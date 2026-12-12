---
title: 装好 PhotoCraft，改第一张照片
audience: mom
status: active
summary: 让 Harness 一次性下载、核对并装好 PhotoCraft 命令行，放好照片工作区规则，然后用一句话把一张偏暗的练习照片调亮，在「预览」里对比改前改后。
---
这一讲做成两件事：让 Harness 把修图工具装好，再用一句话把第一张照片调亮。只有这一讲要装东西，最好请家人在旁边；以后改照片都只是和 Harness 说话。

先认识几个名字：

| 名字 | 是什么 |
|---|---|
| ArtCraft | 一组免费、开源创作工具的总称，PhotoCraft 是其中之一 |
| PhotoCraft | 修图工具，功能类似 Photoshop |
| `photocraft-cli` | 没有窗口的 PhotoCraft。Harness 用它改照片，你不需要打开它 |
| 预览 | Mac 自带的看图应用，用来看改好的照片 |

课稿里的命令块是「Harness 实际做了什么」的备查记录，不需要你自己输入。PhotoCraft 还是早期版本，所以我们**只改照片副本，原图永远不动**。

### 1. 建照片工作区

打开 Harness，新开一个会话，把下面这段发给它：

```text
请在我的个人文件夹里建一个照片工作区 ~/Photo-Work/，里面建 tools、originals、output 三个文件夹，再在 tools 里建 recipes 文件夹。
只建文件夹，不要动其他文件。做完列出 ~/Photo-Work/ 里有什么。
```

它应该列出这几个文件夹：

| 文件夹 | 放什么 |
|---|---|
| `originals/` | 放进来要改的照片，只读，不覆盖 |
| `output/` | 改好的照片 |
| `tools/` | PhotoCraft 命令行 |
| `tools/recipes/` | 一组照片的批量做法（第 3 讲用） |

### 2. 让 Harness 装好 PhotoCraft 命令行

**新开一个 Harness 会话，工作区选 `~/Photo-Work`**，发这段：

```text
请帮我安装 PhotoCraft 的命令行版本 photocraft-cli，不要装 PhotoCraft App。
1. 在 https://github.com/storytold/photocraft/releases/latest 找到最新版本，用 curl 把 macOS 命令行包（文件名像 photocraft-cli-<版本>-macos-universal.zip）和 SHA256SUMS.txt 下载到 ~/Downloads。如果这两个文件已经在 ~/Downloads 里，就不要再下载。
2. 用 shasum -a 256 算 zip 的哈希，和 SHA256SUMS.txt 里对应那一行比较；不一致就停下来告诉我，不要继续。
3. 解压到 ~/Photo-Work/tools/，保留里面的许可文件。
4. 建一个包装脚本 ~/Photo-Work/tools/photocraft：用 exec 调用刚解压出来的 photocraft-cli，参数原样传过去；加上可执行权限。
5. 运行 tools/photocraft --version。如果 macOS 说无法打开或已损坏，只对这一个 photocraft-cli 文件去掉隔离标记（xattr -d com.apple.quarantine），再试一次。
只改 ~/Photo-Work/tools/ 和 ~/Downloads 里的这两个文件，不要改别的地方。
做完告诉我：版本号、两行哈希是否完全一样、tools 里有哪些文件。
```

亲手核对：

- 它报告的两行哈希**完全一样**；
- 版本号像 `photocraft-cli 0.24.6 (3d66f4ef4, 2026-12-10)`，有更新的版本时数字会更大；
- `tools/` 里有 `photocraft` 和一个 `photocraft-cli-…-macos-universal` 文件夹。

命令行包约 143 MB，要从 GitHub 下载。国内下载很慢或失败时，请家人在能顺利访问 GitHub 的地方下好 zip 和 `SHA256SUMS.txt`，用微信电脑版发过来，存到「下载」；然后把上面这段原样再发一次，它会跳过下载，照样核对哈希。

Harness 会运行类似下面的命令（备查，版本号以实际为准）：

```sh
cd ~/Downloads
curl -LO https://github.com/storytold/photocraft/releases/download/v0.24.6/photocraft-cli-0.24.6-macos-universal.zip
curl -LO https://github.com/storytold/photocraft/releases/download/v0.24.6/SHA256SUMS.txt
shasum -a 256 photocraft-cli-0.24.6-macos-universal.zip
grep photocraft-cli-0.24.6-macos-universal.zip SHA256SUMS.txt
ditto -x -k photocraft-cli-0.24.6-macos-universal.zip ~/Photo-Work/tools/
cat > ~/Photo-Work/tools/photocraft <<'SH'
#!/bin/sh
exec "$HOME/Photo-Work/tools/photocraft-cli-0.24.6-macos-universal/photocraft-cli" "$@"
SH
chmod +x ~/Photo-Work/tools/photocraft
~/Photo-Work/tools/photocraft --version
```

### 3. 放好工作区规则

点这个链接下载课程模板：[Photo-Work-AGENTS.md](../../../assets/topics/artcraft/examples/Photo-Work-AGENTS.md)，它会出现在「下载」里。然后在同一个会话里说：

```text
请把 ~/Downloads/Photo-Work-AGENTS.md 复制到 ~/Photo-Work/AGENTS.md。只复制这一个文件。
```

这份规则写着：`originals/` 只读，改好的照片只放 `output/`，缩小只缩不放，存照片时去掉拍摄地点，做完在「预览」里打开给你看，不上传照片。

然后**再新开一个会话，工作区选 `~/Photo-Work`**，发：

```text
请先读当前工作区的 AGENTS.md，用自己的话告诉我：哪个文件夹不能动、改好的照片放哪里、缩小照片有什么规矩、做完要给我看什么。
然后运行 tools/photocraft --version。不要修改任何文件。
```

它复述的内容应该和上面那段一致。如果它说没有找到 AGENTS.md，先确认这个会话的工作区是 `~/Photo-Work`，再试一次。

### 4. 放进第一张练习照片

下载课程的练习照片：[practice-living-room.jpg](../../../assets/topics/artcraft/examples/practice-living-room.jpg)。这是一张故意调暗的客厅图（原图由 AI 生成，不是真实照片），宽 1200、高 800 像素。

在 Harness 里说：

```text
请把 ~/Downloads/practice-living-room.jpg 复制到 originals/（复制，不是移动），然后告诉我它的宽和高。
```

它应该报告 **1200 × 800**。

### 5. 一句话把它调亮

```text
请把 originals/practice-living-room.jpg 调亮一点，颜色自然一点，存成 JPEG 放到 output/。
按 AGENTS.md 的规则做。做完告诉我新文件在哪、做了什么，然后在「预览」里把原图和新照片一起打开。
```

「预览」会打开两张照片。亲手核对：

1. 新照片明显比原图亮，颜色没有发黄、发灰；
2. 新照片在 `output/` 里，文件名里有「调亮」之类的说明；
3. 原图还是暗的：Harness 只读了它，没有改。

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/01-before-after.jpg"
       alt="两张同一个客厅的照片并排：左边偏暗，右边更亮，墙面和沙发的颜色更清楚"
       width="1816" height="600" loading="lazy">
  <figcaption>左边是练习照片，右边是 PhotoCraft 命令行调亮后的实际结果（亮度 +45、对比度 +10、自然饱和度 +10）。练习照片由 AI 生成的客厅图调暗而来。</figcaption>
</figure>

### 6. 不满意就直接说

看着不对，就把你看到的说出来，例如：

- 「还是有点暗，再亮一点。」
- 「太亮了，窗外都发白了，退回去一点。」
- 「颜色有点黄，自然一点。」

它会再做一张新照片，不会覆盖刚才那张，你可以在「预览」里对比哪张更好。改照片不需要懂「亮度」「对比度」这些词，说你眼睛看到的就行。

### 7. 安装出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 下载很慢或失败 | 请家人下好 zip 和 `SHA256SUMS.txt` 发过来，放进「下载」，再发一次第 2 步的提示词 |
| 哈希不一致 | 文件没下完整或下错了；删掉重新下载，不要跳过核对 |
| 提示「无法打开」或「已损坏」 | 让 Harness 只对 `photocraft-cli` 去掉隔离标记，见第 2 步第 5 条 |
| Harness 说找不到 `tools/photocraft` | 先确认会话的工作区是 `~/Photo-Work`，再让它报告 `tools/` 里有什么 |
| Harness 没按规则做（例如改了原图、没打开「预览」） | 新开会话、工作区选 `~/Photo-Work`，先让它复述 AGENTS.md 再做 |

### 检查清单

- [ ] `~/Photo-Work/` 里有 `tools`、`originals`、`output` 三个文件夹。
- [ ] 两行哈希完全一样；`tools/photocraft --version` 能显示版本号。
- [ ] `~/Photo-Work/AGENTS.md` 已放好，新会话能复述规则。
- [ ] 练习照片在 `originals/` 里，尺寸是 1200 × 800。
- [ ] 我只说了一句话，就在「预览」里看到了调亮前后的两张照片。
- [ ] 原图没有变。

下一讲：[一句话改照片](02-one-sentence-edits.md)。

备查：[PhotoCraft 官网](https://getartcraft.com/apps/photocraft) · [最新版本](https://github.com/storytold/photocraft/releases/latest) · [GitHub 仓库](https://github.com/storytold/photocraft)
