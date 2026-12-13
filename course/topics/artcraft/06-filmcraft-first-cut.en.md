---
title: Cut phone clips into a first version
summary: Copy a few phone clips into the workspace, have the AI pull frames and look at them, and suggest three storylines from your one-sentence theme. You pick one, the AI cuts a 60–90 second first version in the open FilmCraft window, and you watch the timeline and point out what needs changing.
zh_hash: b3d49ec84d
---
This lesson starts on video. The AI can **see** the picture: it pulls a few frames from each clip and looks at them, then suggests storylines from your one-sentence theme. It **can't hear** the sound — this version of FilmCraft can't transcribe audio — so the words for the narration and the captions have to come from you, spoken or typed.

What you need:

- 3–5 short clips you shot on your phone (a few seconds to a dozen or so each). Copy them into `~/Film-Work/clips/` first, and leave the originals on the phone or in Photos, untouched;
- one sentence saying what the film is about and how it should feel, for example: *Last winter we walked around Shanghai. Keep it quiet, and let the ending feel warm.*

### 1. Create the video workspace

Start a new Harness conversation and send this:

```text
Please create a video workspace ~/Film-Work/ in my home folder, with five folders inside it: tools, clips, projects, output and frames. Then create an mcp folder inside tools.
Also write ~/Film-Work/AGENTS.md with just these rules: clips/ is read-only, never overwrite or move anything there; frames/ only holds frames pulled for looking at the footage; finished files go only in output/; never overwrite an old file, save under a new name; upload nothing; when done, report the paths and open the result in FilmCraft.
Only create these folders and this one file. When you're done, list what's in ~/Film-Work/ and read AGENTS.md back to me.
```

| Folder | What goes in it |
|---|---|
| `clips/` | The original clips to cut, **read-only**: never moved or overwritten |
| `frames/` | PNG frames pulled out to look at the footage; never used in the film |
| `projects/` | FilmCraft project files (`.fcproj`) |
| `output/` | The exported MP4 |
| `tools/` | FilmCraft's command-line tool and the MCP configuration |

Send the clips from your phone to the Mac with AirDrop, then have Harness copy them into `clips/`. Tell it to copy only, and not to change the original files.

### 2. Install the FilmCraft app and command-line tool

**Start a new Harness conversation with `~/Film-Work` as the workspace** and send this:

```text
Please install FilmCraft for me — both parts: the app with a window, and the command-line version filmcraft-cli.
1. Find the latest release at https://github.com/storytold/filmcraft/releases/latest, and use curl to download three files into ~/Downloads:
   FilmCraft's DMG (its name looks like filmcraft-<version>-macos-universal.dmg),
   the command-line package (filmcraft-cli-<version>-macos-universal.zip),
   and the checksum file SHA256SUMS.txt. If they're already in ~/Downloads, don't download them again.
2. Check the DMG and the zip with shasum -a 256. If either one differs, stop and tell me.
3. Mount the DMG with hdiutil, copy FilmCraft.app from it into /Applications with ditto, then eject the DMG.
4. Unzip the command-line package into ~/Film-Work/tools/, and create a wrapper script ~/Film-Work/tools/filmcraft that uses exec to call the filmcraft-cli you unzipped, passing the arguments through unchanged. Make it executable.
5. Run tools/filmcraft --version and open -a FilmCraft.
Only change /Applications, ~/Film-Work/tools/ and these files in ~/Downloads.
When you're done, tell me the version numbers, whether both hash lines match, and whether the app opens.
```

Check it yourself: the hashes match; the version reads something like `filmcraft-cli 0.21.1`; the FilmCraft window opens. The app is about 134 MB and the command-line package about 103 MB.

### 3. Connect the live window (MCP)

Download the course configuration: [filmcraft-mcp.zip](../../../assets/topics/artcraft/examples/filmcraft-mcp.zip). Then, in Harness, say:

```text
Please connect FilmCraft to Harness's MCP client, using the live window (bridge mode):
1. Unzip filmcraft-mcp.zip from Downloads and copy it to ~/Film-Work/tools/mcp/, without changing its contents.
2. If FilmCraft is already open, quit it first (⌘Q).
   Generate the control token: python3 -c 'import secrets;print(secrets.token_hex(32))' > ~/Film-Work/tools/mcp/token
   Then start FilmCraft with it:
   FILMCRAFT_CONTROL_TOKEN=$(cat ~/Film-Work/tools/mcp/token) /Applications/FilmCraft.app/Contents/MacOS/FilmCraft --control 9886 &
   Wait until the window appears.
3. Use your plugin manager to install ~/Film-Work/tools/mcp/filmcraft-mcp, until tools starting with mcp__filmcraft__ appear.
4. If any step fails, stop and tell me exactly what's on screen; don't pretend it worked.
```

Check: the tool list includes `mcp__filmcraft__doc_inspect`, `mcp__filmcraft__command_run` and `mcp__filmcraft__ui_screenshot`, and the FilmCraft window is open.

### 4. Let the AI look at the footage first

```text
Please only look, and don't change the footage, in three steps:
1. Create a temporary project just for looking at the footage, ~/Film-Work/projects/look.fcproj, and import each video from clips/. Get each item's id, duration, size and frame rate. Importing only adds references; the original files stay untouched.
2. Use file.exportFrame (target "source", item = the media item id, time = about 1 second, the middle, and near the end of the clip) to export three PNGs per clip into frames/. Look at each one and describe what is in each clip in one or two sentences.
3. Suggest three storylines from this sentence of mine. For each one, write: which shot it opens on, how the middle runs, which shot it ends on, and roughly how many seconds it lasts:
"Last winter we walked around Shanghai. Keep it quiet, and let the ending feel warm."
The temporary project doesn't need saving; don't create the real project yet; wait for me to choose a storyline.
```

It should report what each clip actually is, and give you three different storylines. Read them, then choose one, or change a line or two, for example "The second one, but open on the shot out of the window."

<figure>
  <img src="../../../assets/topics/artcraft/screenshots/06-filmcraft-first-cut.png"
       alt="One frame from FilmCraft's demo footage: the sun setting over the sea, with a path of light on the water"
       width="1600" height="900" loading="lazy">
  <figcaption>An example of what pulling a frame shows (FilmCraft's own demo footage, a synthetic picture). In the real lesson you use your own phone clips, which never enter the repository.</figcaption>
</figure>

### 5. Cut the first version

Tell it which storyline you've chosen, then send:

```text
Please cut a 60–90 second first version following the second storyline:
create a project ~/Film-Work/projects/spring-walk.fcproj, sequence 1920×1080 at 30 fps;
use MCP to put the clips from clips/ on the timeline in order, and trim the spare footage off the start and end;
no transitions, titles or captions yet, and no music.
Save the project, and export ~/Film-Work/output/spring-walk-初版.mp4.
When you're done, show me the timeline in the FilmCraft window and tell me how long the film is.
```

It works in the window, so you can see each clip dropping onto the timeline. When it's done, press play and watch it through once. (初版 in the file name means "first cut".)

### 6. Say what to change, in the window

After watching the first version, name the one thing you most want changed, for example:

- "The first shot is too long. Lose the first two seconds."
- "Move the middle section to after the second shot."
- "End on the flowers, not on the last shot."
- "Make the whole thing faster; cut it under 60 seconds."

It changes the same project over MCP; you watch the timeline change, and when you're happy, have it save and export the first version again.

### 7. If the first cut goes wrong, check these first

| What you see | Try this first |
|---|---|
| There are no `mcp__filmcraft__` tools | Check that FilmCraft is open and `tools/mcp/token` exists; have Harness reinstall the plugin, or start a new conversation |
| Harness says it has no plugin manager | Ask a family member to add a local plugin on the Plugins page, pointing at `~/Film-Work/tools/mcp/filmcraft-mcp` |
| A portrait clip is cropped top and bottom, with black bars at the sides | That's normal: portrait footage is centred at its original size by default. Have it scale the clip with Motion, or change the sequence to portrait |
| The picture looks dark (phone HDR) | This version doesn't convert HDR to normal brightness automatically; accept it or have it adjust the brightness, but don't expect it to look identical to the phone |
| No transcription or automatic captions appear | This release doesn't include that feature; you say the captions out loud, it writes them down, then imports them |
| The export fails or is very slow | First check that the clips are all in `clips/` and the project is in `projects/`; a minute of 1080p usually takes twenty-odd seconds |

### Checklist

- [ ] 3–5 clips are in `clips/`, and the originals are untouched.
- [ ] Both the FilmCraft app and the command-line tool are installed, and the `mcp__filmcraft__` tools appear.
- [ ] The AI described what's in each clip and gave three storylines, and I chose one.
- [ ] The timeline has shot after shot, the first version is 60–90 seconds, and it plays.
- [ ] I pointed out one thing to change, and it changed it in the window and exported again.
- [ ] The original clips haven't been overwritten.

Previous lesson: [Build a household budget with GridCraft](05-gridcraft-budget.md) · Next lesson: [Polish the film and export it](07-filmcraft-finish.md).

For reference: [FilmCraft website](https://getartcraft.com/apps/filmcraft) · [Latest release](https://github.com/storytold/filmcraft/releases/latest) · [FilmCraft MCP notes](https://github.com/storytold/filmcraft/blob/main/docs/agents.md)
