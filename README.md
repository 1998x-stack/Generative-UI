<div align="center">

# Generative UI

### Design. Render. Critique. Refine.

An evidence-first design harness for AI agents.<br>
Turn structured ideas into beautiful, self-contained HTML and SVG — **no vision model required.**

![Version](https://img.shields.io/badge/version-4.0.0-146b5c) ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Output](https://img.shields.io/badge/output-HTML%20%2F%20SVG-525e59) ![Runtime](https://img.shields.io/badge/runtime-offline-146b5c)

[Quickstart](#quickstart) · [Gallery](#gallery) · [Architecture](#architecture) · [Evaluations](#evaluations) · [中文说明](README.zh-CN.md)

</div>

![Actual rendered research, mathematics and architecture previews](docs/gallery.png)

## Why Generative UI?

Most AI-generated UI is a one-shot output. Generative UI treats design as a **testable search process**: preserve the facts, explore compositions, measure defects, try bounded repairs, and retain only verified improvements. The default critic works with browser geometry, not a vision API.

- **Design system:** typography, semantic color, visual hierarchy, native SVG charts and diagrams, responsive light/dark themes.
- **Communication design:** conclusion-led titles, meaningful visual emphasis, evidence and uncertainty, interactive learning checkpoints.
- **Design search:** five composition policies — Flow, Focus, Rail, Spread, Studio — sharing the same content fingerprint.
- **Evidence-first critic:** measure actual SVG font sizes, potential label collisions and boundary issues. Try constrained repairs, rerun regression checks, and roll back failed attempts.
- **Design memory:** explicitly approved repair recipes with evidence, scope, retrieval and fresh validation. Optional human or multimodal review, never a fabricated beauty score.

## Quickstart

Requires Python 3.10+ and Git. A modern browser opens the output directly. Installation may require network access; generated pages do not need a CDN or an API key.

```bash
git clone https://github.com/1998x-stack/Generative-UI.git generative-ui-skill
cd generative-ui-skill
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/render.py examples/specs/research-report.json -o report.html
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Open `report.html` in your browser.

### Use as an Agent Skill

Clone into your agent's skill discovery directory (the host must support Agent Skills; discovery paths vary by host and version):

```bash
mkdir -p .pi/skills
git clone https://github.com/1998x-stack/Generative-UI.git .pi/skills/generative-ui-skill
```

Read [SKILL.md](SKILL.md) for the workflow and deliverable contract. Example prompt:

> Use generative-ui-skill to explain the trade-offs in a retrieval pipeline. Preserve the input data and sources. Generate a standalone HTML report, compare alternative layouts, and report the quality checks actually performed.

### Compare, critique and refine

```bash
python -m pip install -r requirements-browser.txt
python -m playwright install chromium
python scripts/compete.py examples/specs/research-report.json --out competition --goal compare --browser
python scripts/critic.py examples/specs/interactive-math.json --out run-math --goal explore --rounds 2
```

Without Chromium or a vision model:

```bash
python scripts/critic.py examples/specs/research-report.json --out run-static --static-only
```

Static-only results are explicitly unverified at browser/visual level. See the [critic and memory guide](references/critic-and-memory.md) for approvals, evidence and optional external visual review.

## Gallery

Download or clone the HTML files and open them locally. GitHub's file viewer displays source rather than running the interactive page.

| Example | HTML source | Editable specification |
|---|---|---|
| Research report | [HTML](examples/research-report.html) | [JSON](examples/specs/research-report.json) |
| Interactive mathematics | [HTML](examples/interactive-math.html) | [JSON](examples/specs/interactive-math.json) |
| Neural network | [HTML](examples/neural-network.html) | [JSON](examples/specs/neural-network.json) |
| Business case | [HTML](examples/business-case.html) | [JSON](examples/specs/business-case.json) |
| Agent harness | [HTML](examples/agent-harness.html) | [JSON](examples/specs/agent-harness.json) |

Explore all [examples](examples/index.html), the [V3 competition gallery](evals/v3/index.html), and the [V4 actual repair evidence](evals/v4/interactive-math/studio/). All example data are illustrative unless the source specification states otherwise.

## Architecture

```mermaid
flowchart TD
    A[Design brief] --> B[Validated UI spec]
    B --> C[Candidate layouts]
    C --> D[Native HTML / SVG renderer]
    D --> E[Static and geometry critic]
    E --> F{Bounded repair and regression}
    F -->|Accepted| G[Verified artifact]
    F -->|Rejected| D
    F -->|Explicit approval| H[Design memory]
    H --> C
    D -. optional .-> I[Human or vision critic]
    I -. evidence .-> F
```

| Capability | Static only | Browser geometry | Optional visual review |
|---|:---:|:---:|:---:|
| Schema & content checks | ✓ | ✓ | ✓ |
| Candidate layout search | ✓ | ✓ | ✓ |
| Actual rendered geometry & interactions | — | ✓ | ✓ |
| Verified repair & memory | — | ✓ | ✓ |
| Subjective visual assessment | — | — | External |

## Version history

Each branch retains its historical source and evidence. `main` and `v4.0.0` are the latest snapshot; do not backport new features into archived versions.

| Branch | Milestone |
|---|---|
| [v1.0.0](../../tree/v1.0.0) | Structured rendering and design tokens |
| [v2.0.0](../../tree/v2.0.0) | Art direction, communication design, Reflexion |
| [v3.0.0](../../tree/v3.0.0) | Multi-candidate composition and competition |
| [v4.0.0](../../tree/v4.0.0) | Geometry critic, bounded repair, design memory |

## Evaluations

The archived V4 run records **59/59 unit tests · 96/96 Chromium cases · 9/9 integration checks · zero vision-model calls**. In the three mathematics layouts, the small-label warnings fell from 72 to 0; the same repair was revalidated on a second parameter set. These are recorded local results, not a GitHub CI badge or a claim about human learning outcomes.

```bash
python -m unittest discover -s tests
python scripts/evaluate.py --browser
```

Read the [V4 evidence summary](evals/v4/summary.json), [V4 Reflexion log](evals/reflexion-v4.md), and [communication rubric](evals/communication-rubric.md). Actual rendered screenshots are retained alongside the reports.

## Repository layout

```text
SKILL.md          Agent workflow and deliverable contract
schemas/          Closed, versioned UI schema
components/       Native renderer registry
tokens/           Design tokens and layout policies
assets/           Local runtime and browser critic
scripts/          Render, compete, critique, repair, remember
references/       Design and engineering knowledge
evals/            Reproducible fixtures, logs, screenshots
tests/            Regression tests
examples/         Runnable HTML and editable specs
```

## Contributing

Reproduce an issue with a minimal spec, describe the expected behavior, and include a screenshot or measured evidence when relevant. New components require schema, renderer and regression coverage. Keep the renderer portable and avoid adding network dependencies to generated pages.

## Scope & attribution

This is an independent implementation, not OpenAI's private rendering engine or an official ChatGPT integration. It uses [Agent Skills](https://agentskills.io/specification), [SVG](https://www.w3.org/TR/SVG2/), [JSON Schema](https://json-schema.org/draft/2020-12), and design guidance including [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as public references. Geometry checks cannot establish artistic quality, comprehensive accessibility, or real reader comprehension. The component registry is intentionally finite. The original detailed guide is preserved in [docs/ORIGINAL-README.md](docs/ORIGINAL-README.md).

Licensing terms have not been specified; no open-source license is asserted.
