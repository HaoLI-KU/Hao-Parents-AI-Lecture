---
name: new-lesson
when: 在已有专题里加一讲
skills: sync-indexes, write-lesson, write-ai-prompt, verify-links, prepare-image, translate-page, review-translation, privacy-check, build-and-check, visual-review, publish
---

# 新增一讲

## 触发场景

已有专题里要多学一件事，或把一讲拆成两讲。

## 准备材料

- 专题 slug、讲次编号（接在最后，或插入后重新编号）、英文短文件名。
- 小任务：输入、产出、成功标准；受众和状态。
- 需要的截图、示例文件、官方链接（先收集，后面逐个核对）。

## 步骤

1. **先写计划行**：`sync-indexes` 在 `course/curriculum.md` 加这一讲的一行（前置、学完能做到、产出/验收、覆盖点、视觉）。

   > **GATE｜讲次计划**
   > - 交给维护者看：这一讲的小任务、受众、产出和验收
   > - 维护者确认：讲次计划（可以改）；从 explore-new-tool 转来且课程计划已确认时，这一关已过
   > - 确认之前不做：写课稿

2. **写课稿**：`write-lesson` 建 `course/topics/<slug>/NN-slug.md`。
3. **写提示词**：需要 AI 完成任务的地方用 `write-ai-prompt`。
4. **核对链接**：`verify-links`。
5. **配图**（需要时）：`prepare-image`，每张图走一遍。
6. **同步索引**：`sync-indexes` 更新 README「课程一览」和路径讲数、`course/skill-map.md`；插入讲次时改前后讲的「上一讲/下一讲」文字链接。
7. **英文版**：`translate-page` 写 `NN-slug.en.md`，再 `review-translation`。
8. **检查**：`privacy-check` → `build-and-check` → `visual-review`（新课页、专题页、路径页、搜索这一讲的关键词、英文页）。
9. **发布**：`publish`。

## 完成标准

- 新课页中英文都能从专题页、路径页和搜索到达；上一讲/下一讲衔接正确。
- 课程地图、README、技能地图与课稿一致；`make check` 0 错误。

## 变体

- 插入到中间：后面的讲次重新编号就是改 URL，按 [revise-lesson](revise-lesson.md) 的「改名或重新编号」处理。
