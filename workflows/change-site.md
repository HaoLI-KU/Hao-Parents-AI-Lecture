---
name: change-site
when: 要改网站样式、页面结构、界面文字或构建器
skills: build-and-check, visual-review, translate-page, publish
---

# 改网站

## 触发场景

调整版式、颜色、组件、导航，新增一种页面，或改 `site/build.py`、`site/check_site.py`、`site/i18n.py`。

## 准备材料

想改什么、为什么；改前的截图（1280px 和 500px）。

## 步骤

1. **先读规范**：[网站结构](../guidelines/website.md) 和 [网站语言与视觉规范](../guidelines/website-style.md)。改动和规范冲突时，先改规范（按 [improve-rules](improve-rules.md)），再改代码。

   > **GATE｜改规范**
   > - 交给维护者看：改动和规范冲突的地方，以及规范打算怎么改（不冲突时这一关不用停）
   > - 维护者确认：可以先改规范
   > - 确认之前不做：改代码

2. **改代码**：样式在 `site/style.css`，交互在 `site/ui.js`/`site/search.js`，页面结构在 `site/build.py`，界面文字在 `site/i18n.py`（中英文两份都要写）。
3. **同步规范**：页面结构、组件或设计变量变了，更新 `website.md` / `website-style.md` 对应章节。
4. **检查**：`build-and-check`；新增的规则需要自动检查时，在 `site/check_site.py` 里加。
5. **预览**：`visual-review` 全套（宽度、200%、键盘、打印、两种语言）。

   > **GATE｜看效果**
   > - 交给维护者看：1280px 和 500px 截图，中英文各一张；改了打印样式时加打印预览
   > - 维护者确认：效果可以上线
   > - 确认之前不做：发布

6. **发布**：`publish`。

## 完成标准

- 规范描述和网站实际一致；`make check` 0 错误；两种语言都正常。
