# 工作流

工作流是**遇到某种情况时的完整做法**：按顺序调用 [skills/](../skills/README.md) 里的技能，所有技能遵守 [guidelines/](../guidelines/README.md)。手头有新材料或新要求时，先在下表找到对应的工作流，从第一步开始做。

| 我手头有…… | 用这个工作流 |
|---|---|
| 想教一件新工具或新做法，但用什么、怎么装、怎么接 AI 还没定 | [explore-new-tool](explore-new-tool.md) |
| 一个新的学习方向，需要一组新讲次 | [new-topic](new-topic.md) |
| 已有专题里要加一讲 | [new-lesson](new-lesson.md) |
| 要改一讲的内容、标题、受众、状态、顺序，或改名、删除 | [revise-lesson](revise-lesson.md) |
| 新的照片、截图或示意图 | [add-images](add-images.md) |
| 网页上的批注、家人或读者的反馈 | [apply-feedback](apply-feedback.md) |
| 一件课程之外的小作品（拾趣） | [add-gallery-item](add-gallery-item.md) |
| 爸爸或妈妈学会了什么、卡在哪 | [record-progress](record-progress.md) |
| 要改网站样式、页面结构或构建器 | [change-site](change-site.md) |
| 中文改了、英文要跟上，或英文需要润色 | [translate](translate.md) |
| 定期体检：链接、工具版本、规则一致性 | [periodic-review](periodic-review.md) |
| 一条规则要改，或重复的做法值得沉淀成技能/工作流 | [improve-rules](improve-rules.md) |

## 写一个新工作流

1. 文件名用英文小写短横线，例如 `workflows/new-video.md`。
2. frontmatter 写 `name`、`when`（什么情况用）和 `skills`（按调用顺序列出用到的技能，逗号分隔）。
3. 正文固定几节：触发场景 · 准备材料 · 步骤（每步写调用哪个技能）· 完成标准 · 变体。
4. 在本表加一行；`make check` 校验 `skills` 里的技能都存在。
