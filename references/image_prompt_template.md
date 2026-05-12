# Infographic prompt (template)

Goal: generate **one** clean architecture infographic image (PNG). The diagram must be legible at 1920px wide.

## Style
- Clean research-paper figure style, white background.
- Vector-like shapes, consistent line weights, minimal textures.
- Sans-serif font; large readable labels.
- Use a restrained palette (e.g., blue/orange/red/gray).

## Layout
- Put the architecture diagram in the center.
- Put numbered callout boxes around the four sides (top/bottom/left/right).
- Draw arrows from each callout to the corresponding block in the center diagram.
- Route arrows only through whitespace/gutters. Use short orthogonal elbow arrows where possible.
- No arrow, connector, line, or arrowhead may cross, touch, cover, or sit behind any text.
- Keep spacing generous; avoid overlapping lines.
- Keep all text inside its box with visible padding; shorten labels before reducing font size.
- Leave at least one clear arrow-free lane between groups of text boxes.

## Visual polish rules
- Use a clear grid: aligned card edges, consistent spacing, and balanced left/right/top/bottom whitespace.
- Use 2–3 font sizes only, with strong hierarchy between title, block labels, and callout text.
- Keep body copy to 1–2 short lines per callout. Move details to the text legend rather than crowding the image.
- Use consistent line weights and arrowhead sizes.
- Use a restrained palette with one main color plus 2–3 semantic accents; keep contrast high.
- Avoid decorative clutter, gradients, shadows, textures, bokeh, or unnecessary icons.

## Content to fill in
- Paper title: {{TITLE}}
- Task: {{TASK}}
- Diagram focus: {{FOCUS}}  (model-structure / training-pipeline)
- Steps (5–9 total): {{STEPS}}

## Output constraints
- No tiny text.
- No photorealistic images.
- Prefer simplified icons for modalities (image / point cloud / text).
- No text overflow, clipped text, overlapping labels, or lines through text.
- If the layout is crowded, make the diagram wider/taller or reduce the amount of text.

## Prompt (copy/paste and fill)

Create a clean deep-learning model architecture infographic in Chinese.

Paper: {{TITLE}}.
Task: {{TASK}}.
Focus: {{FOCUS}}.

Center diagram blocks and connections (re-draw, simplified but faithful):
{{CENTER_DIAGRAM}}

Around the diagram, place 8 numbered callout boxes with short explanations (1–2 lines each), and arrows pointing to the referenced block:
{{STEPS}}

Hard constraints:
- All text must remain inside its box with padding.
- Arrows must be routed through blank space and must not cross or touch text.
- Arrowheads must land on target block boundaries or empty padding, not on labels.
- Use generous whitespace, aligned card edges, consistent line weights, and high contrast.

Make it look like a high-quality figure from a CVPR/ICLR paper: crisp lines, consistent typography, white background, legible at 1920px width.
