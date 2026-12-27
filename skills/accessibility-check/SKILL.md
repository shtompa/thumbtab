---
name: accessibility-check
description: Use when building, editing, or reviewing frontend UI components, forms, modals, or pages to ensure keyboard support, labels, semantic HTML, and readable contrast. Triggers on "accessibility check", "a11y", "ARIA", or "screen reader".
---

# Accessibility Check

> **Iron Law:** `EVERY INTERACTIVE CONTROL MUST WORK WITH KEYBOARD, LABELS, AND VISIBLE FOCUS.`

## Checklist

1. **Semantic HTML:** `<button>`, `<a>`, `<nav>`, `<main>`, `<label>` — never `<div onClick>`.
2. **Labels & Names:** Every input has `<label>`/`aria-label`; icon-only buttons have accessible names; images have `alt` (or `alt=""` if decorative).
3. **Keyboard Flow:** Reachable via `Tab`, activates on `Enter`/`Space`, modals/menus close on `Escape` and manage focus cleanly.
4. **Focus Visibility:** Never set `outline: none` without a visible `:focus-visible` ring.
5. **Contrast & Targets:** ≥ 4.5:1 normal text (≥ 3:1 large text/UI), tap targets ≥ 44×44px on mobile.
6. **Live Feedback:** Inline errors and async updates use `aria-live` or clear focus cues.

## Red Flags — STOP
- Using `<div onClick>` or `<span onClick>` for buttons/links.
- Shipping icon-only close/menu buttons with no `aria-label`.

## Output Format & Example
`[ISSUE] file:line — Why it matters — Exact fix`
- ✅ `[ISSUE] Modal.tsx:19 — <div onClick> unreachable via Tab — Use <button type="button" aria-label="Close">`.
- ❌ Ship a modal with mouse-only click close and invisible focus ring.
