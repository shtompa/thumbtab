#!/usr/bin/env bash
set -euo pipefail

# Cross-tool installer for autopilot skills.
# Supports: antigravity, claude, codex, cursor, all

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$SCRIPT_DIR/skills"

TOOL="antigravity"
SCOPE="global"
TARGET="$(pwd)"
FILTER_SKILLS=""
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage: ./install.sh [options]

Options:
  --tool <name>     antigravity | claude | codex | cursor | all (default: antigravity)
  --scope <scope>   global | project (default: global)
  --target <path>   Project directory when --scope project (default: current dir)
  --skills <csv>    Comma-separated subset of skills (default: all)
  --dry-run         Print actions without copying files
  -h, --help        Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tool) TOOL="${2:-}"; shift 2 ;;
    --scope) SCOPE="${2:-}"; shift 2 ;;
    --target) TARGET="${2:-}"; shift 2 ;;
    --skills) FILTER_SKILLS="${2:-}"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ "$SCOPE" != "global" && "$SCOPE" != "project" ]]; then
  echo "Invalid --scope '$SCOPE'. Use 'global' or 'project'." >&2
  exit 1
fi

dest_for_tool() {
  local tool="$1"
  if [[ "$SCOPE" == "global" ]]; then
    case "$tool" in
      antigravity) echo "$HOME/.gemini/config/skills" ;;
      claude)      echo "$HOME/.claude/skills" ;;
      codex)       echo "$HOME/.agents/skills" ;;
      cursor)      echo "$HOME/.claude/skills" ;;
      *) echo "Unknown tool: $tool" >&2; return 1 ;;
    esac
  else
    case "$tool" in
      antigravity) echo "$TARGET/.agents/skills" ;;
      claude)      echo "$TARGET/.claude/skills" ;;
      codex)       echo "$TARGET/.agents/skills" ;;
      cursor)      echo "$TARGET/.claude/skills" ;;
      *) echo "Unknown tool: $tool" >&2; return 1 ;;
    esac
  fi
}

if [[ "$TOOL" == "all" ]]; then
  TOOLS=(antigravity claude codex cursor)
else
  TOOLS=("$TOOL")
fi

# Collect skill names
AVAILABLE=()
for dir in "$SKILLS_SRC"/*/; do
  [[ -f "$dir/SKILL.md" ]] || continue
  AVAILABLE+=("$(basename "$dir")")
done

SELECTED=()
if [[ -n "$FILTER_SKILLS" ]]; then
  IFS=',' read -ra REQUESTED <<< "$FILTER_SKILLS"
  for name in "${REQUESTED[@]}"; do
    name="$(echo "$name" | xargs)"
    if [[ ! -f "$SKILLS_SRC/$name/SKILL.md" ]]; then
      echo "Skill not found: $name" >&2
      exit 1
    fi
    SELECTED+=("$name")
  done
else
  SELECTED=("${AVAILABLE[@]}")
fi

# Deduplicate destination paths when installing multiple tools (e.g. claude+cursor or antigravity+codex)
SEEN_DESTS=""
for t in "${TOOLS[@]}"; do
  DEST="$(dest_for_tool "$t")"
  if [[ " $SEEN_DESTS " == *" $DEST "* ]]; then
    echo "[skip] $t shares destination $DEST"
    continue
  fi
  SEEN_DESTS="$SEEN_DESTS $DEST"

  echo "[tool] $t -> $DEST (${#SELECTED[@]} skills)"
  for skill in "${SELECTED[@]}"; do
    SRC="$SKILLS_SRC/$skill"
    OUT="$DEST/$skill"
    if [[ "$DRY_RUN" -eq 1 ]]; then
      echo "  [dry-run] copy $SRC -> $OUT"
    else
      mkdir -p "$DEST"
      rm -rf "$OUT"
      cp -R "$SRC" "$OUT"
    fi
  done
done

echo "Done."
