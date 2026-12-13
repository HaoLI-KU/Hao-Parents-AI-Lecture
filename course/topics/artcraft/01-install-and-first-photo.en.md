---
title: Install PhotoCraft and edit your first photo
summary: Have Harness download, check and install both the PhotoCraft app and its command-line tool in one go, put the photo workspace rules in place, then brighten a dark practice photo with one sentence and compare before and after in Preview.
zh_hash: 536dc9c140
---
This lesson does two things: Harness installs the photo tool, and you brighten your first photo with one sentence. This lesson installs the shared foundation for the Craft family: how to install an app and its command-line tool, how to put the workspace rules in place, and how to get the AI to change files. The other tools use the same routine, so it helps to have a family member nearby. After this, editing photos is just talking to Harness.

A few names first:

| Name | What it is |
|---|---|
| ArtCraft | The name for a set of free, open-source creative tools; PhotoCraft is one of them |
| PhotoCraft app | A photo editor with a window, similar to Photoshop; in this lesson you only open it to look at the result |
| `photocraft-cli` | PhotoCraft without a window. Harness uses it to edit photos |
| Preview | The image viewer built into your Mac, for looking at the edited photos |

The command blocks in this lesson are a record of what Harness actually runs, for reference. You don't need to type them. PhotoCraft is still an early version, so we **only ever edit copies of photos; the originals are never touched**.

### 1. Create the photo workspace

Open Harness, start a new conversation and send this:

```text
Please create a photo workspace ~/Photo-Work/ in my home folder, with three folders inside it: tools, originals and output.
Only create folders; don't touch any other files. When you're done, list what's in ~/Photo-Work/.
```

It should list these three folders:

| Folder | What goes in it |
|---|---|
| `originals/` | Photos you put in to be edited; read-only, never overwritten |
| `output/` | The edited photos |
| `tools/` | PhotoCraft's command-line tool and what you'll need later |

### 2. Install the PhotoCraft app and command-line tool

**Start a new Harness conversation with `~/Photo-Work` as the workspace** and send this:

```text
Please install PhotoCraft for me — both parts: the app with a window, and the command-line version photocraft-cli.
1. Find the latest release at https://github.com/storytold/photocraft/releases/latest, and use curl to download three files into ~/Downloads:
   PhotoCraft's DMG (its name looks like photocraft-<version>-macos-universal.dmg),
   the command-line package (photocraft-cli-<version>-macos-universal.zip),
   and the checksum file SHA256SUMS.txt. If they're already in ~/Downloads, don't download them again.
2. Work out the hash of the DMG and of the zip with shasum -a 256, and compare each with its line in SHA256SUMS.txt. If either one differs, stop and tell me; don't go any further.
3. Mount the DMG with hdiutil, copy PhotoCraft.app from it into /Applications with ditto, then eject the DMG.
4. Unzip the command-line package into ~/Photo-Work/tools/, keeping the licence files inside. Create a wrapper script ~/Photo-Work/tools/photocraft that uses exec to call the photocraft-cli you just unzipped, passing the arguments through unchanged. Make it executable.
5. Run tools/photocraft --version and open -a PhotoCraft. If macOS says the command-line tool can't be opened, remove the quarantine flag from that one photocraft-cli file only (xattr -d com.apple.quarantine) and try again.
Only change /Applications, ~/Photo-Work/tools/ and these files in ~/Downloads; don't change anything else.
When you're done, tell me: both version numbers, whether both hash lines are exactly the same, and whether the app opens.
```

Check it yourself:

- The two hash lines it reports are **exactly the same**.
- The version looks like `photocraft-cli 0.24.6 (3d66f4ef4, 2026-12-10)`; if there's a newer release, the numbers will be higher.
- The PhotoCraft app is open, and you can see PhotoCraft in the menu bar.
- `tools/` contains `photocraft` and a folder called `photocraft-cli-…-macos-universal`.

The app is about 412 MB and the command-line package about 143 MB, and both come from GitHub. If the download is very slow or fails in China, ask a family member somewhere with reliable access to GitHub to download all three files and send them to you with WeChat for Mac (China's main messaging app). Save them in Downloads, then send the prompt above again unchanged: it will skip the download and still check the hashes.

Harness runs commands like these (for reference; the version number will be whatever is current):

```sh
cd ~/Downloads
curl -LO https://github.com/storytold/photocraft/releases/download/v0.24.6/photocraft-0.24.6-macos-universal.dmg
curl -LO https://github.com/storytold/photocraft/releases/download/v0.24.6/photocraft-cli-0.24.6-macos-universal.zip
curl -LO https://github.com/storytold/photocraft/releases/download/v0.24.6/SHA256SUMS.txt
shasum -a 256 photocraft-0.24.6-macos-universal.dmg photocraft-cli-0.24.6-macos-universal.zip
grep -E 'photocraft(-cli)?-0.24.6-macos-universal' SHA256SUMS.txt
hdiutil attach -nobrowse ~/Downloads/photocraft-0.24.6-macos-universal.dmg
ditto /Volumes/PhotoCraft/PhotoCraft.app /Applications/PhotoCraft.app
hdiutil detach /Volumes/PhotoCraft
ditto -x -k ~/Downloads/photocraft-cli-0.24.6-macos-universal.zip ~/Photo-Work/tools/
cat > ~/Photo-Work/tools/photocraft <<'SH'
#!/bin/sh
exec "$HOME/Photo-Work/tools/photocraft-cli-0.24.6-macos-universal/photocraft-cli" "$@"
SH
chmod +x ~/Photo-Work/tools/photocraft
~/Photo-Work/tools/photocraft --version
open -a PhotoCraft
```

### 3. Put the workspace rules in place

Click this link to download the course template: [Photo-Work-AGENTS.md](../../../assets/topics/artcraft/examples/Photo-Work-AGENTS.md). It lands in Downloads. Then, in the same conversation, say:

```text
Please copy ~/Downloads/Photo-Work-AGENTS.md to ~/Photo-Work/AGENTS.md. Copy only that one file.
```

The rules say: `originals/` is read-only; edited photos go only into `output/`; photos are only ever made smaller, never larger; the shooting location is removed when a photo is saved; the result is opened in Preview for you when it's done; and photos are never uploaded. The app is only for opening a result to look at it; you don't work its interface.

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
2. The new photo is in `output/`, and its file name includes a short note of what was done, such as 调亮 ("brightened").
3. The original is still dark: Harness only read it and didn't change it.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/01-before-after.jpg"
       alt="Two photos of the same living room side by side: the left one is dark, the right one is brighter, with clearer colours on the wall and sofa"
       width="1816" height="600" loading="lazy">
  <figcaption>Left: the practice photo. Right: the actual result after PhotoCraft's command-line tool brightened it (brightness +45, contrast +10, vibrance +10). The practice photo was made by darkening an AI-generated living room picture.</figcaption>
</figure>

### 6. Open it in PhotoCraft

In Harness, say:

```text
Please open the photo you just made in output/ with PhotoCraft, so I can see it.
```

The PhotoCraft window appears, with tools on the left and layers on the right. You only need to look: is the photo brighter, do the colours look natural? In this lesson the AI doesn't change anything in that window. In the next lesson, changes will show up in the window while you watch.

### 7. If you don't like it, just say so

If something looks wrong, say what you see. For example:

- "It's still a bit dark. Make it brighter."
- "That's too bright; the view out of the window has gone white. Go back a little."
- "The colours look a bit yellow. Make them more natural."

It makes another new photo and doesn't overwrite the last one, so you can compare them in Preview. You don't need words like "brightness" or "contrast": just describe what your eyes see.

### 8. If the installation goes wrong, check these first

| What you see | Try this first |
|---|---|
| The download is slow or fails | Ask a family member to download all three files and send them; put them in Downloads and send the prompt from step 2 again |
| The hashes don't match | The file is incomplete or the wrong one; delete it and download again. Don't skip the check |
| The command line says it "can't be opened" or "is damaged" | Ask Harness to remove the quarantine flag from `photocraft-cli` only; see point 5 of step 2 |
| The PhotoCraft app won't open | In Applications, right-click it and choose Open; if that doesn't work, give Harness the exact words on screen |
| Harness says it can't find `tools/photocraft` | Check that the conversation's workspace is `~/Photo-Work`, then ask it to report what's in `tools/` |
| Harness doesn't follow the rules (for example, it changed the original or didn't open Preview) | Start a new conversation with `~/Photo-Work` as the workspace, ask it to repeat AGENTS.md back, then try again |

### Checklist

- [ ] `~/Photo-Work/` contains the `tools`, `originals` and `output` folders.
- [ ] The app opens; the two hashes are exactly the same; `tools/photocraft --version` shows a version number.
- [ ] `~/Photo-Work/AGENTS.md` is in place, and a new conversation can repeat the rules back.
- [ ] The practice photo is in `originals/` and measures 1200 × 800.
- [ ] With one sentence, I got the photo before and after brightening side by side in Preview.
- [ ] The original hasn't changed.

Next lesson: [Edit a photo with one sentence, and watch it happen in the app](02-one-sentence-edits.md).

For reference: [PhotoCraft website](https://getartcraft.com/apps/photocraft) · [Latest release](https://github.com/storytold/photocraft/releases/latest) · [GitHub repository](https://github.com/storytold/photocraft)
