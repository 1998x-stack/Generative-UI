# Information-first design

## Plan before drawing
Define audience, primary question, desired action, data confidence, available width, and interaction budget. Write a one-sentence takeaway. Choose the least complex representation that makes the insight apparent. A diagram is not decoration; each mark must encode information. Prefer a natural reading order, and preserve the user's requested medium.

## Layout grammar
- Editorial: title → finding → evidence → implications → sources. Use whitespace and dividers instead of card grids.
- Embedded: start with the actual visualization; avoid navigation, hero text, brand chrome and repeated titles. Target a 320–760 px host container.
- Dashboard: place 2–4 meaningful metrics before the primary comparison. Never fill empty space with invented metrics.
- Lesson: introduce the concept, let the learner change a meaningful parameter, then explain why and propose a prediction.
- Case: situation → alternatives → evidence → decision questions. Distinguish assumptions and observed facts.

## Hierarchy and craft
Use one dominant focal point, a consistent rhythm (4/8/12/16/24/32 px), one accent plus semantic alternatives, restrained borders, and meaningful grouping. Align values and labels. Avoid repeated pill labels, arbitrary shadows, gradients, tiny captions, fake decorative graphs, and icons that repeat text. Use no more than two column levels. At small widths stack reading-order elements. Avoid layouts that require desktop-only interactions.

## Critique
Identify the top three defects by user impact. Fix structural problems before surface polish. Ask: can a reader state the takeaway in five seconds? Can they recover exact values? Is the next action apparent? Are there unsupported implications? Review at actual viewport size, not only zoomed screenshots.

Public inspiration: https://developers.openai.com/api/docs/guides/frontend-prompt and https://developers.openai.com/plugins/concepts/ui-guidelines . This is our own design system, not a private OpenAI specification.
