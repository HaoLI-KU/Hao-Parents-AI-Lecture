# 维护规范

给备课、维护仓库和发布网站的人和协作工具看，不发布到课程网站。

仓库的维护知识分三层：

| 层 | 目录 | 回答什么 |
|---|---|---|
| 规范 | `guidelines/`（本目录） | 什么必须成立：规则、格式、边界 |
| 技能 | [`skills/`](../skills/README.md) | 怎样做好一件事：可复用的步骤，引用规范，不重复规范 |
| 工作流 | [`workflows/`](../workflows/README.md) | 遇到某种情况按什么顺序做：串起多个技能 |

每条规则只写在一个文件里；其他地方只链接。改规则时改它所在的那一个文件，再按 [improve-rules](../workflows/improve-rules.md) 同步索引。

## 哪个文件管什么

| 文件 | 管什么 |
|---|---|
| [content.md](content.md) | 专题和讲次、frontmatter、课稿写法、提示词要素、课程地图字段、要同步的索引、URL |
| [teaching.md](teaching.md) | 怎么学：家庭训练模式 |
| [website.md](website.md) | 站点结构、页面、两种语言、搜索、素材复制、嵌入式浏览器、验收 |
| [website-style.md](website-style.md) | 语言写法、视觉、设计变量、字体、布局、组件、拾趣页、可达性、打印 |
| [images.md](images.md) | 四类图片、数量、目录和命名、尺寸、figure 写法、署名 |
| [privacy.md](privacy.md) | 公开与私有边界、截图遮挡、真人信息和拾趣的确认、本地工作文件 |
| [research.md](research.md) | 什么时候先调研、证据要求、动手试用、调研记录格式、谁来拍板 |
| [cad.md](cad.md) | CADCraft 工作流、禁止 GUI 自动化、工作区模板 |
| [translation.md](translation.md) | 中译英原则、英文文件格式、术语表 |

课程计划文件不在这里：课程地图是 [`course/curriculum.md`](../course/curriculum.md)，长期技能地图是 [`course/skill-map.md`](../course/skill-map.md)，调研记录在 [`course/research/`](../course/research/README.md)。

本目录里的路径都相对仓库根目录：课程内容在 `course/topics/`，构建器在 `site/`，生成物在 `docs/`。
