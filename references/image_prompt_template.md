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
- Keep spacing generous; avoid overlapping lines.

## Content to fill in
- Paper title: {{TITLE}}
- Task: {{TASK}}
- Diagram focus: {{FOCUS}}  (model-structure / training-pipeline)
- Steps (5–9 total): {{STEPS}}

## Output constraints
- No tiny text.
- No photorealistic images.
- Prefer simplified icons for modalities (image / point cloud / text).

## Prompt (copy/paste and fill)

Create a clean deep-learning model architecture infographic in Chinese.

Paper: {{TITLE}}.
Task: {{TASK}}.
Focus: {{FOCUS}}.

Center diagram blocks and connections (re-draw, simplified but faithful):
{{CENTER_DIAGRAM}}

Around the diagram, place 8 numbered callout boxes with short explanations (1–2 lines each), and arrows pointing to the referenced block:
{{STEPS}}

Make it look like a high-quality figure from a CVPR/ICLR paper: crisp lines, consistent typography, white background, legible at 1920px width.
