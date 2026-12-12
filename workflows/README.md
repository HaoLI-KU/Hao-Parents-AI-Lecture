# 工作流

工作流是**遇到某种情况时的完整做法**：按顺序调用 [skills/](../skills/README.md) 里的技能，所有技能遵守 [guidelines/](../guidelines/README.md)。手头有新材料或新要求时，先在下表找到对应的工作流，从第一步开始做。

| 我手头有…… | 用这个工作流 | GATE（停下等维护者确认） |
|---|---|---|
| 想教一件新工具或新做法，但用什么、怎么装、怎么接 AI 还没定 | [explore-new-tool](explore-new-tool.md) | 路线、课程计划、清理 |
| 一个新的学习方向，需要一组新讲次 | [new-topic](new-topic.md) | 专题大纲 |
| 已有专题里要加一讲 | [new-lesson](new-lesson.md) | 讲次计划 |
| 要改一讲的内容、标题、受众、状态、顺序，或改名、删除 | [revise-lesson](revise-lesson.md) | 改网址、删除 |
| 新的照片、截图或示意图 | [add-images](add-images.md) | 真实照片和截图 |
| 网页上的批注、家人或读者的反馈 | [apply-feedback](apply-feedback.md) | — |
| 一件课程之外的小作品（拾趣） | [add-gallery-item](add-gallery-item.md) | 本人同意 |
| 爸爸或妈妈学会了什么、卡在哪 | [record-progress](record-progress.md) | — |
| 要改网站样式、页面结构或构建器 | [change-site](change-site.md) | 改规范、看效果 |
| 中文改了、英文要跟上，或英文需要润色 | [translate](translate.md) | — |
| 定期体检：链接、工具版本、规则一致性 | [periodic-review](periodic-review.md) | 问题清单 |
| 一条规则要改，或重复的做法值得沉淀成技能/工作流 | [improve-rules](improve-rules.md) | 改规则 |

凡是以 `publish` 结尾的工作流，推送前还有 publish 技能里的「推送」GATE。

## 确认点（GATE）

GATE 是工作流里「做到这里必须停下，等维护者本人回复」的地方。它不是哪个工具的内置功能，而是本仓库的约定：任何协作工具读到 GATE 都要照做。写法固定，放在对应步骤下面，缩进 3 格：

```markdown
   > **GATE｜<名字>**
   > - 交给维护者看：<要摆出来的材料>
   > - 维护者确认：<要维护者决定的事>
   > - 确认之前不做：<在确认前禁止的动作>
```

含义：

1. 到 GATE 必须停下：把「交给维护者看」的内容摆出来，然后提问。只有维护者明确回复才继续；沉默、或者回答了别的问题，都不算确认。
2. 一次确认只管这一个 GATE、这一次；下次运行工作流要重新确认。
3. 维护者事先明确说「这次跳过某个 GATE」时可以跳过，交回时写明跳过了哪个。GATE 里写了「不用停」的条件时，按条件判断。
4. 技能里也可以有 GATE（例如 [publish](../skills/publish/SKILL.md) 的「推送」）；工作流调用这个技能时不再重复写。
5. 新增 GATE 时同步上表的 GATE 列；`make check` 校验每个 GATE 块的三行齐全，并且和上表一致。

什么时候值得放 GATE：公开、不可撤回或涉及别人信息的动作（推送、改网址、删除、真人信息、真实照片）；方向性决定，事后返工代价大（路线、专题大纲、讲次计划、改规则、上线前的视觉效果、复查后修什么）。小而可撤回的改动不放，靠最后的推送 GATE 兜底。

## 写一个新工作流

1. 文件名用英文小写短横线，例如 `workflows/new-video.md`。
2. frontmatter 写 `name`、`when`（什么情况用）和 `skills`（按调用顺序列出用到的技能，逗号分隔）。
3. 正文固定几节：触发场景 · 准备材料 · 步骤（每步写调用哪个技能；需要维护者拍板的地方放 GATE）· 完成标准 · 变体。
4. 在本表加一行（含 GATE 列）；`make check` 校验 `skills` 里的技能都存在。
