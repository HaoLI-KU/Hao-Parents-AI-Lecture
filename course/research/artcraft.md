# 调研记录：ArtCraft 系列工具（新专题，从 PhotoCraft 开始）

2026-12-12 维护者开放式讨论时做的案头调研，按 [explore-new-tool](../../workflows/explore-new-tool.md) 走完试用、路线和课程计划，先写成 3 讲。2026-12-13 维护者确认扩成整个 Craft 家族（PhotoCraft 2 讲 + 办公三件 + FilmCraft 2 讲），补完 MCP、桥接和办公工具的试用，七讲已写成并发布（`course/topics/artcraft/`）。

## 目标

新开一个专题，专门讲 ArtCraft 系列工具。第一步给妈妈：用一个好上手、能让 AI 代劳的工具修改照片和图片，以后再做视频。受众：先妈妈，之后可扩到共同。

2026-12-13 补充：整个 Craft 家族放在这一个专题里，不拆成「创作」和「办公」两个专题（维护者 2026-12-13 口头说明）。顺序：PhotoCraft（妈妈）→ WordCraft、DeckCraft、GridCraft（共同，日常文字、演示和表格）→ FilmCraft（妈妈，把手机拍的原始视频剪成 1–2 分钟的短片）。CADCraft 仍留在「和图纸对话」专题。

和「把想法画出来」的分工：那个专题用 Seedream 生成新图，按张计费，像素会重画；这个专题在真实照片上做精确修改，免费、在本机运行，只花 Harness 的 DeepSeek token。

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
| 之后：WordCraft（对应 Word） | 0.21.0（2026-12-09） | 文字处理，读写 `.docx` | [GitHub](https://github.com/storytold/wordcraft) · [Releases](https://github.com/storytold/wordcraft/releases) |
| 之后：DeckCraft（对应 PowerPoint） | 0.20.0（2026-11-28） | 演示文稿，读写 `.pptx`，可导入 `.ppt` | [GitHub](https://github.com/storytold/deckcraft) · [Releases](https://github.com/storytold/deckcraft/releases) |
| 之后：GridCraft（对应 Excel） | 0.20.0（2026-11-29） | 表格和数据分析，读写 `.xlsx` | [GitHub](https://github.com/storytold/gridcraft) · [Releases](https://github.com/storytold/gridcraft/releases) |
| 暂不考虑：EffectCraft、AniCraft | 未查 | 动态图形和特效；2D 矢量动画 | 同上；对妈妈的短片来说超出需要，FilmCraft 熟了以后再看 |
| 已用：CADCraft | 0.21.0 | 「和图纸对话」专题 | [调研记录](cad.md) |

PhotoCraft 内部怎么接 AI，有几条路，试用时比较：

- A. Harness 直接调 `photocraft-cli run` / `batch`（命令行，文件进文件出）；
- B. Harness 连 `photocraft-cli mcp`（MCP 服务，可以无界面，也可以桥接到正在运行的 App）；
- C. 妈妈只用 App 手动改，AI 只在旁边说步骤（对照组）。

## 证据

案头调研 2026-12-12（官网、GitHub README 和 docs），当天在维护者的 Mac（Apple M2 Pro，macOS 26.1）上实测补全。

| 项 | PhotoCraft |
|---|---|
| 来源 | [官网](https://getartcraft.com/apps/photocraft)、[GitHub](https://github.com/storytold/photocraft)、[Releases](https://github.com/storytold/photocraft/releases)、仓库 `docs/mcp.md` |
| 版本和日期 | v0.24.6（2026-12-10 发布），「Early alpha」；`photocraft-cli --version` 显示 `0.24.6 (3d66f4ef4, 2026-12-10)` |
| 授权和费用 | MIT 或 Apache-2.0；免费，不需要账号。付费点数只用于 ArtCraft 的云端 AI 生成，本课不用 |
| 系统 | macOS Universal（Apple 芯片和 Intel）。2026-12-13 实测 0.24.6：App DMG 412 MB，已签名并公证（`spctl`: Notarized Developer ID）；单独的 `photocraft-cli` 二进制已签名但**不能带公证票据**（`spctl`: Unnotarized Developer ID）：用浏览器下载会带隔离标记，macOS 可能拦；用 `curl` 下载或去掉隔离标记后可运行。安装后 App 占约 900 MB |
| 自动化 | `photocraft-cli` 有 `run`、`batch`、`convert`、`info`、`commands`、`mcp`、`serve`；引擎命令 1040 条，每条用 `commands <id>` 查参数。MCP 服务 21 个工具（`doc_open`、`doc_save`、`doc_inspect`、`command_run`、`command_batch`、`render_preview`、`ui_screenshot`、`ui_set` 等），读写范围由启动参数 `--automation-read-root` / `--automation-write-root` 限定；开窗模式在 App 里用 `--control <port>` + token 文件，CLI 用 `mcp --bridge` 连上（2026-12-13 实测） |
| 在中国能不能装 | 三种装法都从 GitHub 下载（见下表）。2026-12-12 丹麦实测约 2 MB/s：CLI 包 143 MB 用 71 秒，DMG 412 MB 用 215 秒；2026-12-13 的 0.24.6 是 CLI 143 MB、DMG 412 MB，和 FilmCraft 并行下载约 8 分钟。国内：待国内实测 |
| 中文 | 中文文字图层正常，不缺字（系统字体 Heiti SC、PingFang SC 可用）；App 内置简体中文界面（二进制里有「简体中文」），跟随系统语言，维护者 Mac 首选英文，未目视确认切换。2026-12-13 桥接模式加中文并导出 JPEG，确认不缺字 |
| 产出 | 读 JPEG、PNG、HEIC（iPhone 照片）、PSD 等；导出 JPEG（可设质量）、PNG、WebP、TIFF、PSD；默认（`--metadata all`）会把 EXIF 和定位原样写进新照片，`--metadata scrub` 才去掉（2026-12-12 写课时实测，`run`、`batch`、`convert` 都一样；照片方向在读入时已转正，去掉 EXIF 不会转歪）。工具自带中文字体 `Noto Sans CJK SC` |

三种「从 GitHub 安装」的比较（2026-12-12）：

| 装法 | 怎么做 | 大小和用时 | 给爸妈的难度 | 国内风险 |
|---|---|---|---|---|
| 1. ArtCraft Launcher | 装 Launcher（`storytold/craft-launcher` 的 DMG），在窗口里点安装各个 App | Launcher + 各 App 的 DMG | 要点界面；想让 AI 用全部 Craft App（`craft-ai-mcp`）还要在 Launcher 设置里手动打开「Let AI agents use Craft apps」 | Launcher 自己也从 `github.com/storytold/<app>/releases` 下载 |
| 2. GitHub Release 现成包 | AI 用 `curl` 下载 CLI 包和 `SHA256SUMS.txt`，`shasum` 核对，`ditto` 解压 | 只要 CLI：143 MB；加 App：再 412 MB（解压后 887 MB） | 一句话交给 Harness 就能做完；不需要 App | 同样依赖 GitHub 下载；可以由维护者在国外下好、传过去，再核对 SHA256 |
| 3. 从源码构建 | 装 Rust 工具链（rustup，1.100.0），`git clone` 仓库，`cargo build --release -p photocraft-cli` | 克隆约 1 分钟；编译 8 分 22 秒（M2 Pro，12 核）；占磁盘约 4 GB（工具链 1.4 GB、源码和编译产物 2.6 GB） | 不适合爸妈：时间长、出错难处理 | 还要 rustup 和 crates.io 的国内镜像，以及能克隆 GitHub |

风险：早期 alpha，功能可能缺、可能有 bug；号称净室重写、不含 Adobe 代码。课程只用免费、本地的功能，只改副本。

**WordCraft / DeckCraft / GridCraft（2026-12-13 补查）**：三个都是 MIT 或 Apache-2.0、免费、不需要账号；macOS 都有 Universal 的 DMG 和单独的 CLI zip。和 PhotoCraft 一样从 GitHub Release 下载，带 `SHA256SUMS.txt`。

| 项 | WordCraft 0.21.0 | DeckCraft 0.20.0 | GridCraft 0.20.0 |
|---|---|---|---|
| 成熟度（官方自述） | 早期；DOCX 读写，Word 格式综合覆盖约 60%，**没有对真实世界 `.docx` 的语料验证** | alpha；PPTX 读写，覆盖约 84% 的功能面、约 55% 可投入真实工作；**PPTX 语料只有自己做的演示**，没有 PowerPoint 对照 | 早期；XLSX 读写较完整，Windows 上用真实 Excel 做过 24/25 个文件无修复提示的检查，但没有大规模真实语料 |
| 包大小 | DMG 352.9 MB，CLI 120.9 MB | DMG 124.3 MB，CLI 96.3 MB | DMG 104.5 MB，CLI 21.0 MB |
| 命令行 | `text`、`inspect`、`convert`（docx/pdf/odt/rtf/html/md/tex/txt/png）、`run`、`mcp` | `info`、`render`、`convert`、`run`、`mcp` | `info`、`cat`、`eval`、`convert`、`check`（公式和往返保真）、`run`、`mcp` |
| MCP | 有；开窗需要 File › Options › Agents 里手动允许，另有 headless 和已弃用的 `--connect` | 有；`mcp`、`--connect`（需 token 文件）、读写根 | 有；开窗、`--headless`、`--in/--sample`、读写根 |
| 中文 | 界面简体中文约 98%，CJK 字体和输入法可用；中文按字计词 | 界面简体中文 0%（菜单英文），但画面里的中文用系统 CJK 字体回退，能显示 | 界面简体中文约 12%（菜单级），画面中文靠系统字体回退，中文输入法未验证 |
| 产出 | `.docx`、PDF、ODT、RTF、HTML、Markdown、LaTeX、TXT、PNG | `.pptx`、`.deckcraft`、PDF、PNG/JPG、GIF、Markdown 大纲 | `.xlsx`、CSV/TSV/JSON/HTML、PDF |

三个工具的 UI 都不是给妈妈看的中文界面；课程要靠「妈妈说、AI 操作、妈妈核对文件」，界面语言不是硬门槛，但要在讲次里说明。

## 试用

2026-12-12，实验目录 `~/Tool-Lab/artcraft/`（仓库外，删掉目录即全部清除，包括 Rust 工具链）。素材：仓库里已公开的 4 张虚构或 AI 图片，另用 `sips` 转出 2 张 HEIC 当作 iPhone 照片；原图设为只读并记下 SHA256。

**A. 命令行（`photocraft-cli run` / `batch`）**：每件事一条命令，全部一次成功，4 件事合计约 1 秒。

| 妈妈会说的话 | 实际命令 | 结果 |
|---|---|---|
| 调亮一点、颜色自然点 | `--cmd image.autoTone --cmd image.adjustments.vibrance --params '{"vibrance":15}'` | 成功，但对本来曝光就好的图几乎看不出变化；改用 `image.adjustments.brightnessContrast {"brightness":25}` 才明显变亮 |
| 缩小发微信 | `--cmd image.imageSize --params '{"width":1600}'` | 2100 px 宽的图缩到 1600 px。**坑**：1200 px 的图被放大到 1600 px，AI 要先用 `info` 看尺寸，只缩不放 |
| 裁成正方形 | `--cmd image.crop --params '{"x":270,"y":0,"width":900,"height":900}'` | 1440×900 裁成 900×900 |
| 左下角加一行中文 | `--cmd type.create --params '{"x":48,"y":1140,"text":"上海温室花园 · 12 月 26 日","font":"Heiti SC","size":44,"color":"#ffffff"}'` | 中文完整，不缺字 |
| iPhone 照片都转成 JPEG | `batch --actions wechat.json --in iphone --out 5-iphone-jpeg --format jpg --quality 85` | 2 张 HEIC 都转成 JPEG，`2 succeeded, 0 failed` |

**B. MCP（`photocraft-cli mcp --headless`，读写目录分开）**：

- 自写的 stdio 客户端连上，列出 21 个工具（当前版本）。
- 另开一个无界面的 Claude Code 会话，只接 PhotoCraft 的 MCP，给它一句话：「帮我把 sofa.jpg 这张照片调亮一点，颜色自然一点，缩小到适合发微信的大小，再在左下角加一行白色的字：上海温室花园 · 12 月 26 日。存成 JPEG。原图不要动。做完告诉我新文件在哪，并看一眼结果确认文字没有缺字。」
- 它自己查命令、调亮调色、缩到 1080×1080、加苹方字体的白字和淡阴影，用 `render_preview` 看了结果，再存成 JPEG：59 秒，32 步，一次成功。成品目视正常，文字完整。

**ArtCraft Launcher 自带的 `craft-ai-mcp`**：一个入口管所有 Craft App（4 个工具：`craft_list_apps`、`craft_find_tools`、`craft_describe_tool`、`craft_call_tool`）。默认关闭，要在 Launcher 设置里手动打开，没有打开。

**DeepSeek Harness 怎么接 MCP**（只读查看，没有改 Harness 设置）：Harness 自带官方 MCP 客户端 `@deepseek-ai/dsh-mcp-client`，每个服务一条配置（stdio：`command` + `args`），工具名是 `mcp__<名字>__<工具>`。按 Harness 自带文档，它的 AI 可以自己写一个只含配置的插件包并用 `plugin_manager` 装上，装好后同一个对话里就能用。也就是说，妈妈可以直接说「帮我把 PhotoCraft 接上」。2026-12-13 已用课程 zip 在 DSH 里实测，见下面 E。

逐条核对：

- [x] App 和 CLI 在 Apple 芯片 macOS 上能装能运行，不需要账号。CLI 单独可用，不需要 App。
- [x] CLI 无界面完成调亮、缩小、裁剪、加中文、HEIC 转 JPEG，成品目视正常。
- [x] MCP 能被协作工具连上，一句话改图一次成功。
- [x] 中文文字不缺字（官方包和自己编译的都正常）。
- [x] 原图 SHA256 前后一致（6 张）。
- [x] App 能打开 AI 做出的文件：App 已启动并打开成品；桥接时 `ui_screenshot` 也截到了窗口。
- [x] 界面语言：内置简体中文，跟随系统语言；本课不依赖界面，未逐个核对翻译。
- [x] DeepSeek Harness 接 MCP：2026-12-13 已用课程 zip 和 DSH 自带 MCP 客户端实测。
- 国内下载：维护者按 GitHub 可用处理，不再单独测试。

**已解决的待测项（2026-12-13）**：Harness 里的 MCP 客户端、桥接窗口、DMG 安装、五个 CLI 的下载校验、中文标题和字幕、办公三件的读写往返，都已实测；细节在「试用」。还在的两项：完整课稿从 01 到 07 按顺序走一遍（组件已跑通，整条学员路径还没走），以及 03–07 的配图。国内下载由维护者按可用处理，不再列为待测。

## 决定

维护者 2026-12-13 确认最终路线和课程计划；七讲已写成并发布（`course/topics/artcraft/`）。

名词：

- **ArtCraft** 是 17 个 App 的系列名；**PhotoCraft / WordCraft / DeckCraft / GridCraft / FilmCraft** 各有自己的 Release，每个都提供有窗口的 **App**（DMG）和无窗口的**命令行**（CLI zip），App 和命令行共用同一引擎。
- **MCP** 是让 AI 把工具当函数一步步调用的标准接口；**桥接**（bridge）是 MCP 连到正在运行的 App，AI 的改动直接出现在妈妈眼前的窗口里；**live 模式**是不用端口和 token 的未来方式，但目前只认 App 里本人的开关。
- **Craft 家族共用基础**：安装 App + 命令行到工作区的 `tools/`、核对 SHA256、建工作区 `AGENTS.md`、只改副本；每个新工具只重复这一套。

路线（2026-12-13 确认）：

1. **PhotoCraft**：第 1 讲装 App + 命令行，用命令行调亮第一张照片；第 2 讲先用命令行做发微信照片，再用课程提供的 `photocraft-mcp.zip` 接桥接，在开着的窗口里看着 AI 改、自己指挥一处。App 只用来打开看和桥接，不做界面点击。
2. **办公三件**：WordCraft、DeckCraft、GridCraft 各 1 讲，受众共同；都用同一套安装套路，任务分别是写信、三页演示、家庭预算；命令行做文件，结果用 Word/PowerPoint/Excel 或网页版打开核对。
3. **FilmCraft**：2 讲，妈妈；第 1 讲抽源帧看素材、提故事线、桥接连到窗口剪初版；第 2 讲精修、字幕、配乐闪避、导出。发布版不能自动转写，字幕由妈妈口述、AI 写入后用 `transcript.set` 导入。
4. **看得见**：PhotoCraft 和 FilmCraft 都用 `--control` + `mcp --bridge`（官方标 deprecated，但已实测）；live 模式等以后稳定再升级。

证据补充：

- MCP 和桥接：用 DSH 自带 MCP 客户端实测；两个课程 zip（`photocraft-mcp.zip`、`filmcraft-mcp.zip`）安装后工具出现，能改窗口、截图、保存。完整记录见「试用」E。
- 办公三件：CLI 读写中文文件、公式/往返检查、PDF 导出都实测；维护者已用真正的 Word/PowerPoint/Excel 打开三个成品核对过。
- 环境：国内 GitHub 下载按维护者判断可用；iMovie 对照不做（不能 AI 驱动）；妈妈的主观验收后补，不阻塞写课。
- 清理：2026-12-13 已删实验目录、`/Applications` 里的两个测试 App、模型缓存和 `~/Photo-Work/`、`~/Film-Work/`；DSH profile 里的测试 bundle 已移除。`~/Tool-Lab/` 空目录保留。

## 放弃的方案和理由

- **从源码构建给爸妈用**：要装 Rust 工具链、编译 8 分钟以上、占约 4 GB，国内还要配镜像；结果和现成包一样。只在现成包下不到、或要验证某个改动时由维护者自己用。
- **ArtCraft Launcher 作为安装入口**：要点界面，打开 AI 权限也要手动操作，下载来源还是 GitHub。以后同时用多个 Craft App 时可重新考虑。
- **妈妈手动用 App、AI 在旁边说步骤**：违背「不做手动界面操作」的目标。
- **只装命令行、不装 App**：与「视频/修图要看得见」冲突；桥接需要 App，所以第 1/2 讲和 FilmCraft 都装 App。
- **默认 live 模式**：2026-12-13 暂缓，改走 bridge；等 live 成为稳定默认或 bridge 被移除时再换。
- **依赖自动转写**：FilmCraft 0.21.1 发布包没有 whisper，不能承诺；字幕改为口述/导入。
- **把专题拆成「创作」和「办公」两个**：维护者 2026-12-13 不同意，Craft 家族共用安装和接 AI 的办法，放一个专题更简单。

## 课程计划草案

已实现，见 [课程地图 · artcraft](../curriculum.md) 和 `course/topics/artcraft/` 七讲：

1. 装好 PhotoCraft，改第一张照片（妈妈）
2. 一句话改照片，还能在 App 里看着改（妈妈）
3. 让 AI 写一封信（共同）
4. 用 DeckCraft 做三页家庭小演示（共同）
5. 用 GridCraft 做一份家庭月度预算（共同）
6. 把手机视频剪成初版（妈妈）
7. 精修短片并导出（妈妈）

图片：01/02 有对照图和结果图；03–07 已补实际输出的结果图（信件 PDF、三页演示、预算 PDF、抽帧和成片帧）。真实的 Harness 对话/App 窗口截图还没补。

## 何时重查

- DSH 的 MCP 配置 bundle 从课程 zip 变成长期安装方式，或 DSH/插件管理器接口变化之后；
- FilmCraft 的 bridge 被移除、live 成为稳定默认之后；
- FilmCraft 发布版真的带上 whisper，或官方修好转写之后；
- PhotoCraft/FilmCraft/办公三件出新大版本、改授权或 CLI/MCP 接口变化之后；
- 维护者按 01–07 完整走一遍、或妈妈实际用完之后（调整步骤、补图、改时间估计）。
