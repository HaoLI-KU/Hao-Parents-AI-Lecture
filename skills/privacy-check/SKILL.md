---
name: privacy-check
description: 提交或发布前扫描改动里的个人信息、账号、密钥、真实图纸和未确认的真人信息。Use before committing or publishing, and when adding screenshots, photos or gallery items.
---

# privacy-check：发布前隐私检查

## 用途

确保公开仓库和网站里只有可以公开的东西。

## 必须遵守

- [隐私规范](../../guidelines/privacy.md)；涉及 CAD 时加 [CAD 规范](../../guidelines/cad.md)。

## 步骤

1. 列出本次改动：`git status --short` 和 `git diff --cached --stat`（还没暂存就看 `git diff --stat`）。
2. 扫文本（只扫源文件：`docs/` 由源文件生成，扫它只会重复命中，还会被压缩的搜索索引淹没）：
   ```sh
   git diff --cached -- . ':!docs' | grep -nE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}|sk-[A-Za-z0-9]{16,}|api[_-]?key|password|token|\b1[3-9][0-9]{9}\b|/Users/[A-Za-z]'
   ```
   命中的每一条都要说得出为什么可以公开（例如已确认的页脚作者邮箱、拾趣页邮箱）。`/Users/<名字>` 是本机路径，课稿里改写成 `~/…`。
3. 看图片：新增或改动的每张图在原尺寸下逐张看，找账号、头像、通知、姓名、门牌、快递单、私人文件名。
   照片还要查元数据：`mdimport <文件>` 后 `mdls -name kMDItemLatitude <文件>`，压缩包先解开再查。有拍摄地点就先去掉；只有课程写明是虚构定位的练习素材可以保留。
4. 查 CAD：没有 `~/CAD-Work/` 里的真实图纸、图号、位号或修改记录；公开示例只有虚构的「糖浆配制」图纸。
5. 查真人信息：新出现的真人姓名、单位、邮箱或原图，确认本人已同意，并在提交说明里写明。
6. 查二进制：没有提交 CADCraft 等外部工具的二进制，也没有大体积的私人素材。

## 完成标准

- 每一处命中都有明确的公开理由，或已经删除/遮挡。

## 不做

- 不把敏感内容「先提交再删」：一旦推送就可能被缓存。
