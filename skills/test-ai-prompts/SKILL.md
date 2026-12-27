---
name: test-ai-prompts
description: Use when creating or changing LLM prompts, system instructions, tool schemas, or AI-powered features to test output quality systematically instead of eyeballing one run. Triggers on "test prompt", "prompt eval", "eval suite", or "check AI output quality".
---

# Test AI Prompts

Treat prompts like production code — measure changes against real test cases, not vibes.

## Protocol

1. **Define 5–10 small test cases:**
   - 2–3 happy paths
   - 2–3 tricky edge cases (empty/messy/ambiguous input)
   - 1–2 failure/safety cases (out-of-scope or adversarial input)
2. **Pick the cheapest reliable grader:**
   - **Deterministic first:** JSON schema valid, required keys present, regex/substring match, length limit, tool call name/args.
   - **Rubric second:** Short binary checklist (pass/fail per criterion) when grading prose or reasoning.
3. **Compare baseline vs. candidate:** Run the **same** cases before and after the prompt edit.
4. **Report exact score delta:** `Passed X/N -> Y/N`, noting every regression clearly before shipping.
