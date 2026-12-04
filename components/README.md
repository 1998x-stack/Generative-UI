# Registry

| Type | Implementation | Contract |
|---|---|---|
| text, note, metrics, steps, comparison, table, sources, checkpoint | layout/render.py | semantic HTML, escaped strings |
| chart | charts/render.py | line or grouped bar, 2–12 categories, ≤3 series, data table, optional numeric x axis and focus |
| diagram | diagrams/render.py | 2–6 layers, ≤3 nodes/layer, adjacent forward edges, at most one feedback edge |
| quadratic | mathematics/render.py + assets/runtime.js | a ∈ [0.25,3], b,c ∈ [-4,4], dynamic graph/readouts and visible real roots |

Adding a component: edit schema, semantic validator, renderer dispatch, design guidance, example, regression tests, and browser interaction checks. Never introduce an unvalidated raw HTML property. Data is not code. Do not assume unsupported component types exist. For arbitrary diagram layouts, custom SVG is the supported escape hatch.
