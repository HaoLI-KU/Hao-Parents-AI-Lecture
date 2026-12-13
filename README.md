# 爸妈的 Mac 与 AI 课

**[打开公开课程网站](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/)** · [English version](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/en/) · [专题总览](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/topics/) · [爸爸的学习路径](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/dad/) · [妈妈的学习路径](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/mom/)

**8 个专题 / 31 讲** · Python + Markdown 静态站点 · 代码 MIT / 内容 CC BY 4.0

> A public family course on macOS, AI tools, Chinese LaTeX, CAD drawing review, image generation, version control and trip planning — a bilingual (Chinese/English) static site generated from Markdown. [Read it in English](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/en/).

## 这是什么

这是给爸爸妈妈做的家庭 AI 课，也是一份公开的课程网站。课程正文按**专题**维护在 `course/topics/<英文slug>/`，每讲是一份中文 Markdown，旁边一份英文版 `.en.md`；`site/build.py` 把它们生成中英文两套静态页面，发布在 GitHub Pages（英文在 `/en/`）。内容覆盖 Mac 基础、AI 工具、DeepSeek Harness 与 VS Code、中文 LaTeX、CAD 图纸（CADCraft）、图片生成、版本管理和行程规划。

## 怎么学

- 按专题和进度走；两条路径不必同步，共用的讲次只有一份内容。
- 在自己的电脑上动手；需要提示词时，照课页里的提示词块发给 AI。
- 做完亲手核对；卡住就描述眼前画面，让 AI 给一步。

详细做法见[怎么学：家庭训练模式](guidelines/teaching.md)。

## 课程一览

| 专题 | 讲什么 | 讲数 | 谁 |
|---|---|---|---|
| [把 Mac 用顺](course/topics/mac/topic.md) | Mac 基础与家庭协作 | 4 | 妈妈 |
| [AI 入门与基础](course/topics/ai/topic.md) | 从提问到 Harness 与 VS Code | 4 | 共同 |
| [把技术文档做成书](course/topics/word-to-latex/topic.md) | 从 Word 到可维护的中文 LaTeX（用 AI） | 6 | 爸爸 |
| [和图纸对话](course/topics/cad/topic.md) | 用 CADCraft 读懂、修改和核对工艺流程图（用 AI） | 4 | 爸爸 |
| [让 AI 帮你修图、做文档和剪片](course/topics/artcraft/topic.md) | 用 PhotoCraft 修照片、WordCraft/DeckCraft/GridCraft 办公、FilmCraft 剪短片（用 AI） | 7 | 妈妈 / 共同 |
| [把想法画出来](course/topics/image-generation/topic.md) | 图片生成与改图（用 AI，按需） | 2 | 共同 |
| [版本管理与协作](course/topics/version-control/topic.md) | 用 GitHub 管好文件和改动（按需） | 1 | 共同 |
| [把一次出门安排明白](course/topics/trip-planning/topic.md) | 用行程规划插件做一日行程（用 AI，按需） | 3 | 共同 |

学习路径：爸爸主路径 14 讲（AI 4 + LaTeX 6 + 图纸 4），妈妈主路径 15 讲（Mac 4 + AI 4 + 修图、文档和剪片 7）；算上生图 2 讲、版本管理 1 讲和行程规划 3 讲三个按需专题，两条路径分别显示 20 讲和 21 讲，按需专题两边都可以随时插入。

逐讲的顺序、前置、学完能做到、产出验收和覆盖点见[课程地图](course/curriculum.md)。可以从[第一个专题](course/topics/mac/topic.md)或[专题总览](https://haoli-ku.github.io/Hao-Parents-AI-Lecture/topics/)开始。

## 仓库结构

```text
.
├── course/        课程内容：专题和讲次（中英文）、拾趣、课程地图、长期技能地图、调研记录
├── assets/        课稿图片、练习示例、拾趣图片、全站插画
├── site/          构建器、界面文字、检查脚本、样式和脚本
├── docs/          生成的网站，GitHub Pages 从这里发布（不要手改）
├── guidelines/    维护规范：什么必须成立
├── skills/        维护技能：怎样做好一件事
├── workflows/     维护工作流：遇到某种情况按什么顺序做
├── AGENTS.md      协作工具入口（CLAUDE.md 指向它）
└── LICENSE / LICENSE-CONTENT.md / Makefile
```

详细地图和硬规则见 [AGENTS.md](AGENTS.md)。

## 快速开始

```sh
make setup      # 第一次：建 .venv 并安装依赖（Python 3 + Markdown）
make all        # 重建并检查链接、锚点、搜索、课程地图、英文版和维护文档
make serve      # 打开 http://localhost:8000 预览（英文版 /en/）
```

改完课稿或样式后运行 `make all`，0 错误后提交源文件和重建后的 `docs/`，推送到 `main`。具体怎么做，从 [工作流索引](workflows/README.md) 里找对应的情况，例如[新增一讲](workflows/new-lesson.md)、[加图片](workflows/add-images.md)、[更新英文版](workflows/translate.md)。

CAD 图纸专题使用外部 CADCraft App 和 CLI；课程默认由父亲用自然语言交代任务、Harness 执行命令，父亲负责核对。课程不把二进制放进仓库，安装步骤见课稿第 1 讲。

## 拾趣

课程之外的小作品、画和家里好玩的东西。第一件是[办公室白板上的画](course/gallery/whiteboard.md)：原画由**我的妻子赵诗雅博士**手绘，整理版线稿由 **ChatGPT** 生成；页面可以点击切换原图和线稿。

## 维护文档

- [维护规范](guidelines/README.md)：内容、网站、视觉、图片、隐私、调研、CAD、翻译；以及[怎么学](guidelines/teaching.md)。
- [技能](skills/README.md) 和 [工作流](workflows/README.md)：遇到新材料、新专题、新照片或反馈时怎么做。
- [课程地图](course/curriculum.md)、[长期技能地图](course/skill-map.md) 和[调研记录](course/research/README.md)（新工具为什么选这条路线）。
- [AGENTS.md](AGENTS.md)：协作工具的入口和硬规则。

## 许可

- **代码**（`site/` 等）：[MIT](LICENSE)。
- **课程文字（中英文）、原创插图和站点文案**：[CC BY 4.0](LICENSE-CONTENT.md)。转载或改编请署名并链接回本仓库。
- **第三方素材**（字体、行程插件示例、白板原图和 AI 生成图）：按各自条款，见 [LICENSE-CONTENT.md](LICENSE-CONTENT.md#第三方素材)。

建议署名：Hao Li，《爸妈的 Mac 与 AI 课》，<https://github.com/HaoLI-KU/Hao-Parents-AI-Lecture>，CC BY 4.0。
