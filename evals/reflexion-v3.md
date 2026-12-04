# V3 Reflexion log

## Iteration 1 — content-invariant search
- Problem: V2 chose a profile, but offered no meaningful alternative layout or explicit rejection process. Implemented five eligible policies, immutable common section/header fingerprint, goal-based ordering, browser gates, and comparison gallery. Added explicit reviewer scoring separate from machine results.
- Evidence: all 15 candidates across five source documents passed the first 90 Chromium viewport/theme cases. The first-round screenshot inspection of research and math desktop montages showed spread brings both evidence charts into one horizontal field; studio brings controls and plot together. It also showed rail can narrow the headline and the focus variant initially over-enlarged the quadratic plot.

## Iteration 2 — visual legibility and stale evidence
- Problem: side-by-side charts scale down SVG text; desktop focus plot uses too much vertical space; a reused output directory could expose old screenshots when browser tests are skipped.
- Patch: scoped 16-unit SVG labels (15 for direct values) to desktop spread, cap desktop focus quadratic at 480 px, remove only known prior screenshot files before each run, validate spec before variant eligibility. Preserve unmodified section markup. Before screenshots in `v3-baseline/`.
- General rules: check actual rendered text size rather than merely viewBox font size; plot size is a communication decision, not maximized by default; never accept stale browser evidence. Re-test all candidates and retain both hard-gate failures and subjective vetoes.
- Limitations: desktop research and math montages and selected pages were visually inspected, not every screenshot scored; no actual reader experiments, no fully automatic aesthetic critic. The included candidate preferences are rule-based and remain provisional.
