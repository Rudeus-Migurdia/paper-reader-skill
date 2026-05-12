---
name: paper-reader
description: "Read, summarize, and critique academic research papers (PDFs, arXiv links/IDs, DOIs, conference/journal papers) with a structured workflow. Use when Codex needs to: (1) quickly understand a paper’s contributions, (2) produce reading notes, (3) assess strengths/weaknesses and limitations, (4) extract implementation details, experimental setup, and reproducibility checklist, (5) generate BibTeX from DOI, or (6) propose follow-up experiments and next steps."
---

# Paper Reader

Use this skill to produce high-signal reading notes and reviews, not a section-by-section rewrite. Prefer grounded claims (“the paper reports X on dataset Y”) and explicitly call out missing info.

## Inputs

Ask for one of:
- PDF file (best)
- arXiv ID or URL (e.g., `2301.01234` or `https://arxiv.org/abs/2301.01234`)
- DOI (e.g., `10.1145/...`)
- Plain text excerpt (abstract / key sections) if the user can’t share the PDF

Also ask (briefly) for:
- Goal: `skim` | `deep read` | `implementation` | `review rebuttal` | `journal club`
- Time budget: `5m` | `20m` | `60m+`
- Background level: `beginner` | `practitioner` | `researcher`
- Diagram focus (DL papers): `model-structure` | `training-pipeline` | `ablation-summary`

## Workflow

### 1) Acquire the paper (only if needed)

- If the user gives an arXiv ID/URL and wants a local copy, run `scripts/fetch_arxiv_pdf.py`.
- If the user gives a DOI and wants BibTeX, run `scripts/doi_to_bibtex.py`.
- If the user gives only a web URL, use web browsing tools to fetch the canonical PDF/HTML.

### 2) Diagram-first extraction (default for deep learning papers)

Goal: get a clean image of the **model structure figure** (or training pipeline figure) and use it as the anchor for the explanation.

Do not ask follow-up questions by default. Make reasonable assumptions and proceed.

Preferred input from the user (when they already provided it):
- A screenshot of the architecture figure
- A PDF page number that contains the figure

If a PDF page number is known:
- Render that page to PNG with `scripts/render_pdf_page_png.py`.
- Trim margins/whitespace with `scripts/trim_whitespace.py`.

If the paper image is too dense or unreadable:
- Still proceed by **re-drawing** a clean diagram based on what is visible; clearly label uncertain parts.

### 2) Skim pass (always)

Extract:
- 1–2 sentence problem statement + setting
- Claimed contributions (as bullets)
- Key method idea (one paragraph, no equations unless essential)
- Evidence summary: datasets, baselines, metrics, headline numbers

If the user asked for `skim`, stop here and output: `TL;DR`, `Key Claims`, `Evidence`, `Caveats`, `Who Should Read`.

### 3) Deep pass (when requested)

Read sections in this order:
1. Abstract + intro (what/why)
2. Method (how; assumptions; what’s new vs prior work)
3. Experiments (what’s tested; fairness; ablations; robustness)
4. Limitations + ethics (failure modes; scope)
5. Related work (positioning claims)

Continuously track:
- Definitions/notation that the rest depends on
- Hidden assumptions (data access, labels, compute, test-time info)
- “Unknowns”: missing hyperparams, unclear preprocessing, missing baseline details

### 4) Produce the requested artifact(s)

Use templates in:
- `references/paper_note_template.md` for reading notes
- `references/review_template.md` for a reviewer-style critique
- `references/diagram_flow_template.md` for a diagram-centered walkthrough (figure in the middle, step-by-step explanations around it)

When the user asks for implementation guidance, add:
- Pseudocode for the core algorithm
- Minimal reproduction checklist (data, preprocessing, model, training, eval)
- “Gotchas” list (common pitfalls)

### 5) Turn the diagram into a step-by-step walkthrough (DL focus)

1. Identify 5–9 “blocks” in the model diagram (backbone, encoder/decoder, attention, fusion, heads, loss, etc.).
2. Infer data flow direction (left→right, bottom→top, or stage-wise).
3. Create **numbered callouts** anchored to the blocks, each with:
   - What it does (1 sentence)
   - Inputs/outputs (shapes if available)
   - Why it exists (intuition)
   - Implementation tip (PyTorch module / tensor ops)
4. Always produce a visual deliverable by default (unless the user explicitly says “no image”):
   - Use `$imagegen` to generate a clean infographic (PNG) that **re-draws** the architecture (do not rely on embedding the original figure).
   - Keep the architecture in the center; place callout boxes around the four sides.
   - Add arrows from callouts to the referenced block.
   - Use concise text; avoid tiny fonts.
   - Default assumptions when unspecified: `model-structure`, 8 steps, Chinese, “clean paper figure” style.
   - Use `references/image_prompt_template.md` as the base prompt and fill it with paper-specific details.
   - Save the final image as `./outputs/<paper-slug>_infographic.png` (create `outputs/` if needed). If the user provided a target path, also copy it there.

### 6) Infographic layout and visual QA rules

These rules are mandatory for every generated or re-drawn infographic:

- **No connector-over-text mistakes**: arrows, leader lines, brackets, and callout pointers must never cross, touch, or sit behind readable text. Route connectors through gutters and whitespace. Prefer short orthogonal elbow connectors with 1–3 waypoints over long diagonal arrows.
- **Text containment**: all text must stay inside its box with visible padding. If text does not fit, shorten it, wrap it to fewer lines, enlarge the box, or move detail into the legend. Do not use tiny text to force content into a box.
- **Stable layout**: use a clear grid with fixed regions: central architecture/pipeline, side callouts, and optional bottom legend. Keep at least one arrow-free whitespace lane between text boxes where connectors can travel.
- **Readable typography**: use 2–3 font sizes only; labels should remain legible at 1920px width. Avoid dense paragraphs inside boxes; prefer noun phrases and one short action sentence.
- **Arrow anchoring**: arrows should start and end on block/card edges, not in the middle of text. Arrowheads should land in empty padding or on the target shape boundary.
- **Visual polish**: use a white or very light background, restrained palette, consistent line weights, aligned box edges, generous spacing, and high contrast. Avoid decorative clutter, gradients, shadows, or textures unless they clarify the diagram.
- **Final inspection**: after creating the PNG, inspect the actual image before responding. Regenerate or redraw if any text overflows, arrows cross text, labels overlap, fonts are too small, contrast is weak, or the layout feels crowded.
- **Fallback rule**: if `$imagegen` repeatedly violates layout constraints, create a deterministic SVG/HTML/PIL diagram instead, using explicit text wrapping and arrow waypoints, then inspect the rendered output.

### 7) Fixed Markdown deliverable

Always write the final paper explanation as a Markdown file in `./outputs/`. The file name must be the paper title: `./outputs/<paper-title>.md`. Use the canonical title from the paper, preserving capitalization; replace only filesystem-invalid characters (`/`, `\`, `:`, `*`, `?`, `"`, `<`, `>`, `|`, newlines) with spaces and collapse repeated whitespace.

The Markdown file must contain exactly these top-level sections, in this order:

```markdown
# <Paper Title>

## 论文主旨

## 图片

## 创新点

## 不足
```

Section requirements:

- **论文主旨**: 2-4 concise paragraphs explaining the problem, setting, core method, and what the evidence supports. Keep author claims separate from measured evidence when the distinction matters.
- **图片**: directly embed exactly one infographic image with Markdown image syntax, followed by a 1-3 sentence caption. Use the generated PNG's absolute local path in the image tag so Codex can render it inline, e.g. `![caption](/abs/path/outputs/<paper-slug>_infographic.png)`.
- **创新点**: 2-5 bullets. Each bullet starts with a bold phrase, then a short explanation grounded in the paper.
- **不足**: 2-5 bullets. Include limitations, assumptions, missing details, dataset scope, reproducibility risks, and inherited model failures when relevant.

Text-formatting polish rules:

- Use clean Chinese Markdown by default unless the user asks for another language.
- Keep headings short and stable; do not add extra top-level sections before, between, or after the required four sections.
- Prefer short paragraphs and evidence-rich bullets over dense blocks of text.
- Bold only key terms, method names, metrics, and important caveats; avoid over-bolded sentences.
- Mention exact table/figure numbers and headline metrics inline when available.
- Avoid nested bullets unless implementation detail is explicitly requested.
- Do not paste long equations or full abstracts; explain their role in prose.
- Final chat response should show the infographic inline and also link both the Markdown report and the standalone PNG, with a brief note on validation rather than duplicating the whole report.

## Output rules

- Separate **What the authors claim** vs **What the evidence supports**.
- Prefer quoting exact table/figure numbers when available.
- When uncertain (missing details), label it explicitly and propose how to verify.
- Default output includes:
   - Exactly **one** infographic image (PNG)
   - Exactly **one** Markdown report named after the paper title
   - The same PNG embedded directly in the Markdown report using an absolute local image path
   - The required Markdown sections: `论文主旨`, `图片`, `创新点`, `不足`

## Scripts

- `scripts/fetch_arxiv_pdf.py`: Download an arXiv PDF from an arXiv ID/URL.
- `scripts/doi_to_bibtex.py`: Fetch BibTeX for a DOI via Crossref.
- `scripts/render_pdf_page_png.py`: Render a PDF page to a high-resolution PNG (for extracting architecture figures).
- `scripts/trim_whitespace.py`: Trim image whitespace/margins (useful after rendering a PDF page).
