---
title: 用 DeckCraft 做三页家庭小演示
audience: both
status: active
summary: 装好 DeckCraft App 和命令行，用一句话从零做出三页家庭演示（标题、三条要点、一张小表格），渲染成图片逐页核对，再用 PowerPoint 打开成品并导出 PDF。
---
这一讲把做演示交给 AI：你说清三页各讲什么，Harness 用 DeckCraft 的命令行把文件做出来，你只负责打开核对。前置是[一句话改照片](02-one-sentence-edits.md)（修照片 02）：那一讲你已经在会话里说清要什么、在「预览」里核对过结果，这一讲用同一套办法。

先认识几个名字：DeckCraft 是做演示的工具，作用类似 PowerPoint；`deckcraft-cli` 是没有窗口的 DeckCraft，Harness 用它做文件，你不用打开；`.deckcraft` 是它自己的格式，改起来不丢内容，留作底稿；`.pptx` 是拿去打开和发送的 PowerPoint 文件。两条规矩：**只在副本上改，不覆盖原件**；成品放 `~/Deck-Work/output/`。DeckCraft 的菜单是英文（目前没有简体中文界面），但幻灯片里的中文能正常显示；本讲不靠点菜单，App 只用来打开看结果。课稿里的命令块是「Harness 实际做了什么」的备查记录，不需要你输入。

### 1. 建演示工作区

打开 Harness，新开一个会话，发下面这段；它应该列出 `input`、`tools`、`output` 和 `AGENTS.md`。

```text
请在我的个人文件夹里建演示工作区 ~/Deck-Work/，里面建 input、tools、output 三个文件夹，再写一个简短的 AGENTS.md：只在副本上改、不覆盖原件；做好的演示和导出文件都放 output/，文件名带日期；每页 960 × 540 点（16:9），中文用系统中文字体；做完报告每个文件的完整路径，不上传任何文件。
只建文件夹和这一个 AGENTS.md，不要动其他文件。做完列出 ~/Deck-Work/ 里有什么，并把 AGENTS.md 念一遍。
```

### 2. 装 DeckCraft App 和命令行

**新开一个会话，工作区选 `~/Deck-Work`**，发：

```text
请帮我装 DeckCraft，App 和命令行都要（macOS，Apple 芯片）。
1. 从 https://github.com/storytold/deckcraft/releases/latest 用 curl 下载 macOS 的 DMG（deckcraft-<版本>-macos-universal.dmg）、命令行 zip（deckcraft-cli-<版本>-macos-universal.zip）和 SHA256SUMS.txt 到 ~/Downloads；已经下过就不再下。
2. 用 shasum -a 256 算 DMG 和 zip 的哈希，和 SHA256SUMS.txt 里对应两行逐字比较；不一致就停下来告诉我，不要继续。
3. 挂载 DMG，把 DeckCraft.app 拷进「应用程序」后卸载；解压 zip 到 ~/Deck-Work/tools/，保留许可文件；再建 ~/Deck-Work/tools/deckcraft 包装脚本，用 exec 调用解压出来的 deckcraft-cli、参数原样传过去，并加上可执行权限。
4. 运行 tools/deckcraft --version；只改 ~/Deck-Work/tools/、「应用程序」和 ~/Downloads 里这几个文件。做完告诉我：版本号、两个哈希是否完全一样、tools 里有什么、DeckCraft 是否在「应用程序」里。
```

亲手核对：两个哈希和 `SHA256SUMS.txt` 里对应行完全一样；版本号像 `deckcraft-cli 0.20.0`；`tools/` 里有 `deckcraft` 和解压出来的文件夹；「应用程序」里有 DeckCraft，第一次打开不会提示「已损坏」（App 已公证）。

App 的 DMG 约 124 MB，命令行 zip 约 96 MB，都从 GitHub 下载。国内下载慢或失败时，请家人在能顺利访问 GitHub 的地方把这三个文件下好，用微信电脑版发过来存到「下载」，再把上面这段原样发一次：它会跳过下载，照样核对哈希。

Harness 会运行类似下面的命令（备查，版本号以实际为准）：

```sh
cd ~/Downloads
curl -LO https://github.com/storytold/deckcraft/releases/download/v0.20.0/deckcraft-0.20.0-macos-universal.dmg -LO https://github.com/storytold/deckcraft/releases/download/v0.20.0/deckcraft-cli-0.20.0-macos-universal.zip -LO https://github.com/storytold/deckcraft/releases/download/v0.20.0/SHA256SUMS.txt
shasum -a 256 deckcraft-0.20.0-macos-universal.dmg deckcraft-cli-0.20.0-macos-universal.zip
hdiutil attach deckcraft-0.20.0-macos-universal.dmg && ditto "/Volumes/DeckCraft/DeckCraft.app" /Applications/DeckCraft.app && hdiutil detach "/Volumes/DeckCraft"
ditto -x -k deckcraft-cli-0.20.0-macos-universal.zip ~/Deck-Work/tools/
printf '#!/bin/sh\nexec "$HOME/Deck-Work/tools/deckcraft-cli-0.20.0-macos-universal/deckcraft-cli" "$@"\n' > ~/Deck-Work/tools/deckcraft
chmod +x ~/Deck-Work/tools/deckcraft && ~/Deck-Work/tools/deckcraft --version
```

### 3. 说清三页，让 AI 从零做出来

**新开一个会话，工作区选 `~/Deck-Work`**。先把三页内容说清楚：

```text
请用 DeckCraft 命令行的 run 从零做一个三页的家庭小演示，主题「春天的周末」（虚构示例），16:9，中文，第一页就是标题页，前面不要留空白页。
第 1 页标题「春天的周末」，下面一行小字「2026 年 3 月」。
第 2 页标题「我们去了哪里」，三条要点：中山公园看早樱、河边慢慢走、回家一起包饺子。
第 3 页标题「周末安排」，一张 4 行 2 列的小表格：时间 / 做什么；周六上午 / 中山公园；周六下午 / 在家休息；周日 / 包饺子。
先存成 output/2026-03-周末.deckcraft，再用 convert 导出 output/2026-03-周末.pptx，只写这两个文件；做完报告两个文件的路径和大小、每页标题、一共几页。
```

它应该报告 **3 页**，第一页是「春天的周末」。从零新建时 DeckCraft 会先放一张空白标题页；如果它没处理，提醒它「删掉多出来的空白页」。`.pptx` 大约二十多 KB，内容不同会有出入；页数和标题对得上才算做完。

### 4. 渲染成图片，逐页看中文

```text
请用 render 把 output/2026-03-周末.pptx 的每一页渲染成 PNG，放到 output/预览/，用 --scale 2；做完列出每张图的路径和像素尺寸，并在「预览」里打开第一张。
```

应该得到 3 张 **1920 × 1080** 的图片。在「预览」里逐页核对：中文完整，没有方框或缺字；标题没被正文或表格压住，文字没跑出页面；表格四行两列都在，格子里的字没挤在一起；字号在电脑上看得清。

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/04-deckcraft-slides.png"
       alt="DeckCraft 渲染出的三页中文演示，从上到下：标题页「春天的周末」、三条要点的「我们去了哪里」、带四行两列表格的「周末安排」"
       width="940" height="1598" loading="lazy">
  <figcaption>DeckCraft 实际渲染的三页：标题、三条要点和一张 4×2 表格都在，中文不缺字。内容为虚构示例。</figcaption>
</figure>看着不对就照实说，例如「第二页字太小」「表格太挤，行高一点」，让它把新版另存一份再渲染，别覆盖刚才那张。

### 5. 用 PowerPoint 打开核对，再导出 PDF

渲染图是 DeckCraft 自己画的，不等于 PowerPoint 里的样子。DeckCraft 还是 alpha，官方说功能面约 84%、能投入真实工作约 55%，PPTX 也只在自家做的演示上验证过，所以**一定要用 PowerPoint 打开一次**：在 `output/` 里双击 `.pptx`（没有 PowerPoint 就右键「打开方式」选 Keynote，或用浏览器登录网页版 PowerPoint），一页页看顺序对不对、中文有没有变成方框、表格线在不在、文字有没有跑出页面。版式和渲染图略有差别是正常的，**以 PowerPoint 里看到的为准**；有明显问题就回第 3、4 步让它改。

核对没问题，再说：

```text
请用 convert 把 output/2026-03-周末.pptx 导出成 output/2026-03-周末.pdf，不要动 pptx；做完告诉我路径和大小，并在「预览」里打开。
```

在「预览」里翻一遍 PDF，中文和版式都正常，就可以发微信给家人。想看看 `.deckcraft` 本身，可以双击用 DeckCraft App 打开；菜单是英文的，但内容正常显示。

### 6. DeckCraft 出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 下载很慢、失败或哈希不一致 | 请家人在国外下好三个文件发过来，放进「下载」，再发一次第 2 步的提示词；哈希不一致就删掉重下，不要跳过核对 |
| App 提示「无法打开」或「已损坏」 | 先确认 DMG 哈希一致；仍然不行就只对 DeckCraft.app 去掉隔离标记（`xattr -d com.apple.quarantine`），或先只用命令行做文件 |
| 渲染图里中文是方框或缺字 | 让它换成系统中文字体（例如 PingFang SC）重做这一页再渲染；不行就以 PowerPoint 里看到的为准 |
| PowerPoint 里版式错位、字跑出页面 | 说清哪一页哪个元素，让它改 `.deckcraft` 后重新导出；不要直接改 pptx |
| Harness 说找不到文件 | 先确认会话工作区是 `~/Deck-Work`，再让它列出 `output/` 里有什么 |

### 检查清单

- [ ] `~/Deck-Work/` 里有 `input`、`tools`、`output` 和 `AGENTS.md`，新会话能复述规则。
- [ ] 两个哈希完全一样，`tools/deckcraft --version` 显示版本号，「应用程序」里有 DeckCraft。
- [ ] `output/` 里有 `.deckcraft` 和 `.pptx`，正好 3 页，第一页是标题页。
- [ ] 渲染出 3 张 1920 × 1080 的图片，逐页看过中文和版式。
- [ ] 用 PowerPoint、Keynote 或网页版 PowerPoint 打开过，中文和表格都正常，PDF 也打开了，原件没被改。

上一讲：[让 AI 写一封信](03-wordcraft-letter.md) · 下一讲：[用 GridCraft 做一份家庭月度预算](05-gridcraft-budget.md)。备查：[DeckCraft 官网](https://getartcraft.com/apps/deckcraft) · [最新版本](https://github.com/storytold/deckcraft/releases/latest) · [GitHub 仓库](https://github.com/storytold/deckcraft)
