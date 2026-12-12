---
name: periodic-review
when: 每月一次，或较大更新之前的体检
skills: verify-links, privacy-check, build-and-check, translate-page, visual-review
---

# 定期复查

## 触发场景

课程已经稳定运行一段时间；工具升级了（macOS、Harness、CADCraft、DeepSeek 等）；准备一轮大的改版。

## 步骤

1. **外部链接**：`verify-links` 逐讲复查；失效的替换，英文版用英文官方页面。
2. **调研记录**：逐条看 `course/research/` 里每份记录的「何时重查」；条件满足的按 [explore-new-tool](explore-new-tool.md) 的「重查已有路线」做。
3. **工具和版本**：核对课稿里写死的版本和界面（例如 CADCraft CLI 版本、macOS 版本号、DeepSeek 模型名和价格页）；变了就转 [revise-lesson](revise-lesson.md)。
4. **全部 Markdown 人工读一遍**：
   - 每个专题有 `topic.md` 和 `topic.en.md`，每讲 frontmatter 齐全、编号唯一；
   - `course/curriculum.md` 覆盖每个专题和每一讲，标题、受众、状态与课稿一致；
   - README「课程一览」与 `course/topics/` 一致；
   - `course/skill-map.md` 和两人的实际进度一致，妈妈的长期技能完整保留；
   - 规范之间没有互相矛盾或重复的规则（每条规则只在一个文件里）；
   - 技能和工作流仍然和规范一致，没有过时的步骤；
   - 没有 `course/lessons/`、`course/practices/` 或旧课稿残留。
5. **隐私**：对整个仓库跑一次 `privacy-check`（不只是最近的改动）；确认真实图纸、账号和家庭资料没有进入仓库。
6. **英文版**：`make check` 没有过期提醒；抽查每个专题一讲，看界面标签是否与当前英文系统一致。
7. **构建和预览**：`build-and-check` → `visual-review`。

## 完成标准

- 发现的问题都已处理，或写进课程地图「待安排」。
