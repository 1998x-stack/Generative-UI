# Design competition: choose the best fit, not the most decorative

## Start with a brief
Record audience, question, destination (embed/page), dominant device, content dependencies, evidence, and task success criteria. Make a shared JSON source. Never edit facts, units, comparison baselines, captions, source notes or learning sequence to make a candidate look better. If editorial wording changes, verify it separately and restart the shared-source comparison.

| Policy | Intended effect | When to avoid |
|---|---|---|
| flow | Single reading path, stable narrative | Dense desktop cross-comparison |
| focus | Strong visual emphasis, open whitespace, calmer hierarchy | Scan-heavy tasks that need more items visible |
| rail | Desktop editorial header beside content | Embed, lesson, narrow screen, verbose title |
| spread | Adjacent evidence panels on a shared desktop spread | Dependent steps, large/dense charts, unequal scales without explicit labels |
| studio | Simultaneous plot and controls on a wide screen | Narrow screen; tasks without interactive math |

The policies are not universal styles. Generate eligible candidates only; do not reward novelty, color count, shadow, or visual density. At mobile widths the reading order remains intact and some layouts intentionally converge. Structured candidates preserve section order and rendered section content. Layout is not arbitrary code generation.

## Two-stage selection
1. Validate schema, section/header fingerprints, source digest and every viewport/theme's browser gate. A failed or unverified candidate cannot win. Run `compete.py --browser`.
2. The rule-based preference reflects the goal, not aesthetic quality. Open all eligible candidates, inspect light/dark at 360 and 1280 px and optionally 768, examine full page and actual interactions. Use `select-design.py --template` to create a blank review; fill genuine observations before aggregating.
3. Check whether the key conclusion is obvious, evidence remains adjacent, labels are legible, and a reader can navigate without unnecessary cognitive load. Include a concrete screenshot observation per rating. Veto misleading, inaccessible or fundamentally unsuitable designs even if tests passed. Keep ties unresolved unless justified by a new review.
4. Save source and candidate HTML digests, screenshots, review, selection report, and a short reason for discarded alternatives. Review templates must never be reported as completed reviews. The selector checks file presence and HTML digest, not truthfulness or screenshot provenance; the reviewer must inspect the actual files. Subjective scores do not measure communication outcomes.
5. Refine the winning design or repair a rejected candidate. Rerun competition against the same source; invalidate prior reviews when HTML changes. A change to shared facts starts a new comparison. Record before/after evidence, root cause, patch, test, and new general rule. Never claim automatic LLM calls: the host Agent performs semantic and visual review.

## Goal mapping
`narrative` prioritizes flow; `compare` spread; `explore` studio; `reference` rail; `overview` focus. Eligibility overrides preference. `--mobile-first` favors flow/focus since wide-only compositions collapse on small devices. These are explicit heuristic defaults, not learned preferences or user-study results. If multiple solutions are viable, show the tradeoff and keep alternatives.
