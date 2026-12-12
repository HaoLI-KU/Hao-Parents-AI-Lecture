# 课程仓库协作说明

本仓库直接承载爸爸妈妈的公开 HTML 教程网站：中文是主站，英文版在 `/en/` 逐页对应。根据两人的实际进度维护各自的学习路径。学员页以 `course/topics/` 的 Markdown 为内容源，`docs/` 由构建器生成。

## 三层维护知识

| 层 | 目录 | 作用 |
|---|---|---|
| 规范 | [`guidelines/`](guidelines/README.md) | 什么必须成立；每条规则只写在一个文件里 |
| 技能 | [`skills/`](skills/README.md) | 怎样做好一件事；遵守规范、只链接不重复 |
| 工作流 | [`workflows/`](workflows/README.md) | 遇到某种情况按什么顺序做；串起技能 |

**开始任何任务前**：先在 [workflows/README.md](workflows/README.md) 找到对应的工作流，按它的步骤调用技能；遇到 **GATE** 必须停下，把材料交给维护者，等本人明确回复再继续；每个技能列出它必须遵守的规范章节。没有合适的工作流时，按 [improve-rules](workflows/improve-rules.md) 补一个。规则冲突时以 `guidelines/` 为准，并修正冲突。

## 仓库地图

```text
.
├── README.md                  # 公开简介、课程一览、快速开始、许可
├── AGENTS.md / CLAUDE.md      # 协作工具入口（本文件）
├── LICENSE                    # 代码 MIT
├── LICENSE-CONTENT.md         # 内容 CC BY 4.0 + 第三方素材
├── Makefile                   # setup / build / check / serve / stamp / clean
├── guidelines/                # 规范，不发布
│   ├── content.md             # 专题、讲次、课稿写法、提示词、课程地图、同步、URL
│   ├── teaching.md            # 怎么学：家庭训练模式
│   ├── website.md             # 站点结构、两种语言、搜索、验收
│   ├── website-style.md       # 语言写法、视觉、组件、可达性、打印
│   ├── images.md              # 四类图片、目录命名、写法、署名
│   ├── privacy.md             # 公开与私有边界、真人确认
│   ├── research.md            # 新工具先调研、试用、定路线
│   ├── cad.md                 # CADCraft 工作流
│   └── translation.md         # 中译英原则和术语表
├── skills/<name>/SKILL.md     # 技能
├── workflows/<name>.md        # 工作流
├── course/
│   ├── topics/<slug>/         # topic.md + NN-slug.md，各有 .en.md
│   ├── gallery/               # 拾趣（中英文）
│   ├── research/              # 调研记录（只写中文，不生成网页）
│   ├── curriculum.md          # 课程地图（计划索引）
│   └── skill-map.md           # 长期技能地图（两人的进度和目标）
├── assets/                    # topics/<slug>/、gallery/、site/
├── site/                      # build.py、i18n.py、check_site.py、stamp_translation.py、样式和脚本
└── docs/                      # 生成物，GitHub Pages 从这里发布
```

## 硬规则

每条都有归属的规范文件，细节以那里为准。

1. **`docs/` 是生成物，不要手改**；改完任何源文件运行 `make all`，0 错误才算完成（[website](guidelines/website.md)）。
2. **内容只按专题组织**：`course/topics/<slug>/`，不重建 `course/lessons/` 等平级目录；新增或修改讲次时同步课程地图、README「课程一览」、`course/skill-map.md` 和英文版（[content](guidelines/content.md#改内容时要同步的地方)）。
3. **中英文逐页对应**：专题、讲次和拾趣的每份中文源文件都有 `.en.md`，英文给英文读者写，不逐字直译；中文改了就更新英文并 `make stamp`（[translation](guidelines/translation.md)）。
4. **公开仓库，只放可公开的教学资料**：真实家庭媒体、账号、密钥、真实 CAD 图纸留在本机；公开真人信息前必须获得本人确认（[privacy](guidelines/privacy.md)）。
5. **图片**按四类图片和数量规则；AI 图不得冒充真实界面或结果；不新增 `images/` 目录（[images](guidelines/images.md)）。
6. **提示词**写清任务、材料或工具、操作范围、预期结果和亲手核对方法（[content](guidelines/content.md#提示词)）。
7. **URL 变更直接生效**，不保留旧路径、别名或重定向页（[content](guidelines/content.md#url)）。
8. **CAD 禁止 GUI 自动化，包括向 AutoCAD 键入命令**；用 CADCraft App + cadcraft-cli 在文件层工作（[cad](guidelines/cad.md)）。
9. 保留课稿里的快捷键写法（如 `⌘C`）和课页的本节步骤、上一讲/下一讲导航。
10. 推送 `main` 会公开发布：推送前先跑隐私检查，并先征得维护者同意（[publish](skills/publish/SKILL.md)）。
11. **新工具先调研再写课**：路线没定时按 [explore-new-tool](workflows/explore-new-tool.md) 调研、试用；路线和课程计划都由维护者确认后才写课稿（[research](guidelines/research.md)）。

## 常用命令

| 命令 | 用途 |
|---|---|
| `make setup` | 第一次使用：建 `.venv` 并安装依赖 |
| `make all` | 重建并检查（有 `.venv` 时自动使用） |
| `make build` / `make check` | 只重建 / 只检查 |
| `make serve` | 本地预览 `http://localhost:8000`（英文 `/en/`） |
| `make stamp FILE=<x.en.md>` | 更新英文版后写入中文指纹；不带 FILE 时处理所有 `pending` |
| `make clean` | 清理 `.DS_Store` 和 `__pycache__` |
