---
title: Install PhotoCraft and edit your first photo
summary: Have Harness download, check and install PhotoCraft's command-line tool in one go, put the photo workspace rules in place, then brighten a dark practice photo with one sentence and compare before and after in Preview.
zh_hash: 3bc2a01ab4
---
In this lesson you get two things done: Harness installs the photo tool, and you brighten your first photo with one sentence. This is the only lesson where anything gets installed, so it's best to have a family member next to you. After this, editing photos is just talking to Harness (the DeepSeek Harness AI agent you set up in [Lesson 2 of Getting started with AI](../ai/02-harness-setup.md)).

A few names first:

| Name | What it is |
|---|---|
| ArtCraft | The name for a set of free, open-source creative tools; PhotoCraft is one of them |
| PhotoCraft | A photo editor, similar to Photoshop |
| `photocraft-cli` | PhotoCraft without a window. Harness uses it to edit photos; you never need to open it |
| Preview | The image viewer built into your Mac, for looking at the edited photos |

The command blocks in this lesson are a record of what Harness actually runs, for reference. You don't need to type them. PhotoCraft is still an early version, so we **only ever edit copies of photos; the originals are never touched**.

### 1. Create the photo workspace

Open Harness, start a new conversation and send this:

```text
Please create a photo workspace ~/Photo-Work/ in my home folder, with three folders inside it: tools, originals and output. Then create a recipes folder inside tools.
Only create folders; don't touch any other files. When you're done, list what's in ~/Photo-Work/.
```

It should list these folders:

| Folder | What goes in it |
|---|---|
| `originals/` | Photos you put in to be edited; read-only, never overwritten |
| `output/` | The edited photos |
| `tools/` | PhotoCraft's command-line tool |
| `tools/recipes/` | Batch recipes for a set of photos (used in Lesson 3) |

### 2. Have Harness install PhotoCraft's command-line tool

**Start a new Harness conversation with `~/Photo-Work` as the workspace** and send this:

```text
Please install the command-line version of PhotoCraft, photocraft-cli. Don't install the PhotoCraft app.
1. Find the latest version at https://github.com/storytold/photocraft/releases/latest. Use curl to download the macOS command-line package (its name looks like photocraft-cli-<version>-macos-universal.zip) and SHA256SUMS.txt into ~/Downloads. If both files are already in ~/Downloads, don't download them again.
2. Work out the zip's hash with shasum -a 256 and compare it with the matching line in SHA256SUMS.txt. If they differ, stop and tell me; don't carry on.
3. Unzip it into ~/Photo-Work/tools/, keeping the licence files inside.
4. Create a wrapper script ~/Photo-Work/tools/photocraft that uses exec to call the photocraft-cli you just unzipped, passing the arguments through unchanged. Make it executable.
5. Run tools/photocraft --version. If macOS says it can't be opened or is damaged, remove the quarantine flag from that one photocraft-cli file only (xattr -d com.apple.quarantine) and try again.
Only change ~/Photo-Work/tools/ and these two files in ~/Downloads; don't change anything else.
When you're done, tell me the version number, whether the two hashes are exactly the same, and which files are in tools.
```

Check it yourself:

- The two hashes it reports are **exactly the same**.
- The version looks like `photocraft-cli 0.24.6 (3d66f4ef4, 2026-12-10)`; if there's a newer release, the numbers will be higher.
- `tools/` contains `photocraft` and a folder called `photocraft-cli-…-macos-universal`.

The command-line package is about 143 MB and comes from GitHub. If the download is very slow or fails in China, ask a family member somewhere with reliable access to GitHub to download the zip and `SHA256SUMS.txt` and send them to you with WeChat for Mac (China's main messaging app). Save them to Downloads, then send the prompt above again unchanged: it will skip the download and still check the hash.

Harness runs commands like these (for reference; the version number will be whatever is current):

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

### 3. Put the workspace rules in place

Click this link to download the course template: [Photo-Work-AGENTS.md](../../../assets/topics/artcraft/examples/Photo-Work-AGENTS.md). It lands in Downloads. Then, in the same conversation, say:

```text
Please copy ~/Downloads/Photo-Work-AGENTS.md to ~/Photo-Work/AGENTS.md. Copy only that one file.
```

The template is written in Chinese; Harness reads it without any trouble. It says: `originals/` is read-only; edited photos go only into `output/`; photos are only ever made smaller, never larger; the shooting location is removed when a photo is saved; Harness opens the result in Preview for you when it's done; and photos are never uploaded.

Then **start another new conversation with `~/Photo-Work` as the workspace** and send:

```text
First read AGENTS.md in this workspace. In your own words, tell me which folder must not be touched, where edited photos go, what the rule is for making photos smaller, and what you'll show me when you've finished.
Then run tools/photocraft --version. Don't change any files.
```

What it tells you should match the paragraph above. If it says it can't find AGENTS.md, check that the conversation's workspace really is `~/Photo-Work`, then try again.

### 4. Put in your first practice photo

Download the course practice photo: [practice-living-room.jpg](../../../assets/topics/artcraft/examples/practice-living-room.jpg). It's a living room picture that has been made darker on purpose (the original was generated by AI; it isn't a real photo). It's 1200 pixels wide and 800 high.

In Harness, say:

```text
Please copy ~/Downloads/practice-living-room.jpg into originals/ (copy it, don't move it), then tell me its width and height.
```

It should report **1200 × 800**.

### 5. Brighten it with one sentence

```text
Please make originals/practice-living-room.jpg a bit brighter, with natural colours, and save it as a JPEG in output/.
Follow the rules in AGENTS.md. When you're done, tell me where the new file is and what you did, then open the original and the new photo together in Preview.
```

Preview opens both photos. Check it yourself:

1. The new photo is clearly brighter than the original, and the colours haven't turned yellow or grey.
2. The new photo is in `output/`, and its name ends with a short note of what was done (because the rules are in Chinese, this may be Chinese, such as 调亮, "brightened").
3. The original is still dark: Harness only read it and didn't change it.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/01-before-after.jpg"
       alt="Two photos of the same living room side by side: the left one is dark, the right one is brighter, with clearer colours on the wall and sofa"
       width="1816" height="600" loading="lazy">
  <figcaption>Left: the practice photo. Right: the actual result after PhotoCraft's command-line tool brightened it (brightness +45, contrast +10, vibrance +10). The practice photo was made by darkening an AI-generated living room picture.</figcaption>
</figure>

### 6. If you don't like it, just say so

If something looks wrong, say what you see. For example:

- "It's still a bit dark. Make it brighter."
- "That's too bright; the view out of the window has gone white. Go back a little."
- "The colours look a bit yellow. Make them more natural."

It makes another new photo and doesn't overwrite the last one, so you can compare them in Preview. You don't need words like "brightness" or "contrast": just describe what your eyes see.

### 7. If the installation goes wrong, check these first

| What you see | Try this first |
|---|---|
| The download is slow or fails | Ask a family member to download the zip and `SHA256SUMS.txt` and send them; put them in Downloads and send the prompt from step 2 again |
| The hashes don't match | The file is incomplete or the wrong one; delete it and download again. Don't skip the check |
| macOS says it "can't be opened" or "is damaged" | Ask Harness to remove the quarantine flag from `photocraft-cli` only; see point 5 of step 2 |
| Harness says it can't find `tools/photocraft` | Check that the conversation's workspace is `~/Photo-Work`, then ask it to list what's in `tools/` |
| Harness doesn't follow the rules (for example, it changed the original or didn't open Preview) | Start a new conversation with `~/Photo-Work` as the workspace, ask it to repeat AGENTS.md back, then try again |

### Checklist

- [ ] `~/Photo-Work/` contains the `tools`, `originals` and `output` folders.
- [ ] The two hashes are exactly the same, and `tools/photocraft --version` shows a version number.
- [ ] `~/Photo-Work/AGENTS.md` is in place, and a new conversation can repeat the rules back.
- [ ] The practice photo is in `originals/` and measures 1200 × 800.
- [ ] With one sentence, I got the photo before and after brightening side by side in Preview.
- [ ] The original hasn't changed.

Next lesson: [Edit a photo with one sentence](02-one-sentence-edits.md).

For reference: [PhotoCraft website](https://getartcraft.com/apps/photocraft) · [Latest release](https://github.com/storytold/photocraft/releases/latest) · [GitHub repository](https://github.com/storytold/photocraft)
