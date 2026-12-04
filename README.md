# Generative UI

**Design, render, critique, and refine self-contained HTML/SVG with AI agents — even without a vision model.**

Generative UI is an independent Agent Skill and design harness for visual explanations, interactive mathematics, research reports, architecture diagrams and business cases. It turns structured content into offline-ready HTML, explores alternative compositions, and uses browser evidence to detect and repair layout defects.

> **Repository setup:** the four version archives have been built and tested locally. The source-history import is pending; this README is the repository landing page, not a claim that the code is already available here.

## What makes it different?

- **Design, not just code generation:** art direction, information hierarchy, communication design and reusable design tokens.
- **One source, multiple layouts:** compare Flow, Focus, Rail, Spread and Studio without changing the underlying facts.
- **No vision model required:** inspect DOM and SVG geometry, actual rendered font sizes, potential text collisions and overflow.
- **Evidence-first refinement:** constrained repairs, regression gates and approval-based design memory.
- **Portable output:** native HTML/CSS/SVG/JavaScript, no CDN or runtime API key.

## Evolution

| Version | Focus |
|---|---|
| v1.0.0 | Structured renderer and design system |
| v2.0.0 | Art direction, communication and Reflexion |
| v3.0.0 | Multi-candidate design search and selection |
| v4.0.0 | Geometry critic, bounded repair and design memory |

The intended branch policy is one historical branch per version, with `main` pointing to the latest version commit.

## Verification

The packaged v4 evaluation recorded 59/59 unit tests, 96/96 Chromium scenarios and 9/9 integration checks. These are local package results, not GitHub Actions status. No vision model was called. Geometry checks are not a substitute for human aesthetic judgment, comprehensive accessibility testing, or reader comprehension experiments.

## Architecture

```mermaid
flowchart TD
    A[Design brief] --> B[Structured specification]
    B --> C[Candidate compositions]
    C --> D[HTML and SVG rendering]
    D --> E[Static and geometry critic]
    E --> F[Bounded repair and regression]
    F --> G[Verified artifact]
    F --> H[Approved design memory]
    H --> C
```

Independent implementation; not affiliated with OpenAI and not a reproduction of ChatGPT's private rendering system. Licensing terms are not yet specified.
