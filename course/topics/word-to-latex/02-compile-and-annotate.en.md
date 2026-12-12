---
title: Compiling Chinese LaTeX and annotating the PDF
summary: Compile a Chinese PDF on your Mac, leave an annotation tied to a spot on the page, change the source, compile again and check the result.
zh_hash: de653a2245
---
This lesson uses a made-up Chinese LaTeX manual with two chapters. The aim is to go round the whole loop once: open the project, compile it, leave an annotation on the PDF, find the matching place in the source, change it, compile again and check the PDF. Then you can take the same method to your own technical document.

### 1. Open a practice copy

1. Download the [Chinese manual practice project (ZIP)](../../../assets/topics/word-to-latex/examples/chinese-manual.zip) and unzip it into **Documents** in Finder. Keep the original ZIP and work only in the unzipped `chinese-manual` copy.
2. Open the whole practice folder in DeepSeek Harness, and make sure the workspace points to the unzipped copy.

Give Harness the task below. It should actually run the compile and tell you where it saved the new PDF.

```text
The current workspace is a Chinese LaTeX practice copy that I've just unzipped. First look at main.tex and the chapters/ folder, and work out which file is the compile entry point and how it brings in the two chapters.
Compile the main file with XeLaTeX from the MacTeX already installed on this Mac, running it enough times for the table of contents to update. Actually run it, then tell me the path of the PDF this run produced and whether the compile succeeded.
If it fails, point out the first important error in the log and the file it involves. Make only the fixes you need, and only inside this practice copy, then try again. If you need to install software or change any system settings, ask me first.
I'll open the PDF from this run and check the cover, the table of contents and the two Chinese chapters.
```

When it has finished, open the PDF that Harness reported and check the cover, the table of contents and both Chinese chapters. Check the file's modified time to make sure it comes from this compile, not an older one.

### 2. Leave an annotation tied to a spot on the page

1. In the Harness preview, make sure the `dsh-quote-annotate-pro` plugin is turned on. Select the title on the cover and add this annotation: change it to 「爸爸的技术手册练习」 ("Dad's technical manual practice").
2. In the list of annotations, check that the selected text is right, then send the annotation to the current conversation.

Once the selected annotation has been sent, you can carry on giving instructions in the same conversation.

```text
Read the PDF annotation I've just sent. Before changing anything, tell me the original text it selects, which .tex source file that text is in, and the exact wording you plan to change it to. Keep the new title in Chinese, exactly as written in my annotation.
Wait until I've checked the location. Then change only that one place and compile the main file again. Tell me the path of the PDF produced this time.
I'll open the new PDF and check that the title has changed and that the table of contents and both Chinese chapters still read properly.
```

Dad checks the location Harness found against `main.tex`, then lets it make the change and compile again. Open the new PDF and check the new title, the table of contents and both chapters. If the annotation plugin can't find the spot on your Mac, just give Harness `main.tex` and the original title text, and practise with the same steps: locate, change, compile again.

### 3. Know where to find templates later

Today you used the Chinese LaTeX practice files that come with the lesson. Next lesson, we'll look through the [Books category](https://www.overleaf.com/gallery/tagged/book) of the [official Overleaf template gallery](https://www.overleaf.com/gallery) with Dad, pick a template he likes, and use made-up content to turn it into a multi-chapter Chinese technical book that compiles. Today, just browse the layouts and learn where to find them. You don't need to decide on one yet.

This lesson is done when Dad can select text in the Harness preview, submit an annotation, and see the new title in the recompiled PDF. Check that the table of contents and both chapters still read properly. In Lesson 3 we'll choose an Overleaf template and build the Chinese technical book template that the rest of the course uses.
