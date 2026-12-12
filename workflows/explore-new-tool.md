---
name: explore-new-tool
when: 想教一件新工具或新做法，目标清楚但路线还没定
skills: research-tool, verify-links, decide-route, privacy-check, build-and-check, publish
---

# 探索新工具：调研 → 定路线 → 课程计划 → 写课

## 触发场景

维护者知道想做成什么（例如「给演示和爸妈的项目做高质量的矢量图和动画」），但还不确定用哪个工具、怎么装、怎么让 AI 调用。也可能只有一个工具名或一个网址作为线索。CAD 专题就是这样走过来的，见 [CAD 调研记录](../course/research/cad.md)。

## 准备材料

- 目标：做成什么，给谁。
- 约束：爸爸妈妈的 Mac 在国内、macOS 版本、预算、默认用自然语言交代任务等。
- 线索：维护者提到的工具、网址或别人推荐的做法。

## 步骤

1. **写简报**：建 `course/research/<slug>.md`，写好「目标」「约束」；在 `course/research/README.md` 加一行，状态「调研中」。规则见[调研与选路线规范](../guidelines/research.md)。
2. **案头调研**：`research-tool` 的第 2–3 步，列候选、查官方证据；外部链接用 `verify-links` 核对。
3. **动手试用**：`research-tool` 的第 4–5 步，在 `~/Tool-Lab/<slug>/` 安装并做出一个最小成品，需要时做一个小作品。
4. **定路线**：`decide-route` 第 1–3 步。**停下，等维护者确认路线。**
5. **课程计划**：`decide-route` 第 4–6 步，写专题归属、讲次拆分和重查条件。**停下，等维护者确认课程计划。**
6. **提交调研记录**：`privacy-check` → `build-and-check` → `publish`（推送前仍要征得同意）。调研记录不生成网页，但仓库公开。
7. **写课**：转 [new-topic](new-topic.md)（新专题或新的工具家族专题）或 [new-lesson](new-lesson.md)（并入已有专题）。课稿的「备查」可以链接官方来源；调研记录本身不链接进课稿。

## 完成标准

- 调研记录九节齐全，路线和课程计划都有维护者确认的日期。
- `course/research/README.md` 的状态已更新。
- 已转到写课的工作流，或明确记录为「不做」。

## 变体

- **重查已有路线**：工具出了大版本、换了授权或安装方式，或 [periodic-review](periodic-review.md) 发现某条记录的「何时重查」条件已满足。打开原记录，补充新证据和试用，再走第 4–5 步；路线变了就转 [revise-lesson](revise-lesson.md)。
- **结论是不教**：记录照样提交，状态「不做」，写清理由和重新考虑的条件。
- **只是维护者自己用**（例如做演示用的图）：目标写「维护者自己」，第 5 步的课程计划可以写「暂不成课」。
