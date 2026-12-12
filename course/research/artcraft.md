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

案头调研 2026-12-12（官网、GitHub README 和 docs），当天在维护者的 Mac（Apple M2 Pro，macOS 26.1）上实测补全。

| 项 | PhotoCraft |
|---|---|
| 来源 | [官网](https://getartcraft.com/apps/photocraft)、[GitHub](https://github.com/storytold/photocraft)、[Releases](https://github.com/storytold/photocraft/releases)、仓库 `docs/mcp.md` |
| 版本和日期 | v0.24.6（2026-12-10 发布），「Early alpha」；`photocraft-cli --version` 显示 `0.24.6 (3d66f4ef4, 2026-12-10)` |
| 授权和费用 | MIT 或 Apache-2.0；免费，不需要账号。付费点数只用于 ArtCraft 的云端 AI 生成，本课不用 |
| 系统 | macOS Universal（Apple 芯片和 Intel）；App 已签名并公证（`spctl`: Notarized Developer ID）。单独的 `photocraft-cli` 二进制已签名但**不能带公证票据**（`spctl`: Unnotarized Developer ID）：用浏览器下载会带隔离标记，macOS 可能拦；用 `curl` 下载或去掉隔离标记后可运行 |
| 自动化 | `photocraft-cli` 有 `run`、`batch`、`convert`、`info`、`commands`、`mcp`、`serve`；引擎命令 1040 条，每条用 `commands <id>` 查参数。MCP 服务 20 个工具（`doc_open`、`command_run`、`command_batch`、`render_preview`、`doc_save` 等），读写范围由启动参数 `--automation-read-root` / `--automation-write-root` 限定 |
| 在中国能不能装 | 三种装法都从 GitHub 下载（见下表）。丹麦实测约 2 MB/s：CLI 包 143 MB 用 71 秒，DMG 412 MB 用 215 秒。国内：待国内实测 |
| 中文 | 中文文字图层正常，不缺字（系统字体 Heiti SC、PingFang SC 可用）；App 内置简体中文界面（二进制里有「简体中文」），跟随系统语言，维护者 Mac 首选英文，未目视确认切换 |
| 产出 | 读 JPEG、PNG、HEIC（iPhone 照片）、PSD 等；导出 JPEG（可设质量）、PNG、WebP、TIFF、PSD；默认（`--metadata all`）会把 EXIF 和定位原样写进新照片，`--metadata scrub` 才去掉（2026-12-12 写课时实测，`run`、`batch`、`convert` 都一样；照片方向在读入时已转正，去掉 EXIF 不会转歪）。工具自带中文字体 `Noto Sans CJK SC` |

三种「从 GitHub 安装」的比较（2026-12-12）：

| 装法 | 怎么做 | 大小和用时 | 给爸妈的难度 | 国内风险 |
|---|---|---|---|---|
| 1. ArtCraft Launcher | 装 Launcher（`storytold/craft-launcher` 的 DMG），在窗口里点安装各个 App | Launcher + 各 App 的 DMG | 要点界面；想让 AI 用全部 Craft App（`craft-ai-mcp`）还要在 Launcher 设置里手动打开「Let AI agents use Craft apps」 | Launcher 自己也从 `github.com/storytold/<app>/releases` 下载 |
| 2. GitHub Release 现成包 | AI 用 `curl` 下载 CLI 包和 `SHA256SUMS.txt`，`shasum` 核对，`ditto` 解压 | 只要 CLI：143 MB；加 App：再 412 MB（解压后 887 MB） | 一句话交给 Harness 就能做完；不需要 App | 同样依赖 GitHub 下载；可以由维护者在国外下好、传过去，再核对 SHA256 |
| 3. 从源码构建 | 装 Rust 工具链（rustup，1.100.0），`git clone` 仓库，`cargo build --release -p photocraft-cli` | 克隆约 1 分钟；编译 8 分 22 秒（M2 Pro，12 核）；占磁盘约 4 GB（工具链 1.4 GB、源码和编译产物 2.6 GB） | 不适合爸妈：时间长、出错难处理 | 还要 rustup 和 crates.io 的国内镜像，以及能克隆 GitHub |

风险：早期 alpha，功能可能缺、可能有 bug；号称净室重写、不含 Adobe 代码。课程只用免费、本地的功能，只改副本。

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

## 决定

部分已定：新专题讲 ArtCraft，从 PhotoCraft 开始，先给妈妈（维护者 2026-12-12 确认）。

名词先说清楚：

- **ArtCraft** 只是 17 个 App 的系列名，没有「ArtCraft 命令行」。整个系列共用的只有 Launcher（装各个 App 的入口），本课不用。
- **PhotoCraft** 有自己的仓库 `storytold/photocraft`，每个 Release 提供两种形式：**App**（DMG，412 MB，有窗口和按钮，类似 Photoshop）和**命令行**（zip，143 MB，一个叫 `photocraft-cli` 的程序，没有窗口，修图引擎和 App 相同）。本课只装命令行。
- **命令行和 MCP 是 AI 使用同一个 `photocraft-cli` 的两种方式**，不是两个程序。命令行：AI 一次写好整串步骤，程序做完就结束。MCP：一个标准接口，让 AI 把 PhotoCraft 的功能当工具一步步调用，中间可以用 `render_preview` 自己看一眼结果。MCP 不是看图工具，也不打开任何窗口。
- **看结果**：成品是普通 JPEG，用 macOS 自带的「预览」看。

路线（维护者 2026-12-12 确认）：

1. **安装**：由 Harness 从 PhotoCraft 的 GitHub Release 下载**命令行包**（143 MB）和 `SHA256SUMS.txt`，核对 SHA256，解压到固定目录（例如 `~/PhotoCraft-Work/tools/`）。不装 App。国内下载慢时，由维护者在国外下好传过去，到手后照样核对 SHA256。
2. **接 AI**：**先用命令行**。Harness 本来就会跑命令（CAD 课已经这样用），不需要额外设置，试用里每件事都一次成功。MCP 放到后面单独一讲，等维护者在 Harness 里实测接通之后再写；它值得加的理由留在这里：AI 能用 `render_preview` 自己核对结果，读写目录分开，原图从机制上碰不到。
3. **看结果**：只用「预览」。AI 做完用 `open` 打开成品，需要时把改前、改后一起打开对比。
4. **AI 规则**（写进工作区的 `AGENTS.md`，像 CAD 一样）：先把照片复制进工作区，只在副本上改；先 `info` 看尺寸，只缩不放；「调亮」用亮度/对比度，不只用 Auto Tone；发微信前去掉定位信息；做完报告新文件路径并在「预览」里打开。命令行路线没有 MCP 的读写目录限制，保护原图全靠这几条规则，所以第一条必须写。

## 放弃的方案和理由

- **从源码构建给爸妈用**：要装 Rust 工具链、等 8 分钟以上编译、占约 4 GB，国内还要配镜像；结果和现成包一样。只在现成包下不到、或要验证某个改动时由维护者自己用。
- **ArtCraft Launcher 作为爸妈的安装入口**：要点界面，打开 AI 权限也要手动操作；下载来源还是 GitHub。以后要同时用多个 Craft App 时可以重新考虑它的 `craft-ai-mcp` 统一入口。
- **C. 妈妈手动用 App、AI 在旁边说步骤**：违背「不做手动界面操作」的目标。
- **装 App 用来看结果**：暂缓。「预览」已经够看；App 是 Photoshop 式界面，爸妈用不上。爸妈想看图层或自己动手微调时再考虑。
- **MCP 作为主路线**：暂缓，不是放弃。Harness 里还没实测接通；接通后加一讲。
- PdfCraft、LightCraft、FilmCraft 不是放弃，是排在 PhotoCraft 之后；视频先看 FilmCraft。

## 课程计划草案

路线和课程计划都已确认（维护者 2026-12-12）。专题 `artcraft`（Craft 工具家族专题），受众先妈妈；前置：Harness 相关讲次（会让 AI 跑命令、会看 AI 报告的文件路径）。

1. **第 1 讲：装好 PhotoCraft，改第一张照片**（一次性，家人在旁边）。小任务：让 Harness 下载、核对、解压 PhotoCraft 命令行包；建照片工作区和 `AGENTS.md` 规则；把一张照片调亮。产出：工作区和第一张改好的照片。核对：AI 在「预览」里打开改前、改后，自己看出区别。
2. **第 2 讲：一句话改照片**。小任务：调亮、裁成正方形、缩小发微信、加一行中文字。产出：几张可以发微信的照片。核对：在「预览」里看效果；用「预览」的 `⌘I` 看像素尺寸；放大看中文没有缺字。
3. **第 3 讲：一组照片批量处理**。小任务：iPhone 照片（HEIC）转 JPEG、去掉定位信息、统一尺寸。产出：一个整理好的输出文件夹。核对：数一数文件数量和原来一样；抽几张在「预览」里看。
4. **之后**：MCP 一讲（维护者在 Harness 实测接通后），让 AI 自己看预览、改不好再改；视频（FilmCraft）另做调研。

图片：每讲用改前、改后的示例图（仓库里已公开的虚构图或 AI 图，标明是示例），加 Harness 对话的真实截图；不用家里的真实照片。

## 何时重查

- 维护者在 Harness 里实测接 MCP 之后（决定什么时候写 MCP 那一讲）；
- 国内实测下载之后；
- PhotoCraft 发布 1.0、改授权或 CLI/MCP 接口有大变化时。
