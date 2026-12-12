---
title: Edit a photo with one sentence
summary: On the practice photo, first do one thing at a time (crop it square, add a line of Chinese text), then do brightening, cropping, shrinking and captioning in one sentence to make a photo ready for WeChat. Finally, try it on a photo of your own.
zh_hash: b780fde727
---
In the last lesson you installed PhotoCraft and brightened a photo. This lesson is about *how to ask*. First you ask for one thing at a time and get to know the results; then you put several things into one sentence and make a photo you can send straight to WeChat (China's main messaging app).

You'll need the practice photo `practice-living-room.jpg` (1200 × 800) that you put in `originals/` last time.

To check a photo's size in Preview: open the photo and press `⌘I (Command + I)` to open the Inspector, which shows the width and height in pixels.

### 1. Open the photo workspace

Every time you edit photos, **start a new Harness conversation with `~/Photo-Work` as the workspace**. That way Harness reads the workspace rules first: it knows the originals mustn't be touched and where the photos go.

### 2. Crop it square

```text
Please crop originals/practice-living-room.jpg to a square, keeping the whole sofa in, and save it to output/.
When you're done, tell me the new photo's width and height and open it in Preview.
```

Check it yourself:

- The whole sofa is there; no part of it has been cut off.
- Press `⌘I` to see the size. It should be **800 × 800**: the original is 800 high, so that's the largest square it can be.

### 3. Add a line of Chinese text

The caption below means "Weekend living room · 26 December". Keep it in Chinese: this is how you check that Chinese characters come out complete.

```text
On the square photo you just made, add a line of text: 周末的客厅 · 12 月 26 日
Put it on the wall in the top-left corner, in a colour that stands out clearly against the wall, without covering the sofa. Save it as a new photo, don't overwrite the last one, then open it in Preview.
```

Check it yourself: in Preview, press `⌘+ (Command + plus)` to zoom in and read every character. The Chinese characters and numbers should all be complete, with no boxes or missing characters.

### 4. Make a photo for WeChat with one sentence

So far it has been one thing at a time. Once you're comfortable, you can put several things into one sentence:

```text
Please use originals/practice-living-room.jpg to make a photo for WeChat:
make it a bit brighter, with natural colours; crop it to a square, keeping the whole sofa in; make it a suitable size for WeChat (the long side no more than 1600 pixels, and don't enlarge a photo that's already smaller);
add a line of text 周末的客厅 · 12 月 26 日 on the wall in the top-left corner, in a colour that's easy to read; remove the shooting location and other details; save it as a JPEG in output/.
When you're done, tell me what you did at each step and the new photo's size, then open the original and the finished photo together in Preview.
```

It should tell you that after cropping the photo is 800 × 800, already smaller than 1600, so it **didn't enlarge it**. If it did enlarge it, remind it of the rule "only shrink, never enlarge" and ask it to do it again.

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/02-wechat-square.jpg"
       alt="A brightened square photo of the living room with the whole sofa in it; on the wall at the top left is a line of dark grey Chinese text: 周末的客厅 · 12 月 26 日"
       width="800" height="800" loading="lazy">
  <figcaption>The actual result from PhotoCraft's command-line tool: brightened, cropped to 800 × 800 and captioned in Noto Sans CJK SC, a font that comes with the tool. The practice photo was made by darkening an AI-generated living room picture.</figcaption>
</figure>

### 5. If it looks wrong, say exactly what you see

The position, colour and size the AI picks may not be what you had in mind. Say what's wrong:

- "The text is too small. Make it bigger."
- "The text is covering the curtain. Move it a bit to the right."
- "The text colour is too pale; I can't read it."
- "Make me two versions: one with the text at the top left and one with it at the bottom, and I'll choose."

Each time it saves a new photo and doesn't overwrite the earlier ones. When you're done, just tell it which one you've chosen.

### 6. Try it on your own photo

Once you're comfortable, use one of your own photos:

1. On your iPhone, select the photo and send it to this Mac with AirDrop. It appears in Downloads.
2. In Harness, say:

```text
Please copy the newest photo in Downloads into originals/ and tell me its file name and size.
Then make a WeChat version: a bit brighter; the long side no more than 1600 pixels; remove the shooting location and other details; save it as a JPEG in output/.
When you're done, open the original and the finished photo together in Preview.
```

iPhone photos are usually about 4000 pixels wide, so this time it should really shrink the photo to 1600 on the long side. Your own photos stay only on this Mac, in `~/Photo-Work/`. Don't send them to the course and don't upload them anywhere.

### Checklist

- [ ] The square photo is 800 × 800, with the whole sofa in it.
- [ ] Zoomed in, the Chinese text is complete, with no missing characters.
- [ ] One sentence produced a WeChat photo, and it told me it didn't enlarge the photo.
- [ ] At least once, I said what was wrong and it saved a new photo.
- [ ] I made a WeChat version of one of my own photos and looked at it in Preview.

Previous lesson: [Install PhotoCraft and edit your first photo](01-install-and-first-photo.md) · Next lesson: [Process a set of photos in one go](03-batch-photos.md).
