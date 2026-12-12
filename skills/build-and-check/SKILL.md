---
name: build-and-check
description: 重建网站并运行检查，区分必须修的错误和由人判断的提醒。Use after any change to course content, assets, guidelines, skills, workflows or site code.
---

# build-and-check：重建并检查

## 用途

确认生成的网站完整、链接和索引一致，再进入预览或发布。

## 必须遵守

- [网站结构 · 验收](../../guidelines/website.md#验收)。
- 不手改 `docs/`；所有改动从源文件重建。

## 步骤

1. 第一次使用时：`make setup`（建 `.venv` 并安装 `site/requirements.txt`）。
2. 运行 `make all`（等于 `make build && make check`）。
3. **错误**（「错误：…」，检查失败）必须修完：死链、缺锚点、搜索没覆盖、课程地图不一致、README 计数不对、缺英文版、图片缺 `alt`/`figcaption`、规范/技能/工作流里的坏链接等。
4. **提醒**（「提醒：…」）逐条判断：重复覆盖点、相似标题/摘要、重复步骤标题由人决定是否合并；「英文版过期」交给 [translate-page](../translate-page/SKILL.md)。
5. 修完后再跑一次 `make all`，直到 0 错误。
6. 看一眼 `git status --short docs/`：生成物的变化应当能由本次源文件改动解释。

## 完成标准

- `make check` 输出「检查通过。」；剩下的提醒都已判断过。

## 不做

- 不为了让检查通过而删掉检查本身；规则变了先改规范，再改检查。
