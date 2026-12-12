---
name: add-images
when: 手头有新的照片、截图或示意图要放进课稿
skills: prepare-image, privacy-check, sync-indexes, translate-page, build-and-check, visual-review, publish
---

# 加图片

## 触发场景

上课时截了图、拍了结果、画了示意图，或课程地图「视觉」列里计划的图做好了。

## 准备材料

- 原始图片放在仓库外或已忽略的工作目录（例如 `dsh-image-gen/`），不要直接放进 `assets/`。
- 每张图要放进哪一讲、哪一步，想说明什么。

## 步骤

1. **逐张处理**：`prepare-image`（分类、遮挡、压缩、命名、放置、写 `figure`）。
2. **隐私复查**：`privacy-check`，原尺寸逐张看。

   > **GATE｜真实照片和截图**
   > - 交给维护者看：遮挡后的原尺寸图，逐张；只有 AI 图、示意图时这一关不用停
   > - 维护者确认：这些图可以公开
   > - 确认之前不做：同步索引和发布

3. **同步**：`sync-indexes` 把课程地图「视觉」改成实际类型和数量；AI 或第三方图补进 `LICENSE-CONTENT.md`。
4. **英文版**：在对应 `.en.md` 里加同一个 `figure`，`alt` 和图注译成英文（`translate-page`）。
5. **检查**：`build-and-check` → `visual-review`（1280px、500px、打印）。
6. **发布**：`publish`。

## 完成标准

- 每讲不超过 3 张图、每步不超过 1 张；`make check` 没有图片错误；看不到个人信息。

## 变体

- 只是替换一张更新的截图：保持文件名不变，覆盖文件，重新核对 `width`/`height`。
