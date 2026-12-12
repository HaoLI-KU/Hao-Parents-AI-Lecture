# 课程地图

课程的计划索引，不是第二份课稿：只记录讲次顺序、受众、前置、学完能做到什么、产出/验收、覆盖点和计划中的配图。正文只写在 `course/topics/<slug>/NN-slug.md`。字段含义、维护顺序和要同步的地方见 [内容规范 · 课程地图](../guidelines/content.md#课程地图)；`make check` 校验地图与课稿一致。

## 专题：mac｜把 Mac 用顺

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/mac/01-new-mac.md | 把新 Mac 设置到能视频开会 | 妈妈 | active | 无 | 能联网、装软件、更新、登录 Apple 账户并进入一次视频会议 | 成功入会并共享屏幕；记下卡住的一步 | mac-first-run, software-install, apple-account, video-meeting | 截图 |
| 02 | topics/mac/02-apps-and-email.md | 验收应用，配好邮箱并核对同步 | 妈妈 | active | Mac 01 | 能检查应用、添加邮箱并完成一次收发同步核对 | 收件箱和已发送各有一封测试邮件 | app-check, email-setup, mail-sync | 截图 |
| 03 | topics/mac/03-shortcuts-and-sharing.md | 练快捷键、触控板与家庭共享 | 妈妈 | active | Mac 02 | 能用复制粘贴、截图、窗口操作，并验证家庭共享 | 完成一次截图；共享日历、备忘录或相簿可见 | mac-shortcuts, trackpad, family-sharing | 截图 |
| 04 | topics/mac/04-meetings-and-mactex.md | 会议预约、微信输入法语音输入与 MacTeX | 妈妈 | active | Mac 03 | 能用微信输入法完成两种语音输入场景，并用 TeXShop 编译中文 PDF | 日历出现会议；场景 A/B 测试成功；中文 PDF 编译成功 | meeting-scheduling, wechat-ime-voice, voice-focus-test, mactex | — |

## 专题：ai｜AI 入门与基础

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/ai/01-models-and-tools.md | 认识两层 AI，用自己的账户跑通 Codex | 共同 | active | 无 | 能分清界面与模型，用自己的账户跑通 Codex 并核对用量 | 收到测试回复；开放平台能看到这次用量 | ai-layers, deepseek-account, codex-setup, usage-check | 概念图 |
| 02 | topics/ai/02-harness-setup.md | 初始化 Harness，装输入法和本机插件 | 共同 | active | AI 01 | 能初始化 Harness、核对本机插件，并用 Config Sync 迁移配置 | Harness 登录成功；插件开关核对表；一次配置导出/导入 | harness-install, wechat-ime, plugin-inventory, config-migration | 截图 |
| 03 | topics/ai/03-effort-and-usage.md | 比较推理强度，读网页和本机日历 | 共同 | active | AI 02 | 能比较推理档位、核对用量，并只读网页和本机测试日程 | 两次用量记录；一次公开网页读取；一条只读本机日程 | effort-comparison, usage-reading, readonly-web, local-calendar-read | 截图 |
| 04 | topics/ai/04-vscode-copilot.md | 在 VS Code 里用 Copilot Chat 接 DeepSeek | 共同 | active | AI 01 | 能安装 VS Code 和 Copilot Chat，用 Custom Endpoint 接入 DeepSeek，发测试并核对模型、推理档位和用量 | 一个可用的 DeepSeek 模型；一次文本和图片测试；一次用量记录 | vscode-install, copilot-chat, custom-endpoint, byok-key, model-limits | — |

## 专题：word-to-latex｜把技术文档做成书

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/word-to-latex/01-project-goal.md | 说清 Word 转 LaTeX 的目标 | 爸爸 | active | 无 | 能写清原件、预期产出、内容保持要求和长期目标 | 一页项目说明 | project-input, latex-goal | — |
| 02 | topics/word-to-latex/02-compile-and-annotate.md | 编译中文 LaTeX，练习 PDF 批注 | 爸爸 | active | LaTeX 01 | 能在本机编译中文 PDF，做带位置批注、改源码、重编 | 带批注 PDF；重编成功 | xelatex-compile, pdf-annotation, template-discovery | 结果图 |
| 03 | topics/word-to-latex/03-template.md | 做可编译的中文技术书模板 | 爸爸 | active | LaTeX 02 | 能做出覆盖章节、图表、公式、TikZ、代码和索引的中文模板 | 可编译模板；预览 PDF | latex-book-structure, latex-template, tikz-code-index | 结果图 |
| 04 | topics/word-to-latex/04-project-layout.md | 分开模板来源、通用模板和项目 | 爸爸 | active | LaTeX 03 | 能分开模板来源、工作副本和第一份 Word | Technical-Publishing 目录；来源记录 | publishing-layout, file-provenance | 截图 |
| 05 | topics/word-to-latex/05-project-rules.md | 写项目入口、路线和内容规则 | 爸爸 | active | LaTeX 04 | 能写 AGENTS.md、ROADMAP.md 和 standards，并验证新会话读取 | 三份规则文件；新会话核对 | agents-md, roadmap, standards, harness-verification | 结果图 |
| 06 | topics/word-to-latex/06-convert-segment.md | 转换一小段 Word 并沉淀流程 | 爸爸 | followup | LaTeX 05 | 能把一小段 Word 忠实转成 LaTeX，编译、核对并沉淀 Skill | 编译通过；逐项核对；一份 Skill | word-segment-convert, latex-verification, skill-capture | 结果图 |

## 专题：cad｜和图纸对话

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/cad/01-install-and-inspect.md | 装好 CADCraft 和命令行，先看一张图 | 爸爸 | active | AI 02 | 能一次性安装 App/CLI、放好工作区规则，并用一句话让 Harness 读取和预览第一张图 | CLI 版本 0.20.1；AGENTS.md 被读到；info/texts 输出；PNG 预览 | cadcraft-install, cadcraft-info, cad-preview | 结果图 |
| 02 | topics/cad/02-read-a-drawing.md | 让 Harness 读懂图层、块和文字 | 爸爸 | active | CAD 01 | 能用自然语言让 Harness 读出图层、块、属性、文字和 handle，并让每条结论指回证据 | 阅读记录；3 个 handle 核对 | cad-layers, cad-blocks-attributes, cad-handles | — |
| 03 | topics/cad/03-edit-and-verify.md | 按 handle 改图，写副本并核对 | 爸爸 | active | CAD 02 | 能用三段自然语言完成「先计划、再执行、后核对」，只改副本并验证 | 修改副本；前后预览；校验记录 | cad-attedit, cad-save-verify, cad-roundtrip | — |
| 04 | topics/cad/04-batch-and-deliver.md | 批量梳理、跨图核对与交付 | 爸爸 | active | CAD 03 | 能用自然语言让 Harness 批量只读台账、列跨图疑点、选一张修改并交付 | 台账；疑点清单；交付目录 | cad-batch, cad-cross-check, cad-delivery | — |

## 专题：artcraft｜让 AI 帮你修照片

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/artcraft/01-install-and-first-photo.md | 装好 PhotoCraft，改第一张照片 | 妈妈 | active | AI 02 | 能让 Harness 下载、核对并装好 PhotoCraft 命令行，放好照片工作区规则，用一句话调亮一张照片 | 版本号；两行哈希一致；AGENTS.md 被读到；调亮的新照片，原图未变 | photocraft-install, photo-workspace, photo-brighten | 对照 |
| 02 | topics/artcraft/02-one-sentence-edits.md | 一句话改照片 | 妈妈 | active | 修照片 01 | 能用一句话让 AI 裁剪、加中文字、只缩不放，做出一张发微信的照片 | 800 × 800 正方形；中文字完整；发微信版本；自己的一张照片 | photo-crop, photo-caption, photo-wechat | 结果图 |
| 03 | topics/artcraft/03-batch-photos.md | 一组照片一起处理 | 妈妈 | active | 修照片 02 | 能让 AI 先只看再试一张，把一组 iPhone 照片转成 JPEG、去掉拍摄地点、只缩不放 | 张数一致；尺寸表；无拍摄地点；保存的批量做法 | photo-batch, heic-to-jpeg, location-scrub | — |

## 专题：image-generation｜把想法画出来

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/image-generation/01-provider-setup.md | 配置 Seedream 和 dsh-image-gen | 共同 | active | AI 02 | 能开通火山方舟、配置 dsh-image-gen 并生成一张测试图 | 测试连接；模型列表；一张测试图 | image-provider, ark-api-key, plugin-config, connection-test | — |
| 02 | topics/image-generation/02-generate-and-edit.md | 用虚构客厅练习生图和改图 | 共同 | active | 图片生成 01 | 能用虚构客厅练习生图、只改一处和软装方向对比 | 客厅图；局部改图；三套方向 | living-room, image-edit, soft-furnishing, shopping-check | 结果图 ×3 |

## 专题：version-control｜版本管理与协作

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/version-control/01-first-repository.md | 第一次把文件放进 GitHub 仓库 | 共同 | active | AI 02 | 能注册账号、建私有仓库，并完成 clone、commit、push | 私有仓库；提交记录；本机文件 | github-account, private-repo, clone-commit-push | 概念图 ×2 |

## 专题：trip-planning｜把一次出门安排明白

| 讲 | 文件 | 标题 | 受众 | 状态 | 前置 | 学完能做到 | 产出 / 验收 | 覆盖点 | 视觉 |
|---|---|---|---|---|---|---|---|---|---|
| 01 | topics/trip-planning/01-plan-the-shape.md | 你先开口，AI 给候选 | 共同 | active | AI 02 | 能写清 3 个人的条件和第一段 prompt，从 AI 的候选里选出午饭、晚饭和下午 | 条件卡；第一段 prompt；三个选择 | trip-intake, prompt-writing, candidate-choice | — |
| 02 | topics/trip-planning/02-verify-the-day.md | AI 排到小时，你核对和订位 | 共同 | active | 行程 01 | 能说回选择，分清估算与已核实，完成换乘核对、订位和买票 | 时间线；已核实/估算表；订位和门票 | itinerary-timeline, hop-check, booking-handoff | — |
| 03 | topics/trip-planning/03-make-it-a-page.md | AI 做成网页，你检查保存 | 共同 | active | 行程 02 | 能指定 zine 模板，检查 AI 交回的网页，保存网页、KML 和 ICS | zine 网页；KML；ICS；三条复盘 | theme-render, file-handoff, trip-retro | 结果图 ×2 |

## 待安排

- 配图阶段：按每行 `视觉` 列逐讲补图；第一轮试点已完成：图片生成第 2 讲（3 张效果图）和版本管理第 1 讲（2 张 Git 示意图）。
- 修照片 01–03：提示词已在实验目录用 PhotoCraft 命令行实跑，但还**未在 Harness 实测**；维护者走一遍第 1 讲后去掉这条，并可各补 1 张 Harness 对话的真实截图（安装报告、复述规则、批量结果表格）。
- 不把未制作的图写进学员课稿；图片构想先留在这里。
