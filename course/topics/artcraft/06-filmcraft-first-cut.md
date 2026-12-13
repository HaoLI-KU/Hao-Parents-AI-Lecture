---
title: 把手机视频剪成初版
audience: mom
status: active
summary: 把几段手机视频复制进工作区，让 AI 抽帧看画面、按你的一句话主题提三条故事线；你选一条，AI 在开着的 FilmCraft 窗口里剪出 60–90 秒初版，你看着时间线指出要改的地方。
---
这一讲开始剪视频。AI 能**看**画面：它会把每段视频抽几帧出来看，再按你的一句话主题提故事线。它**听不见**声音——这一版 FilmCraft 不能自动转写，所以旁白和字幕的文字要由你说或写给它。

需要准备：

- 3–5 段手机随手拍的视频（每段几秒到十几秒），先复制进 `~/Film-Work/clips/`，原文件留在手机或相册里不动；
- 一句话说清想要的主题和感觉，例如「去年冬天在上海散步，安静一点，结尾温暖」。

### 1. 建视频工作区

新开一个 Harness 会话，发：

```text
请在我的个人文件夹里建一个视频工作区 ~/Film-Work/，里面建 tools、clips、projects、output、frames 五个文件夹，再在 tools 里建 mcp 文件夹。
再写 ~/Film-Work/AGENTS.md，只写这几条：clips/ 只读，永远不覆盖、不移动；frames/ 只放看素材用的帧；成品只放 output/；不覆盖旧文件，另存新名；不上传；做完报告路径并在 FilmCraft 里打开。
只建这些文件夹和这一个文件。做完列出 ~/Film-Work/ 里有什么，并把 AGENTS.md 念一遍。
```

| 文件夹 | 放什么 |
|---|---|
| `clips/` | 要剪的原始视频，**只读**，不移动、不覆盖 |
| `frames/` | 抽出来看素材的 PNG，不放进成片 |
| `projects/` | FilmCraft 工程文件（`.fcproj`） |
| `output/` | 导出的 MP4 |
| `tools/` | FilmCraft 命令行和 MCP 配置 |

把手机里的视频用「隔空投送」发到 Mac，再让 Harness 复制进 `clips/`；告诉它只复制，不要改原文件。

### 2. 装 FilmCraft App 和命令行

**新开一个 Harness 会话，工作区选 `~/Film-Work`**，发：

```text
请帮我安装 FilmCraft，两个都要：有窗口的 App 和命令行 filmcraft-cli。
1. 在 https://github.com/storytold/filmcraft/releases/latest 找到最新版本，用 curl 把三个文件下载到 ~/Downloads：
   FilmCraft 的 DMG（文件名像 filmcraft-<版本>-macos-universal.dmg）、
   命令行包（filmcraft-cli-<版本>-macos-universal.zip）、
   校验文件 SHA256SUMS.txt。如果已经在 ~/Downloads 里，就不要再下载。
2. 用 shasum -a 256 分别核对 DMG 和 zip；有一个不一致就停下告诉我。
3. 用 hdiutil 挂载 DMG，把 FilmCraft.app 用 ditto 拷进 /Applications，再推出 DMG。
4. 把命令行包解压到 ~/Film-Work/tools/，建包装脚本 ~/Film-Work/tools/filmcraft：用 exec 调用解压出来的 filmcraft-cli，参数原样传过去；加上可执行权限。
5. 运行 tools/filmcraft --version 和 open -a FilmCraft。
只改 /Applications、~/Film-Work/tools/ 和 ~/Downloads 里的这几个文件。
做完告诉我版本号、两行哈希是否一样、App 能不能打开。
```

亲手核对：哈希一致；版本像 `filmcraft-cli 0.21.1`；FilmCraft 窗口能打开。App 约 134 MB、命令行约 103 MB。

### 3. 接上实时窗口（MCP）

下载课程配置：[filmcraft-mcp.zip](../../../assets/topics/artcraft/examples/filmcraft-mcp.zip)。然后在 Harness 里说：

```text
请把 FilmCraft 接到 Harness 的 MCP 客户端，用实时窗口（桥接）：
1. 把「下载」里的 filmcraft-mcp.zip 解压，复制到 ~/Film-Work/tools/mcp/，不改内容。
2. 如果 FilmCraft 已经开着，先退出它（⌘Q）。
   先生成控制 token：python3 -c 'import secrets;print(secrets.token_hex(32))' > ~/Film-Work/tools/mcp/token
   再用它启动 FilmCraft：
   FILMCRAFT_CONTROL_TOKEN=$(cat ~/Film-Work/tools/mcp/token) /Applications/FilmCraft.app/Contents/MacOS/FilmCraft --control 9886 &
   等窗口出现。
3. 用你的插件管理器安装 ~/Film-Work/tools/mcp/filmcraft-mcp，直到出现 mcp__filmcraft__ 开头的工具。
4. 任何一步失败就停下告诉我原文，不要假装成功。
```

核对：工具列表里有 `mcp__filmcraft__doc_inspect`、`mcp__filmcraft__command_run`、`mcp__filmcraft__ui_screenshot`；FilmCraft 窗口开着。

### 4. 让 AI 先看懂素材

```text
请先只看不改，分三步：
1. 新建一个只看素材的临时工程 ~/Film-Work/projects/look.fcproj，把 clips/ 里每段视频导入，拿到每段的 item id；读取时长、尺寸和帧率。导入只添加引用，原文件不动。
2. 用 file.exportFrame（target 用 "source"，item 用素材 id，time 取片段内的大约 1 秒、中间、接近结尾）把每段导出 3 张 PNG 到 frames/；逐张看一眼，用一两句话分别说每段画面里有什么。
3. 按我这句话提三条故事线，每条写：开头用什么画面、中间怎么走、结尾停在哪个画面、大约多少秒：
「去年冬天在上海散步，安静一点，结尾温暖。」
临时工程看完不用保存；先不要建正式工程，等我选故事线。
```

它应该报出每段素材的实际情况，并给出三条不同的故事线。你看完选一条，或者改两句，例如「第二条，但开头用窗外的镜头」。

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/06-filmcraft-first-cut.png"
       alt="FilmCraft 演示素材里的一帧：夕阳落在海面上，海面有一条亮光"
       width="1600" height="900" loading="lazy">
  <figcaption>抽帧看到的画面示例（FilmCraft 自带演示素材，合成画面）。实际课上换成你自己的手机视频，不放进仓库。</figcaption>
</figure>

### 5. 剪出初版

告诉它你选的故事线，然后发：

```text
请按第二条故事线剪一个 60–90 秒的初版：
新建工程 ~/Film-Work/projects/spring-walk.fcproj，序列 1920×1080、30 fps；
用 MCP 把 clips 里的素材按顺序放到时间线，剪掉开头和结尾多余的部分；
先不加转场、片头和字幕，也不加音乐。
保存工程，并导出 ~/Film-Work/output/spring-walk-初版.mp4。
做完在 FilmCraft 窗口里把时间线给我看，并告诉我成片多长。
```

它在窗口里操作，你能看到 clip 一段段落到时间线上。做完按播放键看一遍。

### 6. 在窗口里指出要改的地方

看完初版，说一处最想改的，例如：

- 「第一段太长了，开头两秒不要。」
- 「中间那段换到第二段后面。」
- 「结尾停在花上，不要最后一个镜头。」
- 「整体再快一点，剪到 60 秒以内。」

它会用 MCP 改同一个工程；你看着时间线变，确认后再让它保存并重新导出初版。

### 7. 剪初版出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 工具里没有 `mcp__filmcraft__` | 确认 FilmCraft 开着、`tools/mcp/token` 存在；让 Harness 重装插件或新开会话 |
| Harness 说没有插件管理器 | 请家人在「插件」页添加本地插件，指向 `~/Film-Work/tools/mcp/filmcraft-mcp` |
| 竖拍视频上下被裁、左右黑边 | 正常：竖拍默认按原尺寸居中。让它用 Motion 缩放或把序列改成竖屏 |
| 画面偏暗（手机 HDR） | 这一版不会自动把 HDR 转成普通亮度；先接受或让它调亮度，别承诺「和手机里一模一样」 |
| 转写/自动字幕没有出现 | 这一版发布包没有这个功能；字幕要你口述、它写下来再导入 |
| 导出失败或很慢 | 先确认素材都在 `clips/`、工程在 `projects/`；1080p 一分钟通常二十多秒 |

### 检查清单

- [ ] 3–5 段素材在 `clips/` 里，原文件没动。
- [ ] FilmCraft App 和命令行都装好，`mcp__filmcraft__` 工具出现。
- [ ] AI 报出了每段素材的画面和三条故事线，我选了一条。
- [ ] 时间线上有一段段画面，初版 60–90 秒，能播放。
- [ ] 我指出了一处要改的地方，它在窗口里改完并重新导出。
- [ ] 原视频没有被覆盖。

上一讲：[用 GridCraft 做一份家庭月度预算](05-gridcraft-budget.md) · 下一讲：[精修短片并导出](07-filmcraft-finish.md)。

备查：[FilmCraft 官网](https://getartcraft.com/apps/filmcraft) · [最新版本](https://github.com/storytold/filmcraft/releases/latest) · [FilmCraft MCP 说明](https://github.com/storytold/filmcraft/blob/main/docs/agents.md)
