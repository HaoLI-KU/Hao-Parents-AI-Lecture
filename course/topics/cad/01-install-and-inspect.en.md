---
title: Install CADCraft and its command-line tool, then look at your first drawing
summary: Install the CADCraft app and cadcraft-cli once, hand the workspace rules to Harness, then read and preview your first fictional drawing with a single plain-language request.
zh_hash: 90dee63445
---
This lesson starts from scratch. You don't need CADCraft on your Mac already, and you don't need to know how to use Terminal. Once everything is installed, **you just describe the task in plain language and Harness runs the commands underneath** (Harness is the DeepSeek Harness AI agent you set up in [Lesson 2 of Getting started with AI](../ai/02-harness-setup.md)). Your part is to confirm the scope and check the results.

You'll install two things:

- **CADCraft app**: for opening drawings and checking them by eye.
- **cadcraft-cli**: the command-line tool Harness uses to read and edit drawings. It's the same version as the app and doesn't open a window.

This is the only lesson where you install anything by hand. From now on, reading and editing drawings happens in conversation. The command blocks in these lessons are a record of what Harness actually runs, for reference. You don't need to type them one by one.

Always work on copies of drawings. Real drawings stay on your Mac in `~/CAD-Work/` and never go into the course repository.

### 1. Create the workspace folders

Run this in Terminal, or give Harness this instruction: "Please create six folders inside `~/CAD-Work/`: `tools`, `config`, `originals`, `work`, `preview` and `notes`."

```sh
mkdir -p ~/CAD-Work/{tools,config,originals,work,preview,notes}
```

What each folder is for:

| Folder | What goes in it |
|---|---|
| `originals/` | Copies of the original drawings; read-only, never overwritten |
| `work/` | Edited files and intermediate copies |
| `preview/` | PNG/PDF previews |
| `notes/` | Reading notes, registers and check results |
| `tools/` | The command-line tool |
| `config/` | CADCraft's settings and logs, kept separate from your Mac's own settings |

### 2. Install the CADCraft app

1. Open the [CADCraft website](https://getartcraft.com/apps/cadcraft), or go straight to the [latest release on GitHub](https://github.com/storytold/cadcraft/releases/latest).
2. In the macOS downloads, find **`cadcraft-0.20.1-macos-universal.dmg`**. *Universal* means it runs on both Apple silicon and Intel Macs. If a newer version is out, the version number in the file name will be different.
3. Download `SHA256SUMS.txt` to your Downloads folder as well. You can ask Harness to check the download against it, or run this yourself:

```sh
cd ~/Downloads
shasum -a 256 cadcraft-0.20.1-macos-universal.dmg
grep cadcraft-0.20.1-macos-universal.dmg SHA256SUMS.txt
```

The two hashes must match exactly. If they don't, download the file again and don't install it.

4. Do this step by hand: double-click the DMG and drag **CADCraft** into Applications. Then eject the disk image from the Finder sidebar.
5. The first time you open it, macOS may say it can't verify the developer. If so, open Applications in Finder, Control-click CADCraft and choose **Open**. Or go to **System Settings → Privacy & Security** and click **Open Anyway**.
6. Once it's open, choose **CADCraft → About CADCraft** from the menu bar and check that the version is **0.20.1**. CADCraft needs macOS 11 or later; if your Mac is older, update macOS first.

You only use the app to view and check drawings. The command-line tool below is what Harness uses to read and edit them.

### 3. Install cadcraft-cli

1. On the same release page, download **`cadcraft-cli-0.20.1-macos-universal.zip`** and `SHA256SUMS.txt`.
2. Check the file (you can hand this to Harness):

```sh
cd ~/Downloads
shasum -a 256 cadcraft-cli-0.20.1-macos-universal.zip
grep cadcraft-cli-0.20.1-macos-universal.zip SHA256SUMS.txt
```

3. Unzip it into the workspace. Keep the LICENSE, README and font licence files that come with it:

```sh
unzip -q ~/Downloads/cadcraft-cli-0.20.1-macos-universal.zip -d ~/CAD-Work/tools
chmod +x ~/CAD-Work/tools/cadcraft-cli-0.20.1-macos-universal/cadcraft-cli
```

4. If macOS says the tool can't be opened or is damaged, remove the download quarantine flag (for this one tool only):

```sh
xattr -d com.apple.quarantine ~/CAD-Work/tools/cadcraft-cli-0.20.1-macos-universal/cadcraft-cli
```

5. Create a small wrapper script that always uses the workspace's config folder:

```sh
cat > ~/CAD-Work/tools/cad <<'SH'
#!/bin/sh
export CADCRAFT_CONFIG_DIR="$HOME/CAD-Work/config"
exec "$HOME/CAD-Work/tools/cadcraft-cli-0.20.1-macos-universal/cadcraft-cli" "$@"
SH
chmod +x ~/CAD-Work/tools/cad
~/CAD-Work/tools/cad --version
```

The last line should print `cadcraft-cli 0.20.1`. The app and the CLI must be the same version. If they aren't, download them again from the release page.

### 4. Give Harness the workspace rules

Download the course template [CAD-Work-AGENTS.md](../../../assets/topics/cad/examples/CAD-Work-AGENTS.md), put it at the top level of the workspace and rename it:

```sh
cp ~/Downloads/CAD-Work-AGENTS.md ~/CAD-Work/AGENTS.md
```

The template is written in Chinese; Harness reads it without any trouble. It sets these rules: `originals/` is read-only; edits go only into `work/`; Harness gives you a plan first and waits until you say "execute" (the template uses the Chinese word 执行, but "execute" in English works too); it runs a fidelity check before any edit; afterwards it reports the commands, handles and hashes; and real drawings never leave your Mac. Whenever you open a Harness conversation in `~/CAD-Work`, it reads these rules first.

Next, **start a new Harness conversation with `~/CAD-Work` as the workspace** and send this first test prompt:

```text
First read AGENTS.md in this workspace. In your own words, tell me which folders are read-only, where edits go, what you must do before changing a drawing, and what you must report when you've finished.
Then run tools/cad --version and tell me the path of the current workspace.
Don't change any files.
```

The rules it repeats back should match the template. If it didn't find AGENTS.md, check that the conversation's workspace really is `~/CAD-Work`, then try again.

### 5. Read your first drawing in plain language

Download the fictional course example into `originals/`: [sample-pfd.dxf](../../../assets/topics/cad/examples/sample-pfd.dxf). You can also ask Harness to copy it there.

Once it's in `originals/`, tell Harness:

```text
The workspace is ~/CAD-Work/. Read originals/sample-pfd.dxf without changing it:
1. Run tools/cad info and texts (limit 5), and tell me the exact commands you ran.
2. Report the number of entities, layers and blocks, plus the readNotes and skipped fields.
3. Run convert to write a preview to preview/sample-pfd.png.
4. Don't change the original.
```

Harness will run these commands (for reference):

```sh
~/CAD-Work/tools/cad info ~/CAD-Work/originals/sample-pfd.dxf
~/CAD-Work/tools/cad run ~/CAD-Work/originals/sample-pfd.dxf --cmd 'texts {"limit":5}'
~/CAD-Work/tools/cad convert ~/CAD-Work/originals/sample-pfd.dxf ~/CAD-Work/preview/sample-pfd.png
```

What to expect from the example: **62 entities, 9 layers and 9 blocks**. The `texts` output should include 「糖浆配制工艺流程图」 (Syrup Preparation Process Flow Diagram), the drawing's title. Open `preview/sample-pfd.png` and check that the Chinese text, the title block and the pipe lines all show up.

Next, record the original's hash. You'll need it later to prove the original hasn't been touched:

```sh
shasum -a 256 ~/CAD-Work/originals/sample-pfd.dxf
```

Write the output at the top of `~/CAD-Work/notes/sample-pfd-阅读.md` (阅读 means "reading"; this is your reading notes file).

<figure>
  <img src="../../../assets/topics/cad/examples/sample-pfd.png"
       alt="A fictional syrup-preparation process flow diagram rendered by CADCraft, in black lines on white, with Chinese labels and tag numbers including V-101, P-101, E-101, R-101 and T-101"
       width="2000" height="1000" loading="lazy">
  <figcaption>The fictional sample drawing, rendered with CADCraft. Its labels are in Chinese. It's for practice only and doesn't represent a real plant.</figcaption>
</figure>

### 6. If the install fails, check these first

| What you see | Check first |
|---|---|
| The hashes don't match | The download was cut off or it's the wrong file; download it again and don't skip the check |
| The app won't open | Control-click and choose **Open**; allow it in System Settings; check you're on macOS 11 or later |
| The CLI says it can't run | Run `chmod +x`; remove the quarantine flag; check the path is `~/CAD-Work/tools/...` and not a file inside the app |
| `cad: command not found` | Use the full path `~/CAD-Work/tools/cad`, not just `cad` |
| Harness says it can't find the tool | Check that the conversation's workspace is `~/CAD-Work`, then ask it to report the path to `tools/cad` |
| Chinese text shows as boxes | Zoom in on the preview; if needed, set a fallback font in the app, or add `CADCRAFT_FONTFALLBACK` to the `cad` script |

### Checklist

- [ ] The six folders in `~/CAD-Work/` are set up.
- [ ] The CADCraft app opens, and **About** shows 0.20.1.
- [ ] The CLI and the app are the same version.
- [ ] `~/CAD-Work/AGENTS.md` is in place, and a new conversation can repeat the rules back.
- [ ] The sample DXF is in `originals/`, and I've recorded the original's hash.
- [ ] With one plain-language request, I got Harness to report 62 entities and 9 layers and export a preview.
- [ ] I can point to the commands Harness actually ran.

Next lesson: [Let Harness read the layers, blocks and text](02-read-a-drawing.md).

For reference: [CADCraft website](https://getartcraft.com/apps/cadcraft) · [Latest release](https://github.com/storytold/cadcraft/releases/latest) · [CLI documentation](https://github.com/storytold/cadcraft/blob/main/docs/cli.md)
