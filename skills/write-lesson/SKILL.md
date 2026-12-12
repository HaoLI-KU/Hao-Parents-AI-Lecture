---
name: write-lesson
description: 写或修改一讲课稿（frontmatter、介绍段、### 步骤、清单、表格、链接）。Use when drafting a new lesson, rewriting lesson content, or editing a topic.md.
---

# write-lesson：写一讲课稿

## 用途

把一个明确的小任务写成可以照着做的一讲：读者知道要准备什么、按哪几步做、做完怎么确认。

## 必须遵守

- [内容规范](../../guidelines/content.md)：frontmatter、课稿结构、外部链接、要同步的地方。
- [网站语言与视觉规范 · 语言与写法](../../guidelines/website-style.md#语言与写法)。
- [怎么学](../../guidelines/teaching.md)：一次一小步、自己动手、亲手核对。
- [隐私规范](../../guidelines/privacy.md)；涉及 CAD 时加 [CAD 规范](../../guidelines/cad.md)。

## 输入

- 专题 slug、讲次编号和文件名、受众、状态。
- 这一讲的小任务：输入、产出、成功标准。
- 课程地图里这一讲的计划行（新讲先由 `sync-indexes` 加好）。

## 步骤

1. 写 frontmatter：`title`、`audience`、`status`、`summary`，与课程地图一致。
2. 写介绍段：这一讲做成什么、需要准备什么。
3. 写 `### 1. …` 起的步骤：每步一个动作和一个可见结果；简单操作用短编号列表。
4. 需要 AI 完成具体任务的地方，用 [write-ai-prompt](../write-ai-prompt/SKILL.md) 写提示词块。
5. 需要外部入口的地方，用 [verify-links](../verify-links/SKILL.md) 加官方直达链接；工具或版本未确认时写明现场验证条件和替代流程。
6. 提示词的预期结果和练习素材按[内容规范 · 一讲怎么写](../../guidelines/content.md#一讲怎么写)：先在实验目录里照课稿实跑一遍，把真实结果写进课稿。
7. 需要图时，用 [prepare-image](../prepare-image/SKILL.md)。
8. 结尾写 `### 检查清单` 或 `### 收尾`，列出可勾选的验收项。
9. 链接前后讲次（相对 `.md` 链接），检查和上一讲、下一讲是否衔接。

## 完成标准

- 只读这一讲就能做完任务，并知道怎样确认成功。
- frontmatter 与课程地图一致；没有未制作的图片构想写在课稿里。

## 不做

- 不复制其他讲的长段内容；需要时链接过去。
- 不写固定课表、地点或平台安排。
