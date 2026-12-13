---
title: Edit a photo with one sentence, and watch it happen in the app
summary: First edit a photo with the command line, as in the last lesson; then connect PhotoCraft to Harness over MCP and do the same job in the open app window, watching it change and asking for one more fix; finally say how the two ways differ.
zh_hash: ad86e0926e
---
Last lesson you brightened a photo from the command line. This lesson does the same job two ways: first you say nothing and wait for the result; then you let the AI change the photo in the PhotoCraft window that's open, so you watch it change bit by bit and can ask it to stop or change something at any point.

You'll need what you made last time: `~/Photo-Work/`, `tools/photocraft` and the practice photo `originals/practice-living-room.jpg` (1200 × 800).

### 1. Do it once from the command line

**Start a new Harness conversation with `~/Photo-Work` as the workspace** and send this:

```text
Please use originals/practice-living-room.jpg to make a photo for WeChat:
make it a bit brighter, with natural colours; crop it to a square, keeping the whole sofa in; shrink it to a size that suits WeChat (the long side no more than 1600 pixels, and don't enlarge a photo that's already smaller);
add a line of Chinese text 周末的客厅 · 12 月 26 日 ("Weekend living room · 26 December") on the wall in the top-left corner, in a colour that's easy to read; remove the shooting location and other details; save it as a JPEG in output/.
When you're done, tell me what you did at each step and the new photo's size, then open the original and the finished photo together in Preview.
```

It should tell you the photo is 800 × 800 after cropping, already smaller than 1600, so it **didn't enlarge it**. In Preview, press `⌘I (Command + I)` to see the size, and `⌘+ (Command + plus)` to zoom in and check that no Chinese characters are missing.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/02-wechat-square.jpg"
       alt="A brightened square photo of the living room with the whole sofa in it; on the wall at the top left is a line of dark grey Chinese text: 周末的客厅 · 12 月 26 日"
       width="800" height="800" loading="lazy">
  <figcaption>The result from the command line: brightened, cropped to 800 × 800 and captioned. This lesson does the same job again over MCP in the app window, and the result should look the same.</figcaption>
</figure>

### 2. Connect PhotoCraft to Harness over MCP

You only do this once, so it's best to have a family member next to you. It lets Harness change the PhotoCraft window that's **actually running**, instead of quietly working in the background.

First download the course configuration file: [photocraft-mcp.zip](../../../assets/topics/artcraft/examples/photocraft-mcp.zip). It lands in Downloads. Then, in Harness, say:

```text
Please connect PhotoCraft to Harness's MCP client, using the live window (bridge mode):
1. Unzip photocraft-mcp.zip from Downloads to get a photocraft-mcp folder, and copy it to ~/Photo-Work/tools/mcp/. Copy only these configuration files; don't change their contents.
2. If PhotoCraft is already open, quit it first (⌘Q). Then start the bridge from the app's own executable:
   /Applications/PhotoCraft.app/Contents/MacOS/PhotoCraft --control 7878 --control-token-file ~/Photo-Work/tools/mcp/token --automation-read-root ~/Photo-Work --automation-write-root ~/Photo-Work &
   Wait until the PhotoCraft window and ~/Photo-Work/tools/mcp/token appear.
3. Use your plugin manager to install ~/Photo-Work/tools/mcp/photocraft-mcp, until tools starting with mcp__photocraft__ appear in the tool list.
4. Don't change any other settings. If any step fails, stop and tell me exactly what's on screen; don't pretend it worked.
```

If it says it has no plugin manager, ask a family member to help: in Harness, go to the Plugins page, choose Add local plugin, and point it at `~/Photo-Work/tools/mcp/photocraft-mcp`. Then come back to the conversation and have it confirm the tools have appeared.

Check it yourself:

- The PhotoCraft window is open;
- the tool names Harness reports include `mcp__photocraft__doc_open`, `mcp__photocraft__command_run` and `mcp__photocraft__doc_save`;
- `~/Photo-Work/tools/mcp/token` exists.

### 3. Watch it work in the window

In the same conversation, send:

```text
Please use MCP to edit originals/practice-living-room.jpg in the PhotoCraft window that's open now:
open it first, crop it to a square (keeping the whole sofa in), and don't enlarge it because it's already smaller than 1600;
then raise the brightness by 25 and make the colours a little more natural; I want to watch the window change.
When you're done, show me a screenshot of the window, but don't save yet.
```

You should see the photo get brighter in the PhotoCraft window. Then send:

```text
Add a line of Chinese text in the bottom-left corner: 上海温室花园 · 虚构示例 ("Shanghai glasshouse garden · fictional example"), in PingFang, white, size 52.
When you're done, show me a screenshot, then save it as a JPEG in output/practice-living-room-mcp.jpg.
```

Check the screenshot against the window: the Chinese is complete and sits inside the frame (if it runs off the canvas, have it read the canvas size and move the text back in). When it saves, it will warn that the layers will be flattened; that's a normal JPEG reminder.

### 4. Make one change yourself

Now it's your turn to direct. Watch the window and say one thing, for example:

- "The text is too small. Make it bigger."
- "The text is covering the sofa. Move it down."
- "A bit brighter, but don't let the view out of the window go white."
- "Drop that last step and go back."

It changes the same window; if you don't like it, keep going until you say "that's it, save it".

### 5. How the two ways differ

| | Command line (step 1) | MCP live window (steps 3–4) |
|---|---|---|
| How you wait | You ask, wait for it to finish, then look at the result in Preview | You watch the window change, and can stop or change things at any point |
| If it goes wrong | It saves another new photo, and you compare | You can step back, and see the change in the window straight away |
| Good for | Getting one job done, batches, not wanting to watch the screen | Joining in, fine-tuning, seeing every step |
| This time's result | The command-line version in `output/` | `output/practice-living-room-mcp.jpg` |

Keep both and compare them in Preview; they should be very close. Whichever feels easier, use that one from now on.

### 6. If the live window goes wrong, check these first

| What you see | Try this first |
|---|---|
| There are no `mcp__photocraft__` tools | Check that PhotoCraft is open and `tools/mcp/token` exists; have Harness install the plugin again, or start a new conversation |
| Harness says it has no plugin manager | Ask a family member to add a local plugin on the Plugins page, pointing at `~/Photo-Work/tools/mcp/photocraft-mcp` |
| The window doesn't change | Check the tool is an `mcp__photocraft__` one and not another command-line run in the background; have it report the current file from `doc_inspect` |
| Saving says format/quality can't be used | In bridge mode the format and quality follow the app's settings; give it only a path and let it save by file extension |
| The text runs off the canvas | Have it read the width and height with `doc_inspect` first, then move the text back in with `layer.translate` |
| You've made a mess and want to start again | Say "go back one step" or "open the original in originals/ again"; don't let it overwrite the original |

### Checklist

- [ ] The command line made an 800 × 800 photo ready for WeChat.
- [ ] The `mcp__photocraft__` tools appear in Harness, and the PhotoCraft window is open.
- [ ] I watched the photo get brighter and the text appear in the window, not just the result in Preview.
- [ ] I directed at least one change, it did as asked and saved a new photo.
- [ ] I've looked at both results and can say which way felt easier.
- [ ] The original hasn't changed.

Previous lesson: [Install PhotoCraft and edit your first photo](01-install-and-first-photo.md) · Next lesson: [Write a letter with AI](03-wordcraft-letter.md) (in WordCraft).

For reference: [PhotoCraft website](https://getartcraft.com/apps/photocraft) · [PhotoCraft control protocol (bridge)](https://github.com/storytold/photocraft/blob/main/docs/control-protocol.md)
