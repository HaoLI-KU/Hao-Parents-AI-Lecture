---
name: decide-route
description: 根据调研证据比较候选，写出推荐路线、放弃的方案、重查条件和课程计划草案，交维护者确认。Use after research-tool, when the evidence is in and a route and lesson plan need the maintainer's decision.
---

# decide-route：定路线和课程计划

## 用途

把调研结果变成一个能拍板的选择：推荐哪条路线、为什么、不选的为什么、将来什么情况下要重查，以及大致怎么拆成课。

## 必须遵守

- [调研与选路线规范](../../guidelines/research.md)：调研记录的固定几节和两个检查点。
- [内容规范 · 专题和讲次](../../guidelines/content.md#专题和讲次)：专题归属、工具家族规则。
- [怎么学](../../guidelines/teaching.md)：讲次按「一次一小步、亲手核对」拆。

## 输入

- 填好「目标」「约束」「候选」「证据」「试用」的调研记录 `course/research/<slug>.md`。

## 步骤

1. **对照约束比较**：逐个候选看是否满足每条硬约束；不满足的直接放弃，写进「放弃的方案和理由」，并写什么条件下值得重新考虑。
2. **推荐一条路线**：按[推荐路线](../../guidelines/research.md#推荐路线)的要求，先写「名词」，再在剩下的候选里选一条写进「决定」：一句话理由，加上它的主要风险和低门槛的替代办法（例如国内下载慢时的备用方式）。路线里需要 Harness 新能力、还没实测的一环，标「未在 Harness 实测」并放到后面的讲次。
3. **第一个检查点**：过 [explore-new-tool](../../workflows/explore-new-tool.md) 的「路线」GATE。把路线写成两三个可以直接选的方案（推荐的放第一个，各写一句代价）请维护者选；有修改意见就照改记录；确认后在「决定」写上确认日期。
4. **课程计划草案**：写进「课程计划草案」：
   - 专题归属：新专题、并入已有专题，还是工具家族专题里的一讲；
   - 讲次拆分：每讲一个小任务、产出和亲手核对的方法；
   - 受众、前置讲次和预计要用的图片类型。
5. **第二个检查点**：过 explore-new-tool 的「课程计划」GATE。确认后把 `course/research/README.md` 的状态改为「已定」，然后转 [new-topic](../../workflows/new-topic.md) 或 [new-lesson](../../workflows/new-lesson.md)。
6. **何时重查**：写具体的触发条件（新大版本、授权或安装方式变化、官方接口变化、国内实测结果），供 [periodic-review](../../workflows/periodic-review.md) 使用。

## 完成标准

- 「决定」「放弃的方案和理由」「课程计划草案」「何时重查」都写好，并有维护者的两次确认。

## 不做

- 没有确认就写课稿或改课程地图。
- 不删除放弃的方案；记录保留下来，下次重查时有依据。
