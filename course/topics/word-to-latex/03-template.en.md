---
title: Building a Chinese technical book template that compiles
summary: Choose an Overleaf template and adapt it into a Chinese template that covers chapters, figures, tables, formulas, TikZ, code and an index.
zh_hash: 569f1dd409
---
In Lesson 2 you compiled a two-chapter Chinese practice project and had a first look at the Overleaf template gallery. Today isn't about adding a cover to those two chapters. It's about turning the template you choose into **a Chinese technical book template that you can copy for the next Word document too**.

Start with two reference files:

- [Chinese technical book template (ZIP of the source)](../../../assets/topics/word-to-latex/examples/chinese-book-template.zip)
- [Preview of the compiled result (PDF)](../../../assets/topics/word-to-latex/examples/chinese-book-template-preview.pdf)

The reference template uses made-up content only. It's there to compare against, so you can see what a book should have. It **doesn't replace** the template you pick on Overleaf. Your job is to fill in whatever your own template is missing. If a document class and a package clash, keep the feature and find another way to build it. Don't delete chapters just to get it to compile.

### 1. See what a book needs

| Group | What a book usually has | How this lesson handles it |
|---|---|---|
| Front matter | Cover, copyright/edition page, preface, table of contents, list of figures, list of tables, notation/glossary | Build the skeleton first, and put all of these in the front matter |
| Main text | Parts/chapters/sections, chapter opening pages, headers and footers, page numbers, footnotes, lists, quotations | Use Chinese fonts and one consistent set of heading levels |
| Figures | Single figures, subfigures, side-by-side figures, captions, references from the text | Test images, subfigures, captions and cross-references once each |
| Tables | Three-line (booktabs-style) tables, fixed-width tables, numeric tables, wide landscape tables, tables that run over several pages | Use `siunitx` for numeric tables and `pdflscape` for landscape pages |
| Formulas/units | Numbered equations, multi-line aligned equations, SI values and units | Test equation numbers, `\qty` and a table with units once each |
| TikZ | Flowcharts/block diagrams, labelled coordinate plots, a timeline or a simple `pgfplots` chart | Keep each diagram's source in its own file, with one shared style |
| Code/notes | Code listings, line numbers, line wrapping, tip/warning boxes | `listings` + `tcolorbox` |
| References/links | PDF bookmarks, metadata, Chinese names for "figure", "table" and "equation" | `hyperref` + `cleveref` |
| Back matter | Appendices A/B, bibliography, index, glossary | Appendices and the index both appear in the table of contents |
| Handover | Template README, `latexmkrc`, compile command, version/licence, known issues | Write it all down so the next document can reuse it straight away |

Build the skeleton first, then add features one group at a time. Compile after each group. If a group doesn't work, stop there and don't move on to the next one. Fill in the checklist from what you actually see in the PDF. Don't tick anything just because the AI says "done".

### 2. Choose a template and keep a record of where it came from

Open the [Overleaf Books template gallery](https://www.overleaf.com/gallery/tagged/book) and look at two or three candidates together. Dad picks out the cover, body text, chapter headings and page headers he likes. Then check that the template:

- compiles normally on Overleaf;
- lets you download the complete source as a ZIP, not just a PDF;
- has files, packages and dependencies you can understand;
- states its licence on its page, and the licence allows you to adapt it for these lessons;
- supports XeLaTeX/`ctex`, or is easy to switch to Chinese;
- isn't too complicated, so you can add appendices, a bibliography and TikZ bit by bit.

Download the source ZIP from the project you've chosen. The source ZIP and the PDF are two separate downloads: a PDF is not the template's source. In a private place on Dad's Mac, create `Technical-Publishing/template/original-overleaf/` and `template/technical-book/`. The first holds the original ZIP, a note of the link it came from and an unzipped read-only copy. The second holds a copy of it that you can change. Check the chosen template's page for its actual licence and whether you may share it again. This course doesn't publish the source of the template Dad picks.

### 3. Build the book's skeleton

First get the *structure of the book* in place. Don't worry about the finishing touches yet. A working skeleton looks roughly like this:

```latex
\begin{document}
\frontmatter
\input{frontmatter/titlepage}
\input{frontmatter/copyright}
\input{frontmatter/preface}
\tableofcontents
\listoffigures
\listoftables
\input{frontmatter/notation}

\mainmatter
\input{chapters/chapter-01}
\input{chapters/chapter-02}

\appendix
\input{appendix/appendix-a}
\input{appendix/appendix-b}

\backmatter
\printbibliography[title=参考文献]
\printindex
\end{document}
```

`参考文献` is the Chinese heading for the bibliography; it stays in Chinese because readers of the book will see it.

At the same time, add:

- page setup: A4, inner and outer margins, binding offset;
- Chinese fonts: Song (a serif style) for body text, Hei (a sans-serif style) or Song for headings, and a monospaced font for code;
- page numbers: Roman numerals in the front matter, Arabic numerals in the main text, carrying on through the appendices;
- chapter opening pages, headers and footers, and how many heading levels the table of contents shows;
- a placeholder cover, a copyright/edition page, a preface and a notation/glossary page;
- two placeholder chapters in the main text and one placeholder appendix.

Get just this skeleton to compile before adding any content. You can compare directly with `main.tex` and `frontmatter/` in the reference template.

### 4. Finish the body text layout

Check each of these:

1. Chinese punctuation, mixed Chinese and English text, paragraph indents and line spacing;
2. chapter/section/subsection levels and the spacing between them;
3. footnotes, lists, quotations, and theorem/definition/example blocks;
4. captions below figures and above tables, or another placement used consistently;
5. page headers that show the chapter or section name, with page numbers that never repeat or skip.

You can use `amsthm` for theorem-style blocks:

```latex
\newtheorem{definition}{定义}[chapter]
\newtheorem{example}{例}[chapter]
```

`定义` means "Definition" and `例` means "Example". They stay in Chinese because they're printed in the book.

### 5. Add figures, tables, formulas and units

This group is where things most often *look* fine but don't actually work. Go through it item by item:

| Item | What made-up content to test with | What to check in the PDF |
|---|---|---|
| Single figure and subfigures | One diagram, plus two subfigures each with its own caption | Sharpness, subfigure numbering, main caption, references from the text |
| Three-line table | A sample table with decimals | Header row, every cell's data, numbers lined up |
| Wide landscape table | A table with a lot of columns | The landscape page is rotated correctly and the header is readable |
| Multi-page table | A data table that runs over several pages | The header repeats on each new page and rows don't break badly |
| Formulas | One numbered equation and one multi-line aligned equation | Numbering, alignment, references from the text |
| SI units | `12.5 mm`, `23 °C`, `4.2 kW/m²` | No numbers or units go missing, and table columns line up using S columns |

A `siunitx` example:

```latex
\qty{12.5}{\milli\metre}
\qty{23}{\celsius}
\begin{tabular}{S[table-format=2.1]S[table-format=2.1]}
\toprule
{长度 / \si{\milli\metre}} & {温度 / \si{\celsius}} \\
\midrule
12.5 & 23.0 \\
8.0  & 22.4 \\
\bottomrule
\end{tabular}
```

The column headings `长度` and `温度` mean "length" and "temperature".

Use `pdflscape` for landscape pages and `longtable` for long tables. Page through the PDF to check that the header and page number are the right way round on both.

### 6. Add TikZ, code and note boxes

For TikZ, make one flowchart first, then one labelled diagram with coordinates. The key points: **each diagram's source in its own file, one shared style, and one reference to it from the text**:

```latex
\tikzset{
  box/.style={draw=teal,fill=teal!8,rounded corners=2pt,
    minimum width=2.7cm,minimum height=1.1cm,align=center},
  arrow/.style={-{Latex[length=2.4mm]},thick,draw=teal}
}
\begin{tikzpicture}[node distance=1.1cm and 1.2cm]
  \node[box] (a) {采集输入};
  \node[box,right=of a] (b) {检查条件};
  \node[box,right=of b] (c) {执行任务};
  \draw[arrow] (a) -- (b);
  \draw[arrow] (b) -- (c);
\end{tikzpicture}
```

The three boxes read "collect input", "check conditions" and "run the task".

Then add:

- code listings with `listings`: line numbers, line wrapping and a caption. Put Chinese explanations in the body text, not inside the code;
- tip/warning boxes with `tcolorbox`, titled 「提示」 (Tip), 「注意」 (Caution) or 「核对」 (Check);
- one simple `pgfplots` chart or a timeline, to show the template can draw data charts and not just boxes.

Don't put code or technical data from the real Word document into the template. Use made-up examples only.

### 7. Add references, appendices and an index

- `hyperref`: PDF bookmarks, title, author, link colours;
- `cleveref`: Chinese names in cross-references: 图 (figure), 表 (table), 式 (equation), 章 (chapter) and 节 (section);
- bibliography: choose just one approach. The reference template uses `biblatex` + `biber`;
- appendices: after `\appendix`, add Appendix A (quick reference for diagrams and formulas) and Appendix B (terms and checklists), and make sure the appendices appear in the table of contents;
- index: `imakeidx` + `\index{}` + `\printindex`, with at least 10 entries;
- glossary: start with a table in an appendix. An automatic glossary with `glossaries` is optional; leaving it out avoids bringing in too many tools at once.

Appendix skeleton:

```latex
\appendix
\chapter{图示与公式速查}
\chapter{术语与检查表}
```

The two Chinese chapter titles are "Quick reference: diagrams and formulas" and "Terms and checklists".

If your Mac or Overleaf doesn't run `biber`/`makeindex` automatically, write down the compile command you actually used and the error. Don't skip the bibliography or the index and then record it as "passed".

### 8. Compile in two places, check and hand over the template

First compile on your Mac:

```sh
latexmk -xelatex main.tex
```

Then upload a working copy that contains **only made-up content** to your own Overleaf project and compile it once with XeLaTeX. Once both work, fill in the checklist item by item:

| Check | Result |
|---|---|
| Cover, copyright page, preface, table of contents, list of figures, list of tables | To check |
| Roman page numbers in the front matter, Arabic in the main text, continuing in the appendices | To check |
| Chinese punctuation, fonts embedded, no missing characters | To check |
| Single figures, subfigures, captions, references from the text | To check |
| Three-line tables, numeric tables, landscape tables, long tables | To check |
| Formulas, SI units, cross-references | To check |
| TikZ arrows, labels, size when printed | To check |
| Code listings, note boxes, theorems | To check |
| Bibliography, index, PDF bookmarks | To check |
| Compiles both on your Mac and on Overleaf | To check |
| Template README, version, licence, known issues | To check |

Finally, write a `README.md` for the template that covers:

- the engine and the compile command;
- what each folder holds;
- the features it includes;
- known limitations;
- where it came from and its licence;
- the version date.

You're done when Dad can find, in `template/technical-book/`, the main file, the two chapters, the appendices, TikZ, tables, code, the README and the latest PDF, and the checklist has no required items left open. Keep `original-overleaf/` read-only, and don't mistake the made-up sample for the Word document's text. In Lesson 4 this checked template goes into the long-term project folder, and the first Word document gets a workspace of its own.
