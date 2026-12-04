# V4 — Evidence-first critic with graceful degradation

## Three capability tiers

1. **Static only:** schema + semantic validation, frozen source, rule preflight and candidate generation. Browser and aesthetic selection are explicitly unverified; no automatic repair acceptance or memory promotion. Use `--static-only` when no browser is available. Browser startup failures are errors, not passes.
2. **Text agent + browser (default):** geometry is read from actual rendered DOM and SVG, not inferred from markup or image descriptions. Run six viewport/theme cases for each baseline and trial. The existing browser gates exercise data interaction, contrast tokens, network, labels and document overflow. `getScreenCTM()` scales SVG font sizes to screen CSS pixels. The critic checks visible SVG text bounding-box overlap, text outside the SVG rectangle and small font; HTML text checks are limited to selected elements. Geometry warnings are proxies, not accessibility certification or perception measurements. A layout may pass all hard gates and still have warnings. Pick a provisional rule preference using lexicographic warning counts then goal policy. Mobile-first only changes the policy tie-break, not severity ordering.
3. **Optional human or visual agent:** export manifest with exact evidence digests, open actual candidate screenshots, fill observations, import external review. This is an adapter, not a bundled multimodal model/API. Keep subjective evaluation separate; no fabricated score if unavailable. Evidence binding detects accidental staleness, not dishonest reviewers. Never claim reader comprehension without user study.

## Bounded Reflexion

Start with immutable source and baseline. A trial can append only one named, locally audited CSS recipe. It cannot change JSON, scripts, numbers, visible source text, or arbitrary HTML. Compare each individual width/theme: no diagnostic code may increase and at least one aggregate count must decrease; content gate and all browser gates must pass. If a trial fails, retain the last accepted artifact. Search is bounded to 0–2 accepted rounds per candidate, max 3 recipes per round. Always inspect rejected trials; no universal recipe is assumed. `chart-compact` may change displayed tick density; full data remain in the original table, which is preserved. If no supported repair succeeds, report unresolved issues and ask an agent to design a new bounded recipe and tests, or deliver with caveats. Do not silently hide text, change units, remove evidence, or suppress warnings to win.

## Design memory

`memory/approved.json` starts empty. The memory tool only promotes an accepted attempt after explicit approval (CLI command), re-reading the source, exact renderer output, before/after files, SHA-256 screenshot evidence and raw diagnostics, and rechecking improvement. Memory contains scoped recipes and evidence digests, not executable model output or arbitrary user text. Scope is exact profile, mode, variant, goal, and component types. An approved match only prioritizes a known recipe; new data always require fresh trigger and full rerun. No global generalization from a single successful example. Revocation prevents retrieval. Single-writer local store; atomic replace but no cross-process locking. Do not approve untrusted run directories; hashes bind files but are not signed proof of origin. Keep source/evidence directories if later audits are needed. Never sync or send memory to an external service without permission.

## Commands

```sh
python scripts/critic.py examples/specs/interactive-math.json --out run-math --goal explore --rounds 2
python scripts/critic.py examples/specs/research-report.json --out run-static --static-only
python scripts/design_memory.py --store memory/approved.json approve run-math/report.json --attempt 0
python scripts/design_memory.py --store memory/approved.json list
python scripts/critic.py examples/specs/interactive-math.json --out run-next --memory memory/approved.json
python scripts/design_memory.py --store memory/approved.json revoke ID
python scripts/visual_adapter.py run-math/report.json --template --out review.json
# Only after actual image inspection by a human or image-capable agent:
python scripts/visual_adapter.py run-math/report.json --review review.json --out selection.json
```

Use new run directories; do not overwrite audit evidence. Open `report.json` and the selected candidate's `html` path relative to the run directory. Each `*-evidence` folder contains screenshot PNGs and browser-report.json. Old V3 tooling remains supported. For custom HTML/SVG outside the structured renderer use separate manual validation; automatic patches are not supported. Geometry cannot measure typographic nuance, color harmony, actual glyph occlusion, chart-mark overlaps, emotional appeal or understanding. Bounding-box estimates can produce false positives; dynamic geometry is currently measured at default state only, although existing interaction gates exercise other states. Font differences between OS/browser can change findings.
