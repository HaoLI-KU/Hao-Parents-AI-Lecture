---
name: sync-indexes
description: 课稿增删改后同步课程地图、README 课程一览、长期技能地图和专题文件。Use after adding, renaming, re-ordering, deleting or re-scoping a lesson or topic.
---

# sync-indexes：同步索引

## 用途

让课程地图、README、技能地图和课稿 frontmatter 说的是同一件事。

## 必须遵守

- [内容规范 · 课程地图](../../guidelines/content.md#课程地图) 和 [改内容时要同步的地方](../../guidelines/content.md#改内容时要同步的地方)。

## 步骤

1. **课程地图** `course/curriculum.md`：新讲先加计划行；改动时同步讲、文件、标题、受众、状态、前置、学完能做到、产出/验收、覆盖点、视觉。覆盖点用具体短标签。
2. **README「课程一览」**：专题行的讲数和受众；表格上方的「N 个专题 / M 讲」；下面学习路径一句里的各路径讲数。
3. **长期技能地图** `course/skill-map.md`：新讲对应的技能加到相应的人名下；删讲时删掉或改写对应技能。
4. **专题文件** `topic.md`：讲次范围或重点变了时更新 `summary`。
5. 英文版跟着改：交给 [translate-page](../translate-page/SKILL.md)。
6. 运行 `make check`，处理地图一致性错误；对重复覆盖点和相似标题的提醒逐条判断。

## 完成标准

- `make check` 没有课程地图或 README 计数错误。
- 技能地图里能找到这一讲对应的技能。

## 不做

- 不把正文、步骤或提示词复制进地图。
- 不因为提醒自动删课或合并课。
