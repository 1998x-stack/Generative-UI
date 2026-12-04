# Reflexion loop (design memory, not model training)

1. Freeze baseline spec, screenshot(s), and test summary. Write the intended audience and learning/decision target in `evals/design-brief-template.md`.
2. Compose a candidate and run `python scripts/design-review.py spec.json` (heuristic guidance, not a pass/fail score).
3. Render and execute static/browser tests. Inspect screenshots at 360/768/1280 and both themes; use actual pixels. Check one focal point, chart fidelity, semantic geometry, reading order and interaction.
4. Log each issue: observable evidence → hypothesis → root cause → patch → test → outcome → reusable rule. Separate subjective judgment from verified defects. See `evals/reflexion-log.md`.
5. Retry only affected parts, then re-run full regression. Maximum three revision rounds by default; do not silently loop forever. Prefer the smallest semantic fix over decorative polish. Stop when no known hard blocker remains, the brief is satisfied, and marginal changes no longer address a documented problem; state residual limitations. If a gate fails, never call the result verified.
6. Persist generalized rules into references/tests only when supported by evidence; avoid copying user secrets or domain-specific claims into memory. Keep old compatible specs working. No unsupported numeric aesthetic or communication-effect scores.

The script is a deterministic preflight critic. A calling agent must perform visual critique and reason about intent; there is no autonomous LLM service bundled and no background execution. For human evaluation use the comprehension protocol in `communication-design.md`.
