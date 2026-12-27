---
name: flaky-test-hunter
description: Use when a test passes sometimes and fails other times, fails only in CI, or behaves differently under parallel runs. Triggers on "flaky test", "intermittent failure", "fails randomly", or "passes locally fails in CI".
---

# Flaky Test Hunter

Never mask flakiness with arbitrary `sleep()` calls or blind retries. Find the source of nondeterminism.

## Protocol

1. **Stress-reproduce:** Run the single failing test repeatedly (e.g., 10–20×) and also in randomized order or parallel workers if supported.
2. **Check the top 5 causes:**
   - **Real clock / timers:** Unmocked `Date.now()`, timeouts, or timezone assumptions.
   - **Async races:** Missing `await`, polling conditions too tight, unhandled promise rejections.
   - **Shared state:** Uncleaned DB rows, globals, env vars, temp files, or module caches.
   - **Ordering / randomness:** Unsorted assertions over sets/maps/DB queries without `ORDER BY`, unseeded RNG.
   - **Network / ports:** Hardcoded ports or live external calls.
3. **Fix deterministically:** Replace sleeps with explicit wait/event hooks, isolate fixtures per test, freeze time, or sort outputs.
4. **Verify stability:** Re-run the targeted test 20× in a row and confirm 20/20 passes.
