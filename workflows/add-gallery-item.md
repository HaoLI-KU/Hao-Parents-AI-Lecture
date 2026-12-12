---
name: add-gallery-item
when: 有一件课程之外的小作品、画或家里好玩的东西要放进「拾趣」
skills: privacy-check, prepare-image, translate-page, build-and-check, visual-review, publish
---

# 新增拾趣

## 触发场景

家里出现了值得分享的小作品，不属于任何专题。

## 准备材料

- 作品图片（原图，必要时还有整理版和裁切的小图）。
- 作者是谁、和我们的关系、时间、地点、媒介；**作者本人同意公开的范围**（姓名、单位、邮箱、原图）。

## 步骤

1. **先确认同意**：涉及真人姓名、单位、邮箱或原图时，先取得本人确认，并记下确认的范围（[隐私规范](../guidelines/privacy.md#真人信息与拾趣)）。没有确认就不继续。

   > **GATE｜本人同意**
   > - 交给维护者看：作者是谁、同意公开哪些（姓名、单位、邮箱、原图）、怎么确认的
   > - 维护者确认：这些信息已获本人同意，可以公开
   > - 确认之前不做：处理图片、写作品文件

2. **处理图片**：`prepare-image`，放到 `assets/gallery/`；AI 整理版写明生成工具。
3. **写作品文件**：`course/gallery/<slug>.md`，frontmatter 至少有 `title`、`date`、`summary`、`image`、`alt`、`credit`；有原图时加 `original_image`、`original_alt`，可选 `peek_image`、`image_credit`、`relation`、`affiliation`、`email`、`location`、`medium`。页面样式见[网站语言与视觉规范 · 拾趣](../guidelines/website-style.md#拾趣)。
4. **署名分开**：真人原作和 AI 整理版分别署名；补进 `LICENSE-CONTENT.md` 的第三方素材。
5. **英文版**：`translate-page` 写 `<slug>.en.md`。
6. **检查**：`privacy-check` → `build-and-check` → `visual-review`（拾趣首页、作品页、首页拾趣卡、切换按钮）。
7. **发布**：`publish`，提交说明写明已获本人确认。

## 完成标准

- 作品页中英文都能访问；署名正确；公开信息都在确认范围内。
