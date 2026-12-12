---
title: Writing the project's entry point, roadmap and content rules
summary: Write AGENTS.md, ROADMAP.md and the standards, then open a new conversation to check what Harness actually read.
zh_hash: 1adb2e780c
---
In Lesson 4 you put the chosen Overleaf Chinese template and the first Word document in separate places. Today you write only the three Markdown files you need right now: the project entry point `AGENTS.md`, the roadmap `ROADMAP.md`, and the content-preservation rules `standards/word-conversion.md`. Markdown files open in any ordinary text editor. A line starting with `#` is a heading, and a line starting with `-` is an item in a list.

### 1. Tell six kinds of record apart

| Name | What question it answers | What this lesson does with it |
|---|---|---|
| `AGENTS.md` | What should Harness read first in this project, where may it make changes, and how should it report back? | Goes in the root of `Technical-Publishing/`, with the long-term boundaries and an index of files |
| `ROADMAP.md` | Which stage are we at, and what's the next small step? | Sets out the order: the checked template, converting the first section, then converting the rest in batches |
| Standard | What content or layout requirements have been agreed? | Start with a few settled rules in `standards/word-conversion.md` |
| Development | What important problems came up, and why was a particular fix chosen? | Created in Lesson 6 once there's a real decision, so it isn't filled in advance with made-up lessons |
| Skill | Which steps do you repeat next time you do the same kind of task? | Written in Lesson 6, after one conversion has been checked |
| Tests | How do you check that a change hasn't broken something that already worked? | Written in Lesson 6, from real compiles and checks |

In short: the entry point sets the boundaries, the roadmap tracks the stage, the Standard holds the requirements, the Skill holds the steps, the Tests check the work, and Development explains why decisions were made. `CLAUDE.md` is another file that some tools, and some Harness setups, may read as project instructions. This project uses a single `AGENTS.md` and doesn't keep a second copy of the same content. What matters is which files a new conversation on Dad's Mac actually reads. For reference: [Harness guide to project instructions](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/context/agent-instructions/README.md)

### 2. Let Harness draft them, and write them once Dad agrees

Open the one-page project brief from Lesson 1 that you saved on your Mac. Ask Harness to read it and the Lesson 4 folders, and **only to propose drafts in the conversation**. It shouldn't write any files yet.

```text
The current workspace is Technical-Publishing/. First read the project brief I wrote in Lesson 1, which is saved on this Mac. Then look through the template/ and projects/book-001/ folders without changing anything. If you can't find the project brief, ask me where it is. Don't guess what it says.
In this conversation, draft three files: AGENTS.md in the project root, ROADMAP.md, and standards/word-conversion.md. Don't create or change any files yet.
AGENTS.md should say which existing files to read first; that only working copies such as template/technical-book/ and projects/book-001/latex/ may be changed; that the originals and reference copies must never be overwritten; and that each round starts with a plan and ends with a report of what was checked.
ROADMAP.md should separate three stages: the Overleaf Chinese template, which has already been checked; the next step, converting a short section of the Word document; and later, converting the rest in batches and reusing the workflow. The Standard should contain only the content-preservation rules that are already settled. Mark any layout details that aren't decided yet as "to be decided".
List what you propose for each file and what it's based on. Then wait while I check it against the project brief and Finder.
```

Dad goes through the drafts line by line. Do the folder names really exist? Is the Word document's technical content treated as the input? Is the scope of the checked general template and of the project's own copy described correctly? Has an undecided font or figure style been written down as a rule by mistake? Once he's happy, tell Harness: "Write the three drafts we've just agreed, each to its own path. Create only the `standards/` folder that's needed, and don't touch anything else." Then open all three files from Finder and check them. If Harness can't write the files, Dad can paste the agreed text into a text editor on his Mac and save it himself.

You can start the three files from the **public examples** below, then change them to match Dad's own project brief and folders.

```markdown
# AGENTS.md | Project entry point
Read ROADMAP.md first; before converting anything, also read standards/word-conversion.md.
The originals, template/original-overleaf/ and projects/book-001/original/ are for reading and checking only. Never overwrite them.
In this round you may copy the template from template/technical-book/ into projects/book-001/latex/ as the project copy. The general template must not contain any private text.
Before you start, list the files you'll read and change and how you'll check them; when you finish, report the results and any open problems.
```

```markdown
# ROADMAP.md | Stages
Goal: convert the Word document faithfully, and build a Chinese LaTeX template and workflow that can be reused for years.
Now: the Overleaf template chosen in Lesson 3 has passed its checks for Chinese text, multiple chapters and the full feature set.
Next: convert a short section of book-001, compile it and check it item by item.
Later: convert the whole document in batches, check figures, tables and references, then reuse the template and workflow for the next document.
```

```markdown
# standards/word-conversion.md | Agreed rules
- Don't overwrite the Word original or the template originals, and don't change the reference copy inside the project.
- When converting, keep the body text, numbers, units, formulas, table data and technical conclusions.
- Tables may be laid out again. Figures may be redrawn, but only after a person approves, and the data and technical connections must not change.
- Keep a traceable link between the original's numbering and the LaTeX references. Keep language polishing separate from format conversion, and ask Dad before changing any wording.
```

Each of the three files does one job. `AGENTS.md` only gives the working boundaries and an index; it doesn't repeat the whole Standard. `ROADMAP.md` only records the stages. The Standard records requirements you can use again and again. If you find in Lesson 6 that a rule needs changing, check the real results first, then change the file.

### 3. Open a new conversation and check what it read

Close the current conversation, open a new Harness conversation from the project's root folder, and send this read-only prompt:

```text
First read AGENTS.md in the root of the current project, the ROADMAP.md it points to, and standards/word-conversion.md. Don't change any files or start converting yet.
In your own words, list the current stage, the next small step, the working copies you may change and the originals you must not overwrite. Give the relative paths of the files you actually read. If you can't find a file, say so. Don't fill in the gaps from memory.
I'll open the three Markdown files and the folders in Finder, check each point against them, and then decide on the next step.
```

Dad checks each point against the three files and Finder. If Harness didn't read them, first check that the Harness workspace is `Technical-Publishing/`. Then try again, giving the file paths explicitly, and note which files Harness loaded on your Mac. You're done when the new conversation gets the project stage and the boundaries around the originals right, and Dad can say where steps, checks and important decisions will each be kept from now on.
