# 中译英规范

网站以简体中文为主，英文版放在 `/en/`，两边逐页对应。英文版给**读英文的人**看：读者是第一次系统学 Mac 和 AI 的成年人，不懂中文，也不了解中国大陆的应用。英文要像原本就用英文写成的讲义，而不是中文的逐字翻译。

本文件里的路径都相对仓库根目录。

## 文件和对应关系

- 每份中文源文件旁边放一份英文：`NN-slug.md` ↔ `NN-slug.en.md`，`topic.md` ↔ `topic.en.md`，`course/gallery/<item>.md` ↔ `<item>.en.md`。缺英文文件时 `make check` 报错。
- 英文 frontmatter 只写要翻译的字段和 `zh_hash`：
  - 讲次：`title`、`summary`、`zh_hash`。
  - 专题：`title`、`subtitle`、`summary`、`zh_hash`。
  - 拾趣：`title`、`summary`、`alt`、`original_alt`、`image_credit`、`credit`、`relation`、`location`、`medium`、`zh_hash`。
  - `audience`、`status`、`order`、`optional`、`ai`、图片路径、日期、邮箱和单位只在中文文件里写，构建器从中文读取。
- `zh_hash` 记录翻译时中文文件的指纹。中文改了而英文没跟上，`make check` 提醒「英文版过期」。更新英文后运行 `make stamp FILE=<英文文件>` 写入新指纹；不要手填。指纹不算只在中文文件里写的 `order`、`audience`、`status`、`optional`、`ai`：只改这几项不会让英文版过期。
- 英文正文的 `###` 步骤数量和顺序必须与中文一致，这样两种语言的 `#step-N` 指向同一步，语言切换后停在同一位置。
- 图片和素材两种语言共用。`alt` 和 `figcaption` 要翻译；截图里是中文界面就保留原图，在英文图注里说清图上是什么。

## 原则

1. **译意思，不译字。** 先读懂这一段要读者做什么、为什么，再用英文自然的说法重写。中文的句式、语序和四字短语不要照搬。
   - 「把 Mac 用顺」→ *Getting comfortable with your Mac*，不是 *Use the Mac smoothly*。
   - 「和图纸对话」→ *Talking to your drawings*。
   - 「做完亲手核对」→ *When you're done, check it yourself*。
   - 「一次一小步」→ *One small step at a time*。
2. **语气：温和、直接、第二人称、短句。** 受众是 `dad` 或 `mom` 的讲次直接称 *you*，不写 *Mum clicks…* 这样的第三人称；`both` 讲次在需要区分两人时可以写 *Dad… / Mum…*。 祈使句开头（*Open Finder.*、*Click Save.*）。一个句子只说一件事。不用 *carry out*、*conduct*、*realise*、*in order to*、*kindly* 这类填充词。
3. **British English。** 拼写用 *colour*、*organise*、*favourite*、*centre*；「妈妈」写 *Mum*。日期写 *12 December 2026*。
4. **界面标签与英文系统完全一致。** 菜单、按钮和设置项按英文 macOS / 应用实际显示的文字写，加粗或用引号，例如 **System Settings → General → Software Update**。不确定时查 Apple 英文支持页或实机核对，不要自己意译一个标签。
5. **中国大陆专有的应用和服务保留原名，第一次出现时加一句说明，不换成西方替代品。** 例如 *Doubao (ByteDance's AI assistant)*、*Tencent Meeting (a video-call app widely used in China)*。课程就是在这些工具上做的，英文读者要知道它是什么，而不是被换成 Zoom。
6. **提示词块写成能直接粘贴的英文提示词。** 保留原提示词的任务、材料、范围、预期结果和核对办法。如果产出本身必须是中文（例如中文 LaTeX 书稿、发给家人的中文消息），在英文提示词里明确要求 AI 用中文输出。
7. **读者真正会看到或输入的中文保留中文**（例如中文 LaTeX 样稿、图纸里的中文文字、要在中文界面里点的按钮），旁边用英文解释意思。
8. **快捷键写法不变**：`⌘C (Command + C)`。英文用半角括号。
9. **官方链接换成英文版。** 同一篇文档有英文版时换成英文地址，例如 `support.apple.com/zh-cn/102650` → `support.apple.com/en-gb/102650`，`api-docs.deepseek.com/zh-cn/...` → `api-docs.deepseek.com/...`。没有英文版就保留原链接，并在链接文字后注明 *(in Chinese)*。
10. **金额、地名、虚构人物。** 金额保留人民币，写 *about 10 yuan*，表格里也写 *yuan*，不用 ¥（容易和日元混淆）；地名写通用英文或拼音，必要时括注中文（*Zhongshan Park (中山公园)*），方便读者在地图或订位页面里对上。
11. **不加、不删、不改事实。** 意思要完整，可以拆句、调整顺序、补一句背景，但不增加中文没有的步骤或承诺。发现中文本身有错，先改中文，再译。

## 术语表

重复出现的词以这张表为准。翻译中定下了新译法，就把它加进来。

### 课程结构与站点

| 中文 | English | 说明 |
|---|---|---|
| 爸妈的 Mac 与 AI 课 | Mac & AI Lessons for Mum and Dad | 站点全称 |
| 爸妈的 AI 课 | AI Lessons for Mum & Dad | 站点简称 |
| 家庭课程 · 持续更新 | A family course · Updated as we go | 首页 eyebrow |
| 专题 | topic | 页面标签首字母大写 *Topic* |
| 第 N 讲 / 讲次 | Lesson N / lessons | 英文版用 *Lesson* |
| 学习路径 | learning path | |
| 爸爸 / 妈妈 | Dad / Mum | |
| 共同 | Both | 受众标签 |
| 按需 / 按需专题 | Optional / optional topic | |
| 用 AI | With AI | 专题卡 eyebrow |
| 后续课 | Follow-up | 状态标签 |
| 草稿 | Draft | |
| 拾趣 | Odds & Ends | 栏目名；路径仍是 `/gallery/` |
| 提示词 | prompt | 提示词块标签 *Prompt* |
| 复制 | Copy | |
| 本节步骤 | Steps in this lesson | 课页目录 |
| 备查 | For reference | 课稿里的参考链接行 |
| 收尾 | Wrapping up | |
| 检查清单 / 验收清单 | Checklist | |
| 妈妈清单 | Mum's checklist | |
| 怎么学：家庭训练模式 | How we learn at home | |
| 记下 | write down | 不用 *note* 作动词，避免和「注」卡混淆 |
| 筛 / 筛选候选 | narrow down | 不用 *sift* |
| 待定 | to be decided | |
| 核对 / 亲手核对 | check / check it yourself | 不用 *verify* 堆砌；需要强调时可用 *double-check* |
| 已核实 / 估算 / 待核对 / 待确认 | confirmed / estimate / to check / to confirm | |
| 本机 | your Mac / on this Mac | 不写 *the local machine* |
| 原件 / 副本 | original / copy | |
| 工作区 | workspace | |
| 课程仓库 | the course repository | |
| Craft 家族 | the Craft family | 系列名保留 *Craft* |
| MCP | MCP | 不翻译 |
| 桥接 | bridge | 指 MCP 连到运行中的 App |
| 实时窗口 | live window | |
| 时间线 / 轨道 | timeline / track | |
| 转场 / 交叉溶解 | transition / cross dissolve | |
| 字幕 | caption | |
| 片头 / 片尾 | title card / end card | |
| 闪避 | ducking | 音乐在人声下自动变小 |
| 初版 / 成片 | first cut / finished film | |
| 素材 / 片段 | footage / clip | |
| 抽帧 | pull frames | |

### 专题标题

| 中文 | English title / subtitle |
|---|---|
| 把 Mac 用顺 / Mac 基础与家庭协作 | Getting comfortable with your Mac / Mac basics and sharing with family |
| AI 入门与基础 / 从提问到 Harness 与 VS Code | Getting started with AI / From asking questions to Harness and VS Code |
| 把技术文档做成书 / 从 Word 到可维护的中文 LaTeX | Turning a technical document into a book / From Word to a Chinese LaTeX book you can keep maintaining |
| 和图纸对话 / 用 CADCraft 读懂、修改和核对工艺流程图 | Talking to your drawings / Read, edit and check process flow diagrams with CADCraft |
| 把想法画出来 / 图片生成与改图 | Turning ideas into pictures / Generating and editing images |
| 版本管理与协作 / 用 GitHub 管好文件和改动 | Version control and collaboration / Keep track of your files and changes with GitHub |
| 把一次出门安排明白 / 用行程规划插件做一日行程 | Planning a day out, properly / A one-day itinerary with a trip-planner plugin |
| 让 AI 帮你修图、做文档和剪片 / PhotoCraft、WordCraft、DeckCraft、GridCraft 和 FilmCraft，都用一句话交代 | Letting AI touch up photos, documents and videos / PhotoCraft, WordCraft, DeckCraft, GridCraft and FilmCraft, all driven by one sentence |

跨专题引用时用英文专题标题，例如 `[Lesson 2 of Getting started with AI](../ai/02-harness-setup.md)`；同一专题内也用 *Lesson N of <专题标题>* 的说法。

### Mac 与 Apple

| 中文 | English |
|---|---|
| 访达 | Finder |
| 系统设置 | System Settings |
| 软件更新 | Software Update |
| 关于本机 | About This Mac |
| 应用程序 / 下载 / 文稿 | Applications / Downloads / Documents |
| 文本编辑 | TextEdit |
| 终端 | Terminal |
| 邮件 / 日历 / 备忘录 / 照片 | Mail / Calendar / Notes / Photos |
| 共享相簿 | Shared Albums |
| 共享照片图库 | iCloud Shared Photo Library |
| 调度中心 / 启动台 / 聚焦 | Mission Control / Launchpad / Spotlight |
| 触控板「更多手势」 | Trackpad → More Gestures |
| Apple 账户 | Apple Account |
| 隐私与安全性 | Privacy & Security |
| 录屏与系统录音 | Screen & System Audio Recording |
| 听写 / 文字输入 / 输入法 | Dictation / Text Input / input method |
| 已发送 | Sent |
| 日程 | event |
| 排版（TeXShop） | Typeset |
| 预览（应用） | Preview |
| 检查器（预览） | Inspector |
| 隔空投送 | AirDrop |

### AI 与工具

| 中文 | English | 说明 |
|---|---|---|
| 界面 / 模型 | interface / model | AI 两层 |
| DeepSeek 开放平台 | DeepSeek Platform | platform.deepseek.com |
| API Key / 密钥 | API key | |
| 用量 | usage | |
| 推理强度 / 推理档位 | reasoning effort / effort level | |
| 插件 / 插件市场 | plugin / plugin marketplace | |
| 豆包 | Doubao | 首次出现：*Doubao (ByteDance's AI assistant)* |
| 腾讯会议 | Tencent Meeting | 首次出现说明是中国常用的视频会议应用 |
| 微信输入法 | WeChat Input Method | |
| 网易邮箱 | NetEase Mail | |
| 火山方舟 | Volcano Engine Ark | 字节跳动的模型服务平台 |
| 生图 / 改图 | generate an image / edit an image | |
| 构图 | composition | 不写 *layout* |
| 垫图 | reference image | |
| 客户端授权码 | authorisation code for email apps | 网易邮箱等 |
| 软装 | soft furnishings | |
| 充值 | top up | |
| 用量明细 | usage details | |
| 照片工作区 | photo workspace | `~/Photo-Work/` |
| 拍摄地点 / 定位 | shooting location | 照片里的 GPS 信息 |
| 只缩不放 | only shrink, never enlarge | |
| 批量做法 | batch recipe | `tools/recipes/*.json` |
| 输入 / 输出 / 思考 token | input / output / reasoning tokens | |
| 模型选择器 | model picker | |
| 只读 | read-only | 动词句写 *read … without changing it* |
| 会话 | conversation | |
| 语音输入 | voice typing | |
| Kimi | Kimi | 首次出现：*Kimi (Moonshot AI's chat assistant)* |
| 即梦 AI | Jimeng AI | 字节跳动的生图网站和 App |
| 微信 / 小程序 | WeChat / WeChat mini program | 首次出现：*China's main messaging app* |
| 实名认证 | real-name verification | |
| 高德地图 | Amap | |
| 淘宝 | Taobao | 首次出现：*China's biggest online shopping site* |
| 你做 / AI 做 | you do / AI does | 行程专题 |
| 候选 | options | |
| 雨备 | plan for rain | |

### 版本管理

| 中文 | English |
|---|---|
| 仓库 / 私有 / 公开 | repository / Private / Public |
| 克隆 / 提交 / 推送 / 分支 / 合并 | clone / commit / push / branch / merge |
| 提交说明 | commit message |
| 远端地址 | remote address |

### 中文技术书

| 中文 | English |
|---|---|
| 项目说明 | project brief |
| 留存副本 / 工作副本 | reference copy / working copy |
| 通用模板 / 项目实例 | general template / project copy |
| 项目入口 / 阶段路线 | project entry point / roadmap |
| 内容保持规则 | content-preservation rules |
| 批注 / 划词批注 | annotation |
| 提示 / 注意 / 核对（模板提示框） | Tip / Caution / Check |
| 编译 | compile |
| 前置 / 正文 / 后置 | front matter / main text / back matter |
| 三线表 / 跨页长表 / 横向宽表 | three-line (booktabs-style) table / multi-page table / wide landscape table |

### CAD

| 中文 | English |
|---|---|
| 工艺流程图 | process flow diagram (PFD) |
| 图纸 | drawing |
| 图层 / 块 / 属性 / 文字 | layer / block / attribute / text |
| handle | handle | 首次出现：*the entity's unique ID in the file* |
| 管线 | pipe lines / pipes |
| 执行（确认口令） | execute | 工作区规则模板等「执行」；英文写 *execute* 也可以 |
| 图号 / 位号 | drawing number / tag number |
| 台账 | register |
| 保真门槛 | fidelity check |
| 糖浆配制 | syrup preparation |
| 原料罐 / 原料储罐 | raw material tank / raw material storage tank |
| 实体 / 块参照 / 插入点 | entity / block reference / insertion point |
| 图框 / 图名 / 版本 | title block / drawing title / revision |
| 设备 / 仪表 | equipment / instrument |
| 跨图核对 / 疑点 | cross-drawing check / query |
| 成立 / 不成立 / 需原件确认 | confirmed / not an issue / check against the original |
| 无法从文件确认 | can't confirm from the file |
| 先计划、再执行、后核对 | plan, execute, check |
| 交付目录 | delivery folder |

## 逐字翻译的警示信号

审稿（`review-translation`）时逐条找：

- 英文保留了中文语序，例如 *First open X, then click Y, then …* 一连串；拆成编号步骤或两句话。
- 四字短语被逐字拆译，例如「一目了然」→ *one eye clear*。
- 名词堆叠，例如 *usage check record table*；改成动词句。
- 缺冠词、单复数不一致。
- *carry out*、*conduct*、*realise*、*relevant*、*related* 等空泛词。
- 界面标签被意译，和英文系统里的实际文字对不上。
- 提示词仍是中文、或译成英文后丢了范围和核对要求。
- 文化默认没有解释：读者不知道的中国应用、支付方式或地名。
