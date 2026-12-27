#!/usr/bin/env python3
"""Zero-dependency unit tests for autopilot helpers, rule sync, hooks, routing, and installer."""
from __future__ import annotations

import base64
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
TINY_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)


def run_py(script: Path, *args: str, env: dict[str, str] | None = None, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        env=env,
        input=input_text,
        timeout=15,
    )


class AutopilotHelpersTest(unittest.TestCase):
    def test_file_to_markdown_html_csv_json_docx_and_cache(self) -> None:
        script = SKILLS / "file-to-markdown" / "scripts" / "to_markdown.py"
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            html_file = td / "page.html"
            md_out = td / "page.md"
            html_file.write_text("<html><style>x{}</style><body><h1>Title</h1><p>Hi</p></body></html>", encoding="utf-8")
            res = run_py(script, str(html_file), "--out", str(md_out))
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("# Title", md_out.read_text(encoding="utf-8"))
            self.assertNotIn("x{}", md_out.read_text(encoding="utf-8"))

            res_cached = run_py(script, str(html_file), "--out", str(md_out))
            self.assertEqual(res_cached.returncode, 0)
            self.assertIn("cached=", res_cached.stdout)

            csv_file = td / "rows.csv"
            csv_file.write_text("name,role\nAlice,dev\n", encoding="utf-8")
            res_csv = run_py(script, str(csv_file))
            self.assertEqual(res_csv.returncode, 0)
            self.assertIn("| Alice | dev |", res_csv.stdout)

            big_json = td / "big.json"
            big_json.write_text(json.dumps({"items": [{"id": i, "text": "a" * 150} for i in range(50)]}), encoding="utf-8")
            res_json = run_py(script, str(big_json))
            self.assertEqual(res_json.returncode, 0)
            self.assertIn("Compact JSON schema summary", res_json.stdout)

            docx_file = td / "sample.docx"
            with zipfile.ZipFile(docx_file, "w") as zf:
                zf.writestr(
                    "word/document.xml",
                    '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                    "<w:body><w:p><w:r><w:t>Hello DOCX</w:t></w:r></w:p></w:body></w:document>",
                )
            res_docx = run_py(script, str(docx_file))
            self.assertEqual(res_docx.returncode, 0)
            self.assertIn("Hello DOCX", res_docx.stdout)

            unknown = td / "blob.bin"
            unknown.write_bytes(b"\x00\x01")
            res_bin = run_py(script, str(unknown))
            self.assertEqual(res_bin.returncode, 2)
            self.assertIn("NO_CONVERTER", res_bin.stderr)

    def test_image_to_markdown_no_upscale(self) -> None:
        script = SKILLS / "image-to-markdown" / "scripts" / "prep_image.py"
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "dot.png"
            dst = Path(tmp) / "out.png"
            src.write_bytes(TINY_PNG)
            res = run_py(script, str(src), "--out", str(dst), "--skip-ocr")
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("size=1x1", res.stdout)
            if dst.exists():
                self.assertEqual(dst.stat().st_size, src.stat().st_size, "Must not upscale small images")

    def test_compact_run_pass_fail_empty(self) -> None:
        script = SKILLS / "shorten-command-output" / "scripts" / "compact_run.py"
        ok = run_py(script, "--", sys.executable, "-c", "pass")
        self.assertEqual(ok.returncode, 0)
        self.assertIn("exit=0 lines=0", ok.stdout)

        fail = run_py(
            script,
            "--max-lines",
            "8",
            "--",
            sys.executable,
            "-c",
            "import sys; print('\\n'.join(f'ok {i}' for i in range(25))); print('AssertionError: boom'); sys.exit(1)",
        )
        self.assertEqual(fail.returncode, 1)
        self.assertIn("AssertionError: boom", fail.stdout)
        self.assertIn("[compressed: showing 8/26 lines]", fail.stdout)

    def test_triage_logs_clusters_duplicates(self) -> None:
        script = SKILLS / "error-log-triager" / "scripts" / "triage_logs.py"
        sample = (
            "2026-01-01T10:00:00Z ERROR req 123e4567-e89b-12d3-a456-426614174000 failed at 0xdeadbeef\n"
            "2026-01-01T10:00:01Z ERROR req 987e6543-e21b-12d3-a456-426614174000 failed at 0xcafebabe\n"
            "INFO healthy\n"
        )
        res = run_py(script, "-", input_text=sample)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("error_lines=2 unique_clusters=1", res.stdout)
        self.assertIn("[2x]", res.stdout)

    def test_repo_map_and_skill_auditor(self) -> None:
        mapper = SKILLS / "repo-mapper" / "scripts" / "repo_map.py"
        res_map = run_py(mapper, str(ROOT / "scripts"), "--ext", ".py")
        self.assertEqual(res_map.returncode, 0)
        self.assertIn("validate-skills.py", res_map.stdout)

        auditor = SKILLS / "skill-auditor" / "scripts" / "audit_skills.py"
        res_audit = run_py(auditor, str(SKILLS))
        self.assertEqual(res_audit.returncode, 0)
        self.assertIn("Skills: 35", res_audit.stdout)

    def test_routing_benchmark_isolated_home(self) -> None:
        script = SKILLS / "using-best-skill" / "scripts" / "list_local_skills.py"
        cases = json.loads((ROOT / "tests" / "routing_cases.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as fake_home:
            env = dict(os.environ)
            env["HOME"] = fake_home
            for case in cases:
                res = run_py(script, "--root", str(SKILLS), "--query", case["query"], "--limit", "1", env=env)
                self.assertEqual(res.returncode, 0, res.stderr)
                first_line = res.stdout.strip().splitlines()[0]
                if case["expect"] == "NO_LOCAL_MATCH":
                    self.assertEqual(first_line, "NO_LOCAL_MATCH", f"Query={case['query']} got={first_line}")
                else:
                    self.assertIn(f"] {case['expect']}:", first_line, f"Query={case['query']} expected={case['expect']} got={first_line}")

    def test_rule_sync_with_using_best_skill(self) -> None:
        rule_text = (ROOT / "rules" / "using-best-skill.md").read_text(encoding="utf-8")
        skill_text = (SKILLS / "using-best-skill" / "SKILL.md").read_text(encoding="utf-8")
        marker = "\n# Using Best Skill\n"
        self.assertIn(marker, rule_text)
        self.assertIn(marker, skill_text)
        self.assertIn("<SUBAGENT-STOP>", rule_text)
        self.assertEqual(
            rule_text[rule_text.index(marker) + 1 :].strip(),
            skill_text[skill_text.index(marker) + 1 :].strip(),
            "rules/using-best-skill.md must stay byte-identical to skills/using-best-skill/SKILL.md",
        )

    def test_session_start_hook_outputs_valid_json(self) -> None:
        hook = ROOT / "hooks" / "session-start"
        proc = subprocess.run(["bash", str(hook)], capture_output=True, text=True, timeout=10)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        ctx = data["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Using Best Skill", ctx)
        self.assertNotIn("<skill-dir>", ctx, "Hook must resolve <skill-dir> to actual plugin path")

    def test_agents_and_install_sh(self) -> None:
        for name in ("repo-scout.md", "diff-reviewer.md", "log-triager.md"):
            content = (ROOT / "agents" / name).read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\n"), f"{name} missing frontmatter")
            self.assertIn("subagent: true", content)

        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "proj"
            target.mkdir()
            proc = subprocess.run(
                ["bash", str(ROOT / "install.sh"), "--tool", "all", "--scope", "project", "--target", str(target), "--skills", "using-best-skill,file-to-markdown"],
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue((target / ".agents" / "skills" / "using-best-skill" / "SKILL.md").is_file())
            self.assertTrue((target / ".claude" / "skills" / "file-to-markdown" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
