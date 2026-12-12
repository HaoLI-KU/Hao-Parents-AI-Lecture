---
title: Converting a short section of Word and keeping the method
summary: Convert a short section of Word faithfully into LaTeX, compile it, check it item by item, and write the steps that worked into a Skill.
zh_hash: 2f1a8ab59e
---
In Lesson 3 you chose and checked the Overleaf Chinese template. In Lesson 4 you set up the project folders, and in Lesson 5 you wrote the entry point, the roadmap and the content rules. Today you pick one subsection of the Word document on your Mac and go through the first full round: plan → do → compile and check → keep the method. The template already handles Chinese, so this lesson is all about converting this one passage faithfully. You'll widen the scope later.

### 1. Find the input and plan first

In the Word reference copy in `projects/book-001/original/`, choose a subsection that has a heading, body text and some numbers or units. On your Mac, note its heading and its page number or where the paragraph sits. Don't paste the original text into the public course repository. If Harness can't read the text of the Word file, Dad gives it the text of this subsection, or a working copy on his Mac, in a private conversation. He then asks it to say exactly what it was able to read.

```text
The current workspace is Technical-Publishing/. First read AGENTS.md, ROADMAP.md and standards/word-conversion.md. Then, without changing anything, look at the Word subsection I point you to in projects/book-001/original/, and at template/technical-book/. If you can't read the Word file, stop and tell me which passage you need me to give you.
This round covers only the one subsection I name. Start with a plan, and don't create or change any files. List the original heading and where it is; how you'll copy the general template checked in Lesson 3 into projects/book-001/latex/ as the project copy; the chapter files you plan to create; the compile entry point; and what needs checking in each of the three places: Word, LaTeX and PDF.
Don't change the original or the reference copy, and don't polish the technical wording. The book stays in Chinese: keep the Chinese text exactly as it is and don't translate it. For tables, formulas, figures and the original numbering, explain how you'll keep them and how they'll be checked. Wait until I've approved the plan before you do anything.
```

Dad checks the plan against the Word original and Finder: where the subsection starts and ends, the target paths, how the originals are protected and how the results will be checked. If the plan grows to a whole chapter, changes wording without being asked, or guesses at material Harness hasn't actually read, have Harness correct the plan before going on.

### 2. Convert and compile within the agreed scope

Only after the plan is approved, create `projects/book-001/latex/`, `review/` and `output/`, then send the prompt to start work. `template/original-overleaf/` and `projects/book-001/original/` always stay read-only. `template/technical-book/` stays as the general version that passed its checks in Lesson 3. Copy the whole template into `projects/book-001/latex/` as this book's project copy, and add the real chapters only to that copy, so the general template never refers to the private content of `book-001`.

```text
Following the plan I've just approved, convert only the Word subsection I named. First copy the checked template in template/technical-book/ in full to projects/book-001/latex/ as the project copy. In that copy, write this passage as a .tex chapter and include it from the main file. The book is in Chinese: keep the original Chinese text exactly as it is, without translating it. Keep the body text, numbers, units, formulas, table data and technical conclusions as they are. Don't polish or add to anything on your own, and don't redraw any technical relationships.
Change only projects/book-001/latex/. Don't change template/original-overleaf/, template/technical-book/ or the Word reference copy. If the real material has a structure the Lesson 3 template was never tested on, report the gap and what you suggest first. Don't extend the template on your own.
Actually compile the project copy. Report the files you changed, how you compiled, the path of the newest PDF, the first important error and any open problems. Once it compiles, put this PDF in projects/book-001/output/. I'll open the Word file, the .tex and the PDF to check them before deciding whether to record the method.
```

Dad opens the new PDF and checks its modified time and what it shows, so he isn't looking at an old version by mistake. If this passage needs something new from the template, note it down. Test the change on its own in the template working copy, then copy the template into the project again. Until it has compiled and the content has been checked, this lesson is still in progress.

### 3. Check by hand, with evidence

On your Mac, create `projects/book-001/review/segment-001.md`. For each item, note where it is in Word, which `.tex` file it's in, the PDF page number, the result of the check and anything still to deal with. Dad compares all three places himself. Don't let the AI pass its own conversion just by rereading its own work.

| What to check | How to compare |
|---|---|
| Headings, paragraphs and their order | Go through the Word original paragraph by paragraph and find each one in the `.tex` and the PDF |
| Numbers, units, formulas, technical conclusions | Check each one against the original. Better formatting is fine; rewritten content is not |
| Tables | Check the data in every row and column. The layout may change, but nothing may be left out |
| Figures and technical connections | Keep the original figure to check against. If it's redrawn later, first confirm the connections and parameters haven't changed |
| Numbering and cross-references | Record how each Word number maps to a LaTeX label and to what the PDF shows |
| Compiling the project | Open the PDF from this run and check that the Chinese text, the table of contents or references, and the parts you didn't change still read properly |

Write "not applicable" for anything this subsection doesn't have, and "to check" for anything you haven't checked yet. Don't mark those as passed. If the wording needs polishing, list your suggestions separately for Dad to approve. Don't mix them into this format conversion.

### 4. Keep the method that worked

This round produces four kinds of record. Keep them apart:

- `review/segment-001.md` holds the evidence from checking this document.
- `tests/word-segment-check.md` describes conversion and compile checks you can repeat: the entry point, how it was actually run, what you expect to see and this round's result.
- `development/decisions.md` is only for when you genuinely solved a conversion or reference problem. Record the problem, its cause, the fix you chose and how you checked it.
- General content requirements that have been checked stay in `standards/word-conversion.md`.

In future, Git will keep the history of changes to each `.tex` file; Development explains why important decisions were made.

You can start the two check records from the placeholder layout below. When you fill them in, use only the real results from Dad's Mac:

```markdown
# projects/book-001/review/segment-001.md
Word location: on this Mac, [page/section]; LaTeX file: [relative path]; PDF: [file and page]
Headings and paragraphs: to check; numbers and units: to check
Tables/figures/formulas/references: fill in passed, not applicable or to check, based on what this passage contains
Open problems: [the actual problem, or "none"]
```

```markdown
# tests/word-segment-check.md
Compile entry point: [the book-001 project copy's main file used this time]
How to repeat: [the compile command or steps Harness actually ran]
Expected: a new PDF is produced, this passage's heading and content read properly, and the table of contents or references appear as this passage requires
This run: [time of the run, PDF location, passed or the actual error]
```

Once this round has passed, ask Harness to draft the first reusable Skill:

```text
First read this round's Word subsection, the converted .tex, the newest PDF, projects/book-001/review/segment-001.md and tests/word-segment-check.md. Based only on the checks that actually passed, draft .agents/skills/word-to-latex/SKILL.md. Show me the draft in the conversation first, and wait for my approval before writing the file.
The Skill should record only the steps you can repeat next time you convert another subsection: find the original text, plan the matching files, change only the working copy, compile, compare with the original and record anything still to confirm. Refer to standards/word-conversion.md for the rules rather than copying out long passages. Don't turn any fix that hasn't been tested into a fixed step.
Also suggest the next small step for ROADMAP.md. If a stable new rule or a real technical decision came out of this round, tell me which file should be updated and why. Leave alone any file that doesn't need changing. I'll check all of this against this round's check records.
```

Below is just the bare shape of a Skill. Dad should write his own version from the steps this round actually proved. For reference: [Harness guide to project Skills](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md)

```markdown
---
name: word-to-latex
description: Faithfully convert a located Word subsection into the project's LaTeX working copy and check it
---
# Converting one subsection
1. Read the project entry point, the current roadmap and the content rules, then find the original text in Word.
2. List which source paragraphs go into which target .tex files first, and wait for a person to approve.
3. Change only the working copy, compile the current template and report the new PDF.
4. Compare Word, the .tex and the PDF, and record what passed, what's still to check, and any problems.
```

This lesson only creates the checked `word-to-latex` Skill. Later, template maintenance can grow into `latex-template-engineering`, and proofreading into `technical-writing-review`. Keep proofreading suggestions separate from format conversion, and Dad approves any change to the original wording. If Harness on your Mac doesn't pick up the new Skill, point it to the file directly and note what you found on your Mac. Don't count the Skill as finished just because Harness is supposed to detect it.

You're done when Dad can show a new PDF compiled from the project copy of the checked `technical-book/` template, along with the matching `.tex`, a record of every check, and a compile check you can repeat. Only after that passes do you save the Skill and note the next passage, or the next piece of template work, in `ROADMAP.md`.
