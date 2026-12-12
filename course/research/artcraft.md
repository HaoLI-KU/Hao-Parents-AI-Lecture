# 调研记录：ArtCraft 系列工具（新专题，从 PhotoCraft 开始）

2026-12-12 维护者开放式讨论时做的案头调研，接下来按 [explore-new-tool](../../workflows/explore-new-tool.md) 从第 3 步（动手试用）继续，到「路线」GATE 停下。

## 目标

新开一个专题，专门讲 ArtCraft 系列工具。第一步给妈妈：用一个好上手、能让 AI 代劳的工具修改照片和图片，以后再做视频。受众：先妈妈，之后可扩到共同。

## 约束

- 妈妈的 Mac 在国内；免费、不需要账号的功能优先，不依赖 ArtCraft 的付费 AI 点数。
- 「vibe coding 友好」：妈妈用自然语言说想怎么改，Harness 调命令或 MCP 去做，妈妈看结果、亲手核对。不做 GUI 自动化。
- 工具还在早期阶段：只在副本上改，原图不动。
- 真实家庭照片不进仓库；试用只用虚构或可公开的图片（[隐私规范](../../guidelines/privacy.md)）。

## 候选

ArtCraft 官网列出 17 个工具（[CADCraft 页面的工具列表](https://getartcraft.com/apps/cadcraft)，2026-12-12 查）。维护者 2026-12-12 定下：专题从 PhotoCraft 开始。

| 候选 | 版本 | 用途 | 来源 |
|---|---|---|---|
| PhotoCraft（对应 Photoshop） | 0.24.6，早期 alpha | 改照片和图片：调色、滤镜、图层、文字 | [官网](https://getartcraft.com/apps/photocraft) · [GitHub](https://github.com/storytold/photocraft) |
| 之后：FilmCraft（对应 Premiere） | 0.21.1，开发中 | 做视频 | [官网](https://getartcraft.com/apps/filmcraft) · [GitHub](https://github.com/storytold/filmcraft) |
| 之后：LightCraft、PdfCraft | 0.22.0 / 0.23.2 | 照片库归档；整理 PDF | [LightCraft](https://getartcraft.com/apps/lightcraft) · [PdfCraft](https://getartcraft.com/apps/pdfcraft) |
| 已用：CADCraft | 0.21.0 | 「和图纸对话」专题 | [调研记录](cad.md) |

PhotoCraft 内部怎么接 AI，有几条路，试用时比较：

- A. Harness 直接调 `photocraft-cli run` / `batch`（命令行，文件进文件出）；
- B. Harness 连 `photocraft-cli mcp`（MCP 服务，可以无界面，也可以桥接到正在运行的 App）；
- C. 妈妈只用 App 手动改，AI 只在旁边说步骤（对照组）。

## 证据

案头调研，2026-12-12，来自官网工具页和 GitHub README；没有实测。

| 项 | PhotoCraft |
|---|---|
| 来源 | [官网](https://getartcraft.com/apps/photocraft)、[GitHub README](https://github.com/storytold/photocraft) |
| 版本和日期 | 官网 0.24.6，「Early alpha」；README 未写版本，最新版见 Releases |
| 授权和费用 | MIT 或 Apache-2.0 双授权；ArtCraft 名称和标志是商标。付费点数只用于云端 AI 生成（[pbxscience](https://pbxscience.com/is-artcraft-really-free-the-open-source-adobe-alternative-and-its-price-plans-explained/)） |
| 系统 | macOS（Universal DMG，已签名和公证）、Windows、Linux、Web |
| 自动化 | `photocraft-cli run <file> --cmd <id> --params <json> --out <file>`；`photocraft-cli batch --actions <json> --in <dir> --out <dir>`；`photocraft-cli mcp`；号称 500+ 命令同一注册表；App 有只限本机的控制通道 `photocraft --control` |
| 在中国能不能装 | 从 GitHub Release 下载；未确认，待国内实测 |
| 中文 | README 只说 CJK 字体用系统字体；中文界面、中文文字图层：未确认 |
| 产出 | 读写 PSD/PSB；8/16/32 位，RGB/CMYK/Lab/灰度，ICC 色彩管理；常见格式导出：未确认 |

风险：早期 alpha，报道提到功能缺失和 bug；号称净室重写、不含 Adobe 代码，专利问题报道里说不清。课程只用免费、本地的功能。

## 试用

未做。试用计划：

- 实验目录 `~/Tool-Lab/artcraft/photocraft/`（仓库外）：从 GitHub Release 下载 App 和同版本 `photocraft-cli`，核对 SHA256，记录下载大小和用时。
- 素材：3–5 张虚构或可公开的图片（例如仓库里已公开的 AI 示意图），记下原图 SHA256。
- 三件妈妈会想做的事：调亮或调色、裁剪或缩小尺寸、加一行中文文字，导出 JPEG。
- 每次从一句自然语言开始，先走 A（CLI `run` / `batch`），再走 B（MCP）；记录 AI 实际调用的命令或工具、是否一次成功。
- 逐条核对：
  - [ ] App 和 CLI 在 Apple 芯片 macOS 上能装能运行，不需要账号；
  - [ ] CLI 无界面完成三件事，导出的 JPEG 在「预览」里看起来对；
  - [ ] MCP 能被协作工具连上，至少一次改图成功；
  - [ ] 中文文字不缺字；
  - [ ] 原图 SHA256 前后一致；
  - [ ] App 能打开 CLI/MCP 做出的文件，妈妈能亲眼核对；
  - [ ] 界面语言：有没有中文界面，怎么切换；
  - [ ] DeepSeek Harness 能不能接 MCP，妈妈要怎么接；
  - 国内能否顺利下载：待国内实测。
- 截图和成品留在实验目录，不进仓库。

## 决定

部分已定：新专题讲 ArtCraft，第一讲从 PhotoCraft 开始，先给妈妈（维护者 2026-12-12 确认）。还没定：AI 走 A（CLI）、B（MCP）还是两者都教；等试用结果后在「路线」GATE 确认。

## 放弃的方案和理由

暂无。PdfCraft、LightCraft、FilmCraft 不是放弃，是排在 PhotoCraft 之后；视频先看 FilmCraft。

## 课程计划草案

待试用后写。初步设想：专题 `artcraft`，第 1 讲装好 PhotoCraft 并让 AI 改一张图；第 2 讲批量处理一组照片；之后视频（FilmCraft）。

## 何时重查

- 试用完成后（本次）；
- PhotoCraft 发布 1.0、改授权或 CLI/MCP 接口有大变化时。
