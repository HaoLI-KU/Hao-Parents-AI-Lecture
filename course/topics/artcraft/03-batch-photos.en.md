---
title: Process a set of photos in one go
summary: Turn a set of iPhone photos (HEIC) into JPEGs, remove the shooting location and shrink them all in one go. Look first without changing anything, try one photo, then do the whole set, and finally count the files and spot-check a few.
zh_hash: 088dd27340
---
iPhones usually save photos in HEIC format, which some computers and websites can't open. Photos also often record where they were taken, so anyone you send them to can see where you were. In this lesson Harness processes a whole set of photos in one go: it converts them to JPEG, removes the shooting location and shrinks them to a size that suits WeChat.

You still just talk to it, as in the last lesson; the only difference is that it's a set of photos instead of one. The rule is: **look first without changing anything, then try one, then do the whole set**.

### 1. Put in a set of practice photos

Download the course's practice photo pack: [practice-iphone-photos.zip](../../../assets/topics/artcraft/examples/practice-iphone-photos.zip). It holds 3 HEIC photos: two are 2400 × 1600 and one is 1200 × 1200. They were made from AI-generated living room pictures and contain a made-up shooting location (near a park in Shanghai) so you can practise removing it.

**Start a new Harness conversation with `~/Photo-Work` as the workspace** and send:

```text
There's practice-iphone-photos in Downloads (it may be a zip, or it may already have been unzipped into a folder).
Please copy the photos inside it into originals/iphone-practice/ (copy them, don't move them; if it's a zip, unzip it first).
When you're done, tell me how many photos you put in.
```

It should report **3 photos**.

### 2. Look first, without changing anything

```text
Please only read the photos in originals/iphone-practice/; don't change anything.
Give me a table with each photo's file name, format, width and height, and whether it has a shooting location (check with mdimport and mdls).
```

Its table should show that all 3 are HEIC; IMG_0101 and IMG_0102 are 2400 × 1600 and IMG_0103 is 1200 × 1200; and all 3 have a shooting location (latitude about 31.08).

Looking first means you know which photos need shrinking and which don't before anything changes.

### 3. Write the recipe and try one photo

```text
Please write a batch recipe for WeChat and save it as tools/recipes/wechat.json:
convert to JPEG; shrink any photo whose long side is over 1600 pixels so the long side is 1600, keeping the proportions, and never enlarge a smaller one; remove the shooting location and other details.
First use it on IMG_0101 only, put the result in output/iphone-practice-wechat/, open it in Preview for me and tell me its size.
```

Check it yourself: the photo opens normally in Preview and isn't turned on its side. Press `⌘I (Command + I)` to see the size: it should be **1600 × 1067**.

If this one looks fine, carry on. If something's wrong, say what you see and ask it to change the recipe and try again.

### 4. Do the whole set

```text
The recipe is fine. Please use tools/recipes/wechat.json on all the photos in originals/iphone-practice/ and put the results in output/iphone-practice-wechat/.
Remember: only shrink, never enlarge. Photos smaller than 1600 just get converted and have their location removed; don't make them bigger.
When you're done, give me a table with each new file name and size and whether it has a shooting location, plus how many photos went in and how many came out. Then open the output folder.
```

Its table should look like this:

| Photo | New size | Shooting location |
|---|---|---|
| IMG_0101.jpg | 1600 × 1067 | None |
| IMG_0102.jpg | 1600 × 1067 | None |
| IMG_0103.jpg | 1200 × 1200 (not enlarged) | None |

### 5. Check it yourself

1. In the output folder it opened, count the files: **3 JPEGs**, the same number you put in.
2. Double-click one or two to open them in Preview: the right way up, normal colours, not blurry.
3. Press `⌘I` to see the size; it should match the table.
4. Take a look at `originals/iphone-practice/`: the same 3 HEIC photos are still there, none missing.

If the numbers don't match, a photo won't open, or it says "done" but can't give you the table, tell it what you see and ask it to look into it.

### 6. Use the same recipe next time

The recipe is saved in `tools/recipes/wechat.json`, so processing your own photos is easy from now on:

1. On your iPhone, select a set of photos and send them to this Mac with AirDrop. They appear in Downloads.
2. In Harness, say:

```text
Please copy the iPhone photos I've just received in Downloads into originals/<today's date>/,
then process them with tools/recipes/wechat.json and put the results in output/<today's date>-wechat/.
First tell me how many there are and how big each one is, then go ahead. When you're done, tell me the counts and open the output folder.
```

Replace `<today's date>` with the real date, for example `2026-12-26`. The finished JPEGs can go straight to WeChat; your own photos stay on this Mac.

### Checklist

- [ ] The 3 practice photos are in `originals/iphone-practice/`. I looked first without changing anything, and the table showed they had a shooting location.
- [ ] I tried one photo: it's 1600 × 1067 and the right way up.
- [ ] After the whole set there are 3 JPEGs, the small one wasn't enlarged, and none has a shooting location.
- [ ] The original 3 HEIC photos haven't changed.
- [ ] `tools/recipes/wechat.json` is saved, and I know how to use it next time.

Previous lesson: [Edit a photo with one sentence](02-one-sentence-edits.md).
