---
title: Build a monthly budget with GridCraft
summary: Install GridCraft's app and command-line tool the way the photo lesson installed PhotoCraft, have the AI build a four-item monthly budget from a blank workbook (budget, actual, difference formula, totals), read the numbers back with cat and eval and verify them with check, change one actual figure and watch the formulas update, then export a PDF and CSV and open the workbook in Excel or Numbers.
zh_hash: e1e02ed3d5
---

The install routine from [Lesson 1 of the photo topic](01-install-and-first-photo.md) comes back here, this time for a spreadsheet tool. By the end you'll have a four-item monthly budget: budget, actual and difference for each item, with totals worked out by formulas. Change one actual figure and the difference and totals follow by themselves. Finish [Edit a photo with one sentence](02-one-sentence-edits.md) (photo Lesson 2) first.

GridCraft reads and writes `.xlsx` files and works much like Excel; `gridcraft-cli` is the same tool without a window, and Harness uses it to build the sheet, edit it and work out formulas. Open the finished file in Excel, Excel for the web or Numbers to check it. The command block is a record of what Harness actually runs, for reference; you don't need to type it. The items and amounts are made up, and all amounts are in yuan.

### 1. Create the spreadsheet workspace

Start a new Harness conversation and send this:

```text
Please create a spreadsheet workspace ~/Sheet-Work/ in my home folder, with tools/ and output/ inside.
Then write ~/Sheet-Work/AGENTS.md with four rules: only edit copies, and never overwrite an original; finished files go only in output/; after any change run check and report the result; when you're done, report the paths and open output/.
Create only these two folders and this one file. When you're done, list what's in ~/Sheet-Work/ and read AGENTS.md back to me.
```

Check it yourself: `output/` is for finished files, `tools/` for the command-line tool, and the four rules match what you sent.

### 2. Install GridCraft's app and command-line tool

**Start a new conversation with `~/Sheet-Work` as the workspace** and send this:

```text
Please install GridCraft the same way Lesson 1 installed PhotoCraft:
1. Find the latest release at https://github.com/storytold/gridcraft/releases/latest. Use curl to download the macOS Universal DMG (about 104.5 MB), the command-line zip (about 21 MB; its name looks like gridcraft-cli-0.20.0-macos-universal.zip) and SHA256SUMS.txt into ~/Downloads. Don't download anything that's already there.
2. Check the DMG and the zip with shasum -a 256 against the matching lines in SHA256SUMS.txt. If they differ, stop and tell me. Then mount the DMG, copy GridCraft.app into Applications, and eject the disk image.
3. Unzip into tools/ (keep the licence files) and make a wrapper script tools/gridcraft that uses exec to call the gridcraft-cli you unzipped, passing the arguments through unchanged. Make it executable.
4. Run tools/gridcraft --version. If macOS blocks the command-line tool, remove the quarantine flag from that file only; the app is notarised, so leave it alone.
Only change tools/ and these files in ~/Downloads. When you're done, report the version number, whether the two hashes match, whether the app is in Applications, and what's in tools/.
```

Check it yourself: the DMG and zip hashes match their lines in SHA256SUMS.txt; the version reads `gridcraft-cli 0.20.0` (a newer release will have higher numbers); `tools/` contains `gridcraft` and a folder with the version in its name. The DMG is about 104.5 MB and the command-line zip about 21 MB, both from GitHub. If the download is slow or fails in China, ask a family member abroad to fetch all three files and send them; put them in Downloads and send the prompt again.

### 3. Build the budget from a blank workbook, then read the numbers back

```text
Please create a monthly budget workbook and save it as output/budget-2026-12.xlsx: column A item, B budget, C actual, D difference.
Four items: 买菜 (groceries) 1200/1180, 交通 (transport) 300/320, 娱乐 (fun) 200/150, 水电 (utilities) 400/410. In column D use the formula budget minus actual.
Row 1 is the title 家庭预算（虚构）, "household budget (fictional)". Row 2 is the header row: 项目, 预算, 实际, 差额. Row 7 is the total row, with B7, C7 and D7 each using SUM over the four rows above.
When it's saved, read A1:D7 back to me with cat, then work out D4, B7, C7 and D7 with eval and tell me each result. Don't change any files.
```

The totals should be 2100 / 2060 / 40. Transport at −20 and utilities at −10 are negative, which means overspent; a positive difference is money left over. It should report D4 as −20, B7 as 2100, C7 as 2060 and D7 as 40. Check one yourself: 300 − 320 = −20.

### 4. Change one actual figure and watch the formulas follow

```text
Please change the actual spend on 买菜 (groceries) in output/budget-2026-12.xlsx from 1180 to 1250 and save it as output/budget-2026-12-revised.xlsx. Don't overwrite the original file.
Then run check on the new file and read A1:D7 back to me with cat.
```

Expect the groceries difference to become −50, and the budget total to stay 2100, the actual total to become 2130, and the difference total to become −30; `check` should report 7 formulas checked, 7 matched, and `round trip: all equal`.

Here is what Harness actually runs (for reference; you don't type it):

```sh
~/Sheet-Work/tools/gridcraft run --in output/budget-2026-12.xlsx --cmd 'cell.set={"cell":"C3","input":1250}' --out output/budget-2026-12-revised.xlsx --print A1:D7
~/Sheet-Work/tools/gridcraft check output/budget-2026-12-revised.xlsx
~/Sheet-Work/tools/gridcraft cat output/budget-2026-12-revised.xlsx --range A1:D7
```

Check it yourself: both files are in `output/`, and the original `budget-2026-12.xlsx` still shows 1180.

### 5. Export a PDF and CSV, then open the workbook in Excel or Numbers

```text
Please export the revised workbook to output/ as a PDF (the current sheet only) and a CSV (the displayed values), then open output/.
```

- Open the PDF in Preview: the Chinese text is complete and the table isn't cut off.
- Open the CSV in Numbers: the four rows and the totals are all there.
- Open `budget-2026-12-revised.xlsx` in Excel, Excel for the web or Numbers: the Chinese is fine, clicking D3 shows `=B3-C3` in the formula bar, and the totals read 2100 budget, 2130 actual and −30 difference.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/05-gridcraft-budget.png"
       alt="The Chinese budget PDF exported from GridCraft: four columns for item, budget, actual and difference, four rows plus a totals row of 2100, 2130 and −30"
       width="1359" height="810" loading="lazy">
  <figcaption>The budget PDF GridCraft actually exported: four rows, the difference formulas and the revised totals. The numbers and items are a made-up example.</figcaption>
</figure>

GridCraft's own notes say it was tried on Windows with 18 public synthetic fixtures plus 7 feature scenarios: 24 of the 25 saved files opened without a repair prompt, and there is no large real-world test set. So always open the finished workbook in real Excel once. `check` compares values, formulas, number formats, merged cells, tables and charts, but not fonts or fill colours, so don't expect the styling to survive perfectly. Only about 12% of the app's interface is in Simplified Chinese; this lesson doesn't rely on the interface.

### 6. If GridCraft goes wrong, check these first

| What you see | Try this first |
|---|---|
| The download is slow or fails | Ask a family member abroad to send the DMG, the zip and `SHA256SUMS.txt`; put them in Downloads and send step 2 again |
| The hashes don't match | The file didn't download completely; delete it and download again. Don't skip the check |
| The app or the command-line tool won't open | Check that both came from the release and that the app is in Applications; if the command-line tool is blocked, remove the quarantine flag from `gridcraft-cli` only |
| Excel offers to repair the file | Send the exact message to the AI, keep the original and make another copy before changing anything |
| Chinese characters are missing or show as boxes | Ask the AI to confirm it wrote Chinese, redo it with the system font PingFang SC, then look again in Excel |
| The formulas don't update | Ask the AI to work them out with `eval`; if `check` reports a mismatch, fix the formula rather than typing in a number |
| The AI says it can't find a file | Check that the conversation's workspace is `~/Sheet-Work`, then ask it to list `output/` |

### Checklist

- [ ] `~/Sheet-Work/` contains `tools/`, `output/` and the four-rule `AGENTS.md`.
- [ ] The hashes match and `tools/gridcraft --version` shows 0.20.0.
- [ ] The budget has four items with totals of 2100 / 2060 / 40, and a negative difference means overspent.
- [ ] After the change the totals are 2100 budget, 2130 actual and −30 difference, and `check` matches all 7 formulas with no round-trip difference.
- [ ] The PDF and CSV exported, and I looked at them in Preview and Numbers; I opened the xlsx in Excel or Excel for the web and the Chinese, formulas and totals were all correct.

Previous lesson: [Build a three-slide family presentation with DeckCraft](04-deckcraft-slides.md) · Next lesson: [Cut phone clips into a first version](06-filmcraft-first-cut.md). The prerequisite is [Edit a photo with one sentence](02-one-sentence-edits.md) (photo Lesson 2), and the install routine is in [Install PhotoCraft and edit your first photo](01-install-and-first-photo.md). For reference: [GridCraft website](https://getartcraft.com/apps/gridcraft) · [Latest release](https://github.com/storytold/gridcraft/releases/latest) · [GitHub repository](https://github.com/storytold/gridcraft)
