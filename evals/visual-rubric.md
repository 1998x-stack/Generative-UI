# Visual review rubric (manual / multimodal)

Score 0–4 for each dimension: 0 unusable; 1 major defects; 2 adequate but flawed; 3 professional; 4 exceptionally clear and purposeful. Attach observations to screenshot, viewport and component. Do not assign scores without actually viewing the artifact. Weighted score = Σ(weight × score/4).

| Dimension | Weight | Evidence |
|---|---:|---|
| Intent & information structure | 20 | correct focal point, useful order, no irrelevant content |
| Data / mathematical integrity | 20 | units, source, scale, exact values, correct transformations |
| Layout & visual hierarchy | 15 | alignment, spacing, grouping, no clipping/overlap |
| Typography & contrast | 10 | readable at actual widths, consistent roles, theme parity |
| Visual encoding & restraint | 10 | correct mark choice, minimal decoration, meaningful colors |
| Interaction & accessibility | 15 | labels, keyboard, reset, alternative data representation |
| Delivery & robustness | 10 | offline, responsive, reproducible, error-free, safe content |

Recommended gate: ≥80/100 and no blocker; no dimension below 2. This is a suggested decision rubric, not a benchmark score. Hard blockers: false evidence or wrong math, nonfunctional required interaction, XSS/network leak, hidden essential content, missing required deliverable. Automated checks cannot replace this rubric. Log before/after issues and distinguish automatic from human/multimodal review.
