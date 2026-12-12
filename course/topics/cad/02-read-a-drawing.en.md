---
title: Let Harness read the layers, blocks and text
summary: Ask Harness in plain language to read the layers, blocks, attributes, text and handles, with every finding traced back to evidence. Harness runs the commands; Dad checks the results.
zh_hash: 0f1a1d14a7
---
In the last lesson you installed the tools and looked at your first drawing. This lesson is about reading it accurately. You tell Harness clearly what you want, and it runs the commands. Your part is to make it show its evidence, and then check that evidence in CADCraft.

You don't need to memorise any commands. You can copy the prompts below as they are; the command blocks are a record of what Harness will run, for reference.

### 1. Start with an overview

In the `~/CAD-Work` workspace, send:

```text
Read originals/sample-pfd.dxf, but don't change it or any other file.
Run tools/cad info and report: the number of entities, the count for each entity type, the list of layers, the block definitions, textStyles, and readNotes and skipped.
List the full commands you actually ran first, then give your findings.
```

It should report **62 entities, 9 layers and 9 blocks**. The fields to look at:

| Field | What it means |
|---|---|
| `entityCount` | The number of entities in model space and the layouts |
| `counts` | Counts by type: Line, Polyline, Text, MText, Block Reference and so on |
| `layers` | Layer name, colour, linetype, and whether it's on/off, frozen or locked |
| `blocks` | Block definition names |
| `readNotes` / `skipped` | What was skipped while reading; if these aren't empty, find out why before going on |

If `readNotes` or `skipped` isn't empty, ask it to list what's there and record it in `notes/`. Don't carry on and guess.

### 2. Read the text and block attributes

```text
Keep reading originals/sample-pfd.dxf without changing it.
Run texts (limit 500) and give me the equipment and instrument tag numbers and names. For each one, include the handle, the layer and the original text.
Then list the drawing title, drawing number, revision and date from the title block separately, again with handles.
Don't infer how the pipes connect, and don't fill in missing tag numbers. If something isn't in the file, write "can't confirm from the file".
```

It should give you the equipment and instrument attributes, for example `TAG = V-101` and `NAME = 原料储罐` (raw material storage tank) on the block with handle `E4`, along with the title block text and its handles.

You can follow up and narrow it down:

```text
List only the text on the TITLE layer, and show me the exact command you ran.
```

### 3. Read the entities and handles

```text
Keep reading originals/sample-pfd.dxf without changing it.
Run drawing.inspect (entities: true, limit 80) and give me:
1. the number of entities on each layer;
2. the handle, layer and insertion point of each equipment and instrument block reference;
3. which entities are Polyline, Line, Text or MText.
Report only a summary and the key handles. Don't paste the whole JSON.
```

Make sure you understand these three fields:

- `type`: Block Reference, Polyline, Line, Text or MText.
- `layer`: which layer the entity is on.
- `handle`: the entity's unique ID in the file. You'll use it to find the entity when you edit it later. "Roughly over there" isn't good enough.

### 4. Make every finding show its evidence

Use this as the checking rule for the lesson:

```text
From now on, after every finding, state the evidence: the handle, the layer or the original text.
If a finding doesn't match, read the file again before you answer. Don't use "it looks like" in place of evidence.
If you can't confirm something from the file, write "can't confirm from the file".
```

Check its answers:

- Does every tag number have a handle?
- Does the title block information quote the original text?
- Is each layer's purpose judged only from its name and the entities on it?
- Has it presented any pipe connections as fact?

### 5. Check in the app

Open the CADCraft app and open the same DXF:

1. Look at the layer manager. The number of layers should match `info`.
2. Select a piece of equipment and check that TAG and NAME in its properties match Harness's report.
3. Pick 3 handles. Ask Harness where each entity is, then find it in the app and confirm.

Write the results of your own checks in `~/CAD-Work/notes/sample-pfd-阅读.md`:

```markdown
# sample-pfd reading notes
- Entities / layers / blocks:
- Equipment tag numbers and handles:
- Instrument tag numbers and handles:
- Title block information:
- readNotes/skipped:
- The 3 handles I checked:
```

### 6. A trap with block attributes

In `texts`, the `handle` shown for a block attribute is **the handle of the block reference**, not a separate handle for the attribute itself. When you edit an attribute in the next lesson, Harness must use `attedit` on that handle, not `properties.set` on `text`. The next lesson tries both so you can compare.

### 7. Reference commands: reading

```sh
~/CAD-Work/tools/cad info ~/CAD-Work/originals/sample-pfd.dxf
~/CAD-Work/tools/cad run ~/CAD-Work/originals/sample-pfd.dxf --cmd 'texts {"limit":500}'
~/CAD-Work/tools/cad run ~/CAD-Work/originals/sample-pfd.dxf --cmd 'texts {"layer":"TITLE"}'
~/CAD-Work/tools/cad run ~/CAD-Work/originals/sample-pfd.dxf --cmd 'drawing.inspect {"entities":true,"limit":80}'
```

### Checklist

- [ ] Using only plain language, I got Harness to report the number of entities, layers and blocks.
- [ ] The numbers from `info` match the app.
- [ ] Every tag number and piece of title block information from Harness has a handle or the original text.
- [ ] I picked 3 handles and checked their positions in the app.
- [ ] `readNotes`/`skipped` are recorded or explained.
- [ ] `notes/sample-pfd-阅读.md` is written.
- [ ] I haven't treated the AI's guesses as facts from the file.

Previous lesson: [Install CADCraft and its command-line tool](01-install-and-inspect.md) · Next lesson: [Edit by handle and check the result](03-edit-and-verify.md).

For reference: [CLI documentation](https://github.com/storytold/cadcraft/blob/main/docs/cli.md) · [MCP documentation](https://github.com/storytold/cadcraft/blob/main/docs/mcp.md)
