---
title: Edit by handle, save a copy and check it
summary: Use three plain-language messages to plan, execute and check. Harness runs attedit, properties.set, move, erase and saveas; Dad only confirms and checks.
zh_hash: af63fed15d
---
In this lesson you start changing the drawing. You only need to send three messages: **ask for a plan, approve it, then check the result**. Harness runs the commands. Before it touches anything, it must give you the handles, the current values, the target values and the fidelity check, and then wait until you say "execute".

### 1. First message: just a plan

In the `~/CAD-Work` workspace, send:

```text
The workspace is ~/CAD-Work/. Read originals/sample-pfd.dxf without changing it, and don't change any files.
First copy the original to work/sample-pfd.dxf (copy only, no changes).
Then give me an edit plan with these goals (keep the new values in Chinese, exactly as written):
- change the NAME of V-101 from 「原料储罐」 to 「原料罐」;
- change the drawing title from 「糖浆配制工艺流程图」 to 「糖浆配制流程（审核版）」;
- move V-101 to the EQ-REVIEW layer;
- move TI-101 down by 10 units;
- delete TI-102.
For each item, give the handle, the current value, the target value, the command you'll run and how you'll check it.
Also explain how you'll run the fidelity check before any edit. Don't make any changes yet. Wait for me to approve.
```

(In English, the name change is from "raw material storage tank" to "raw material tank", and the title changes from "Syrup Preparation Process Flow Diagram" to "Syrup Preparation Process (Review Version)".)

It should first run `info`, `texts` and `drawing.inspect` to find the handles, then give you the plan. Go through it item by item:

- Are the handles right? (You can ask it where each one is, so you can find it in the app.)
- Are the new values what you want?
- Is it changing anything else along the way?
- Are you sure about the object it will delete?

If it starts editing straight away, tell it at once: "Stop. Just give me the plan first."

### 2. Second message: execute once you've approved

When you're happy with the plan, send:

```text
Execute the plan you just gave. Only change the copy in work/; don't touch originals/.
First run roundtrip --same-format on work/sample-pfd.dxf and put the report folder in work/roundtrip-sample.
If anything is lost from geometry, objects, table records or layouts, stop and report. Don't go on.
Once the fidelity check passes, make the edits in order, then use saveas to save the result as work/sample-pfd-edit-<today's date>.dxf in version 2018 format.
Report the exact command and the JSON result for every step. Don't use --in-place.
```

It will run `attedit`, `properties.set`, `move`, `erase` and `saveas`. If you see `error`, tell it to stop. If you see `nonPortableFonts`, that's a font warning, not a failed save.

### 3. Third message: re-read and check

```text
Re-read work/sample-pfd-edit-<date>.dxf without changing it. Please check:
1. The number of entities should be 61 (it was 62, and 1 was deleted).
2. The NAME of V-101 is 「原料罐」 and its layer is EQ-REVIEW.
3. The drawing title is 「糖浆配制流程（审核版）」.
4. The y coordinate of TI-101 has changed from 440 to 430.
5. TI-102 no longer exists.
6. Export two PNGs, before and after the edits, to preview/.
7. Report the sha256 of originals/sample-pfd.dxf to confirm the original hasn't changed.
Write the exact command and result for each check in notes/sample-pfd-修改.md.
```

(修改 in the file name means "edits".)

Open the two PNGs and compare them in the CADCraft app: layers, tag numbers, text and positions. The original's hash should match the one you recorded in Lesson 1.

### 4. Reference commands: editing and checking

Planning:

```sh
cp ~/CAD-Work/originals/sample-pfd.dxf ~/CAD-Work/work/sample-pfd.dxf
~/CAD-Work/tools/cad info ~/CAD-Work/work/sample-pfd.dxf
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf --cmd 'texts {"contains":"V-101"}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf --cmd 'drawing.inspect {"entities":true,"limit":80}'
```

Executing:

```sh
~/CAD-Work/tools/cad roundtrip ~/CAD-Work/work/sample-pfd.dxf --same-format --out ~/CAD-Work/work/roundtrip-sample
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf \
  --cmd 'attedit {"handle":"E4","values":{"NAME":"原料罐"}}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf \
  --cmd 'properties.set {"handles":["D5"],"text":"糖浆配制流程（审核版）"}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf \
  --cmd 'properties.set {"handles":["E4"],"layer":"EQ-REVIEW"}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf \
  --cmd 'move {"handles":["114"],"delta":[0,-10]}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf \
  --cmd 'erase {"handles":["123"]}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd.dxf \
  --cmd 'saveas {"path":"work/sample-pfd-edit-20261123.dxf","version":2018}'
```

Checking:

```sh
~/CAD-Work/tools/cad info ~/CAD-Work/work/sample-pfd-edit-20261123.dxf
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd-edit-20261123.dxf --cmd 'texts {"contains":"原料罐"}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd-edit-20261123.dxf --cmd 'texts {"contains":"审核版"}'
~/CAD-Work/tools/cad run ~/CAD-Work/work/sample-pfd-edit-20261123.dxf --cmd 'drawing.inspect {"entities":true,"limit":80}'
~/CAD-Work/tools/cad convert ~/CAD-Work/work/sample-pfd-edit-20261123.dxf ~/CAD-Work/preview/sample-pfd-edit.png
shasum -a 256 ~/CAD-Work/originals/sample-pfd.dxf
```

### 5. How to back out when something goes wrong

| What you see | What to do |
|---|---|
| Harness edits the drawing straight away | Say "Stop. Just give me the plan first." Ask it to restore the file or start again, editing only the copy |
| `attedit` reports an unknown tag | Ask it to check the spelling of the attribute tag with `texts` instead of guessing |
| `properties.set` reports `changed`, but the text is the same | It has probably changed the block reference rather than the attribute; ask it to use `attedit` instead |
| The entity count is wrong | A command may have run twice; start again from the copy you made before editing |
| The fidelity check reports lost geometry/objects | Treat this drawing as read-only: analyse it, but don't deliver any edits to it |
| Chinese characters are missing in the preview | Zoom in to make sure; if they really are missing, set `CADCRAFT_FONTALT`/`CADCRAFT_FONTFALLBACK` |
| The original's hash has changed | Stop at once and check whether anything was written to `originals/`; restore from your backup |

### Checklist

- [ ] I asked for a plan first and didn't let it edit straight away.
- [ ] Every item in the plan has a handle, a current value and a target value.
- [ ] The fidelity check was run and its result recorded.
- [ ] I only edited the copy in `work/`.
- [ ] The edits used `attedit`/`properties.set`/`move`/`erase`, and the result was saved as version 2018.
- [ ] Re-reading confirmed the entity count, new values, layer and position.
- [ ] The original's sha256 hasn't changed.
- [ ] There's one preview from before the edits and one from after.

Previous lesson: [Let Harness read the layers, blocks and text](02-read-a-drawing.md) · Next lesson: [Batch registers, cross-drawing checks and delivery](04-batch-and-deliver.md).

For reference: [CLI documentation](https://github.com/storytold/cadcraft/blob/main/docs/cli.md)
