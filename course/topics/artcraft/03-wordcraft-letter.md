---
title: 让 AI 写一封信
audience: both
status: active
summary: 照第 1 讲的办法装好 WordCraft 的 App 和命令行，建一个只改副本的文档工作区，让 AI 写一封给家人的信、把结尾加粗，导出 PDF，再用 Word 或 Pages 打开 docx 核对。
---
上一讲：[一句话改照片，还能在 App 里看着改](02-one-sentence-edits.md)是在照片副本上改；这一讲换成文字：装好 WordCraft，让 AI 写一封给家人的信，改一处、导出 PDF，最后用真正的 Word 打开核对。

WordCraft 是类似 Word 的文字处理 App（本课只用它打开成品看结果），`wordcraft-cli` 是没有窗口的版本，Harness 用它写、改、转文件；最后用 Word、Pages 或网页版 Word 打开 `.docx` 核对。课稿里的命令块是「Harness 实际做了什么」的备查记录，不需要你自己输入。WordCraft 还是早期版本，所以照旧**只在副本上改，原件不动**。

### 1. 建文档工作区

新开一个 Harness 会话，发这段：

```text
请建 ~/Doc-Work/，里面建 tools、originals、output 三个文件夹。
再写 ~/Doc-Work/AGENTS.md，只写五条：originals/ 只读、永远不覆盖；要改先复制到 output/，成品只放 output/；不覆盖旧文件，另存新名；不上传；做完报告路径并在 WordCraft 里打开。
只建这三个文件夹和这一个文件，做完把 AGENTS.md 念给我听。
```

### 2. 装 WordCraft 的 App 和命令行

**新开一个会话，工作区选 `~/Doc-Work`**，发这段：

```text
请帮我安装 WordCraft 的 App 和命令行，装最新版。
1. 在 https://github.com/storytold/wordcraft/releases/latest 用 curl 把 macOS 的 dmg、命令行 zip（名字都带 wordcraft 和 macos-universal）和 SHA256SUMS.txt 下到 ~/Downloads；已经在就跳过。
2. 用 shasum -a 256 核对这两个文件；和 SHA256SUMS.txt 不一致就停下来告诉我，不要装。
3. 打开 dmg，把 WordCraft.app 拷进「应用程序」再推出；命令行 zip 解压到 ~/Doc-Work/tools/，保留许可文件。
4. 建 ~/Doc-Work/tools/wordcraft 包装脚本，用 exec 调用解压出来的 wordcraft-cli，参数原样传过去，加可执行权限。
5. 运行 tools/wordcraft --version，再用 open -a WordCraft 打开一次 App。
只改 ~/Downloads 里的这三个文件、~/Doc-Work/tools/ 和「应用程序」里的 WordCraft.app。
做完告诉我版本号、两个文件的哈希是否都和 SHA256SUMS.txt 一致、App 能不能打开、tools 里有什么。
```

亲手核对：两个文件的哈希和 `SHA256SUMS.txt` 里对应行**完全一样**，都显示 `OK`；版本号是 `wordcraft-cli 0.21.0`（有更新版时数字更大）；「应用程序」里有 WordCraft，`tools/` 里有 `wordcraft` 和 `wordcraft-cli-…-macos-universal` 文件夹。

两个安装包加起来约 474 MB（App 352.9 MB、命令行 120.9 MB）。国内下载慢或失败时，请家人在国外下好这三个文件，用微信电脑版发过来存到「下载」，再发一次上面的提示词；它会跳过下载，照样核对哈希。App 已签名并公证，正常双击就能打开；以后装 DeckCraft、GridCraft 也是这套办法，只换名字。

### 3. 让 AI 写一封信，再改一处

```text
请帮我写一封给家人的信，用中文。
收信人：我的姐姐（练习时用这个称呼，换成你实际要写给的人）。
想说的话：天气冷了，问问她那边怎么样；告诉她我这边都好；约她元旦来家里吃饭。
长度 200 字以内，语气平常、温暖，不要「此致敬礼」这类客套话。最后一句单独一行，写成「等你们回来吃饭。」
请先写草稿 ~/Doc-Work/output/letter.md，再用 tools/wordcraft 转成 output/letter.docx。
只写这两个文件，不要动 originals/ 里的东西；做完告诉我路径和字数，并在 WordCraft 里打开 docx。
```

它在 WordCraft 里打开后，逐段核对：标题、正文分段都在；中文没有方框缺字；最后一句单独一行；字数在 200 以内。

看着满意后，只改一处：

```text
请只改一处：把 output/letter.docx 最后一句「等你们回来吃饭。」加粗，别的文字、标点和分段都不要动。
另存成 output/letter-bold.docx，不要覆盖 letter.docx；改完用 tools/wordcraft text 读一遍确认文字没变，再在 WordCraft 里打开给我看。
```

核对：最后一句明显变粗，其余和上一版一样；`output/` 里有两份 docx。

Harness 会运行类似下面的命令（备查，版本号以实际为准）：

```sh
cd ~/Doc-Work
tools/wordcraft convert output/letter.md output/letter.docx
tools/wordcraft run --file output/letter.docx --cmd 'select.text={"text":"等你们回来吃饭。"}' --cmd format.bold --save output/letter-bold.docx
```

### 4. 导出 PDF，再用真正的 Word 核对

```text
请把 output/letter-bold.docx 转成 output/letter-bold.pdf，用 --strict；有字画不出来就停下来告诉我，不要绕过。
转完在「预览」里打开 PDF，告诉我命令和结果。
```

在「预览」里看 PDF：一页装下、中文完整、加粗的那句也在。转换时如果提示标题字体被替换（例如 Cambria 换成 Times New Roman），那是正常的字体替代，不是缺字。

再用 Word、Pages 或网页版 Word 打开 `output/letter-bold.docx`，核对中文、分段和加粗。

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/03-wordcraft-letter.png"
       alt="WordCraft 导出的中文信件 PDF 页面：标题、称呼、两段正文和单独一行的结尾，结尾一句是粗体"
       width="1400" height="538" loading="lazy">
  <figcaption>WordCraft 实际导出的 PDF：中文完整，最后一句「等你们回来吃饭。」是粗体。信的内容是虚构示例。</figcaption>
</figure>**这一步不能省**：WordCraft 官方说 DOCX 保真约 60%，也没有拿大量真实文件验证过。显示得不一样时先记下来，别急着改；要发给别人就发 PDF，版式不会跑。家里没有 Word 或 Pages，就用网页版 Word（要登录微软账号），或请家人在他们的 Word 里打开念给你听。

### 5. WordCraft 出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 下载很慢、失败或哈希不一致 | 请家人下好 dmg、zip 和 `SHA256SUMS.txt` 发过来放进「下载」，再发一次第 2 步的提示词；哈希不一致就删掉重下，不要跳过 |
| App 或命令行提示无法打开 | App 确认在「应用程序」里并用 `open -a WordCraft` 再试；命令行只对 `wordcraft-cli` 去掉隔离标记，不要关系统安全设置 |
| PDF 有方框，或 `--strict` 报错 | 有字没画出来；把报错原文给 Harness，让它换字体重做，不要去掉 `--strict` |
| Harness 说找不到 `tools/wordcraft` | 先确认会话工作区是 `~/Doc-Work`，再让它列出 `tools/` 里有什么 |

### 6. 检查清单

- [ ] `~/Doc-Work/` 里有 `tools`、`originals`、`output`，`AGENTS.md` 的内容和我要求的一致。
- [ ] App 能打开；`tools/wordcraft --version` 显示 `0.21.0` 或更新的版本；两个包的哈希和 `SHA256SUMS.txt` 完全一致。
- [ ] `output/letter.docx` 中文完整；`letter-bold.docx` 只把最后一句加粗，其余没变，旧文件还在。
- [ ] `output/letter-bold.pdf` 一页装下、不缺字；用 Word 或 Pages 打开过 docx。

上一讲：[一句话改照片，还能在 App 里看着改](02-one-sentence-edits.md) · 下一讲：[用 DeckCraft 做三页家庭小演示](04-deckcraft-slides.md)。

备查：[WordCraft 最新版本](https://github.com/storytold/wordcraft/releases/latest) · [GitHub 仓库](https://github.com/storytold/wordcraft)
