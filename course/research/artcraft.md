# 调研记录：ArtCraft 系列工具（新专题，从 PhotoCraft 开始）

2026-12-12 维护者开放式讨论时做的案头调研，按 [explore-new-tool](../../workflows/explore-new-tool.md) 走完试用、路线和课程计划；3 讲已写成并发布（`course/topics/artcraft/`）。

**2026-12-13 重开（待确认）**：维护者讨论后想调整计划：PhotoCraft 改成 2 讲（第 1 讲详细安装 App 和命令行，第 2 讲同一件小事用命令行和 MCP 各做一次，MCP 最好是能在 App 窗口里看到的桥接模式），专题扩到 WordCraft、DeckCraft、GridCraft，最后接 FilmCraft（[单独的调研记录](filmcraft.md)）。新计划要先在 Harness 里实测，见「试用」末尾的「待实测」清单；实测后回到「路线」和「课程计划」两个 GATE。已发布的 3 讲在确认前不动，确认后按 [revise-lesson](../../workflows/revise-lesson.md) 改。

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

- 自写的 stdio 客户端连上，列出 20 个工具。
- 另开一个无界面的 Claude Code 会话，只接 PhotoCraft 的 MCP，给它一句话：「帮我把 sofa.jpg 这张照片调亮一点，颜色自然一点，缩小到适合发微信的大小，再在左下角加一行白色的字：上海温室花园 · 12 月 26 日。存成 JPEG。原图不要动。做完告诉我新文件在哪，并看一眼结果确认文字没有缺字。」
- 它自己查命令、调亮调色、缩到 1080×1080、加苹方字体的白字和淡阴影，用 `render_preview` 看了结果，再存成 JPEG：59 秒，32 步，一次成功。成品目视正常，文字完整。

**ArtCraft Launcher 自带的 `craft-ai-mcp`**：一个入口管所有 Craft App（4 个工具：`craft_list_apps`、`craft_find_tools`、`craft_describe_tool`、`craft_call_tool`）。默认关闭，要在 Launcher 设置里手动打开，没有打开。

**DeepSeek Harness 怎么接 MCP**（只读查看，没有改 Harness 设置）：Harness 自带官方 MCP 客户端 `@deepseek-ai/dsh-mcp-client`，每个服务一条配置（stdio：`command` + `args`），工具名是 `mcp__<名字>__<工具>`。按 Harness 自带文档，它的 AI 可以自己写一个只含配置的插件包并用 `plugin_manager` 装上，装好后同一个对话里就能用。也就是说，妈妈可以直接说「帮我把 PhotoCraft 接上」。还没有在 Harness 里实测。

逐条核对：

- [x] App 和 CLI 在 Apple 芯片 macOS 上能装能运行，不需要账号。CLI 单独可用，不需要 App。
- [x] CLI 无界面完成调亮、缩小、裁剪、加中文、HEIC 转 JPEG，成品目视正常。
- [x] MCP 能被协作工具连上，一句话改图一次成功。
- [x] 中文文字不缺字（官方包和自己编译的都正常）。
- [x] 原图 SHA256 前后一致（6 张）。
- [ ] App 能打开 AI 做出的文件：App 已启动并打开成品，但本会话没有截屏权限，需维护者目视确认。纯 AI 路线下用 macOS「预览」看结果就够。
- [ ] 界面语言：内置简体中文，跟随系统语言；需维护者目视确认。纯 AI 路线下不需要看 App 界面。
- [ ] DeepSeek Harness 接 MCP：有官方客户端，方法已查清，需维护者在 Harness 里实测一次。
- 国内能否顺利下载：待国内实测。

**待实测/待定（2026-12-13）**：机器能力（安装、CLI 往返、MCP 协议、桥接截图）已经在本 Harness 会话里由代理测过；下面只列真正需要维护者拍板或亲手做的事，不重复测机器层（[调研规范 · 推荐路线](../../guidelines/research.md#推荐路线)）。素材只用仓库里的虚构练习图（`assets/topics/artcraft/examples/`），不用家里的真实照片。

- [x] **Harness 接 MCP**：2026-12-13 在维护者同意后，用两个只含配置的本地 bundle 把 FilmCraft（headless demo）和 PhotoCraft（headless，读写根 `~/Tool-Lab/artcraft-photo`）接到 DSH 自带的 MCP 客户端；`mcp__filmcraft__*` 和 `mcp__photocraft__*` 工具在同一会话出现。实测 `project_inspect`、`render_frame`、`doc_open`、`command_batch`、`render_preview`、`doc_save` 全部成功。测完把两个 bundle 从 profile 移除，避免留下指向实验目录的配置；bundle 目录在 `~/Tool-Lab/dsh-craft-mcp*`，要重装可直接 `install_bundle`。
- [x] **桥接模式（看得见）**：2026-12-13 先用 Python 客户端，再用 **DSH 自己的 MCP 客户端**（`mcp__filmcraft_live__*`，wrapper 注入控制 token）连到开着的 FilmCraft：`ui_screenshot` 看到完整窗口，`file.open` 打开 story 工程，`playhead.set`、`graphics.set` 改标题位置和颜色，再截图——画面和标题栏（“story - Edited”）跟着变。PhotoCraft 桥接也做了同样的加字/调亮/存 JPEG。默认的开窗模式（不带 `--bridge`）只差 App 里那个「允许 AI 使用窗口」的开关；产品设计上只认本人的点击，代理不能替她开，这是课程第一次使用时要妈妈点一下的步骤，不是复测项。
- [ ] **无界面 MCP 对比（教学选择，不是能力测试）**：同一件小事用 `--headless` 做一次，比较妈妈感受到的差别，以此决定第 2 讲是否只教桥接模式；机器层两种都能跑（headless 的命令和桥接都已实测）。
- [x] **中文字**：2026-12-13 桥接模式下用 `type.create` 加「上海温室花园 · 虚构示例」，App 窗口里和导出的 JPEG 里都不缺字；FilmCraft 的中文标题和字幕也一样（见 [FilmCraft 记录](filmcraft.md)）。
- [x] **用 Harness 装 DMG**：2026-12-13 在本 Harness 会话里用 bash 把 FilmCraft（134 MB）和 PhotoCraft（412 MB）的 DMG `curl` → 校验 → `hdiutil` → `ditto` 进「应用程序」，两个 App 都已公证、首次启动无拦。课程里妈妈只需说一句话，代理生成同样的命令。
- [ ] **命令行放哪里（只差一个约定）**：2026-12-13 用同一套 `curl` → `shasum` → `ditto` 装了五个 CLI，解压后都是带版本号的目录，建稳定名字的符号链接可用。位置（建议 `~/Craft/bin/`）是课程约定，不是待测能力；确认后写进第 1 讲。
- [x] **WordCraft、DeckCraft、GridCraft 案头调研**：2026-12-13 补完，并各做了一次中文文件往返（见下）。
- [ ] 国内下载 App 的 DMG（412 MB）要多久；不行时由维护者在国外下好传过去（只有这一项必须换到国内网络才能测）。

**C. 办公三件的最小往返（2026-12-13）**：实验目录 `~/Tool-Lab/artcraft-office/`，用 DSH 自带 Python 生成虚构的中文测试文件，再让三个 CLI 各读一遍、改一处、另存、重开核对。素材不含任何家庭数据。

| 工具 | 做了什么 | 结果 |
|---|---|---|
| WordCraft | `text` 读中文 `.docx`（标题、正文、表格、图片）；`convert --strict` 出 PDF；`run` 把「结尾」加粗后另存；重新用 `text` 和 python-docx 读回 | 文字、表格、图片、加粗都在；PDF 里中文、表格、图片正常，`--strict` 没有缺字；标题字体是 Cambria，被替换成 Times New Roman（转换提示会说明） |
| DeckCraft | `info` 读中文 `.pptx`；`render` 出两张 PNG；`convert` 出 PDF；`run` 加一个中文文本框后另存，再渲染 | 标题、要点、表格、图片都在；中文正常；新加文本框保存后仍在；渲染位置和 PowerPoint 的版式没有对照 |
| GridCraft | `info` 读中文 `.xlsx`；`check` 做公式/往返检查；`cat` 看值；`eval` 算合计；`run` 改一个单元格后另存；再 `check`、导出 PDF | 合并单元格、图表、公式都在；改动后 7 个公式全部重算一致、往返无差异；PDF 里中文、表格、图表都在，但图表标题被裁掉一角、只画出两个分类，属于图表渲染的简化 |

这三件都通过了「能读、能改、能存、中文能看」的最低门槛，但**都没有在真正的 Office 里打开核对**：WordCraft 的 DOCX 保真官方估计只有约 60%，DeckCraft 的 PPTX 只在自家语料上验证，GridCraft 的 Excel 兼容检查是在 Windows 上另做的。课程如果教它们，第一步必须是「用妈妈手机上的 Word/PowerPoint/Excel 或网页版打开一次」，而不是只看 CLI 自己读回来。

安装套路也在五个 CLI 上验证了：`curl` 下载 zip 和 `SHA256SUMS.txt` → `shasum -a 256 -c` → `ditto` 解压 → 带版本号的目录里建一个稳定名字的符号链接。解压后目录名都带版本，课程要定一个固定位置（例如 `~/Craft/bin/`），否则下次升级路径会变。下载大小：PhotoCraft CLI 143 MB、FilmCraft CLI 103.2 MB、WordCraft 120.9 MB、DeckCraft 96.3 MB、GridCraft 21.0 MB；App 的 DMG 从 104 MB（GridCraft）到 412 MB（PhotoCraft）。

**D. PhotoCraft 桥接（看得见，2026-12-13）**：实验目录 `~/Tool-Lab/artcraft-photo/`。装 App（DMG 412 MB，已公证）和 CLI（143 MB），App 用 `--control 7878 --control-token-file … --automation-read-root … --automation-write-root …` 启动；`photocraft-cli mcp --bridge 127.0.0.1:7878 --control-token-file …` 连上，列出 21 个工具。

- 打开仓库里公开的虚构图 `practice-living-room.jpg`（1200×800），`ui_screenshot` 看到完整 App 窗口（画布、图层面板、属性面板）。
- 用 `command_run` 调 `image.adjustments.brightnessContrast {"brightness":22}`，再用 `type.create` 在左下角加中文「上海温室花园 · 虚构示例」（`PingFang SC` 52 px 白色）。窗口截图前后不同，中文图层出现在图层面板里。
- 第一次把字放在 y=1000（画布只有 800 px 高），字在画布外——说明 AI 要先用 `doc_inspect` 读画布尺寸，不能照 1080 的假设写坐标。
- `layer.translate` 把文字移回画面内，`doc_save` 存成 JPEG；桥接模式下 `format`/`quality` 由 App 当前设置决定，传了会被拒绝，回报「2 层被拼合，不保留图层和混合模式」。
- 成品 `live-result.jpg` 里中文完整、画面正常；原图 SHA256 前后不变。全程约 10 秒（不含 App 启动）。

结论：**桥接模式在 PhotoCraft 上也成立**：AI 通过命令改图时，妈妈能在同一个 App 窗口里看到变化、自己接着微调；不需要模拟点击。和 FilmCraft 一样，这次用的是 `--control` + `--bridge`（官方标为旧方式）；默认的开窗模式（不带 `--bridge`）需要先在 App/Launcher 里允许代理；Harness 里的 MCP 客户端已用 bridge 试通（见下）。

**E. Harness 自己的 MCP 客户端（2026-12-13）**：维护者同意后，在工作区外写了两个只含配置的 bundle（`@local/craft-mcp`、`@local/craft-mcp-live`），用 `plugin_manager install_bundle` 装进当前 profile。装完 `mcp__filmcraft__*`、`mcp__photocraft__*`、`mcp__filmcraft_live__*` 工具立刻出现在同一会话：

- FilmCraft headless（`--demo`）：`project_inspect` 读出示波工程，`render_frame` 直接把画面作为图片返回给模型。
- PhotoCraft headless（读写根限定在 `~/Tool-Lab/artcraft-photo`）：`doc_open` → `command_batch`（调亮 + 加中文）→ `render_preview` 看图 → `doc_save` 存 JPEG；原图 SHA256 未变。
- FilmCraft 实时窗口：wrapper 从 `control_token.txt` 取 token 后 `exec filmcraft-cli mcp --bridge 127.0.0.1:9886`；`file.open` 打开 story 工程，`graphics.set` 把标题改黄、左移，`ui_screenshot` 画面和标题栏都变。App 当时还弹着上次强退留下的 Recovery 对话框，不影响调用。

测完把两个 bundle 从 profile 移除（`remove_bundle`），profile 回到原状；bundle 目录留在 `~/Tool-Lab/dsh-craft-mcp/` 和 `~/Tool-Lab/dsh-craft-mcp-live/`，以后要长期用可以改掉绝对路径再装。结论：**DSH 的 MCP 客户端和 Craft 的 MCP 服务可以端到端工作，不需要维护者再手工复测。**

## 决定

部分已定：新专题讲 ArtCraft，从 PhotoCraft 开始，先给妈妈（维护者 2026-12-12 确认）。

名词先说清楚：

- **ArtCraft** 只是 17 个 App 的系列名，没有「ArtCraft 命令行」。整个系列共用的只有 Launcher（装各个 App 的入口），本课不用。
- **PhotoCraft** 有自己的仓库 `storytold/photocraft`，每个 Release 提供两种形式：**App**（DMG，412 MB，有窗口和按钮，类似 Photoshop）和**命令行**（zip，143 MB，一个叫 `photocraft-cli` 的程序，没有窗口，修图引擎和 App 相同）。2026-12-12 的路线只装命令行；2026-12-13 起为了桥接模式改为两个都装，见下方调整。
- **命令行和 MCP 是 AI 使用同一个 `photocraft-cli` 的两种方式**，不是两个程序。命令行：AI 一次写好整串步骤，程序做完就结束。MCP：一个标准接口，让 AI 把 PhotoCraft 的功能当工具一步步调用，中间可以用 `render_preview` 自己看一眼结果。无界面 MCP 不打开窗口；桥接模式则连到已经开着的 App，改动直接出现在妈妈眼前。
- **看结果**：成品是普通 JPEG，用 macOS 自带的「预览」看。

路线（维护者 2026-12-12 确认）：

1. **安装**：由 Harness 从 PhotoCraft 的 GitHub Release 下载**命令行包**（143 MB）和 `SHA256SUMS.txt`，核对 SHA256，解压到固定目录（例如 `~/PhotoCraft-Work/tools/`）。不装 App。国内下载慢时，由维护者在国外下好传过去，到手后照样核对 SHA256。
2. **接 AI**：**先用命令行**。Harness 本来就会跑命令（CAD 课已经这样用），不需要额外设置，试用里每件事都一次成功。MCP 放到后面单独一讲，等维护者在 Harness 里实测接通之后再写；它值得加的理由留在这里：AI 能用 `render_preview` 自己核对结果，读写目录分开，原图从机制上碰不到。
3. **看结果**：只用「预览」。AI 做完用 `open` 打开成品，需要时把改前、改后一起打开对比。
4. **AI 规则**（写进工作区的 `AGENTS.md`，像 CAD 一样）：先把照片复制进工作区，只在副本上改；先 `info` 看尺寸，只缩不放；「调亮」用亮度/对比度，不只用 Auto Tone；发微信前去掉定位信息；做完报告新文件路径并在「预览」里打开。命令行路线没有 MCP 的读写目录限制，保护原图全靠这几条规则，所以第一条必须写。

**2026-12-13 调整（待维护者确认，实测后再定）**：

- **装 App**：从「不装」改成「装」。桥接模式要 App 开着，所以第 1 讲同时装 App（DMG 拷进「应用程序」）和命令行（MCP 服务也由 `photocraft-cli` 提供）。
- **MCP 进第 2 讲**：同一件小事先用命令行做，再用 MCP 做，让妈妈自己看出区别。MCP 部分以桥接模式为目标：AI 通过命令改图，妈妈在 App 窗口里看着变化、播放、自己再动手，不是模拟鼠标点击，不算 GUI 自动化。MCP 这一半等「待实测」清单里前两项通过后才写。
- **第 1 讲是 Craft 家族的共用基础**：安装套路、命令行的固定位置、接 Harness、「只改副本」的规则，都用 PhotoCraft 演示，结尾有一张真的改好的照片。之后每个 Craft App 只需要一步「照同样的办法装上」，再做自己的任务。不一次性装齐所有 App：用不上的会过期，纯概念的一讲对妈妈太抽象。

2026-12-13 夜里补测到的、会影响这份调整的事实：

- 桥接模式在 PhotoCraft 和 FilmCraft 上都能让 App 窗口跟着 AI 的改动变（机器层已验证）；默认的开窗模式仍要妈妈在 App 里手动允许一次。
- DMG 安装（FilmCraft 134 MB、PhotoCraft 412 MB）已在本 Harness 会话用 `curl` + `hdiutil` + `ditto` 走完，两个 App 都已公证；课程里由妈妈的一句话让代理生成同样的命令。
- 办公三件的 CLI 都能读、改、存中文文件，但都没有在真正的 Office 里打开核对；第一讲要把「用 Office 或网页版打开一次」写成核对步骤。
- FilmCraft 0.21.1 发布版不能自动转写（命令行和 App 都一样），第 5 点里的视频课不能承诺自动字幕，详见 [FilmCraft 调研记录](filmcraft.md)。

**维护者 2026-12-13 确认**：课程计划按当前安排（PhotoCraft 2 讲 + WordCraft/DeckCraft/GridCraft 各 1 讲 + FilmCraft 2 讲）；妈妈的主观验收后补，不阻塞写课；国内 GitHub 下载按可用处理；三个 Office 文件维护者已用真 Office 打开过；iMovie 对照不做（不能 AI 驱动）。两个 GATE 到此关闭，开始按 [new-topic](../../workflows/new-topic.md)/[new-lesson](../../workflows/new-lesson.md) 改课稿。

**2026-12-13 清理已执行**：测试用的两个 DSH MCP bundle 已从 profile 移除；删除了 `~/Tool-Lab/` 里的实验目录、`~/Photo-Work/`、`~/Film-Work/`、`/Applications/FilmCraft.app`、`/Applications/PhotoCraft.app`、`~/Library/Application Support/FilmCraft` 和 `Photocraft`。`~/Tool-Lab/` 空目录保留给下次试用。

## 放弃的方案和理由

- **从源码构建给爸妈用**：要装 Rust 工具链、等 8 分钟以上编译、占约 4 GB，国内还要配镜像；结果和现成包一样。只在现成包下不到、或要验证某个改动时由维护者自己用。
- **ArtCraft Launcher 作为爸妈的安装入口**：要点界面，打开 AI 权限也要手动操作；下载来源还是 GitHub。以后要同时用多个 Craft App 时可以重新考虑它的 `craft-ai-mcp` 统一入口。
- **C. 妈妈手动用 App、AI 在旁边说步骤**：违背「不做手动界面操作」的目标。
- **装 App 用来看结果**：暂缓。「预览」已经够看；App 是 Photoshop 式界面，爸妈用不上。爸妈想看图层或自己动手微调时再考虑。（2026-12-13：为了桥接模式改为要装，见「决定」里的调整。）
- **MCP 作为主路线**：暂缓，不是放弃。Harness 里还没实测接通；接通后加一讲。（2026-12-13：改为放进第 2 讲和命令行对比，仍以 Harness 实测为前提。）
- PdfCraft、LightCraft、FilmCraft 不是放弃，是排在 PhotoCraft 之后；视频先看 FilmCraft。
- **把专题拆成「创作」和「办公」两个**：维护者 2026-12-13 不同意，Craft 家族共用安装和接 AI 的办法，放一个专题更简单。

## 课程计划草案

路线和课程计划都已确认（维护者 2026-12-12）。专题 `artcraft`（Craft 工具家族专题），受众先妈妈；前置：Harness 相关讲次（会让 AI 跑命令、会看 AI 报告的文件路径）。

1. **第 1 讲：装好 PhotoCraft，改第一张照片**（一次性，家人在旁边）。小任务：让 Harness 下载、核对、解压 PhotoCraft 命令行包；建照片工作区和 `AGENTS.md` 规则；把一张照片调亮。产出：工作区和第一张改好的照片。核对：AI 在「预览」里打开改前、改后，自己看出区别。
2. **第 2 讲：一句话改照片**。小任务：调亮、裁成正方形、缩小发微信、加一行中文字。产出：几张可以发微信的照片。核对：在「预览」里看效果；用「预览」的 `⌘I` 看像素尺寸；放大看中文没有缺字。
3. **第 3 讲：一组照片批量处理**。小任务：iPhone 照片（HEIC）转 JPEG、去掉定位信息、统一尺寸。产出：一个整理好的输出文件夹。核对：数一数文件数量和原来一样；抽几张在「预览」里看。
4. **之后**：MCP 一讲（维护者在 Harness 实测接通后），让 AI 自己看预览、改不好再改；视频（FilmCraft）另做调研。

**2026-12-13 新草案（待确认）**：专题 `artcraft` 扩成整个 Craft 家族。

1. **第 1 讲：装好 PhotoCraft（Craft 家族的共用基础）**，写得很细。小任务：让 Harness 下载并核对 App 的 DMG 和命令行包，App 拷进「应用程序」，命令行放到固定位置；建照片工作区和 `AGENTS.md`；接上 Harness 的 MCP；改第一张照片。产出：App 能打开、命令行能报版本、Harness 里能看到 PhotoCraft 的工具、一张改好的照片。
2. **第 2 讲：同一件小事，两种做法**。小任务：同一张照片调亮、裁成正方形、加一行中文字，先让 AI 用命令行做完在「预览」里看，再让 AI 通过 MCP 在开着的 App 里做，妈妈看着变化，最后自己微调一处。产出：两张成品；妈妈说得出两种做法的区别。
3. 现有第 3 讲（批量处理 iPhone 照片）：**删掉**，不并进第 2 讲（维护者 2026-12-13：不那么重要）。按 [revise-lesson](../../workflows/revise-lesson.md) 删，和另外两讲一起改，删网址前过「删除」GATE。
4. **之后**：WordCraft、DeckCraft、GridCraft 各一讲，受众共同，每讲一件真事（例如一封信、一份家庭预算、一个短演示），开头只用一步「照第 1 讲的办法装上」；调研完再定。
5. **最后**：FilmCraft 若干讲，见 [FilmCraft 调研记录](filmcraft.md)。注意 0.21.1 发布版没有自动转写，课计划要按那份记录处理字幕和「看懂素材」。

已发布的 3 讲（`course/topics/artcraft/`）和课程地图、README「课程一览」在确认前保持原样。

图片：每讲用改前、改后的示例图（仓库里已公开的虚构图或 AI 图，标明是示例），加 Harness 对话的真实截图；不用家里的真实照片。

## 何时重查

- 维护者在 Harness 里实测接 MCP 和桥接模式之后（决定第 2 讲的 MCP 部分怎么写）；
- 办公三件的文件拿到真正的 Word/PowerPoint/Excel（或网页版）里打开核对之后；
- 国内实测下载之后（包括五个 CLI 和 App 的 DMG）；
- PhotoCraft 发布 1.0、改授权或 CLI/MCP 接口有大变化时。
