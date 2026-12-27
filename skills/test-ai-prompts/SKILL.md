---
name: test-ai-prompts
description: Use when creating or changing LLM prompts, system instructions, tool schemas, or AI-powered features to test output quality systematically instead of eyeballing one run. Triggers on "test prompt", "prompt eval", "eval suite", or "check AI output quality".
---

# Test AI Prompts

> **Iron Law:** `COMPARE BASELINE VS CANDIDATE ON THE SAME TEST CASES — NEVER SHIP ON VIBES.`

## Protocol

1. Define **5–10 fixed cases**:
   - 2–3 happy paths
   - 2–3 tricky edge cases (empty, messy, ambiguous)
   - 1–2 failure/safety cases (out-of-scope or adversarial)
2. Pick the cheapest reliable grader:
   - **Deterministic first:** valid JSON/schema, required keys, regex/substring, length cap, tool name/args.
   - **Rubric second:** binary pass/fail checklist per criterion for prose or reasoning.
3. Run the **same** cases against baseline and candidate prompt.
4. Report exact score delta (`Passed X/N -> Y/N`) and call out every regression before shipping.

## Red Flags — STOP
- Testing a prompt edit on only 1 hand-picked happy-path example.
- Claiming `"better quality"` without recording before/after scores.

## Example
- ✅ `8 cases: 5/8 -> 7/8 (+2 edge cases fixed, 0 regressions).`
- ❌ "I tweaked the wording and the reply looks nicer."
