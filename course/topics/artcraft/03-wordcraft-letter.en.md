---
title: Write a letter with AI
summary: Install the WordCraft app and command-line tool the same way as Lesson 1, set up a document workspace that only changes copies, have AI write a short letter to family and bold the closing line, export a PDF, then check the .docx in Word or Pages.
zh_hash: e435bb6f50
---
In Lesson 2 of this topic you edited copies of photos. This lesson moves from pictures to words: install WordCraft, have AI write a short letter to your family, change one thing, export a PDF, and check the result in real Word at the end.

WordCraft is a word processor like Word (in this lesson you only use the app to open the finished file and look at it). `wordcraft-cli` is the version without a window; Harness uses it to write, edit and convert files. You'll open the `.docx` in Word, Pages or Word for the web to check it. The command blocks are a record of what Harness actually runs, for reference; you don't need to type them. WordCraft is still an early version, so as before **only work on copies; the originals stay untouched**.

### 1. Create the document workspace

Start a new Harness conversation and send this:

```text
Please create a document workspace ~/Doc-Work/ in my home folder, with three folders inside it: tools, originals and output.
Then write a short ~/Doc-Work/AGENTS.md with just five rules:
1. Files in originals/ are originals: read-only, never overwritten.
2. To change a file, copy it into output/ first; finished files go only in output/.
3. Never overwrite an old file for the same job; save it under a new name.
4. Don't upload any files.
5. When you're done, report the file paths and open the result in WordCraft for me.
Create only these three folders and this one file. When you're done, read AGENTS.md back to me.
```

### 2. Install the WordCraft app and command-line tool

**Start a new conversation with `~/Doc-Work` as the workspace** and send this:

```text
Please install the WordCraft app and command-line tool, latest version.
1. At https://github.com/storytold/wordcraft/releases/latest, use curl to download the macOS dmg, the command-line zip (both names contain wordcraft and macos-universal) and SHA256SUMS.txt into ~/Downloads. Skip any file that's already there.
2. Check both files with shasum -a 256. If either doesn't match SHA256SUMS.txt, stop and tell me; don't install.
3. Open the dmg, copy WordCraft.app into Applications, then eject it. Unzip the command-line package into ~/Doc-Work/tools/ and keep the licence files.
4. Create a wrapper script ~/Doc-Work/tools/wordcraft that uses exec to call the unzipped wordcraft-cli, passing arguments through unchanged, and make it executable.
5. Run tools/wordcraft --version, then open the app once with open -a WordCraft.
Only change these three files in ~/Downloads, ~/Doc-Work/tools/ and WordCraft.app in Applications.
When you're done, tell me the version number, whether both files match SHA256SUMS.txt exactly, whether the app opens, and what's in tools.
```

Check it yourself: both files show **OK**; the version is `wordcraft-cli 0.21.0` (higher numbers mean a newer release); WordCraft is in Applications, and `tools/` holds `wordcraft` and a `wordcraft-cli-…-macos-universal` folder.

The two packages total about 474 MB (352.9 MB for the app, 120.9 MB for the command-line tool). If the download is slow or fails in China, ask a family member abroad to download all three files and send them with WeChat for Mac (China's main messaging app). Save them in Downloads and send the prompt from step 2 again: it will skip the download and still check the hashes. The app is signed and notarised, so it opens with a normal double-click. DeckCraft and GridCraft use the same routine later; only the names change.

### 3. Have AI write a letter, then change one thing

```text
Please write a short letter to my family, in Chinese.
To: my older sister (use this for the practice; replace it with whoever you actually want to write to).
What to say: the weather has turned cold, ask how things are with her, tell her I'm doing well, and invite her to dinner on New Year's Day.
Length: no more than 200 Chinese characters. Tone: plain and warm, no formal 此致敬礼 ("yours sincerely") closing. Put the last sentence on its own line and make it exactly 「等你们回来吃饭。」 ("Come back for dinner.").
First write a Markdown draft to ~/Doc-Work/output/letter.md, then convert it to output/letter.docx with tools/wordcraft.
Write only these two files and don't touch anything in originals/. When you're done, tell me the paths and the character count, and open the .docx in WordCraft.
```

Check it yourself: the title and paragraphs are there; no boxes or missing Chinese characters; the last sentence is on its own line; it's under 200 characters.

When it looks right, change one thing:

```text
Please change one thing only: bold the last sentence in output/letter.docx, 「等你们回来吃饭。」 ("Come back for dinner."), and leave every other word, punctuation mark and paragraph as it is.
Save it as output/letter-bold.docx; don't overwrite letter.docx. When you're done, read it back with tools/wordcraft text to confirm the words haven't changed, then open letter-bold.docx in WordCraft for me.
```

Check it yourself: the last sentence is clearly bold and everything else matches the previous version; `output/` now holds two .docx files.

Harness runs commands like these (for reference; the version number will be whatever is current):

```sh
cd ~/Doc-Work
tools/wordcraft convert output/letter.md output/letter.docx
tools/wordcraft run --file output/letter.docx --cmd 'select.text={"text":"等你们回来吃饭。"}' --cmd format.bold --save output/letter-bold.docx
```

### 4. Export a PDF and check it in real Word

```text
Please convert output/letter-bold.docx to output/letter-bold.pdf with --strict. If any character can't be drawn, stop and tell me; don't work around it.
When it's done, open the PDF in Preview and tell me the command you ran and the result.
```

In Preview, check the PDF: it fits on one page, the Chinese is complete, and the bold sentence is there. If the conversion mentions a substituted heading font (for example Cambria replaced by Times New Roman), that's a normal font substitution, not a missing character.

Now open `output/letter-bold.docx` in Word, Pages or Word for the web and check the Chinese, the paragraphs and the bold.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/03-wordcraft-letter.png"
       alt="The PDF page exported from WordCraft: a Chinese letter title, greeting, two paragraphs and a separate closing line in bold"
       width="1400" height="538" loading="lazy">
  <figcaption>The PDF WordCraft actually exported: complete Chinese, with the last sentence 「等你们回来吃饭。」 (\&quot;Come back for dinner.\&quot;) in bold. The letter is a made-up example.</figcaption>
</figure> **Don't skip this step**: WordCraft's own documentation puts DOCX fidelity at about 60%, and it hasn't been tested against a large set of real-world files. If something looks different, write it down before changing anything. If you're sending the letter to someone, send the PDF: its layout won't shift. If there's no Word or Pages on this Mac, use Word for the web (you'll need a Microsoft account), or ask a family member to open it in their Word and read it back to you.

### 5. If WordCraft goes wrong, check these first

| What you see | Try this first |
|---|---|
| The download is slow, fails, or a hash doesn't match | Ask a family member to download the dmg, zip and `SHA256SUMS.txt` and send them; put them in Downloads and send the prompt from step 2 again. If a hash doesn't match, delete the file and download it again; don't skip the check. |
| The app or command-line tool won't open | For the app, check it's in Applications and try `open -a WordCraft` again. For the command-line tool, remove the quarantine flag from `wordcraft-cli` only. Don't turn off macOS security. |
| The PDF has boxes, or `--strict` reports an error | Some character couldn't be drawn. Give Harness the exact error and ask it to try another font; don't drop `--strict`. |
| Harness can't find `tools/wordcraft` | Check the conversation's workspace is `~/Doc-Work`, then ask it to list what's in `tools/`. |

### Checklist

- [ ] `~/Doc-Work/` holds `tools`, `originals` and `output`, and `AGENTS.md` says what I asked for.
- [ ] The app opens; `tools/wordcraft --version` shows `0.21.0` or newer; both hashes match `SHA256SUMS.txt` exactly.
- [ ] `output/letter.docx` is complete in Chinese; `letter-bold.docx` bolds only the last sentence and leaves the rest alone, with the old file still there.
- [ ] `output/letter-bold.pdf` fits on one page with no missing characters, and I've opened the .docx in Word or Pages.

Previous lesson: [Edit a photo with one sentence](02-one-sentence-edits.md) · Next lesson: [Make a three-page family presentation with DeckCraft](04-deckcraft-slides.md).

For reference: [Latest WordCraft release](https://github.com/storytold/wordcraft/releases/latest) · [GitHub repository](https://github.com/storytold/wordcraft)
