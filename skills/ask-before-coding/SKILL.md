---
name: ask-before-coding
description: Use when a feature request or task prompt is vague, ambiguous, or has major architectural trade-offs before writing any code. Triggers on "grill me", "clarify requirements", "ask before coding", or underspecified tasks.
---

# Ask Before Coding

Five minutes of good questions beats an hour of rewriting the wrong feature.

## Protocol

1. **Do not edit source code yet.**
2. Check the repo briefly first — never ask something the codebase already answers.
3. Ask **3–5 sharp, concrete questions** covering only the real unknowns:
   - Scope (what is explicitly *out* of scope?)
   - Edge cases / error behavior
   - Data shape / API contract / state persistence
   - Constraints (performance, backward compatibility, existing libraries)
4. Offer a sensible **default recommendation** for each question so the user can approve in one reply.
5. Once answered, summarize the agreed spec in 5–8 bullets, then start coding.
