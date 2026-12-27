---
name: flaky-test-hunter
description: Use when a test passes sometimes and fails other times, fails only in CI, or behaves differently under parallel runs. Triggers on "flaky test", "intermittent failure", "fails randomly", or "passes locally fails in CI".
---

# Flaky Test Hunter

> **Iron Law:** `NEVER MASK FLAKINESS WITH SLEEP() OR BLIND RETRIES — FIX THE NONDETERMINISM.`

## Protocol

1. **Stress-reproduce:** Run the single test 10–20× in a row, plus randomized order or parallel workers if supported.
2. **Audit the top 5 causes:**
   - **Real clock/timers:** Unmocked `Date.now()`, tight timeouts, timezone assumptions.
   - **Async races:** Missing `await`, fragile polling, unhandled rejections.
   - **Shared state:** Uncleaned DB rows, globals, env vars, temp files, module caches.
   - **Order/randomness:** Assertions on unsorted sets/maps/queries without `ORDER BY`, unseeded RNG.
   - **Network/ports:** Hardcoded ports or live external calls.
3. **Fix deterministically:** Replace sleeps with explicit event/wait hooks, isolate fixtures, freeze time, sort outputs.
4. **Verify:** Re-run 20× consecutively and require **20/20** green.

## Red Flags — STOP
- Increasing a timeout from `1000ms` to `5000ms` without finding why it hung.
- Adding `retry: 3` to hide a real race condition.

## Example
- ✅ Replace `sleep(500)` with `await waitFor(() => status === 'ready')` → 20/20 pass.
- ❌ Bump `setTimeout(done, 200)` to `2000` and move on.
