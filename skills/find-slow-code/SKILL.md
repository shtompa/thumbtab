---
name: find-slow-code
description: Use when investigating slow endpoints, slow builds, large bundles, high memory use, or sluggish UI rendering. Triggers on "find slow code", "optimize performance", "why is this slow", "bundle too big", or "N+1 query".
---

# Find Slow Code

> **Iron Law:** `MEASURE FIRST, FIX THE #1 BOTTLENECK, MEASURE AGAIN — NO BLIND OPTIMIZATIONS.`

## Protocol

1. **Baseline:** Capture one reproducible metric (latency, query count, bundle KB, render count, memory).
2. **Profile top suspects:**
   - **Backend/DB:** N+1 queries, missing indexes, unbounded fetches, serialized awaits.
   - **Frontend:** Oversized bundles, unoptimized assets, wasted re-renders, blocking scripts.
   - **Runtime/Build:** Repeated work inside tight loops, uncached expensive calls.
3. **Fix one bottleneck:** Smallest blast radius, highest measured payoff.
4. **Re-measure:** Re-run the exact baseline check.
5. **Revert** any "optimization" that adds complexity with no measurable win.

## Red Flags — STOP
- Adding caching or memoization before measuring where time is spent.
- Claiming `"much faster"` without before/after numbers.

## Output Format & Example
`Metric | Before | After | Delta` + 1-line root bottleneck fixed.
- ✅ `GET /orders | 840ms (42 SQL) | 62ms (2 SQL) | -93%` (joined line items).
- ❌ Wrapped 5 random functions in `useMemo` with no render profile.
