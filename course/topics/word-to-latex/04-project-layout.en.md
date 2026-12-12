---
title: Keeping the template source, the general template and the project apart
summary: Set up the Technical-Publishing folder, keeping the original template, the working copy and the first Word document apart.
zh_hash: 22f0af2b73
---
In Lesson 3 you saved two things on your Mac: a copy of the Overleaf template you chose, and a Chinese technical book template that passed its checks. Today you put them into a long-term project structure and give the first Word document a workspace of its own. The real files, paths and Lesson 3 check records stay on Dad's Mac.

### 1. See the whole plan first, then build what you need today

`template/technical-book/` is the general template that you can copy again for a second document later. `projects/book-001/latex/` will hold the first document's project copy of the template, plus its chapters. Today you only add the folder for the Word reference copy, marked "Lesson 4" below. Everything else is created in the lesson where it's needed.

```text
Technical-Publishing/
  AGENTS.md                         Lesson 5: project entry point
  ROADMAP.md                        Lesson 5: roadmap of stages
  .agents/skills/
    word-to-latex/SKILL.md          created after it's tested in Lesson 6
    latex-template-engineering/     created later, when maintaining the template
    technical-writing-review/       created later, for separate proofreading
  standards/
    word-conversion.md              Lesson 5: content-preservation rules
    latex-writing.md                created once the template's layout rules settle
  template/
    original-overleaf/              Lesson 3: where the chosen template came from, plus a read-only copy
    technical-book/                 Lesson 3: the general Chinese template that passed its checks
  projects/
    book-001/
      original/                     Lesson 4: reference copy of the Word document
      latex/                        Lesson 6: this book's project copy and its converted chapters
      review/                       Lesson 6: records of content checks
      output/                       Lesson 6: compiled PDFs
    book-002/                       created only when a second document comes along
  development/                      created when there's an important technical decision
  tests/                            Lesson 6: conversion checks you can repeat
```

`original-overleaf/` keeps the original downloaded ZIP and notes on where it came from and its licence. Later changes never overwrite it. `technical-book/` is the Chinese template you built, and it holds none of the first Word document's private content. Even though the chosen template can be edited on Overleaf, the real Word document is only ever handled in the project on your Mac.

### 2. Find the source, the template and the Word document in Finder

1. Close the window and reopen `Technical-Publishing/` yourself. In `template/original-overleaf/`, find the chosen template's original ZIP and the note of where it came from. In `template/technical-book/`, find the main `.tex` file, the two chapters and the test sample that passed in Lesson 3. If your Lesson 3 working copy is somewhere else at the moment, first copy the whole folder into these two agreed places, and keep the original files so you can go back to them.
2. Go back to the Word original you confirmed in Lesson 1 and try opening it. Create `projects/book-001/original/` and put a copy of the whole Word file there to compare against. The example name is `source-document.docx`; the real file keeps the name Dad gave it. Don't upload it to this repository, and don't overwrite the file in its original place on your Mac.
3. On your Mac, write a short table of paths. Note the actual location of the original Word file, the Word reference copy inside the project, the copy of the Overleaf source, the Chinese template's main file and the latest PDF from Lesson 3. Close Finder and find each one again on your own.

### 3. Check the folders with a read-only prompt

Open `Technical-Publishing/` as the workspace in Harness and send the prompt below. You're not starting the conversion today, and you're not rewriting the template.

```text
Look through template/original-overleaf/, template/technical-book/ and projects/book-001/original/ in the current project, read-only. Don't modify, move, upload or delete any file.
Tell me whether the Overleaf source note and the original ZIP are in place, give the relative paths of the Chinese template's main file and its two separate chapters, and give the file name of the Word reference copy. Then point out which supporting files must come along when the template is later copied into projects/book-001/latex/. Report relative paths inside the project only. Don't copy out any of the Word document's text or any private full paths.
I'll find and check each item myself in Finder. If the real folders differ from the example in the lesson, list the differences as "to confirm". Don't guess.
```

Dad compares the Harness report with what he sees in Finder, then opens the Chinese template's main file and checks that it doesn't refer to `book-001`. You're done when you can explain why the general template, the template's source and the first document are each kept in their own place, and you have a table of the real paths. In Lesson 5 we'll write the project's entry point, its roadmap and the content-preservation rules.
