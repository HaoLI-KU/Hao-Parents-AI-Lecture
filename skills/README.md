# 技能

技能是**可复用的做法**：怎样做好一件事。每个技能一个文件夹，主文件是 `SKILL.md`，需要时可以放辅助脚本或模板。工作流按顺序调用技能（见 [workflows/](../workflows/README.md)）；技能必须遵守 [guidelines/](../guidelines/README.md)，只链接规范，不重复规范。

| 技能 | 做什么 | 遵守 | 被哪些工作流调用 |
|---|---|---|---|
| [research-tool](research-tool/SKILL.md) | 调研并动手试用一个新工具，写进调研记录 | research, privacy, cad | explore-new-tool |
| [decide-route](decide-route/SKILL.md) | 比较候选，定路线和课程计划草案，交维护者确认 | research, content, teaching | explore-new-tool |
| [write-lesson](write-lesson/SKILL.md) | 写或改一讲课稿 | content, website-style, teaching, privacy | new-topic, new-lesson, revise-lesson, apply-feedback |
| [write-ai-prompt](write-ai-prompt/SKILL.md) | 写可复制的提示词块 | content, privacy | new-lesson, revise-lesson |
| [sync-indexes](sync-indexes/SKILL.md) | 同步课程地图、README、技能地图 | content | new-topic, new-lesson, revise-lesson, add-images, record-progress |
| [prepare-image](prepare-image/SKILL.md) | 处理并放置一张图 | images, privacy | new-lesson, add-images, add-gallery-item |
| [privacy-check](privacy-check/SKILL.md) | 发布前隐私扫描 | privacy, cad | 所有发布前的工作流 |
| [verify-links](verify-links/SKILL.md) | 加入并核对官方链接 | content, translation | new-lesson, revise-lesson, periodic-review |
| [build-and-check](build-and-check/SKILL.md) | 重建并检查 | website | 全部 |
| [visual-review](visual-review/SKILL.md) | 本地预览检查 | website, website-style | new-topic, new-lesson, add-images, add-gallery-item, change-site, translate |
| [translate-page](translate-page/SKILL.md) | 写一页英文版 | translation, website-style, content | translate（以及所有内容工作流的翻译步骤） |
| [review-translation](review-translation/SKILL.md) | 独立审读英文版 | translation | translate |
| [publish](publish/SKILL.md) | 提交、确认后推送、核对线上 | website, privacy | 所有要上线的工作流 |

## 写一个新技能

1. 文件夹名用英文小写短横线，例如 `skills/compress-video/`。
2. `SKILL.md` 开头写 frontmatter：`name`（同文件夹名）和 `description`（中文说明 + 英文的使用场景，方便协作工具判断何时调用）。
3. 正文固定几节：用途 · 必须遵守（链接到规范的具体章节）· 输入 · 步骤 · 完成标准 · 不做。
4. 仓库特有的事实（路径、颜色、数量）写在规范里，技能只链接，这样技能可以搬到别的项目复用。
5. 在本表加一行，并在用到它的工作流里写上；`make check` 会校验工作流引用的技能都存在。
