# 课程内容许可与第三方素材

## 课程内容：CC BY 4.0

除特别注明外，本仓库中的课程文字（中文和英文版）、课稿、原创插图和站点文案采用
**Creative Commons Attribution 4.0 International（CC BY 4.0）** 许可。

你可以复制、分发、改编这些内容，用于任何目的，包括商业用途，但需要：

- 给出适当的署名；
- 提供许可链接；
- 说明是否做了修改。

许可全文（法律文本）：<https://creativecommons.org/licenses/by/4.0/legalcode>
人类可读摘要：<https://creativecommons.org/licenses/by/4.0/>

建议署名：

> Hao Li，《爸妈的 Mac 与 AI 课》，<https://github.com/HaoLI-KU/Hao-Parents-AI-Lecture>，CC BY 4.0。

代码（`site/` 等）采用 MIT，见 [LICENSE](LICENSE)。课程里的 MCP 配置包 `assets/topics/artcraft/examples/photocraft-mcp/`、`filmcraft-mcp/` 及其 zip 是课程自写代码和原创图标，同样按 MIT 许可。

## 第三方素材

MIT（代码）和 CC BY 4.0（课程内容）只覆盖作者自己的部分。下面这些素材按各自条款使用，不能由本仓库重新许可。

### 字体

| 文件 | 来源 | 许可 |
|---|---|---|
| `site/fonts/inter.woff2` | Inter，Google Fonts | SIL Open Font License 1.1 |
| `site/fonts/source-serif-4.woff2` | Source Serif 4，Google Fonts | SIL Open Font License 1.1 |

字体文件未修改。再分发时请保留 SIL OFL 1.1 许可；许可全文见 <https://openfontlicense.org/>。

### 行程规划示例页

`assets/topics/trip-planning/examples/shanghai-day/trip-zine.html` 由 `dsh-trip-planner-cn` 生成并渲染。该插件及其素材库以 MIT 许可发布（Copyright (c) 2026 Chenyiming）；示例页内联的 Lucide 图标按 ISC 许可使用（部分图标源自 Feather，MIT，Cole Bemis）。本仓库的 CC BY 4.0 不重新许可这些部分。

### AI 生成图

- `assets/site/whiteboard-lineart.svg`：白板画的整理版线稿，由 ChatGPT 生成。
- `assets/topics/image-generation/screenshots/*.jpg`：课程练习中由图像生成服务生成的虚构房间图。
- `assets/topics/artcraft/examples/practice-living-room.jpg` 和 `assets/topics/artcraft/screenshots/01-before-after.jpg`、`02-wechat-square.jpg`：用上面的虚构房间图经 PhotoCraft 命令行调暗或调亮制作的练习照片和实际结果。
- `assets/topics/artcraft/screenshots/03-wordcraft-letter.png`、`04-deckcraft-slides.png`、`05-gridcraft-budget.png`、`06-filmcraft-first-cut.png`、`07-filmcraft-finish.png`：WordCraft、DeckCraft、GridCraft、FilmCraft 的实际输出或抽帧，内容为虚构示例；FilmCraft 两张用的是它自带的合成演示素材。

这些图按生成工具的服务条款使用；图注写明生成工具，不冒充真实照片或真实界面。

### 白板原图与裁切

- `assets/gallery/whiteboard-original.jpeg`：赵诗雅博士在办公室白板上的原画，经本人确认公开。
- `assets/gallery/whiteboard-peek.jpg`：从原图裁出的局部。

这两张图只在本仓库和课程网站展示，**不在 CC BY 4.0 的再许可范围内**；转载前请先取得作者同意。

### 依赖与外部工具

- `site/requirements.txt` 列出的第三方库按各自许可使用，本仓库不包含它们的源码。
- CADCraft App 与 `cadcraft-cli` 是外部工具，按 MIT 或 Apache-2.0 发布（Copyright (c) 2026 ArtCraft Team and the CADCraft contributors），不随本仓库分发。课程只提供虚构示例和安装说明。
