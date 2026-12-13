---
title: 一句话改照片，还能在 App 里看着改
audience: mom
status: active
summary: 先像上一讲那样用命令行改一张照片；再把 PhotoCraft 接到 Harness 的 MCP 上，同一件事在开着的 App 窗口里做一遍，你看着它变、再让它改一处；最后说出两种做法哪里不一样。
---
上一讲用命令行把照片调亮了。这一讲做同一件事的两种做法：先不说话、等结果；再让 AI 在开着的 PhotoCraft 窗口里改，你看着照片一点点变，随时叫它停或改。

需要准备：上一讲的 `~/Photo-Work/`、`tools/photocraft` 和练习照片 `originals/practice-living-room.jpg`（1200 × 800）。

### 1. 先用命令行做一遍

**新开一个 Harness 会话，工作区选 `~/Photo-Work`**，发：

```text
请用 originals/practice-living-room.jpg 做一张发微信的照片：
调亮一点，颜色自然；裁成正方形，沙发要完整；缩小到适合发微信（长边不超过 1600 像素，本来就小的不要放大）；
在左上角的墙上加一行字「周末的客厅 · 12 月 26 日」，颜色看得清；去掉拍摄地点等信息；存成 JPEG 放到 output/。
做完告诉我每一步做了什么和新照片的尺寸，然后在「预览」里把原图和成品一起打开。
```

它应该告诉你：裁完是 800 × 800，已经比 1600 小，所以**没有放大**。在「预览」里按 `⌘I（Command + I）` 看尺寸；按 `⌘+` 放大看中文有没有缺字。

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/02-wechat-square.jpg"
       alt="调亮后的正方形客厅照片，沙发完整，左上角墙上有一行深灰色的字：周末的客厅 · 12 月 26 日"
       width="800" height="800" loading="lazy">
  <figcaption>命令行做出来的结果：调亮、裁成 800 × 800、加字。这一讲会用 MCP 在 App 窗口里再做一遍，结果应当一样。</figcaption>
</figure>

### 2. 把 PhotoCraft 接到 Harness 的 MCP 上

这一步只做一次，最好请家人在旁边。它让 Harness 能改**正在运行的** PhotoCraft 窗口，而不是在后台偷偷做。

先下载课程里的配置文件：[photocraft-mcp.zip](../../../assets/topics/artcraft/examples/photocraft-mcp.zip)，它会出现在「下载」里。然后在 Harness 里说：

```text
请把 PhotoCraft 接到 Harness 的 MCP 客户端，用实时窗口（桥接）：
1. 把「下载」里的 photocraft-mcp.zip 解压，得到 photocraft-mcp 文件夹，复制到 ~/Photo-Work/tools/mcp/；只复制这些配置文件，不改内容。
2. 如果 PhotoCraft 已经开着，先退出它（⌘Q）。然后从 App 里的程序启动桥接：
   /Applications/PhotoCraft.app/Contents/MacOS/PhotoCraft --control 7878 --control-token-file ~/Photo-Work/tools/mcp/token --automation-read-root ~/Photo-Work --automation-write-root ~/Photo-Work &
   等 PhotoCraft 窗口出现、~/Photo-Work/tools/mcp/token 出现。
3. 用你的插件管理器安装 ~/Photo-Work/tools/mcp/photocraft-mcp，直到工具列表里出现 mcp__photocraft__ 开头的工具。
4. 不要改别的设置；任何一步失败就停下，把屏幕上的原文告诉我，不要假装成功。
```

如果它说没有插件管理器，请家人帮忙：在 Harness 的「插件」页选择「添加本地插件」，指向 `~/Photo-Work/tools/mcp/photocraft-mcp`，再回到会话里让它确认工具出现。

亲手核对：

- PhotoCraft 窗口开着；
- Harness 报出的工具名里有 `mcp__photocraft__doc_open`、`mcp__photocraft__command_run`、`mcp__photocraft__doc_save`；
- `~/Photo-Work/tools/mcp/token` 存在。

### 3. 在窗口里看着它改

在同一个会话里发：

```text
请用 MCP 在当前开着的 PhotoCraft 窗口里改 originals/practice-living-room.jpg：
先打开它，把它裁成正方形（沙发要完整），本来就比 1600 小，所以不要放大；
然后把亮度加 25，颜色自然一点；我要看着窗口变。
做完把窗口截图给我看，先不要保存。
```

PhotoCraft 窗口里应该能看到照片变亮。接着发：

```text
在左下角加一行中文「上海温室花园 · 虚构示例」，苹方字体、白色、字号 52。
做完截图给我看，然后存成 JPEG 放到 output/practice-living-room-mcp.jpg。
```

看截图和窗口核对：中文完整、位置在画面里（如果跑出画布，让它读画布尺寸再挪回来）；保存时它会提示「图层被拼合」，这是 JPEG 的正常提醒。

### 4. 自己动手改一处

现在轮到你指挥。看着窗口说一句，例如：

- 「字太小了，大一点。」
- 「字挡住沙发了，往下挪。」
- 「再亮一点，但别让窗外发白。」
- 「刚才那步不要了，退回去。」

它会在同一个窗口里改；不满意就继续说，直到你说「就这样，存下来」。

### 5. 两种做法有什么不一样

| | 命令行（第 1 步） | MCP 实时窗口（第 3–4 步） |
|---|---|---|
| 你怎么等 | 说完等它做完，在「预览」里看结果 | 看着窗口一点点变，随时叫停或改 |
| 改坏了 | 另存一张新的，再对比 | 可以退回上一步，窗口里立刻看到 |
| 适合 | 一次做完、批量、不想盯屏幕 | 想参与、想微调、想看清每一步 |
| 这次的结果 | `output/` 里的命令行版本 | `output/practice-living-room-mcp.jpg` |

两张都留着，在「预览」里对比；它们应该很接近。你觉得哪种更顺手，以后就用哪种。

### 6. 接窗口出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 工具列表里没有 `mcp__photocraft__` | 确认 PhotoCraft 开着、`tools/mcp/token` 存在；让 Harness 重新安装插件，或新开一个会话 |
| Harness 说没有插件管理器 | 请家人在「插件」页添加本地插件，指向 `~/Photo-Work/tools/mcp/photocraft-mcp` |
| 窗口没变化 | 确认工具是 `mcp__photocraft__`，不是又跑了一个后台命令行；让它报告 `doc_inspect` 的当前文件 |
| 保存时报「format/quality 不能用」 | 桥接模式下格式和画质跟随 App 的设置；只给路径，让它按扩展名存 |
| 字跑出画布 | 让它先用 `doc_inspect` 读宽高，再用 `layer.translate` 挪回画面 |
| 改坏了想重来 | 说「退回上一步」或「重新打开 originals 里的原图」，别让它覆盖原图 |

### 检查清单

- [ ] 先用命令行做出了 800 × 800 的发微信照片。
- [ ] `mcp__photocraft__` 工具出现在 Harness 里，PhotoCraft 窗口开着。
- [ ] 我看着窗口里的照片变亮、加字，而不是只在「预览」里看结果。
- [ ] 我至少指挥它改了一处，它照做并另存了新照片。
- [ ] 两张成品都看过，说得出哪种做法更顺手。
- [ ] 原图没有变。

上一讲：[装好 PhotoCraft，改第一张照片](01-install-and-first-photo.md) · 下一讲：[用 WordCraft 写一封信](03-wordcraft-letter.md)。

备查：[PhotoCraft 官网](https://getartcraft.com/apps/photocraft) · [PhotoCraft 控制协议（桥接）](https://github.com/storytold/photocraft/blob/main/docs/control-protocol.md)
