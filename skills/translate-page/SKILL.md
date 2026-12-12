---
name: translate-page
description: 把一份中文课稿、专题页或拾趣页写成对应的英文版 .en.md。Use when translating a Chinese page to English, updating a stale English page, or adding the English side of new content.
---

# translate-page：写一页英文版

## 用途

为一份中文源文件写出或更新旁边的 `.en.md`，让不懂中文的读者也能照着做。

## 必须遵守

- [中译英规范](../../guidelines/translation.md)：全部原则、文件格式和术语表。
- [网站语言与视觉规范 · 语言与写法](../../guidelines/website-style.md#语言与写法)：British English、快捷键写法、提示词块。
- [内容规范](../../guidelines/content.md)：课稿结构、提示词要素、图片 `figure` 写法。

## 输入

- 中文源文件路径，例如 `course/topics/mac/01-new-mac.md`。
- 已有的英文文件（更新时），以及 `git diff` 里中文的改动。

## 步骤

1. 通读整份中文，先弄清每一步要读者做什么、产出是什么、怎样核对。
2. 查术语表；表里有的词按表写。遇到新的重复术语，定一个译法并加到术语表。
3. 按中文结构逐段写英文：frontmatter 只写规范列出的字段；`###` 步骤数量和顺序与中文一致；表格、清单、提示词块、`<figure>` 保留结构，`alt` 和图注译成英文；相对链接和素材路径不变，跨讲链接仍指向中文 `.md` 文件名（构建器会转换）。
4. 界面标签逐个对照英文 macOS / 应用的实际文字；官方链接换成英文版地址（规则见规范第 9 条）。
5. 提示词块重写为可直接粘贴的英文提示词；产出必须是中文时，在提示词里写明。
6. 自己从头朗读一遍英文：哪一句读起来像翻译，就重写那一句。
7. 运行 `make stamp FILE=<英文文件>` 写入 `zh_hash`。

## 完成标准

- 英文文件存在，frontmatter 字段齐全，`zh_hash` 与当前中文一致。
- 步骤数一致；没有遗漏的段落、表格行、清单项或提示词。
- 不出现中文，除非是读者真正会看到或输入的中文，并且旁边有英文解释。

## 不做

- 不改中文源文件；发现中文有误，记下来交给维护者先改中文。
- 不改 `audience`、`status`、图片路径等只在中文里维护的字段。
- 不手写 `zh_hash`。
