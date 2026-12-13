---
title: 用 GridCraft 做一份家庭月度预算
audience: both
status: active
summary: 照修照片专题第 1 讲的安装套路装好 GridCraft 的 App 和命令行，让 AI 从空白表建一份 4 项的月度预算（预算、实际、差额公式、合计），用 cat、eval 和 check 核对数字，改一个实际支出看公式自己变，最后导出 PDF、CSV，并用 Excel 或 Numbers 打开核对。
---

修照片专题第 1 讲里装 PhotoCraft 的套路，这一讲照做一遍，换成表格工具 GridCraft。做完你会有一份 4 项的月度预算：每项有预算、实际和差额，合计行用公式算；改一个实际数字，差额和合计自己会变。先做完[一句话改照片](02-one-sentence-edits.md)（修照片 02）。GridCraft 做表格、读写 `.xlsx`，功能类似 Excel；`gridcraft-cli` 是它没有窗口的版本，Harness 用它建表、改表和算公式。成品用 Excel、网页版 Excel 或 Numbers 打开核对。命令块是「Harness 实际做了什么」的备查记录，不需要你输入；项目和金额都是虚构的。

### 1. 建表格工作区

新开一个 Harness 会话，发：

```text
请在我的个人文件夹里建表格工作区 ~/Sheet-Work/，里面建 tools/ 和 output/。
再写 ~/Sheet-Work/AGENTS.md，四条规则：只在副本上改、原件不覆盖；成品只放 output/；改完用 check 查公式并报告；做完报告路径并打开 output/。
只建这两个文件夹和这一个文件。做完列出 ~/Sheet-Work/ 里有什么，把 AGENTS.md 念一遍。
```

核对：`output/` 放成品，`tools/` 放命令行，四条规则和你发的一样。

### 2. 装 GridCraft 的 App 和命令行

**新开会话，工作区选 `~/Sheet-Work`**，发：

```text
请照第 1 讲装 PhotoCraft 的办法装 GridCraft：
1. 在 https://github.com/storytold/gridcraft/releases/latest 找最新版，用 curl 把 macOS Universal 的 DMG（约 104.5 MB）、命令行 zip（约 21 MB，文件名像 gridcraft-cli-0.20.0-macos-universal.zip）和 SHA256SUMS.txt 下到 ~/Downloads；已有就不再下。
2. 用 shasum -a 256 核对 DMG 和 zip，和 SHA256SUMS.txt 对应行比较；不一致就停下。然后挂载 DMG，把 GridCraft.app 拷进「应用程序」，再卸载。
3. 把 zip 解压到 tools/（保留许可文件），建包装脚本 tools/gridcraft：用 exec 调解压出来的 gridcraft-cli，参数原样传过去，加可执行权限。
4. 运行 tools/gridcraft --version；CLI 被 macOS 拦住时只对它去掉隔离标记，App 已公证，不要动它。
只改 tools/ 和 ~/Downloads 里的这几个文件。做完报告版本号、两行哈希是否一样、App 在不在「应用程序」、tools 里有什么。
```

核对：DMG 和 zip 的哈希都和 `SHA256SUMS.txt` 里对应的行一样；版本是 `gridcraft-cli 0.20.0`（更新版本数字更大）；`tools/` 里有 `gridcraft` 和带版本号的文件夹。DMG 约 104.5 MB、CLI 约 21 MB，都从 GitHub 下载；国内慢或失败时，请家人在国外下好这三个文件发过来，放进「下载」，再发一次上面这段。

### 3. 从空白表建预算，让它念数字

```text
请新建一份月度预算表，存成 output/家庭预算-2026-12.xlsx：A 列项目、B 列预算、C 列实际、D 列差额。
4 项：买菜 1200/1180、交通 300/320、娱乐 200/150、水电 400/410；D 列用公式「预算-实际」。
第 1 行标题「家庭预算（虚构）」，第 2 行表头；第 7 行合计，B7、C7、D7 分别用 SUM 算上面四行。
存好后用 cat 把 A1:D7 念给我，再用 eval 分别算 D4、B7、C7、D7，把结果念给我；不要改文件。
```

预期合计 2100 / 2060 / 40；交通 −20、水电 −10 是负数，表示超支。它应该说 D4 是 −20、B7 是 2100、C7 是 2060、D7 是 40。自己挑一项算：交通 300 − 320 = −20。

### 4. 改一个实际数字，公式自己会变

```text
请把 output/家庭预算-2026-12.xlsx 里买菜的实际支出 1180 改成 1250，另存为 output/家庭预算-2026-12-改后.xlsx，不要覆盖原文件。
再用 check 检查新文件，用 cat 把 A1:D7 念给我。
```

预期：买菜差额 −50，预算合计 2100、实际合计 2130、差额合计 −30；`check` 报 7 个公式全部匹配、`round trip: all equal`。

Harness 实际运行的命令（备查，不需要你输入）：

```sh
~/Sheet-Work/tools/gridcraft run --in output/家庭预算-2026-12.xlsx --cmd 'cell.set={"cell":"C3","input":1250}' --out output/家庭预算-2026-12-改后.xlsx --print A1:D7
~/Sheet-Work/tools/gridcraft check output/家庭预算-2026-12-改后.xlsx
~/Sheet-Work/tools/gridcraft cat output/家庭预算-2026-12-改后.xlsx --range A1:D7
```

核对：`output/` 里两个文件都在；原来的 `家庭预算-2026-12.xlsx` 还是 1180。

### 5. 导出 PDF、CSV，用 Excel 或 Numbers 打开

```text
请用改后的表导出 PDF（只导出当前这张表）和 CSV（用显示值）到 output/，做完打开 output/。
```

- PDF 用「预览」看中文完整、表格没被裁掉；CSV 用 Numbers 打开，四行数字和合计都对；
- `家庭预算-2026-12-改后.xlsx` 用 Excel、网页版 Excel 或 Numbers 打开：中文正常，点 D3 公式栏是 `=B3-C3`，预算合计 2100、实际 2130、差额 −30。

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/05-gridcraft-budget.png"
       alt="GridCraft 导出的中文预算 PDF：项目、预算、实际、差额四列，四行数据加合计行，合计为 2100、2130、−30"
       width="1359" height="810" loading="lazy">
  <figcaption>GridCraft 实际导出的预算 PDF：四行数据、差额公式和改后的合计都在。数字和项目都是虚构示例。</figcaption>
</figure>

GridCraft 官方在 Windows 上用 18 个公开合成样例加 7 个功能场景试过：保存出的 25 个文件里 24 个能直接打开、没有修复提示，但没有大规模真实语料，所以成品一定要在真正的 Excel 里打开一次。`check` 比对值、公式、数字格式、合并、表和图表，不比对字体和填充色，别期待样式完全保真。App 界面只有约 12% 是简体中文，本讲不靠界面操作。

### 6. GridCraft 出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 下载慢或失败 | 请家人在国外下好 DMG、zip 和 `SHA256SUMS.txt` 发来，放进「下载」，再发一次第 2 步 |
| 哈希不一致 | 文件没下完整，删掉重下；不要跳过核对 |
| App 或命令行打不开 | 确认是从 Release 下载、App 已拷进「应用程序」；CLI 被拦只对 `gridcraft-cli` 去隔离 |
| Excel 打开时提示修复 | 把提示原文发给 AI，保留原文件，另存一份再改 |
| 中文缺字或变成方框 | 让 AI 确认写入的是中文，换系统字体 PingFang SC 重做，再在 Excel 里看 |
| 公式没跟着变 | 让 AI 用 `eval` 算一次；`check` 报 mismatch 就修公式，不要手填数字 |
| AI 说找不到文件 | 确认会话工作区是 `~/Sheet-Work`，让它列出 `output/` |

### 检查清单

- [ ] `~/Sheet-Work/` 里有 `tools/`、`output/` 和四条的 `AGENTS.md`。
- [ ] 哈希一致，`tools/gridcraft --version` 显示 0.20.0。
- [ ] 预算 4 项，合计 2100 / 2060 / 40，差额负数表示超支。
- [ ] 改后预算合计 2100、实际 2130、差额 −30，`check` 7 个公式全匹配、往返无差异。
- [ ] PDF、CSV 导出成功，在「预览」和 Numbers 里看过；用 Excel 或网页版 Excel 打开过 xlsx，中文、公式、合计都对。

上一讲：[用 DeckCraft 做三页家庭小演示](04-deckcraft-slides.md) · 下一讲：[把手机视频剪成初版](06-filmcraft-first-cut.md)。前置是[一句话改照片](02-one-sentence-edits.md)（修照片 02）；安装套路见[装好 PhotoCraft](01-install-and-first-photo.md)。备查：[GridCraft 官网](https://getartcraft.com/apps/gridcraft) · [最新版本](https://github.com/storytold/gridcraft/releases/latest) · [GitHub 仓库](https://github.com/storytold/gridcraft)
