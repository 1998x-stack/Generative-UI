# Reflexion V4 — actual no-vision experiments

## Round 1: replace missing vision with grounded diagnostics
- V3 gates reported passing layouts but did not quantify scaled SVG text. Added DOM/CSS/SVG geometry checks and screenshot/HTML hashes. Research report: all four candidate layouts passed 24 browser cases, with zero of the four measured warning categories. No patch proposed; rule preference Spread. Do not claim these are aesthetically optimal.
- Interactive math: three layouts, 360 px light/dark each with 12 SVG labels at 10.07 CSS px (72 label-warning occurrences across variants and themes). All three baseline layouts passed previous gates. Trial `math-label-plus` changes 12 to 14 SVG font units; measured smallest label at 360 px becomes 11.74 CSS px. All three trials accepted: 18 baseline + 18 trial browser cases pass, warnings 72 → 0, no measured overlap or outside warning added. Selection Studio by task rule. No visual model called.

## Round 2: memory must transfer safely
- Promoted the Studio attempt in a separate demo memory file after exact hash and before/after validation. Default `memory/approved.json` stays empty. New source with changed title and coefficients (1.25,1,-1) retrieves exactly one matching scoped recipe (Studio only); it still runs fresh baseline and trial checks. Flow/Focus independently evaluate their own baseline and trial. All 36 cases pass, Studio is preferred. This is a small same-family transfer, not evidence of cross-domain generalization.
- Static-only run generates 4 candidates, preflight and source, reports no browser results and no selection. No fabricated visual ratings.
- Integration assertions: duplicate approval idempotent, scoped retrieval and revocation, invalid attempt rejected, blank external review rejected, tie retained using in-memory synthetic fixture, stale manifest and actual tampered screenshot rejected. These are test fixtures, not genuine subjective reviews.
- Failures that remain: geometry measured at initial render only; bounding boxes are not glyph perception; warning counts are threshold-dependent; browser/OS differences, reading quality, aesthetic and learning outcomes not certified. No real rejected repair occurred in these two math cases; rollback decision is covered by unit tests, not a browser regression experiment. Optional review adapter is implemented but no external actual reviewer is invoked.

See `v4/summary.json`, per-run `report.json`, each raw `browser-report.json`, and before/after PNGs.
