---
name: prepare-image
description: 把照片、截图或示意图处理成可发布的课程图片：分类、遮挡、压缩、命名、放置和写 figure。Use when adding a screenshot, photo, diagram or AI-generated image to a lesson or the gallery.
---

# prepare-image：准备一张课程图片

## 用途

让每张图都有教学目的、没有隐私问题、大小合适，并按统一写法放进课稿。

## 必须遵守

- [图片规范](../../guidelines/images.md)：四类图片、数量、目录、命名、尺寸、写法、署名。
- [隐私规范](../../guidelines/privacy.md)：截图遮挡和真人信息。

## 输入

原始图片（放在仓库外或已忽略的工作目录）、目标课稿和步骤、这张图要说明什么。

## 步骤

1. **决定要不要配图**：这张图帮读者认出什么？没有明确用途就不配。确认这一讲和这一步没有超过数量上限。
2. **分类**：真实截图 / 概念图 / 结果图 / 对照图；AI 生成的图不当作真实界面或真实结果。
3. **遮挡**：用不透明色块盖住账号、姓名、通知、私人文件名等；按 [privacy-check](../privacy-check/SKILL.md) 再看一遍原尺寸图。
4. **缩放和压缩**（macOS 自带 `sips`）：
   ```sh
   sips -Z 1800 input.png --out output.png                 # 最长边 1800px
   sips -s format jpeg -s formatOptions 80 photo.png --out photo.jpg
   sips -g pixelWidth -g pixelHeight output.png             # 读出宽高写进 img
   ```
   确认单张小于 600KB。
5. **命名和放置**：`NN-短描述.扩展名`，放进规范表格里对应的目录。
6. **写进课稿**：`<figure>` + `<img>`（相对路径、非空 `alt`、`width`/`height`、非首屏 `loading="lazy"`）+ 一句 `figcaption`，AI 图在图注写明生成工具。
7. **同步**：课程地图「视觉」列改成实际类型和数量；新的 AI 或第三方图补到 `LICENSE-CONTENT.md`；英文版翻译 `alt` 和图注。

## 完成标准

- `make check` 没有图片错误；原尺寸下看不到个人信息；1280px 和 500px 下清楚可读。

## 不做

- 不新增 `images/` 目录；不把原始未遮挡的图提交进仓库。
