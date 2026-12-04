---
name: generative-ui-skill
description: >-
  Design and build polished, accessible, responsive, self-contained HTML and SVG visual explanations, interactive lessons, research reports, dashboards, business cases, mathematical visualizations and embeddable widgets. Use when asked to visualize, explain visually, generate HTML/SVG, build interactive charts or create a professional design artifact; not for ordinary text responses or when a specific output medium excludes HTML.
metadata:
  version: "4.0.0"
  category: design-visualization
  output: html-svg
compatibility: Python 3.10+; jsonschema for schema validation; optional Playwright and Chromium for browser quality gates. Generated HTML requires only a modern browser.
---

# Generative UI Skill

Build useful, restrained, trustworthy visual experiences. Treat interface design as information architecture, not decoration. This is an independent implementation inspired by publicly documented design practices, not an OpenAI internal renderer.

## Deliverable contract

- Default: a single offline HTML file with inline CSS, SVG, and local JavaScript when interaction is justified; no CDN, tracking, fonts fetched from the network, or remote assets by default.
- Also keep a `*.json` source specification when using the structured renderer. If the user requests SVG only, output a standalone SVG with accessible title/description; do not substitute HTML.
- For embed requests, use `mode: embed`, no fake application chrome, no full-page hero. State which sandbox permissions are needed. Do not claim native ChatGPT integration.
- Preserve requested language, sources, factual values, units, and uncertainty. Never manufacture data or citations; clearly label illustrative data.
- Report actual validation, browser widths, interaction checks and remaining issues; do not claim visual review or accessibility conformance if not performed.

## Art direction and communication contract (v2)
Read [art direction](references/art-direction.md) and [communication design](references/communication-design.md). For complex work fill [design brief](evals/design-brief-template.md). Choose `editorial`, `technical`, or `lesson` profile; add an evidence-backed takeaway or guiding question, and place each reading cue beside the relevant visual. For teaching use predict → manipulate → observe → explain → transfer. Use `checkpoint` only when self-check adds value. For numeric x values use `xScale: linear` rather than misleading equal spacing. For qualitative comparison do not introduce arbitrary color preference.

Run `python scripts/design-review.py spec.json` for explainable preflight warnings; it does not measure beauty or comprehension. Follow [Reflexion](references/reflexion.md) and [communication rubric](evals/communication-rubric.md): save baseline, critique, patch, re-test, persist supported general rules. Report real verification, not invented scores.

## Multi-candidate design search (v3)
For a complex artifact or explicit design optimization, read [design competition](references/design-competition.md) and [competition rubric](evals/competition-rubric.md). Freeze the shared JSON source. Run `python scripts/compete.py spec.json --out competition --browser --goal compare` (choose goal narrative/compare/explore/reference/overview; omit to infer and disclose the inference). Inspect `competition/index.html` and the screenshots. `--mobile-first` changes rule priority. A rule preference is provisional, not a visual winner. If you can inspect all eligible candidates, run `python scripts/select-design.py competition/report.json --template --out competition/review.json`, fill each rating with observed evidence and reviewer identity/kind, then run with `--review competition/review.json --out competition/selection.json`. If you cannot inspect screenshots, leave ratings blank and report that visual selection is pending. Preserve source, units, qualifiers, reading order, and controls. Any hard-gate failure excludes the candidate; repair then rerun. Store genuine Reflexion observations and tests, not invented improvements.

## Evidence-first critic and design memory (v4)
For complex design or explicit refinement, prefer [critic and memory](references/critic-and-memory.md). Run `python scripts/critic.py spec.json --out fresh-run --goal compare --rounds 1` with Chromium. No multimodal model is required. When no browser exists, run `--static-only`, keep selection unverified, and disclose limitations. Geometry diagnostics are not beauty scores. Fix through allowlisted recipes, test all widths/themes, reject regressions, keep source frozen. Optionally retrieve explicitly approved local recipes with `--memory memory/approved.json`; re-test every reuse. Never silently promote memory. For actual human/vision reviews use `scripts/visual_adapter.py`, bind observations to screenshot digests, and do not claim visual selection when review was not performed. See `evals/reflexion-v4.md` for actual experiments.

## Workflow (Plan → Compose → Render → Inspect → Refine → Deliver)

1. Identify audience, task, question, medium, viewport and evidence. Determine the one takeaway and what the user should be able to do. Ask only if an essential requirement is missing; otherwise state reasonable assumptions.
2. Choose a visual grammar: sequence → flow; comparison → bars/table; trend → line; relationship → scatter; structure → layered graph; mathematical mechanism → coordinate plot + meaningful parameters. Plain text is better when visualization adds no insight.
3. Read `references/design-principles.md` and the relevant specialist reference; see routing below. Sketch a compact layout with one visual focal point, clear text hierarchy and consistent semantic colors. For a complex page, record a design brief with intended interactions and evidence.
4. For supported layouts, author JSON against `schemas/ui.schema.json` (inspect `examples/specs/`). Run `python scripts/validate.py spec.json`, then `python scripts/render.py spec.json -o output.html`. Paths are relative to this skill directory or may be absolute. The renderer performs validation again. No raw HTML, arbitrary code, or SVG injection is accepted in the schema.
5. For supported static chart/diagram SVG export, run `python scripts/export-svg.py spec.json --section INDEX -o output.svg` (zero-based section index). For unsupported designs (custom geometry, advanced interaction, other SVG-only), use native HTML/CSS/SVG and the local tokens. Follow the same accessibility and safety constraints; do not force an unsuitable template. Use `assets/custom-template.html` as a starting point if useful. This path is not automatically secured by the structured renderer; manually audit custom JS and markup.
6. Test locally. Run `python scripts/visual-review.py output.html --out review` for 360/768/1280 px, light/dark, offline, keyboard interaction and basic layout checks; inspect screenshots with your visual capability. Use `python scripts/evaluate.py --browser` to run the bundled regression suite (not an evaluation of every new deliverable). If browser access is unavailable, disclose it and run schema/static validation where possible.
7. Fix root causes: illegible labels, cropped marks, misleading scales, unresponsive controls, duplicated content, color-only encoding, inaccessible buttons, data ambiguity. Re-run tests. Deliver file, source, and concise verification note. No publishing or external writes without authorization.

## Routing: load only the references needed

| Task | Read |
|---|---|
| All visual artifacts | [Design principles](references/design-principles.md), [quality rubric](evals/visual-rubric.md) |
| Text-heavy report / editorial | [Typography](references/typography.md), [color system](references/color-system.md) |
| Diagram / math / standalone SVG | [SVG guidelines](references/svg-guidelines.md), [math](references/mathematics.md) |
| Data dashboard / research | [Chart guidelines](references/chart-guidelines.md), [evidence](references/evidence.md) |
| Interactive widget / embed | [Interaction](references/interaction-patterns.md), [security](references/security.md) |
| Structured renderer | [Schema guide](references/schema-guide.md), [component catalog](components/README.md) |
| Testing and reflection | [Quality gates](references/quality-gates.md), [rubric](evals/visual-rubric.md) |

## Design rules

- One main idea per visualization, with title, units, labels, and explanatory text where needed. Do not wrap every paragraph in a card; avoid arbitrary badges, decoration, gradients and excessive shadows.
- Default text scale: 14–16px body, 12–13px annotation, 20–28px section/page heading; use readable mobile labels and flexible layout rather than scaling text with viewport width. Maintain 4.5:1 normal text contrast and keyboard-visible focus.
- Use semantic color, and redundant text/shape/line-style cues; preserve meaning in dark mode. For charts show exact values or a table, avoid fake precision, start bars at zero, and distinguish simulation from observed evidence.
- Interactive controls must change a meaningful derived quantity, provide labels, keyboard operation and reset where useful. Respect reduced motion. Prefer semantic HTML for text and controls, native SVG for data marks.
- Escape untrusted strings, disallow arbitrary script or URLs in structured input, avoid external requests and secret data, and prefer least privilege when embedding.

## Completion checklist

Intent and evidence correct; appropriate visual encoding; clear hierarchy; mobile/desktop and light/dark verified where possible; all controls work; no unintentional network, overflow, JS errors or unsafe HTML; sources/limitations visible; artifact opens offline. For subjective visual evaluation use rubric and screenshot inspection, not automated pass count alone.
