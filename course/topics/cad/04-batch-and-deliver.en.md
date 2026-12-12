---
title: Batch registers, cross-drawing checks and delivery
summary: Ask Harness in plain language to build a read-only register for a set of drawings and list queries across them. Then pick one low-risk drawing, edit it with "plan, execute, check" and deliver it.
zh_hash: 8e9f94de2a
---
Once you can read and edit a single drawing accurately, the time-consuming part is looking at a whole set of drawings together. In this lesson you still only describe the task. Harness processes the whole batch and puts together the register. Your part is to judge the queries it raises, choose which drawing to edit and do the final check.

### 1. Put the set of drawings in the workspace

Put copies of 3–5 related drawings into `~/CAD-Work/originals/`, named by drawing number. You can also ask Harness to copy them and list the files it can see.

This step is read-only analysis. Don't edit any drawings yet.

### 2. Build a read-only register with one request

```text
The workspace is ~/CAD-Work/. Read all the DWG/DXF files in originals/ without changing any of them.
For each drawing, run info and texts (limit 500), and save the raw output to notes/<drawing number>-info.json and notes/<drawing number>-texts.jsonl.
Then create notes/ledger.md with one row per drawing: file, number of entities, number of layers, equipment tag numbers, instrument tag numbers, readNotes/skipped, and remarks.
Tell me the commands you actually ran first, then give me the register. If a drawing can't be read in full, say so clearly. Don't skip it.
```

The commands it runs (for reference):

```sh
cd ~/CAD-Work
for f in originals/*.dwg; do
  name=$(basename "$f" .dwg)
  tools/cad info "$f" > "notes/$name-info.json"
  tools/cad run "$f" --cmd 'texts {"limit":500}' > "notes/$name-texts.jsonl"
done
```

If your drawings are DXF, change `*.dwg` to `*.dxf`. For each drawing, look first at:

- `entityCount` and `counts`: the number of entities and the mix of types;
- `layers`: the list of layers and the entities on each one;
- `readNotes` / `skipped`: whether anything couldn't be read in full;
- `texts`: the drawing title, drawing number, equipment and instrument tag numbers, and notes on the drawing.

### 3. Ask it only to list queries

```text
Read notes/ledger.md, notes/*-info.json and notes/*-texts.jsonl without changing them. Don't change any drawings.
Check across the drawings, but don't draw conclusions. Only list the items I need to check myself:
1. the same tag number with a different name or different parameters on different drawings;
2. equipment or instrument tag numbers that are duplicated, skip a number, or appear on only one drawing;
3. inconsistent layer names, title block revisions or drawing number formats;
4. anything in readNotes/skipped that wasn't read in full and may be missing content.
For each item, give the query, the evidence (file + handle + original text), why it's worth checking, and where I should look on the original drawing.
If you're not sure, write "to confirm". Don't make up tag numbers, and don't judge for me whether the process design is sound.
```

Go through the items one by one in `notes/cross-check-<date>.md`, and mark each as "confirmed", "not an issue" or "check against the original". If you haven't checked an item, write "to check". Don't write "passed".

### 4. Pick one low-risk drawing to edit

Choose one from the register: a simple drawing that you know well, with a clear-cut change (for example, one tag number's name or one piece of text).

Then use the **three plain-language messages** from the last lesson:

1. Ask it for a plan only (handles, current values, target values, fidelity check), without executing anything.
2. Say "execute the plan". Harness changes only the copy in `work/`. It must pass the roundtrip fidelity check first, and then uses `saveas` to save the result as version 2018.
3. Ask it to re-read the new file, check the entity count, the new values, the entities that shouldn't have changed and the original's hash, and export before and after PNGs.

### 5. Ask it to assemble the delivery folder

```text
Gather the files from this edit into work/<drawing number>-<date>/:
- the edited DXF;
- a DWG made with saveas, if needed;
- before.png and after.png;
- the roundtrip report;
- plan-notes.md, covering the input file and its sha256, the fidelity check result, the handle/old value/new value for every edit, the results of re-reading and checking, and anything left unresolved.
Only gather the files. Don't change originals/.
```

Harness drafts `plan-notes.md`. Go through it item by item against the app and the reports. Don't treat the AI's conclusions as already checked.

### 6. One last look

- Open the edited DXF in the CADCraft app. Compare it with `before.png` and `after.png`: layers, tag numbers, text and positions.
- If needed, open it once more in AutoCAD (CADCraft writes standard DWG/DXF).
- Real drawings, edit records and previews stay on your Mac in `~/CAD-Work/`. Don't commit them to the course repository.

### 7. About MCP

CADCraft also offers an official MCP server, which lets an agent call its tools directly. This course doesn't rely on it. Get comfortable with the CLI first, so that you can rerun every command and reproduce every report, and only then think about more automated ways of calling it. See the official [MCP documentation](https://github.com/storytold/cadcraft/blob/main/docs/mcp.md).

### Checklist

- [ ] A read-only register has been built for a set of 3–5 drawings.
- [ ] Harness reported the commands it actually ran and anything it couldn't read in full.
- [ ] The cross-drawing results contain only queries, evidence and suggested places to check.
- [ ] Every query is marked confirmed, not an issue, or check against the original.
- [ ] The chosen drawing was edited with "plan, execute, check".
- [ ] The fidelity check passed, edits were written only to `work/`, and the original's hash hasn't changed.
- [ ] The delivery folder contains the edited file, before and after previews, the roundtrip report and `plan-notes.md`.
- [ ] I've checked it by eye in CADCraft or AutoCAD.

Previous lesson: [Edit by handle and check the result](03-edit-and-verify.md) · Back to the topic: [Talking to your drawings](index.html).

For reference: [CLI documentation](https://github.com/storytold/cadcraft/blob/main/docs/cli.md) · [CADCraft website](https://getartcraft.com/apps/cadcraft)
