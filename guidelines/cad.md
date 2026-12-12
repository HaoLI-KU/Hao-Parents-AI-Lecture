# CAD 规范

爸爸的「和图纸对话」专题的固定规则。课稿在 `course/topics/cad/`，素材在 `assets/topics/cad/examples/`。

## 工具

- 使用外部 **CADCraft App + cadcraft-cli**，在文件层读取、修改和校验 DWG/DXF。仓库不提交二进制；从零安装 App 和 CLI 的步骤写在 CAD 专题第 1 讲。
- 课稿里固定的 CLI 版本（当前 0.20.1）在 `course/curriculum.md` 的验收里记录；版本变化时按 [periodic-review](../workflows/periodic-review.md) 复核安装讲。
- **禁止 GUI 自动化，包括向 AutoCAD 键入命令。** AutoCAD 只作为人工目视核对的备选。

## 工作方式

- 默认自然语言：父亲用自然语言交代任务，Harness 执行 `info`、`run --cmd`（`drawing.inspect`/`texts`/`attedit`/`properties.set`/`move`/`erase`）、`convert` 和 `saveas`；课稿里的命令块是备查和手动兜底。一批修改和最后的 `saveas` 写在同一次 `run` 的多个 `--cmd` 里（按命令行顺序执行）；分开的 `run` 不保证保留未保存的修改。
- 工作区 `~/CAD-Work/` 必须放 `AGENTS.md`，课程模板是 `assets/topics/cad/examples/CAD-Work-AGENTS.md`（安装讲第 4 步）。模板固定：原件只读、先计划后执行、保真门槛（`roundtrip`）、只写副本和报告要求。改模板时同步安装讲。

## 素材

- 公开示例只有虚构的 `assets/topics/cad/examples/sample-pfd.dxf`、它的预览图和工作区规则模板。
- 真实图纸和相关记录的隐私规则见[隐私规范 · CAD](privacy.md#cad)。
