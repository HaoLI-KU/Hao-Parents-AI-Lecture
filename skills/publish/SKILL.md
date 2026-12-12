---
name: publish
description: 提交源文件和重建后的 docs/，经确认后推送 main，并核对线上页面。Use when changes are built, checked and reviewed and are ready to go live.
---

# publish：提交和发布

## 用途

把一次完整的改动发布到 GitHub Pages。

## 必须遵守

- [网站结构 · 验收](../../guidelines/website.md#验收)。
- [隐私规范](../../guidelines/privacy.md)：推送前先跑 [privacy-check](../privacy-check/SKILL.md)。

## 步骤

1. 确认 [build-and-check](../build-and-check/SKILL.md) 已通过，需要时已做 [visual-review](../visual-review/SKILL.md)。
2. 一起暂存：课稿和英文版、专题文件、课程地图、README、技能地图、素材、样式/构建器、规范/技能/工作流，以及重建后的 `docs/`。
3. 跑 [privacy-check](../privacy-check/SKILL.md)。
4. 提交说明写清改了什么、为什么；涉及真人信息时写明已获本人确认。
5. **推送前先问维护者**：推送 `main` 会让改动公开。

   > **GATE｜推送**
   > - 交给维护者看：提交说明、改动的文件、隐私检查结果
   > - 维护者确认：可以推送 `main`
   > - 确认之前不做：`git push`

6. 等 1–2 分钟，打开线上首页、改到的课页和对应英文页，确认返回 200、内容是新的。

## 完成标准

- 线上页面已更新；源文件和 `docs/` 在同一个提交里。

## 不做

- 不只提交 `docs/` 或只提交源文件。
- 不强推、不改写已推送的历史。
