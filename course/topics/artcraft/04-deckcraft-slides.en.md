---
title: Make a three-page family presentation with DeckCraft
summary: Install the DeckCraft app and its command-line tool, build a three-page family presentation from scratch (a title, three bullets and a small table), check every page as a rendered image, then open the result in PowerPoint and export a PDF.
zh_hash: 626d39eb27
---
This lesson hands the presentation to AI: you say what each of the three pages is about, and Harness uses DeckCraft's command line to build the file. You only open it and check. It builds on [Edit a photo with one sentence](02-one-sentence-edits.md), Lesson 2: there you already said what you wanted and checked the result in Preview; this lesson uses the same habit.

A few names first: DeckCraft makes presentations, much like PowerPoint. `deckcraft-cli` is DeckCraft without a window; Harness uses it to build files, so you never open it. `.deckcraft` is DeckCraft's own format, which keeps everything editable — your working copy. `.pptx` is the PowerPoint file you open and send. Two rules: **work on copies only, never overwrite the original**, and put finished files in `~/Deck-Work/output/`. DeckCraft's menus are in English (there is currently no Simplified Chinese interface), but Chinese text on the slides displays properly. This lesson doesn't depend on the menus at all: the app is only for opening the result. The command blocks record what Harness actually runs; you don't type them.

### 1. Create the presentation workspace

Open Harness, start a new conversation and send this; it should list `input`, `tools`, `output` and `AGENTS.md`.

```text
Please create a presentation workspace ~/Deck-Work/ in my home folder, with three folders inside it: input, tools and output. Then write a short AGENTS.md there: work on copies only and never overwrite an original; finished presentations and exports go in output/ with the date in the file name; each slide is 960 × 540 points (16:9) and Chinese text uses a system Chinese font; when you finish, report the full path of every file, and upload nothing.
Create only the folders and this one AGENTS.md; don't touch anything else. When you're done, list what's in ~/Deck-Work/ and read AGENTS.md back to me.
```

### 2. Install the DeckCraft app and command-line tool

**Start a new conversation with `~/Deck-Work` as the workspace** and send this:

```text
Please install DeckCraft for me, both the app and the command-line tool (macOS, Apple silicon).
1. Find the latest release at https://github.com/storytold/deckcraft/releases/latest and use curl to download the macOS DMG (deckcraft-<version>-macos-universal.dmg), the command-line zip (deckcraft-cli-<version>-macos-universal.zip) and SHA256SUMS.txt into ~/Downloads. If they're already there, don't download them again.
2. Work out the hashes of the DMG and the zip with shasum -a 256 and compare them character by character with the matching lines in SHA256SUMS.txt. If they differ, stop and tell me; don't carry on.
3. Mount the DMG, copy DeckCraft.app into Applications, then unmount it. Unzip the zip into ~/Deck-Work/tools/ and keep the licence files. Create a wrapper script ~/Deck-Work/tools/deckcraft that uses exec to call the unzipped deckcraft-cli and passes the arguments through unchanged; make it executable.
4. Run tools/deckcraft --version. Only change ~/Deck-Work/tools/, Applications and these files in ~/Downloads. When you're done, tell me the version number, whether the two hashes are exactly the same, what's in tools, and whether DeckCraft is in Applications.
```

Check it yourself: both hashes are exactly the same as the matching lines in `SHA256SUMS.txt`; the version looks like `deckcraft-cli 0.20.0`; `tools/` contains `deckcraft` and the unzipped folder; DeckCraft is in Applications, and the first launch doesn't report it as damaged (the app is notarised).

The app's DMG is about 124 MB and the command-line zip about 96 MB, both from GitHub. If the download is slow or fails in China, ask a family member somewhere with reliable access to GitHub to download the three files and send them with WeChat for Mac (China's main messaging app). Save them to Downloads, then send the prompt above again unchanged: it will skip the download and still check the hashes.

Harness runs commands like these (for reference; the version number will be whatever is current):

```sh
cd ~/Downloads
curl -LO https://github.com/storytold/deckcraft/releases/download/v0.20.0/deckcraft-0.20.0-macos-universal.dmg -LO https://github.com/storytold/deckcraft/releases/download/v0.20.0/deckcraft-cli-0.20.0-macos-universal.zip -LO https://github.com/storytold/deckcraft/releases/download/v0.20.0/SHA256SUMS.txt
shasum -a 256 deckcraft-0.20.0-macos-universal.dmg deckcraft-cli-0.20.0-macos-universal.zip
hdiutil attach deckcraft-0.20.0-macos-universal.dmg && ditto "/Volumes/DeckCraft/DeckCraft.app" /Applications/DeckCraft.app && hdiutil detach "/Volumes/DeckCraft"
ditto -x -k deckcraft-cli-0.20.0-macos-universal.zip ~/Deck-Work/tools/
printf '#!/bin/sh\nexec "$HOME/Deck-Work/tools/deckcraft-cli-0.20.0-macos-universal/deckcraft-cli" "$@"\n' > ~/Deck-Work/tools/deckcraft
chmod +x ~/Deck-Work/tools/deckcraft && ~/Deck-Work/tools/deckcraft --version
```

### 3. Say what the three pages are

**Start a new conversation with `~/Deck-Work` as the workspace.** Describe the three pages:

```text
Please use the run command in DeckCraft's command line to build a three-page family presentation from scratch. The subject is "A spring weekend" (a made-up example), 16:9, in Chinese. The first slide must be the title slide; leave no blank slide in front of it.
Page 1: title 春天的周末, with a small line underneath: 2026 年 3 月.
Page 2: title 我们去了哪里, with three bullets: 中山公园看早樱 / 河边慢慢走 / 回家一起包饺子.
Page 3: title 周末安排, with a small 4-row, 2-column table: 时间 / 做什么; 周六上午 / 中山公园; 周六下午 / 在家休息; 周日 / 包饺子.
Save it as output/2026-03-周末.deckcraft first, then use convert to export output/2026-03-周末.pptx. Write only those two files. When you're done, tell me the path and size of both files, the title of each page, and how many pages there are.
```

It should report **3 pages**, with 春天的周末 as the first. A new DeckCraft presentation starts with a blank title slide, so if it leaves that in, ask it to "delete the extra blank slide". The `.pptx` is around twenty-odd KB and varies with the content; what matters is that the page count and titles match.

### 4. Render the pages and look at the Chinese

```text
Use render to draw every page of output/2026-03-周末.pptx as a PNG into output/预览/, at --scale 2. When you're done, list each image's path and pixel size, and open the first one in Preview.
```

Expect 3 images at **1920 × 1080**. In Preview, check each page: the Chinese is complete, with no boxes or missing characters; the title isn't covered by the body text or the table, and nothing runs off the slide; the table has all four rows and two columns, with text that isn't crammed together; the type is large enough to read on a computer screen. If something looks wrong, say so — "the text on page 2 is too small", "the table is too cramped; give the rows more height" — and ask it to save a new copy before rendering again, so the previous one isn't overwritten.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/04-deckcraft-slides.png"
       alt="Three rendered Chinese slides: a title slide '春天的周末', a bullet slide '我们去了哪里', and a slide with a four-row, two-column table '周末安排'"
       width="940" height="1598" loading="lazy">
  <figcaption>The three pages DeckCraft actually rendered: title, three bullets and a 4×2 table, all in Chinese. The content is a made-up example.</figcaption>
</figure>

### 5. Check it in PowerPoint, then export a PDF

The rendered images are DeckCraft's own drawing, not what PowerPoint shows. DeckCraft is still alpha: by its own account about 84% of the feature surface is there and about 55% is ready for real work, and its PPTX output has only been tested on its own presentations. So **open it in PowerPoint once**: double-click the `.pptx` in `output/` (if you don't have PowerPoint, right-click it, choose Open With → Keynote, or sign in to PowerPoint for the web), then go through the pages: is the order right, has any Chinese turned into boxes, are the table lines there, does any text run off the slide? Small differences from the rendered images are normal; **what PowerPoint shows is what counts**. If something is clearly wrong, go back to steps 3 and 4 and ask for a change.

When it looks right, say:

```text
Please use convert to export output/2026-03-周末.pptx as output/2026-03-周末.pdf without changing the pptx. When you're done, tell me the path and size and open it in Preview.
```

Flip through the PDF in Preview. If the Chinese and the layout look right, you can send it to your family on WeChat. To look at the `.deckcraft` itself, double-click it to open it in the DeckCraft app; the menus are in English, but the slides display normally.

### 6. If DeckCraft goes wrong, check these first

| What you see | Try this first |
|---|---|
| The download is slow or fails, or the hashes differ | Ask a family member abroad to download the three files and send them; put them in Downloads and send step 2's prompt again. If a hash differs, delete the file and download it again; never skip the check |
| The app won't open or is "damaged" | First confirm the DMG hash matches. If it still won't open, remove the quarantine flag from DeckCraft.app only (`xattr -d com.apple.quarantine`), or use the command line alone to make the files |
| Chinese shows as boxes or is missing in the rendered images | Ask it to use a system Chinese font (PingFang SC, for example), redo that page and render it again. If that doesn't help, trust what PowerPoint shows |
| The layout is off in PowerPoint, or text runs off the slide | Say which page and which element; ask it to change the `.deckcraft` and export again. Don't edit the pptx directly |
| Harness can't find a file | Check that the conversation's workspace is `~/Deck-Work`, then ask it to list what's in `output/` |

### Checklist

- [ ] `~/Deck-Work/` contains `input`, `tools`, `output` and `AGENTS.md`, and a new conversation can repeat the rules back.
- [ ] Both hashes are exactly the same, `tools/deckcraft --version` shows a version number, and DeckCraft is in Applications.
- [ ] `output/` contains the `.deckcraft` and the `.pptx`, exactly 3 pages, with the title slide first.
- [ ] 3 images at 1920 × 1080 were rendered, and I checked every page's Chinese and layout.
- [ ] I opened it in PowerPoint, Keynote or PowerPoint for the web, the Chinese and the table were fine, the PDF opened, and the original is unchanged.

Previous lesson: [Write a letter with AI](03-wordcraft-letter.md) · Next lesson: [Build a household budget with GridCraft](05-gridcraft-budget.md). For reference: [DeckCraft website](https://getartcraft.com/apps/deckcraft) · [Latest release](https://github.com/storytold/deckcraft/releases/latest) · [GitHub repository](https://github.com/storytold/deckcraft)
