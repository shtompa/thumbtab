---
name: accessibility-check
description: Use when building, editing, or reviewing frontend UI components, forms, modals, or pages to ensure keyboard support, labels, semantic HTML, and readable contrast. Triggers on "accessibility check", "a11y", "ARIA", or "screen reader".
---

# Accessibility Check

AI-generated UI looks good visually but often breaks keyboard and screen-reader users. Audit these 6 essentials.

## Checklist

1. **Semantic HTML:** Use `<button>`, `<a>`, `<nav>`, `<main>`, `<header>`, `<label>` — never `<div onClick>` for interactive controls.
2. **Labels & Names:** Every form input has a linked `<label>` or `aria-label`; icon-only buttons have accessible text; images have meaningful `alt` (or `alt=""` if decorative).
3. **Keyboard Navigation:** All interactive elements are reachable with `Tab`, operable with `Enter`/`Space`, and modals/menus close with `Escape` and manage focus properly.
4. **Focus Visibility:** Never strip focus outlines (`outline: none`) without a visible `:focus-visible` replacement.
5. **Contrast & Size:** Readable text contrast (≥ 4.5:1 normal text, ≥ 3:1 large text/UI) and comfortable tap targets (≥ 44×44px on mobile).
6. **Dynamic Updates:** Inline form errors and async status changes use `aria-live` or clear focus feedback.

Report findings as: `[ISSUE] file:line — Why it matters — Exact fix`.
