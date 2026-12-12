---
name: visual-review
description: 本地预览网站，按宽度、缩放、键盘和打印检查页面。Use after content, image or style changes and before publishing.
---

# visual-review：本地预览检查

## 用途

确认页面在课堂投屏、笔记本、手机和打印时都能读、能点。

## 必须遵守

- [网站结构 · 验收](../../guidelines/website.md#验收)。
- [网站语言与视觉规范 · 验收清单](../../guidelines/website-style.md#验收清单)。

## 步骤

1. `make serve`，打开 `http://localhost:8000`（英文版 `http://localhost:8000/en/`）。
2. 看本次改到的页面，以及首页、专题总览、相关专题页、两条路径、搜索和拾趣。
3. 用浏览器窗口宽度检查 1280px、1024px、500px，再按 `⌘+` 放大到 200%：无横向溢出，页头、目录和分页不重叠。
4. 按 Tab 走一遍：焦点可见，能到达页头、搜索、目录、正文链接、语言切换和分页。
5. 改了图片：在 1280px 和 500px 下图中关键文字可读。
6. 改了长课或样式：打印预览一节长课，提示词、表格和清单不被截断。
7. 改了两种语言之一：用「中文 / EN」切换，确认落在对应页面和步骤。

打不开浏览器窗口时（例如协作工具没有屏幕录制权限），用无界面的 Chrome 截图代替第 1、3、5 步，再逐张看截图：

```sh
(cd docs && python3 -m http.server 8765 &)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --window-size=1280,3000 --screenshot=/tmp/page-1280.png http://localhost:8765/<页面路径>
```

同一页再用 `--window-size=500,3800` 截一次看窄屏。看完用 `pkill -f "http.server 8765"` 停掉服务器。Tab 键、放大和打印这几项截图看不出来，交回时写明没查。

## 完成标准

- 以上各项都看过；发现的问题已修，或明确记录为后续处理。
