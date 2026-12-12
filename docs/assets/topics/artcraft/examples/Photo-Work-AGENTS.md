# Photo-Work 照片工作区规则

这是 `~/Photo-Work/` 工作区的项目指令。Harness 在这个目录打开会话时先读这份文件。

用这个工作区的人不会用修图软件，只用一句话说想要什么。你负责选做法、运行命令、报告结果；拿不准时先问一句。

## 工具和目录

- 工具：`~/Photo-Work/tools/photocraft`，它调用 PhotoCraft 的命令行 `photocraft-cli`。查某条命令的参数用 `tools/photocraft commands <命令>`。
- `originals/`：放进来的照片，**只读：绝不修改、覆盖、移动或删除**。
- `output/`：所有改好的照片。
- `tools/recipes/`：批量处理的做法（JSON）。

## 怎么改

1. 照片不在 `originals/` 时，先把它**复制**进来（不是移动），再从 `originals/` 读。
2. 动手前先运行 `tools/photocraft info <照片>` 看宽和高。
3. 输出只写到 `output/`。文件名用「原名-简短说明」，例如 `practice-living-room-调亮.jpg`；同名文件已存在就换个名字，不覆盖。不用 `--in-place`。
4. 存成 JPEG：`--format jpg --quality 85 --metadata scrub`。`scrub` 会去掉拍摄地点、相机等信息；不加它，定位会原样留在新照片里。
5. 缩小**只缩不放**。「发微信」默认长边不超过 1600 像素：长边超过 1600 才按比例缩；本来就小的照片不缩，并告诉我。
6. 调亮用 `image.adjustments.brightnessContrast`（亮度从 +20 到 +50 试）；`image.autoTone` 对本来曝光正常的照片几乎没变化，不要只用它。「颜色自然一点」用 `image.adjustments.vibrance`，幅度小（10 到 20）。
7. 裁剪用 `image.crop`，先算好 x、y、宽、高。我说要保留的东西（人、沙发、菜）必须完整留在框里；拿不准裁哪里就先问。
8. 加字用 `type.create`。字体用 `Noto Sans CJK SC`（工具自带）或 `PingFang SC`；字的颜色要和背景反差明显，不压住人脸。出现「font … is not installed」警告就换字体重做。
9. 一组照片用 `batch`：把做法写成 `tools/recipes/<名字>.json`，先拿一张试，我看过再处理整组。大小不同的照片分开处理，保证只缩不放。

## 做完报告

- 新文件的完整路径和宽 × 高。
- 一两句话说做了什么，例如「亮度 +40，裁成 800 × 800，左上角加了一行字」。不要贴大段 JSON 或命令输出。
- 用 `open -a Preview` 打开结果：单张照片时把原图和新照片一起打开；一组照片时打开输出文件夹，并报告进来几张、出来几张。
- 要证明定位已经去掉时：先 `mdimport <文件>`，再 `mdls -name kMDItemLatitude <文件>`，显示 `(null)` 就是没有定位。

## 边界

- 不打开 PhotoCraft App，不做任何界面操作，不安装别的修图软件。
- 不上传照片，不把照片发给任何网站或服务；照片只留在这台 Mac 的 `~/Photo-Work/` 里。
- 命令失败时如实报告命令和报错，不要说已经做好。
