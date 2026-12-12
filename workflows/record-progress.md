---
name: record-progress
when: 爸爸或妈妈学会了一项、卡在某一步，或学习目标变了
skills: sync-indexes, write-lesson, translate-page, build-and-check, publish
---

# 记录学习进度

## 触发场景

上完一讲、练成一项技能、发现某一步对他们太难，或家里有了新的长期目标。

## 准备材料

- 谁、完成了什么、卡在哪一步（尽量具体到讲次和步骤）。

## 步骤

1. **更新技能地图** `course/skill-map.md`：勾掉已掌握的 `- [ ]`；新目标加到「长期项目需要的能力」或对应的人名下。
2. **调整讲次状态**：一讲已经可以正式使用就从 `followup`/`draft` 改为 `active`，反之亦然；用 `sync-indexes` 同步课程地图。
3. **卡住的步骤**：记下卡点，转 [revise-lesson](revise-lesson.md) 把步骤改得更小、更清楚；需要新内容时转 [new-lesson](new-lesson.md)。
4. **规划下一讲**：在课程地图里写下一讲的计划行或调整「前置」。
5. **检查和发布**：`build-and-check` → `publish`（只改了技能地图时不影响网页，也可以只提交源文件）。

## 完成标准

- 技能地图反映两人的真实进度；下一步要学什么在课程地图里看得到。
