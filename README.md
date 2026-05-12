# paper-reader (Codex skill)

`paper-reader` 是一个面向论文阅读的 Codex skill，适合快速理解深度学习、计算机视觉、多模态等研究论文。它默认采用 **diagram-first** 的阅读方式：先提炼论文结构或方法流程，生成一张重绘的信息图，再输出一份按论文标题命名的 Markdown 阅读报告。

## 安装

把整个 `paper-reader/` 文件夹复制到 Codex skills 目录：

- `~/.codex/skills/paper-reader` (default)

## 使用方式

在 Codex 中可以这样调用：

- `Use $paper-reader on this paper PDF and create a title-named Markdown report with an infographic, main idea, innovations, and limitations.`

支持的输入包括：

- PDF（推荐）
- arXiv ID/URL
- DOI（可用于生成 BibTeX）
- 摘要、方法、实验等论文片段

## 默认输出

默认会在 `./outputs/` 中生成：

- 1 张 PNG 信息图：重绘论文方法结构，并用 callout 标注关键步骤。
- 1 份 Markdown 报告：文件名使用论文标题，例如 `./outputs/<论文标题>.md`，并在 `图片` 章节中直接嵌入同一张信息图。

PNG 会作为独立图片文件保留，Markdown 也会使用绝对本地路径直接引用它，方便在 Codex 中渲染预览。

Markdown 报告固定包含以下章节，顺序不变：

1. `论文主旨`
2. `图片`
3. `创新点`
4. `不足`

## 图文规范

- 信息图必须避免箭头穿过文字、文字溢出文本框、标签重叠、小字堆砌等问题。
- 箭头应走空白通道，优先使用短折线连接，并落在模块边缘或留白处。
- Markdown 使用清晰的中文段落和证据型 bullet，关键术语、方法名和核心指标可以适度加粗。
- 如果图像生成无法满足版式要求，应回退到 SVG、HTML 或 PIL 等确定性绘图方式，并检查最终图片。

## Example (OpenScene, 2023)

![OpenScene diagram-first infographic](./assets/openscene_infographic.png)

![OpenScene original method overview figure](./assets/openscene_method_overview_with_caption.png)

## Example (EMBODIEDSAM, ICLR 2025)

![EMBODIEDSAM diagram-first infographic](./assets/embodiedsam_iclr2025_infographic.png)

![EMBODIEDSAM original method overview figure](./assets/embodiedsam_original_flowchart.png)
