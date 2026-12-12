---
title: Set up Harness, an input method and plugins
summary: Install DeepSeek Harness, set up the model, check the plugins on your Mac, and use Config Sync to move to a new Mac.
zh_hash: 9b88228920
---
This lesson doesn't build a website, compile LaTeX or test the annotation workflow. It has two goals: get DeepSeek Harness ready for the lessons ahead, and know how to move your settings across when you get a new Mac.

### 1. Install and set up DeepSeek Harness

1. Open the [DeepSeek Harness releases page](https://github.com/DeepSeek-ai/deepseek-harness/releases). Under **Assets** for the version you choose, find the desktop installer for macOS on Apple silicon. Install it in your Applications folder and open it. If the page only shows source code, or you can't find the right installer, stop and check which desktop version is already installed at home and where it gets its updates. Then carry on.
2. Use the same DeepSeek Platform account as in [Lesson 1](../ai/01-models-and-tools.md). Add your own API key in the Harness model settings (**Settings → Models**). If you're sharing your screen, stop sharing first. Paste the key in yourself. Keep the key out of chats, screenshots and the course repository.
3. Open the model picker and check that you can see DeepSeek as a provider, along with the models you can choose. We'll practise with models, reasoning effort and usage in Lesson 3.

[DeepSeek Harness: configuring models](https://deepseek-harness.github.io/deepseek-harness/en/guide/providers.html) · [DeepSeek Platform](https://platform.deepseek.com/)

### 2. Install WeChat Input Method

1. Open the [WeChat Input Method website](https://wetype.weixin.qq.com/) (in Chinese). WeChat Input Method is Tencent's Chinese typing app, and it includes voice typing. Download and install the macOS version.
2. In **System Settings → Keyboard → Text Input**, check that WeChat Input Method appears in your list of input sources. Give it access to the microphone when macOS asks.
3. Find the voice typing shortcut for WeChat Input Method and write it down. Today you're only checking that it's installed and that you know where to start voice typing. You won't dictate tasks into Harness yet, and you won't install Harness's own voice input plugin. For the exact shortcut, the two situations you'll use voice typing in, and what to do about shortcut clashes, see [Lesson 4 of Getting comfortable with your Mac: Scheduling meetings, voice typing with WeChat Input Method, and MacTeX](../mac/04-meetings-and-mactex.md).

### 3. Install the plugin marketplace first

In the Harness plugin settings, install `dshmarket` and turn it on. Restart Harness and check that you can open the visual plugin marketplace. Where the plugin settings are, and what the buttons are called, depends on the version on your Mac.

### 4. Install and check the plugins on your Mac

In the plugin marketplace, search for each plugin in the table below by the name shown in the interface, and install it. If it's already installed, find it in your **Installed** list instead. After each one, go back to the **Installed** list, check the name, and make sure the switch on the right is on. If a search finds nothing, write down your Harness version and what the search showed. We'll work out how to install it together in class.

Once the marketplace opens, you can also type the task below into a Harness session. Read its first answer carefully: which plugin management tools it can actually use, and which plugins it lists as installed. Then let it carry on with the rest, one plugin at a time.

```text
Please check which plugins are installed in DeepSeek Harness right now, and list them by display name:
dshmarket, HTML Annotations, Config Sync, dsh-image-gen,
dsh-quote-annotate-pro, dsh-workspace-folders,
macOS Notifications, 境内旅行规划 (Trip Planner CN / dsh-trip-planner-cn).
For each one, report "installed and on", "installed but off" or "not found". Also tell me whether this session can use tools to install plugins or turn them on.
Don't install dsh-ears. I use WeChat Input Method for all voice input.
If you can manage plugins, install or turn on the missing ones one at a time. After each one, look at the Installed list again and report the display name and whether its switch is on. Stop whenever you need me to confirm something in the interface.
If this session can't install plugins, just tell me the steps to search for and check each one on the plugins page. Don't claim you've installed anything.
```

Check these eight against your own **Installed** list. If Harness can't install plugins from a session, work through the list on the plugins page yourself. For each plugin's version and source, trust what the confirmation box on your Mac shows. [DeepSeek Harness: plugin indexes](https://deepseek-harness.github.io/deepseek-harness/en/guide/plugin-market)

| Name in the Installed list | Package name | What it will do for you |
|---|---|---|
| Plugin marketplace | `dshmarket` | Browse, search for and install plugins |
| HTML Annotations | `dsh-annotate-sync` | Pinpoint and send comments on HTML pages previewed in Harness |
| Config Sync | `dsh-config-transfer` | Export or move your Harness settings and plugin settings |
| dsh-image-gen | `dsh-image-gen` | Connect to an image generation service later, when you need one |
| dsh-quote-annotate-pro | `dsh-quote-annotate-pro` | Comment precisely on selected text in PDF, Markdown and code previews |
| dsh-workspace-folders | `dsh-workspace-folders` | Add extra working folders to a workspace |
| macOS Notifications | `dsh-macos-notify` | Send a macOS notification when a task finishes, fails or is waiting for your approval |
| 境内旅行规划 · Trip Planner CN | `dsh-trip-planner-cn` | Plan trips within China and design itinerary pages (optional) |

Don't install `dsh-ears`. Use WeChat Input Method for all voice input.

### 5. Finish with the checklist

- [ ] DeepSeek Harness opens, and your own DeepSeek settings are saved in the model settings.
- [ ] WeChat Input Method is installed, you can switch to it from the menu bar, and you've found how to start voice typing.
- [ ] `dshmarket` is installed and on.
- [ ] HTML Annotations is installed and on.
- [ ] Config Sync is installed and on.
- [ ] dsh-image-gen is installed and on.
- [ ] dsh-quote-annotate-pro is installed and on.
- [ ] dsh-workspace-folders is installed and on.
- [ ] macOS Notifications is installed and on (desktop app only).
- [ ] 境内旅行规划 (Trip Planner CN) is installed and on (optional).
- [ ] You can export your settings once with Config Sync, and see a preview of the changes on the import page of a new Mac.

These plugins don't have to do any real work today. If one won't turn on because its version isn't compatible, write down its display name, version and error message, and carry on with the others. Harness also has a built-in marketplace bundle and a built-in voice input bundle. Don't install those again as separate plugins.

### Moving to a new Mac

Signing in to your DeepSeek account on a new Mac only brings your account across, not the settings on your old Mac. Use **Config Sync**, which you've already installed, to move them.

**On the old Mac**

1. Install Config Sync (`dsh-config-transfer`) and turn it on.
2. Open **Settings → Config Sync**.
3. Click **Save to file**. You'll get a file called `dsh-config-transfer-YYYYMMDD-HHmm.json`.
4. This file may contain your plugin list and plugin settings. Treat it as a private file: don't commit it to the repository, send it in a chat or put it in a public folder.

**On the new Mac**

1. Install DeepSeek Desktop and sign in with your own account.
2. Install Config Sync and turn it on before anything else.
3. Open **Settings → Config Sync → Choose file**, and select the JSON file you exported from the old Mac.
4. Look through the import plan: the plugins, the settings and any steps you'll need to do by hand. Then click **Start import**.
5. If it asks you to restart, restart DeepSeek. Any settings still waiting in the queue will be applied after the restart.
6. Add by hand the things Config Sync doesn't move:
   - your DeepSeek API key and any other credentials
   - your Apple Account, automation permissions and macOS notification permissions
   - workspace paths on your Mac, your real files and local materials
   - third-party services you need to sign in to again

**Check it worked**

- The plugin list, and which plugins are on, match the old Mac.
- Models, providers and settings are back.
- Send a test task.
- Check that macOS notifications work. If a permission is missing, add it in System Settings.
- Don't put your API key in the export file or the course repository.

### Mum's checklist

You both use the same checklist, each with your own account and key.

1. Install Harness, set up the model and send a "Connected" test.
2. Install WeChat Input Method and find the voice typing shortcut.
3. Check each plugin in turn: the plugin marketplace, HTML Annotations, Config Sync, dsh-image-gen, dsh-quote-annotate-pro, dsh-workspace-folders, macOS Notifications and 境内旅行规划 (Trip Planner CN).
4. Don't install `dsh-ears`. Use WeChat Input Method for voice input. If you get stuck, write down the display name, version and error message, and we'll carry on in the next lesson.
