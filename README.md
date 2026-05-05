# paper-reader (Codex skill)

Generate a **diagram-first** reading artifact for deep learning papers: a single architecture infographic (center diagram + step-by-step callouts around it), plus optional notes/review text.

## Install

Copy the `paper-reader/` folder into your Codex skills directory:

- `~/.codex/skills/paper-reader` (default)

## Use

In Codex, invoke:

- “Use `$paper-reader` on this paper PDF and output one architecture infographic with step-by-step callouts.”

Supported inputs:

- PDF (recommended)
- arXiv ID/URL
- DOI (for BibTeX)

## Output

Default output includes:

- 1 PNG infographic (re-drawn architecture diagram + callouts)
- A short text legend (callout list)

## Example (OpenScene, 2023)

![OpenScene diagram-first infographic](./assets/openscene_infographic.png)

![OpenScene original method overview figure](./assets/openscene_method_overview_with_caption.png)

## Example (EMBODIEDSAM, ICLR 2025)

![EMBODIEDSAM diagram-first infographic](./assets/embodiedsam_iclr2025_infographic.png)

![EMBODIEDSAM original method overview figure](./assets/embodiedsam_original_flowchart.png)
