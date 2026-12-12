---
name: revise-lesson
when: 修改已有一讲的内容或元数据，或改名、重新编号、删除
skills: write-lesson, write-ai-prompt, verify-links, sync-indexes, translate-page, review-translation, privacy-check, build-and-check, visual-review, publish
---

# 修改一讲

## 触发场景

内容过时、工具界面变了、步骤不顺、受众或状态变了、要调整顺序或删掉一讲。

## 准备材料

要改的课稿路径；改动原因（截图、反馈、新版本说明）。

## 步骤

1. **改正文**：`write-lesson`；改到提示词用 `write-ai-prompt`；改到链接用 `verify-links`。
2. **改元数据**（标题、受众、状态、验收）：课稿 frontmatter 和课程地图一起改，用 `sync-indexes`。
3. **改名或重新编号**（URL 会变，直接生效、不留旧路径）：

   > **GATE｜改网址**
   > - 交给维护者看：旧网址 → 新网址的对照表；站内要改的链接；外面可能已经存下的旧链接（例如发给家人的网址）
   > - 维护者确认：可以改名或重新编号
   > - 确认之前不做：`git mv` 和改链接
   - `git mv` 中文和英文两份文件；
   - 改课程地图的「讲」「文件」；
   - 全仓库搜旧文件名，改所有站内链接：`grep -rn "旧文件名" course README.md guidelines skills workflows`；
   - README 或技能地图提到的地方一起改。
4. **删除**：删中英文课稿、地图行；`sync-indexes` 更新 README 讲数和技能地图；改前后讲的衔接文字。

   > **GATE｜删除**
   > - 交给维护者看：要删的文件、会失效的网址、要改衔接的前后讲
   > - 维护者确认：可以删除
   > - 确认之前不做：删除任何文件

5. **英文版**：`translate-page` 更新 `.en.md`（`make check` 会提醒过期），再 `review-translation`。
6. **检查**：`privacy-check` → `build-and-check` → 改动较大时 `visual-review`。
7. **发布**：`publish`。

## 完成标准

- `make check` 0 错误、没有「英文版过期」提醒；站内没有指向旧路径的链接。
