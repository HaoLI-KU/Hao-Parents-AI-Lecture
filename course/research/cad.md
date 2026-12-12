# 调研记录：CAD 工艺流程图（和图纸对话）

事后补写的第一份调研记录，作为[调研与选路线规范](../../guidelines/research.md)的示例。依据是维护者的讲述、当时的提交（`1df7eff` 2026-11-17、`308e02e` 和 `4627045` 2026-11-23）和现有课稿；当时没有单独记下的理由，标「事后整理」。

## 目标

爸爸用 AI 读懂、精确修改并核对已有的 CAD 工艺流程图（DWG），最后形成可复用的核对规则。受众：爸爸。对应专题：[和图纸对话](../topics/cad/topic.md)。

## 约束

- 爸爸的 Mac 在国内；真实图纸只留在本机 `~/CAD-Work/`，不进仓库。
- 修改必须精确、可复核：原件只读，每次修改有前后对照和报告。
- 不做 GUI 自动化，包括向 AutoCAD 键入命令（见 [CAD 规范](../../guidelines/cad.md)）。
- 默认爸爸用自然语言交代任务，Harness 执行命令。

## 候选

| 候选 | 版本 | 来源 |
|---|---|---|
| A. 让 AI 操作 AutoCAD 界面（键入命令、点击） | — | — |
| B. AutoCAD 另存 DXF + 课程自写的 Python 工具箱（基于 ezdxf） | 课程工具箱，ezdxf ≥1.4 | 提交 `1df7eff` |
| C. CADCraft App + cadcraft-cli（ArtCraft 的开源 CAD） | 0.20.1（课稿固定版本） | [GitHub](https://github.com/storytold/cadcraft) · [官网](https://getartcraft.com/apps/cadcraft) |

维护者的路径：一开始脑子里只有 AutoCAD；在网上查到现在有很多专业软件的开源重写版本，逐步找到 ArtCraft 这一系列工具，再换到其中的 CADCraft。

## 证据

候选 C（2026-12-12 补查）：

| 项 | 结果 |
|---|---|
| 来源 | 官方 GitHub 仓库和 Release 页面；CLI 文档 `docs/cli.md`，MCP 文档 `docs/mcp.md` |
| 版本和日期 | 课稿固定 0.20.1；2026-12-12 查到最新版 v0.21.0（2026-11-28 发布） |
| 授权和费用 | Apache-2.0，免费，不需要账号 |
| 系统 | macOS 11 或更新；`macos-universal` 安装包，Apple 芯片和 Intel 都能用 |
| 自动化 | cadcraft-cli 在文件层读写 DWG/DXF：`info`、`texts`、`drawing.inspect`、`roundtrip` 保真检查、`attedit`、`properties.set`、`move`、`erase`、`saveas`；也有 MCP，课程暂不依赖 |
| 在中国能不能装 | 安装包和 CLI 在 GitHub Release 下载，附 `SHA256SUMS.txt`；国内下载速度和可用性：未确认，待国内实测 |
| 中文 | 预览里中文可能缺字，可用 `CADCRAFT_FONTALT`/`CADCRAFT_FONTFALLBACK` 设置字体回退 |
| 产出 | 标准 DWG/DXF（可回到 AutoCAD 打开）、PNG 预览、JSON 报告 |

候选 B 的工具箱有 `cad.py`、`cad_edit.py`、`cad_inventory.py`、`make_review_sheet.py` 等脚本，由课程自己维护。

## 试用

- 2026-11-17 前后：候选 B 跑通 DWG → DXF → 清单 → 计划式修改 → 审图页，做成 6 讲（提交 `1df7eff`）。
- 2026-11-23：候选 C 跑通 roundtrip 保真检查和按 handle 修改；用虚构的糖浆配制流程图 `assets/topics/cad/examples/sample-pfd.dxf` 做示例（提交 `308e02e`）。

## 决定

选 C：CADCraft App + cadcraft-cli，Harness 按工作区规则 `~/CAD-Work/AGENTS.md` 执行命令，爸爸用自然语言交代任务并亲手核对。维护者确认：2026-11-23。

理由（事后整理）：直接读写 DWG/DXF，不用每张图先在 AutoCAD 另存；自带保真检查；工具由上游维护，课程不必维护自己的脚本；开源免费。

## 放弃的方案和理由

- **A. GUI 自动化**：不可复核，容易误操作原件；作为硬规则禁止。不重新考虑。
- **B. AutoCAD + 自写工具箱**（事后整理）：每张图多一步 DXF 转换，工具箱要课程自己维护和测试。若 CADCraft 停止维护或读不了某类图纸，可以重新考虑。

## 课程计划草案

已成课：[和图纸对话](../topics/cad/topic.md) 4 讲，安装和预览 → 读图 → 按 handle 改图并核对 → 批量和交付。CADCraft 是爸爸的工作任务，所以单独成专题，不并入以后的 Craft 工具家族专题（见[内容规范 · 专题和讲次](../../guidelines/content.md#专题和讲次)）。

## 何时重查

- CADCraft 出新版本，CLI 子命令、参数或保存行为变了。**已触发**：v0.21.0 已发布，课稿还写 0.20.1，下次按 [revise-lesson](../../workflows/revise-lesson.md) 核对。
- 官方文档写明多次 `run` 之间是否保留未保存的修改（现在课稿要求同一次 `run` 内修改并 `saveas`）。
- MCP 稳定到可以替代 CLI 命令块时。
- 爸爸在国内安装或下载遇到问题时。
