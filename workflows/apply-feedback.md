---
name: apply-feedback
when: 收到网页批注、家人或读者对页面的反馈
skills: write-lesson, sync-indexes, translate-page, review-translation, build-and-check, visual-review, publish
---

# 处理网页反馈

## 触发场景

在网页上做了批注，或家人说「这一步看不懂」「按钮不叫这个了」。

## 准备材料

- 批注或反馈原文，以及它对应的页面。做网页批注时，从右侧 Files 面板直接打开对应的课页文件（例如 `docs/topics/mac/01-new-mac.html`）；批注按文件保存，改完发送给 Agent。
- 页面 → 源文件的对应：`docs/topics/<slug>/<stem>.html` ↔ `course/topics/<slug>/<stem>.md`；`docs/en/...` ↔ 同名 `.en.md`；专题页 ↔ `topic.md`；拾趣 ↔ `course/gallery/<item>.md`；首页、路径页和界面文字 ↔ `site/build.py` / `site/i18n.py`。

## 步骤

1. **定位源文件**：按上面的对应关系找到 Markdown；**不要改 `docs/`**。
2. **分类**：内容问题（步骤、措辞、界面名称）→ 改课稿；界面或样式问题 → 转 [change-site](change-site.md)；翻译问题 → 只改 `.en.md`。
3. **修改**：`write-lesson`；涉及标题、受众、状态时用 `sync-indexes`。
4. **英文版跟上**：中文改了就 `translate-page` 更新英文。
5. **检查**：`build-and-check`；必要时 `visual-review` 确认批注指出的位置已经改好。
6. **发布**：`publish`。

## 完成标准

- 每条反馈都有处理结果：已改、转到其他工作流、或说明为什么不改。
