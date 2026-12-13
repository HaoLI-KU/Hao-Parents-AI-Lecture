---
name: new-topic
when: 有了一个新的学习方向，需要一组新的讲次
skills: sync-indexes, write-lesson, write-ai-prompt, verify-links, prepare-image, translate-page, review-translation, privacy-check, build-and-check, visual-review, publish
---

# 新增专题

## 触发场景

爸爸或妈妈要开始学一件新的事（例如剪辑视频、整理菜谱），现有专题装不下。

## 准备材料

- 专题的目标：学完能做成什么，给谁（`dad`/`mom`/`both`），是否按需（`optional`），是否以用 AI 为主（`ai: practice`）。
- 拆好的 2–6 个小任务，每个是一讲。
- 可公开的示例素材。

## 步骤

1. **定 slug 和顺序**：英文小写短横线 slug；`order` 接在现有专题后面或插入到合适位置（插入时调整其他专题的 `order`）。规则见[内容规范](../guidelines/content.md#专题和讲次)。
2. **建专题文件**：`course/topics/<slug>/topic.md`，写 `title`、`subtitle`、`summary`、`order` 和可选字段；需要时写一段专题说明。
3. **加课程地图段**：用 `sync-indexes` 在 `course/curriculum.md` 加 `## 专题：<slug>｜<标题>` 和每讲一行计划。

   > **GATE｜专题大纲**
   > - 交给维护者看：专题标题、slug、受众、顺序、讲次拆分（每讲的小任务和产出）
   > - 维护者确认：专题大纲（可以改）；从 explore-new-tool 转来且课程计划已确认时，这一关已过
   > - 确认之前不做：写课稿

4. **逐讲写课稿**：每讲按 [new-lesson](new-lesson.md) 的第 2–6 步做。
5. **同步索引**：`sync-indexes` 更新 README「课程一览」新增一行和总计数、`course/skill-map.md`。
6. **英文版**：按 [translate](translate.md) 写 `topic.en.md` 和每讲的 `.en.md`；新术语加进术语表。
7. **检查和预览**：`privacy-check` → `build-and-check` → `visual-review`（首页专题卡、专题总览、新专题页、两条路径、搜索筛选、英文版）。
8. **发布**：`publish`。

## 完成标准

- 新专题出现在首页、专题总览、相关学习路径和搜索筛选里，中英文都有。
- `make check` 0 错误；README 计数正确。
- 新工具的专题：维护者或在 Harness 里运行的代理已在学员用的 AI 工具（Harness）里走过第 1 讲；还没走时，在 `course/curriculum.md` 的「待安排」写明哪几讲未在 Harness 实测。只有本人能做的步骤（产品只认本人点击的开关、批准改 Harness 配置）留给维护者。

## 变体

- 只先放一讲：照样建 `topic.md` 和地图段，其余讲次先留在地图里标 `draft`。
