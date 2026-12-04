# v2.0.0 actual iteration log

Baseline v1.0.0: 17 unit tests and 30 browser scenarios previously passed (summary retained). Examined baseline research desktop and math mobile screenshots. This release was built on a copy, not by overwriting v1.

## Round 1 — meaning and visual structure
| Observation | Root cause | Change | Verification |
|---|---|---|---|
| Research cards visually equal, chart values only in disclosure/hover | Generic panel system lacks editorial hierarchy | Optional kicker/takeaway/insight, editorial profile, direct sparse labels, explicit focus | Research screenshot, unit tests |
| Budget 1/2/4/8/16 plotted equally spaced | Categorical x-axis default | Opt-in numeric linear xScale, monotonic validation, true positions; example caption states scale | Numeric coordinate ratio test |
| Math readout said roots but curve didn't mark them | Missing spatial contiguity | Root markers, range includes roots, legend; checkpoint | Browser state checks |
| Neutral comparison first side accented | Generic decoration suggests preference | Equal rules for both alternatives | CSS inspection |
| No route from exploration to transfer | No pedagogical component | Native disclosure checkpoint for math/case | Keyboard reveal/close |
Round 1 browser 30/30; unit 16/17 (one stale index expectation). Screenshots showed title wrap with isolated Chinese glyph and repeated opening content. No human study performed.

## Round 2 — repair and precision
| Observation | Change | Verification |
|---|---|---|
| Chinese headline broken awkwardly | Shorter specimen titles, balanced CJK wrapping, wider headline measure | Final screenshots |
| Intro repeated main claim | Replace repetition with evaluation methodology | Research source & screenshot |
| Unit test hard-coded second widget index | Derive from section length and keep unique IDs assertion | Unit test |
| Mobile feedback is only buried in connections | Surface explicit feedback cue with direction and wording | Mobile fixture and test |
| Need verify actual pedagogical interaction | Add keyboard disclosure, root marker state tests | Browser matrix |

Final automated result: 30/30 unit tests, 30/30 Chromium scenarios. Subjective screenshot inspection limited to selected examples; do not interpret these numbers as a score for beauty or learning. Remaining limitations: finite renderer, no automatic graph routing, no measured recall/transfer improvement, no complete accessibility/security audit. Existing equal-spacing category mode remains valid for true categories. New fields are optional, schema version remains 1 for backwards compatibility; package release version is 2.0.0.
