---
name: translate
when: 中文内容新增或修改后，英文版要跟上；或英文版需要润色
skills: translate-page, review-translation, build-and-check, visual-review, publish
---

# 翻译和更新英文版

## 触发场景

- `make check` 提醒「英文版过期」或报错「缺少英文版」；
- 新增了专题、讲次或拾趣；
- 英文读者反馈某处看不懂。

## 准备材料

需要处理的文件清单：`make check` 的输出，或 `git diff --stat course/` 里改过的中文文件。

## 步骤

1. **逐个翻译或更新**：`translate-page`。更新时先看中文的改动（`git diff` 或 `git log -p`），只改受影响的段落，然后通读整页。
2. **新术语进术语表**：在 [中译英规范](../guidelines/translation.md#术语表) 补上，并检查其他英文页是否要统一。
3. **独立审读**：`review-translation`，最好由没写这份译稿的人或新开的代理来做；先只读英文。
4. **写入指纹**：每个改过的英文文件运行 `make stamp FILE=<英文文件>`。
5. **检查和预览**：`build-and-check`（没有缺失或过期提醒）→ `visual-review` 英文页和语言切换。
6. **发布**：`publish`。

## 完成标准

- 没有「缺少英文版」或「英文版过期」；英文页只读英文就能照着做。

## 变体

- 一次翻译很多页：按专题分组，并行翻译，最后统一过一遍术语表，再分专题审读。
