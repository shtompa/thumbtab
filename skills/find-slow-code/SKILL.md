---
name: find-slow-code
description: Use when investigating slow endpoints, slow builds, large bundles, high memory use, or sluggish UI rendering. Triggers on "find slow code", "optimize performance", "why is this slow", "bundle too big", or "N+1 query".
---

# Find Slow Code

Measure first, optimize the #1 bottleneck, measure again. Never optimize blindly.

## Protocol

1. **Baseline:** Capture one reproducible metric (response time, query count, bundle KB, render count, CPU/memory).
2. **Profile top suspects:**
   - **Backend/DB:** N+1 queries, missing indexes, unbounded fetches, serialized awaits that could be parallel.
   - **Frontend:** Oversized client bundles, unoptimized images/fonts, unnecessary re-renders, blocking scripts.
   - **Runtime/Build:** Repeated work inside tight loops, uncached expensive calls.
3. **Fix one bottleneck:** Make the highest-impact change with the smallest blast radius.
4. **Re-measure:** Re-run the exact baseline check and confirm the improvement is real.
5. **Guardrail:** Revert any "optimization" that adds complexity without a measurable win.

## Output Format

`Metric | Before | After | Delta` + 1-line summary of the root bottleneck fixed.
