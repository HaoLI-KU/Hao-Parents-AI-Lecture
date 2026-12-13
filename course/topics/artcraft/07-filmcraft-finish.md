---
title: 精修短片并导出
audience: mom
status: active
summary: 在初版上加转场、中文片头片尾、字幕和配乐，让音乐在人说话时自动变小；你在窗口里自己拖一处、说一句修改；最后导出能发给家人的 MP4，在 Mac 和手机上各看一遍。
---
初版有了顺序，这一讲把它变成能发出去的短片：加转场、片头和片尾、字幕、配乐，再导出 MP4。字幕的文字要你说给 AI 或写给它——这一版 FilmCraft 不能自动听写。

需要准备：上一讲的工程 `~/Film-Work/projects/spring-walk.fcproj`、`~/Film-Work/clips/` 里的素材；如果上一讲的 FilmCraft 窗口关了，先在 Harness 里让它重新启动桥接。

### 1. 打开工程，确认还在

**新开一个 Harness 会话，工作区选 `~/Film-Work`**，发：

```text
请用 MCP 打开 ~/Film-Work/projects/spring-walk.fcproj，在 FilmCraft 窗口里显示时间线，并告诉我现在一共多长、有几段画面。
如果 MCP 工具不在，先退出已经开着的 FilmCraft（⌘Q），再用 FILMCRAFT_CONTROL_TOKEN=$(cat ~/Film-Work/tools/mcp/token) /Applications/FilmCraft.app/Contents/MacOS/FilmCraft --control 9886 启动，等窗口出现。
```

它应该报出总时长和片段数。窗口里能看到上一讲的时间线。

### 2. 加转场和片头片尾

```text
请在三个剪辑点各加一个 15 帧的交叉溶解。
然后加中文片头「春天的周末」和副标题「一部虚构的家庭短片」，放在开头 0–5 秒；片尾「给小花园」放在最后 4 秒，黑底白字。
做完截图给我看片头和片尾各一帧。
```

看截图核对：中文完整、没有方框；片头不挡主要画面；片尾停得够久。

### 3. 加字幕

先把你想要的字幕说给它；如果旁白是你自己录的，就按你记得的句子写。例如：

```text
请给这部短片加中文字幕，用下面四句，时间按旁白的位置大致对齐：
1. 去年冬天，我们在上海的家附近散步。
2. 那天风很大，梧桐树的叶子落了一地。
3. 妈妈说，等春天来了，我们再去那个小花园看看。
4. 现在，春天真的来了。
用 transcript.set 导入这四句（不要用自动转写，这一版没有），再用 transcript.createCaptions 生成字幕轨；
字体用 PingFang SC、白色、带半透明黑底，放在画面下方。
做完把字幕轨给我看，并导出 SRT 到 output/。
```

核对：字幕出现在时间线上；在窗口里把播放头拖到有旁白的位置，字幕应该出现；中文完整。

### 4. 配乐和自动闪避

用一段你有权使用的音乐（自己录的环境声、自己买的曲子，或明确允许使用的免费音乐）。把文件复制进 `~/Film-Work/clips/`，然后说：

```text
请把 clips 里的音乐放到 A1 轨，铺满整条片子；把这段标成 music，把旁白轨标成 dialogue；
用 essentialSound.generateDucking 生成闪避，让说话时音乐自动变小；
如果音乐太轻或太响，调整音乐电平后再让我听。
```

它做完后，在窗口里播放一遍：人说话时音乐应该退下去，说完再回来；不能盖住人声，也不能忽大忽小。

### 5. 你自己拖一处

现在轮到你：在 FilmCraft 窗口里，把某一段的结尾往左拖一点，或者把片头字幕往右挪一点。拖完告诉 Harness：

```text
我刚才在窗口里手动改了时间线。请读一下当前工程，告诉我你看到的变化，不要覆盖我的改动；然后保存。
```

这一步是在练：AI 改完你可以接着改，它不会把你拖的那一下抹掉。

### 6. 导出成片

```text
请先保存工程，然后用命令行导出：
tools/filmcraft --project projects/spring-walk.fcproj export output/spring-walk.mp4 --preset "Match Source – Adaptive High Bitrate" --settings '{"burnCaptions":true}'
导出完告诉我时长、文件大小和路径，并在「预览」里打开给我看。
```

核对：

- 时长 1–2 分钟；文件在 `output/`；
- 在「预览」里播放：画面、字幕、音乐都在；
- 字幕是烧进画面的（换一台设备也能看到）；
- 原素材没有被改。

### 7. 发给家人前再看一遍

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/07-filmcraft-finish.png"
       alt="成片中的一帧：夕阳海面，上方是中文片头「海边的一天」，下方是带半透明黑底的中文字幕「去年冬天，我们在上海散步。」"
       width="1600" height="900" loading="lazy">
  <figcaption>成片里的一帧：中文片头和字幕都烧进了画面。示例用 FilmCraft 自带演示素材，实际成片换成你的家庭视频。</figcaption>
</figure>

把 `output/spring-walk.mp4` 用「隔空投送」发到手机，或通过微信发给家人（文件较大时用「文件」而不是「视频」压缩）。在手机上看一遍：字幕清不清楚、声音会不会太小。

真实家庭视频只留在你和家人的设备上，不上传到课程仓库或公开网站。

### 8. 精修和导出出问题时先查这几件事

| 现象 | 先这样做 |
|---|---|
| 字幕没出现 | 确认字幕轨存在、播放头在字幕时间段内；确认导出时带了 `"burnCaptions":true` |
| 导出的片子没有声音 | 检查 A1/A2 没有静音；音乐文件还在 `clips/` 里 |
| 字是方框或缺字 | 换 `PingFang SC` 或 `Noto Sans CJK SC`，重新设置字幕样式 |
| 窗口里手动改完被覆盖 | 让 AI 先读当前工程再动手；保存前不要重新打开旧工程 |
| 导出很慢 | 1080p 一分钟通常二十多秒；关掉其他占 CPU 的程序再试 |
| 竖拍画面被裁 | 用 Motion 缩放，或把序列改成竖屏尺寸后重新导出 |

### 检查清单

- [ ] 三个剪辑点有转场；片头、片尾中文完整。
- [ ] 四句字幕在时间线上，中文不缺字，导出了 SRT。
- [ ] 音乐在人说话时自动变小，不盖住人声。
- [ ] 我在窗口里自己拖了一处，AI 读到了我的改动、没有覆盖。
- [ ] 导出的 MP4 在「预览」和手机上都能播放，字幕烧进了画面。
- [ ] 原视频没有被改，成片只发给家人。

上一讲：[把手机视频剪成初版](06-filmcraft-first-cut.md)。

备查：[FilmCraft 官网](https://getartcraft.com/apps/filmcraft) · [字幕说明](https://github.com/storytold/filmcraft/blob/main/docs/captions.md) · [声音与闪避](https://github.com/storytold/filmcraft/blob/main/docs/control-protocol.md)
