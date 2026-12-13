---
title: Polish the film and export it
summary: Add transitions, a Chinese title card and end card, captions and music to the first version, with the music ducking under speech; drag one thing yourself in the window and ask for one more change; then export an MP4 you can send to family and watch it once on the Mac and once on the phone.
zh_hash: 6e315cedbf
---
The first version has its order. This lesson turns it into a short film you can send out: transitions, a title card and an end card, captions and music, then an exported MP4. The caption text has to be spoken to the AI or typed for it — this version of FilmCraft can't transcribe audio by itself.

You'll need the project from the last lesson, `~/Film-Work/projects/spring-walk.fcproj`, and the clips in `~/Film-Work/clips/`. If you closed the FilmCraft window since, first have Harness start the bridge again.

### 1. Open the project and check it's still there

**Start a new Harness conversation with `~/Film-Work` as the workspace** and send this:

```text
Please use MCP to open ~/Film-Work/projects/spring-walk.fcproj, show the timeline in the FilmCraft window, and tell me how long it is now and how many shots it has.
If the MCP tools aren't there, quit the open FilmCraft first (⌘Q), then start it with FILMCRAFT_CONTROL_TOKEN=$(cat ~/Film-Work/tools/mcp/token) /Applications/FilmCraft.app/Contents/MacOS/FilmCraft --control 9886, and wait for the window.
```

It should report the total length and the number of shots, and you should see last lesson's timeline in the window.

### 2. Add transitions, a title card and an end card

```text
Please add a 15-frame cross dissolve at each of the three edit points.
Then add a Chinese title card 春天的周末 ("A spring weekend") with the subtitle 一部虚构的家庭短片 ("a fictional family film"), over the first 5 seconds from 0; and an end card 给小花园 ("for the little garden") over the last 4 seconds, white text on black. All of this text is Chinese; please make sure every character comes out complete.
When you're done, show me a screenshot of one frame of the title card and one of the end card.
```

Check the screenshots: the Chinese is complete, with no boxes; the title doesn't cover the main picture; the end card stays up long enough to read.

### 3. Add captions

First tell it the captions you want; if the narration is your own recording, write down the sentences as you remember them. For example:

```text
Please add Chinese captions to this film, using these four sentences, with the timing roughly lined up with the narration:
1. 去年冬天，我们在上海的家附近散步。 ("Last winter we walked near our home in Shanghai.")
2. 那天风很大，梧桐树的叶子落了一地。 ("The wind was strong that day, and plane-tree leaves covered the ground.")
3. 妈妈说，等春天来了，我们再去那个小花园看看。 ("Mum said that when spring came we'd go and see that little garden again.")
4. 现在，春天真的来了。 ("And now spring really is here.")
Import these four lines with transcript.set (don't use automatic transcription — this version doesn't have it), then generate the caption track with transcript.createCaptions.
Use PingFang SC, white text on a semi-transparent black background, at the bottom of the frame.
When you're done, show me the caption track and export the SRT to output/.
```

Check: the captions appear on the timeline; drag the playhead in the window to a place with narration and the caption should show; the Chinese is complete. The captions stay in Chinese because that's what your family will read on screen.

### 4. Music and automatic ducking

Use a piece of music you have the right to use (your own recording of background sound, a track you bought, or free music that's explicitly allowed). Copy the file into `~/Film-Work/clips/`, then say:

```text
Please put the music from clips on track A1, running under the whole film. Label that clip music and label the narration track dialogue.
Generate ducking with essentialSound.generateDucking, so the music drops automatically while someone is speaking.
If the music is too quiet or too loud, adjust the music level and let me hear it again.
```

When it's done, play it once in the window: the music should step back while someone speaks and come back afterwards; it mustn't cover the voices, and it mustn't jump up and down.

### 5. Drag one thing yourself

Your turn: in the FilmCraft window, drag the end of one shot a little to the left, or nudge the title card a little to the right. Then tell Harness:

```text
I just changed the timeline by hand in the window. Please read the current project, tell me what changes you can see, and don't overwrite my edits; then save.
```

This step is practice: after the AI has made a change you can carry on yourself, and it won't wipe out the bit you dragged.

### 6. Export the finished film

```text
Please save the project first, then export it from the command line:
tools/filmcraft --project projects/spring-walk.fcproj export output/spring-walk.mp4 --preset "Match Source – Adaptive High Bitrate" --settings '{"burnCaptions":true}'
When it's done, tell me the duration, file size and path, and open it in Preview for me.
```

Check it yourself:

- The film is 1–2 minutes long, and the file is in `output/`;
- in Preview it plays with picture, captions and music all there;
- the captions are burned into the picture (so they show on any device);
- the original footage hasn't been changed.

### 7. Watch it once more before sending it to family



<figure>
  <img src="../../../assets/topics/artcraft/screenshots/07-filmcraft-finish.png"
       alt="A frame from the finished film: the sun over the sea, a Chinese title card '海边的一天' above, and a Chinese caption '去年冬天，我们在上海散步。' on a dark bar below"
       width="1600" height="900" loading="lazy">
  <figcaption>A frame from the finished film: the Chinese title and caption are burned into the picture. This example uses FilmCraft's demo footage; your own film uses your family video.</figcaption>
</figure>

Send `output/spring-walk.mp4` to your phone with AirDrop, or to your family over WeChat (if the file is large, send it as a File rather than a Video, so it isn't compressed). Watch it once on the phone: are the captions clear, is the sound loud enough?

Real family video stays on your devices and your family's. It doesn't go into the course repository or onto any public website.

### 8. If polishing or export goes wrong, check these first

| What you see | Try this first |
|---|---|
| No captions appear | Check that the caption track exists and the playhead is inside a caption's time range; check that the export included `"burnCaptions":true` |
| The exported film has no sound | Check that A1 and A2 aren't muted, and that the music file is still in `clips/` |
| Characters show as boxes or are missing | Switch to `PingFang SC` or `Noto Sans CJK SC` and set the caption style again |
| Your hand edit in the window gets overwritten | Have the AI read the current project before it touches anything; don't reopen the old project before saving |
| The export is very slow | A minute of 1080p usually takes twenty-odd seconds; close other programs that are using the CPU and try again |
| A portrait clip is cropped | Scale it with Motion, or change the sequence to portrait dimensions and export again |

### Checklist

- [ ] The three edit points have transitions; the title and end cards are complete in Chinese.
- [ ] The four captions are on the timeline, no Chinese characters are missing, and the SRT is exported.
- [ ] The music drops while someone is speaking, without covering the voices.
- [ ] I dragged something myself in the window, and the AI read my change without overwriting it.
- [ ] The exported MP4 plays in Preview and on the phone, with the captions burned in.
- [ ] The original clips are unchanged, and the finished film only goes to family.

Previous lesson: [Cut phone clips into a first version](06-filmcraft-first-cut.md).

For reference: [FilmCraft website](https://getartcraft.com/apps/filmcraft) · [Captions notes](https://github.com/storytold/filmcraft/blob/main/docs/captions.md) · [Sound and ducking](https://github.com/storytold/filmcraft/blob/main/docs/control-protocol.md)
