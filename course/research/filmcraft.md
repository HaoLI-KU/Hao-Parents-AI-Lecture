# 调研记录：FilmCraft（把手机拍的原始视频剪成短片）

2026-12-13 维护者口头讨论后开的简报，当天补完案头调研、安装和一次端到端试用。属于 [ArtCraft 专题](artcraft.md)，排在 PhotoCraft 和办公三件之后；实时窗口 MCP 先在 FilmCraft 自己的试用里验证了机制；之后用 DSH 自带的 MCP 客户端（维护者同意后临时装的配置 bundle）打通了 headless 和实时窗口两条路，测完已把 bundle 从 profile 移除。

## 目标

妈妈用安卓手机随手拍了好几段原始视频，没剪过。她想让 AI 帮忙做成一部 1–2 分钟的短片：AI 先看懂素材、提出故事线和字幕文字（故事线事先不定），妈妈用一两句话说主题和感觉、确认或修改；再由 AI 剪辑、排顺序、加转场、片头和片尾、配乐，导出成能发给家人的视频，看起来像专业剪辑师做的。受众：妈妈。

## 约束

- 妈妈的 Mac 在国内；免费、在本机运行，只花 Harness 的 DeepSeek token。
- 自然语言优先：妈妈说想要什么，Harness 通过命令行或 MCP 去做，不做 GUI 自动化（不模拟点击）。
- **视频要看得见**：节奏、转场、剪在哪一帧，只看文字判断不了。所以和 PhotoCraft 的纯命令行路线不同，剪辑过程里要有 App 窗口：AI 通过 MCP 改同一个打开的工程，妈妈在 FilmCraft 里看、播放、自己再拖一下，或者说「开头短一点」（维护者 2026-12-13 的判断）。
- 只在副本上改，原始视频不动。
- 真实家庭视频不进仓库；试用只用虚构或可公开的素材（[隐私规范](../../guidelines/privacy.md)），例如维护者自己拍的街景、花草、做饭的手部镜头。

## 候选

| 候选 | 版本 | 用途 | 来源 |
|---|---|---|---|
| FilmCraft（对应 Premiere） | 0.21.1（2026-12-07） | 专业非线性剪辑：源/节目监视器、时间线、各种修剪模式、调色和声音 | [官网](https://getartcraft.com/apps/filmcraft) · [GitHub](https://github.com/storytold/filmcraft) · [Releases](https://github.com/storytold/filmcraft/releases) |
| 对照：iMovie | macOS 自带（本机有 `/Applications/iMovie.app`，版本未查） | 简单剪辑；功能有限，基本没法让 AI 驱动 | macOS 自带 |
| 以后：EffectCraft | 未查 | 动态标题和特效（片头卡片之类） | [官网工具列表](https://getartcraft.com/apps/effectcraft) |

## 证据

2026-12-13 查官方 README、GitHub Release 和仓库里的 `docs/agents.md`、`control-protocol.md`、`transcripts.md`、`captions.md`、`project-files.md`、`codec-parity.md`、`gaps.md`；同一天在维护者的 Mac（Apple M2 Pro，macOS 26.1）上安装试用。

| 项 | FilmCraft |
|---|---|
| 来源 | [官网](https://getartcraft.com/apps/filmcraft)、[GitHub](https://github.com/storytold/filmcraft)、[Releases](https://github.com/storytold/filmcraft/releases)、仓库 `docs/agents.md`、`control-protocol.md`、`captions.md`、`transcripts.md` |
| 版本和日期 | v0.21.1（2026-12-07 发布）；`filmcraft-cli --version` 显示 `filmcraft-cli 0.21.1`；App 的 `CFBundleShortVersionString` 也是 0.21.1；CLI 列出 748 条引擎命令 |
| 授权和费用 | MIT OR Apache-2.0（仓库和安装包都带两份许可证）；免费，不需要账号 |
| 系统 | macOS Universal（Apple 芯片和 Intel）：App 是 134.0 MB 的 DMG，命令行是 103.2 MB 的 zip；App 已签名并通过公证（`spctl`: Notarized Developer ID），命令行单独是可运行的 Mach-O，`spctl` 对裸二进制报「valid, not an app」，用 `curl` 下载不带隔离标记 |
| 自动化 | 命令行有 748 条命令（`commands` 列全部，`describe <id>` 查参数），常用：`probe`、`--project … import`、`timeline.place`、`graphics.newText`、`sequence.applyVideoTransition`、`clip.audioGain`、`essentialSound.*`、`transcript.set`、`transcript.createCaptions`、`captions.export`、`export`。MCP 有 17 个工具（`command_list/run/batch`、`doc_inspect`、`project_inspect`、`sequence_inspect`、`media_import`、`render_frame`、`render_preview`、`ui_inspect/elements/screenshot`、`ui_control` 等）。三种接法：开着的窗口（`filmcraft-cli mcp`，先在 App 的 Settings › AI Integrations ›「Let AI agents use this window」打开，默认关）、无界面（`--headless` / `--demo` / `--project`）、旧桥接（`filmcraft --control 9886` + `filmcraft-cli mcp --bridge`，官方标为 deprecated） |
| 在中国能不能装 | 全部从 GitHub Release 下载，带 `SHA256SUMS.txt`。丹麦实测：CLI zip（103 MB）和 App DMG（134 MB）并行下载约 4–5 分钟，单流约 1 MB/s；国内：待国内实测 |
| 中文 | 界面简体中文 99.6%（官方本地化表）；标题和字幕用系统字体（试用里用 `PingFang SC`）在 App 和导出的 MP4 里都不缺字。字幕若从逐词转写生成，中文词之间会有空格；改成整句转写就没有这个问题 |
| 产出 | H.264/AAC 的 MP4（软件编码），也能导出 ProRes、DNxHR、MXF、PNG 序列、GIF、WAV；字幕另存 SRT/WebVTT/SCC。设置 `{"burnCaptions": true}` 才会把字幕烧进画面，默认不烧 |

试用里确认了几个会影响课程路线的事实：

- **发布包没有语音转写。** 命令行和 App 都报 `speech-to-text is not available in this build (built without the whisper feature)`；`transcript.models` 显示 `available: false`。App 仍能把 whisper-base 模型（293 MB）下载到 `~/Library/Application Support/FilmCraft/models`，但下载完照样不能转写。官方文档说发布版默认带 whisper，**和实测不符**，写课时不能承诺「AI 自动听写」。
- **能看懂画面。** `probe` 读出编码、分辨率、10-bit、HLG、旋转；命令行的 `render --seconds` 能导出任意一帧 PNG，Harness 侧可以逐帧看；MCP 工具表里也有 `render_frame`（没单独调用）。
- **实时窗口确实能看见。** 用 `--control` + MCP 桥接打开同一个工程后，`ui_screenshot` 能看到完整时间线、字幕轨和音量表；改一处图层位置再截图，画面跟着变（前后两张截图不同）。
- **手机素材基本能吃。** 竖拍、HEVC Main10 HLG、可变帧率、带 90° 旋转元数据的 H.264 都能导入、放到时间线并导出。但竖拍默认按原尺寸居中，放进 16:9 序列会上下裁掉、左右黑边；需要 Motion 缩放。HLG 在 SDR 序列里没有自动色调映射，画面偏暗。

## 试用

2026-12-13，实验目录 `~/Tool-Lab/filmcraft/`（仓库外）。素材全部虚构：用 ffmpeg 生成测试图案，用 macOS 自带中文语音（`say`）合成一段旁白，用正弦波合成一段 30 秒音乐；没有用任何家庭照片或视频。

| 素材 | 规格 | 用来验证 |
|---|---|---|
| `01-street.mp4` | 1920×1080，H.264 30 fps，14.17 s，AAC 单声道中文旁白 | 主镜头、转写/字幕、片头 |
| `02-plants.mp4` | 1080×1920，HEVC Main10、BT.2020/HLG，15 s，无音轨 | 竖拍 + 10-bit + HDR 导入 |
| `03-kitchen.mp4` | 1920×1080，H.264 可变帧率，12.63 s，无音轨 | 安卓手机常见的 VFR |
| `04-hands.mp4` | 1920×1080 像素 + 90° 显示旋转（显示为竖拍），15 s | 手机旋转元数据 |
| `music.wav` / `narration.wav` | 30 s 合成音乐 / 14.17 s 中文语音 | 配乐、人声和 ducking |

**安装**：`curl` 下载 CLI zip、App DMG 和 `SHA256SUMS.txt`，`shasum -a 256 -c` 两份都 OK；`ditto` 解压 CLI，`hdiutil attach` → `ditto` 到「应用程序」→ `hdiutil detach`。App 首次启动没有拦（已公证），CLI 用 `curl` 下载不带隔离标记，直接可运行。

**剪一条 60 秒短片**（全部用命令行/MCP，不点界面）：

1. `file.newProject` → `file.newSequence`（1920×1080、30 fps）→ `file.import` 六段素材；
2. `timeline.place` 把四段画面依次放在 V1，音乐放 A1（铺两遍盖住 60 秒），旁白放 A2；
3. `graphics.newText` 加中文片头（「春天的周末」+ 副标题）和片尾（「给小花园」），白色 + 阴影；
4. `sequence.applyVideoTransition` 在三个剪辑点加 15 帧交叉溶解；
5. 语音转写不可用，改用 `transcript.set` 导入我按旁白写的整句转写，再 `transcript.createCaptions` 生成 4 条字幕，`captions.setStyle` 设成苹方、54 px、白字黑底；
6. `essentialSound.setType` 把音乐标成 music、旁白标成 dialogue，`essentialSound.generateDucking` 生成闪避关键帧；`clip.audioGain` 调整音乐电平；
7. `export --preset "Match Source – Adaptive High Bitrate" --settings '{"burnCaptions":true}'`，23.5 秒导出 60.78 秒、1823 帧的 MP4。

结果和核对：

- `ffprobe`：H.264 High、1920×1080、30 fps、AAC 48 kHz 立体声、60.778 s、约 8 Mbps、58 MB；导出无警告、无离线素材。
- 抽帧检查：片头中文标题、副标题、烧进画面的中文字幕都完整；片尾标题正常；竖拍片段按原尺寸居中、有黑边；HLG 片段偏暗；VFR 片段正常出画。
- 2026-12-13 补测源帧导出：`filmcraft-cli file.exportFrame` 加 `target="source"` 和 item id，能导出 1920×1080 PNG；第 6 讲「先看懂素材」按这个方法写，不再依赖 ffmpeg。
- 音量：合成音乐原始约 −45 LUFS，设 −22 dB 后几乎听不见（音乐段 −67 LUFS）；改为 +18 dB 后音乐段 −27 LUFS，有人声的段落整体 −17.3 LUFS，ducking 关键帧存在。
- 实时窗口：启动 App（`--control 9886` + 64 位十六进制 token），MCP 桥接打开同一工程并截图；`playhead.set` 到 1 秒，`graphics.set` 把标题往左移，前后两张 `ui_screenshot` 不同，画面里能看到标题移动。窗口里还能看到 C1 字幕轨、A1/A2 音频、转场标记、音量表。
- 原素材没有被改写：只被引用；文件的创建时间停在生成时的 01:00，导入后和导出后两次算的 SHA256 相同，记录存在 `~/Tool-Lab/filmcraft/notes/media-sha256.txt`。

失败和发现：

- **转写**：发布包没有 whisper 特性，`transcript.generate` 不可用（CLI 和 App 都一样），下载的 290 MB 模型用不上；课程不能把它当默认能力。字幕要么由 AI 按妈妈的叙述写、用 `transcript.set` 导入，要么以后另找本机转写工具（需再调研）。
- **默认不烧字幕**：导出要显式 `{"burnCaptions": true}`，否则只有 SRT 文件；这个默认值要写进课稿的核对步骤。
- **字幕词间空格**：`transcript.createCaptions` 按词拼接，逐词中文转写会带空格；用整句作为转写单位就没有。
- **音乐默认会被调得太小**：合成素材本身电平低，−22 dB 后基本听不见；课程要示范「先听一遍，再调电平」，不能只看数字。
- **实时窗口的开关**：默认的 `filmcraft-cli mcp`（不带 `--bridge`）要妈妈先在 App 设置里打开「Let AI agents use this window」；产品设计只认本人的点击，代理不能替她打开。维护者 2026-12-13 选了 bridge 路线（已实测，无开关）；live 模式作为以后升级。
- **iMovie 对照没做**：要手动操作界面，按约束不在实验里模拟点击；留作维护者的主观对照。
- 实验目录之外留下的东西：`/Applications/FilmCraft.app`（约 256 MB）、`~/Library/Application Support/FilmCraft/`（模型约 290 MB、日志、Recovery、Effect Presets）。控制用的临时 token 文件用完已删。清理见本节末尾的清单。

## 决定

维护者 2026-12-13 确认：实时窗口走 **bridge 模式**（路线 A），live 模式作为以后升级。下面是名词和理由；专题归属和讲次拆分还要过「课程计划」GATE。

**名词**

- **FilmCraft** 是 ArtCraft 系列里的剪辑 App；**命令行**是同一个剪辑引擎的无界面形式，回车就跑完；**MCP** 是让 AI 一步步调用 FilmCraft 功能的标准接口；**实时窗口**指 MCP 连到正在运行的 App，AI 的改动直接出现在妈妈眼前的时间线上（旧版叫桥接，`--bridge`）。
- **转写**指把旁白变成文字和字幕；这个版本只能导入写好的文字，不能自己听。

**路线 A（维护者 2026-12-13 选定：bridge 模式）**：装 App + 命令行；Harness 用 `filmcraft --control 9886` 启动 App，MCP 用 `filmcraft-cli mcp --bridge 127.0.0.1:9886` 连上同一个工程，妈妈在旁边看、播放、自己再拖一下；批量或重复的步骤用命令行。代价：启动多一个端口和 token（课程要把它包成一句话）；发布包不能自动转写，字幕要 AI 按妈妈的话写或导入。bridge 官方标 deprecated，但已实测可用；live 模式作为以后升级。

**路线 B（备选）**：只用命令行（无界面），AI 改完导出 MP4，妈妈用「预览」看。代价：看不到时间线，节奏和剪辑点只能看成品；与「视频要看得见」的约束冲突，只在实时窗口出问题时降级用。

**路线 C**：App 手动剪，AI 在旁边说步骤。违背「自然语言优先、不做手动界面操作」，不推荐。

## 放弃的方案和理由

- **iMovie 做主路线**：不能让 AI 驱动，只能手动剪；留作对照，等维护者手动试一次。
- **依赖 FilmCraft 自动转写**：这个发布版没有 whisper，不能承诺；若以后发布版真的带上，再考虑把「自动字幕」加进课。
- **EffectCraft、AniCraft**：对 1–2 分钟的家庭短片超出需要，FilmCraft 熟了以后再看。
- **让 AI 模拟点击 FilmCraft 界面**：UI 自动化在约束里禁止；实时窗口只通过命令和 `ui_screenshot` 看结果。
- **默认 live 模式（App 里打开允许代理）**：2026-12-13 暂缓，改走 bridge；等 live 成为稳定默认或 bridge 被移除时再换。

## 课程计划草案

维护者 2026-12-13 认可整体安排，拆成 2 讲，放在 `artcraft` 专题最后；受众妈妈；前置：PhotoCraft 两讲（会装东西、会用桥接窗口）。

1. **第 1 讲：把手机素材变成初剪**。小任务：把 3–5 段手机视频复制进工作区；让 AI 抽帧看画面、按妈妈的一句话主题起草 3 条故事线；妈妈选一条并改两句；AI 用实时窗口 MCP 剪出 60–90 秒初版（有顺序、有粗剪）。产出：一个 `.fcproj` 工程和一段初版 MP4。核对：在 FilmCraft 窗口里播放，妈妈能指出至少一处要改的地方；原素材只读。
2. **第 2 讲：精修、字幕和导出**。小任务：加转场、片头/片尾、字幕（AI 按妈妈口述写、`transcript.set` 导入，不用自动转写）、配乐并 ducking；妈妈在窗口里自己拖一处并给一句修改；导出 MP4。产出：能发给家人的 1–2 分钟成片。核对：在「预览」里播放，字幕中文完整，音量不刺耳，文件能发微信。

图片：06/07 已补结果图（抽帧画面和成片帧）；真实的 FilmCraft 窗口截图还没补。示例素材用虚构或已公开的画面，不用家里的真实视频。

## 何时重查

- DSH 的 MCP 配置 bundle 从临时实验变成长期配置之后（课程安装步骤要写成一句话）；bridge 被官方移除或 live 成为默认之后；
- FilmCraft 发布版真的带上 whisper，或官方改口/修好之后；
- FilmCraft 出新的大版本，或 MCP/许可证/安装方式变化；
- 国内实测下载之后；
- 妈妈实际剪第一条片子之后（看片长、素材量、导出时间是否可接受）。

清理（2026-12-13 已执行）：删除了 `~/Tool-Lab/filmcraft/`（测试素材、工程和成片）、`/Applications/FilmCraft.app`、`~/Library/Application Support/FilmCraft/`（含 290 MB 模型）、`~/Film-Work/`；DSH 里的测试 MCP bundle 已移除。`~/Tool-Lab/` 空目录保留。
