---
title: Putting your files in a GitHub repository for the first time
summary: Sign up, create a private repository, use Harness to clone, commit and push, then check the permissions and that your files are there.
zh_hash: 054645a336
---
### 1. Create your own accounts and sign in

Each of you, on your own Mac, opens the [GitHub sign-up page](https://github.com/signup) and creates a personal account. Follow the instructions on the page to verify your email address. Once you're signed in, click your profile picture in the top-right corner and check that the username is yours. Do the sign-in, verification codes and permissions yourself. If you get stuck, stop and look at it together. [Creating an account on GitHub](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github)

### 2. When you create a repository, check who can see it first

Each of you opens [Create a new repository](https://github.com/new). Check that **Owner** is set to your own account. Dad could call his `technical-manual`, and Mum could call hers `my-first-repo`. In class, choose **Private** to start with. After you create the repository, check that the word **Private** appears next to its name.

| Option | Who can see it |
|---|---|
| Private | You and the people you give access to. Use this for Dad's manual and Mum's small project for now. |
| Public | Anyone can see the files in the repository and its public commit history. If you want to make one of your small projects public later, we'll first go through the files together and agree what to publish. |

Even in a private repository, only put files you're allowed to upload. For the manual, start with `.tex` files, Markdown rule files and sample charts that you've confirmed you can upload. Keep account details, keys and any internal documents you're not allowed to upload on your Mac only. Mum starts with her own set of made-up practice files. [About repository visibility](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)

<figure>
<img src="../../../assets/topics/version-control/illustrations/01-local-and-remote.svg" alt="How a folder on your Mac, its local .git commit history and the remote repository on GitHub fit together, with clone, commit and push marked" width="840" height="380">
<figcaption>Clone copies a GitHub repository onto your Mac; commit records a version on your Mac; push sends your commits back to GitHub.</figcaption>
</figure>

### 3. Learn a few words, then let Harness do the work

This section assumes DeepSeek Harness is already installed (finish [Lesson 2 of Getting started with AI](../ai/02-harness-setup.md) first).

- **clone**: copy a GitHub repository onto your computer, so you have a local project you can edit.
- **commit**: save a version on your computer, with a short note saying what changed.
- **push**: send your committed versions to a particular GitHub repository.
- **branch**: a separate line of changes. You can commit on your own branch first, and once you're happy, merge it back into `main`.

<figure>
<img src="../../../assets/topics/version-control/illustrations/02-branch-and-merge.svg" alt="Two branch lines, main and feature, with three commits on feature that are then merged back into main" width="840" height="380">
<figcaption>Commit on the feature branch, check there are no conflicts or missing pieces, then merge it back into main.</figcaption>
</figure>

1. Copy the address of your new repository. On your own Mac, choose an empty folder to practise in and ask Harness to clone the repository there. If GitHub asks you to sign in or give permission on your Mac, do that yourself, then let Harness carry on.
2. Open the folder you've just cloned. Dad copies in the manual files he has chosen. Mum copies in her `index.html`, or the practice files from the lesson where she made it. Copying leaves your original project where it was, and it still opens as before. Before you copy anything, check whether the repository has a `.gitignore` file. If it doesn't, create one that leaves out at least `.DS_Store`, key files and private drafts.
3. Tell Harness what you want in plain words. Ask it to list what it's about to upload. Check the list yourself, and only then agree to the push. If Harness can't run git itself, ask it for the commands, then open **Terminal** and run them one at a time yourself, checking the output each time.

```text
This local folder comes from the private GitHub repository I've just created. Please check the remote address and the repository owner, then list the files you plan to commit, the branch and the commit message. Only commit the project files I've just copied in and confirmed are OK to upload. Don't commit any keys, account details or private originals. Wait until I confirm before you commit and push. If you need me to sign in or give permission, stop and tell me first.
```

4. Go back to your browser and refresh your repository. Check that it still says Private, and that your files and commit message are there. Dad opens one of his manual source files, and Mum opens `index.html`. If you can see the file, you've done your first push.

[Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) · [Quickstart for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories)

This lesson only practises pushing files. Later, if you want the family to open one of your pages from a web address, we'll set up GitHub Pages separately and agree what gets published. [What is GitHub Pages?](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)
