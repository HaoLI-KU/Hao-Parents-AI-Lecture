---
title: Scheduling meetings, voice typing with WeChat Input Method, and MacTeX
summary: Schedule a meeting and add it to the calendar, try voice typing in two situations with WeChat Input Method, and check Chinese typesetting in TeXShop.
zh_hash: 1a846c9bf8
---
Start by finishing anything left over from earlier lessons that you'll need today. Once Tencent Meeting (a video-call app widely used in China), WeChat and your Apple Account all open properly, move on to the practice below.

### Schedule a meeting and add it to the calendar

1. On the home screen of the Tencent Meeting app for Mac, click **预定会议** (Schedule meeting). Fill in the topic and time, then click **预定** (Schedule) to save it. Copy the meeting ID and link from the meeting details or the invite menu. Email the date, time zone and link to the family member you're meeting, and ask them to check what time it shows for them in Copenhagen.
2. In Apple's **Calendar**, create a test event. Use the coloured marker in the top-right corner of the event to choose a shared calendar you can edit. Double-click the event and paste the meeting link into **Add Notes, URL or Attachments**. If you need to set a time zone, go to **Calendar → Settings → Advanced** and select **Turn on time zone support**. Then click the event's date and choose the Shanghai time zone. Ask the family member in Copenhagen to check the local start time on their own device, and to open the link to make sure it's the same meeting. [Add, change or delete events in Calendar](https://support.apple.com/en-gb/guide/calendar/icalwr13-events/mac)

### Voice typing with WeChat Input Method

This section uses **WeChat Input Method (WeType)**, not the speech-to-text button in WeChat's chat window. WeChat Input Method is a separate keyboard input method for macOS, made by the company behind WeChat. Once it's installed, you can press a shortcut and speak into any text box.

#### Three things not to mix up

| Name | What it is | How this lesson uses it |
|---|---|---|
| WeChat Input Method | A separate macOS input method that lets you type by voice in any text box | **Used in this lesson** |
| Voice input in the WeChat app | The voice and speech-to-text feature in WeChat's chat window | Not used in this lesson. Its shortcut may clash with WeChat Input Method |
| macOS Dictation | The dictation built into macOS | Backup only. If it also uses Fn, give it a different key from WeChat Input Method |

#### Install and set up

1. Go to the [WeChat Input Method website](https://wetype.weixin.qq.com/) (in Chinese), then download and install the macOS version.
2. Open **System Settings → Keyboard → Text Input** and check that WeChat Input Method is in the list of input sources. Switch to it if you need to.
3. The first time you use voice input, allow microphone access when macOS asks.
4. Open WeChat Input Method's settings and find **语音输入** (Voice input) and **快捷键** (Shortcuts).
5. Set the voice input shortcut to **Fn**. If Fn is already used by macOS or another app, choose a different key in WeChat Input Method, such as a Control combination, and write down which key you chose.
6. In the voice input settings, check these four things:

   - whether you hold the key while you talk, or press once to start and once more to stop;
   - whether there's a hands-free or continuous input mode;
   - whether there's an AI tidy-up option (it may be called 「AI 整理」 or 「语音智能整理」);
   - the settings for punctuation and for mixing Chinese and English.

   The settings screen varies between versions, so go by what your Mac shows.

The goal is: **press Fn once to start speaking, press Fn again to stop, and the text appears in the text box you're using**. If your version only offers hold-to-talk, hold Fn while you speak and let go to stop. What you're checking in Scenarios A and B stays the same.

#### Scenario A: finish speaking in the same text box

1. Open **TextEdit** or **Notes** and click in the main text area.
2. Press Fn once (or hold it down) and start speaking.
3. Say a test sentence that mixes Chinese and English:

   > 明天给薄荷浇水，check the leaves。

   (In English: "Water the mint tomorrow, check the leaves.")

4. Press Fn again (or let go) to stop voice input.
5. Check that the text went into **the text box you were using**, and that you can edit it and undo it.
6. If AI tidy-up is on, check that it hasn't changed what you meant. Never send text you haven't checked.

#### Scenario B: do something else on the desktop while you're still speaking

This is the most important check in this lesson. It tests whether voice input keeps going when the window you started in is no longer in front.

1. Click in the text box in **TextEdit**, press Fn and start speaking.
2. Don't click into another text box. Just switch to Finder, the desktop or another ordinary window, and do one or two simple things there.
3. Watch whether voice input is still running and whether the original text box is still there.
4. Go back to the text box in **TextEdit** and press Fn to stop.
5. Check that the text still went into the place where you started.

How to judge the result:

- If your version supports a hands-free or continuous mode, this scenario should work.
- If voice input stops when you switch windows, write down what actually happened. Don't record it as a success.
- If the text ends up in the wrong text box, the focus has moved. Go back to the original text box before you stop.
- This is the scenario that matters most to you, so do it twice in a row to make sure it didn't just work by luck.

#### Avoid clashes with macOS Dictation and the WeChat app

1. **macOS Dictation**
   - Open **System Settings → Keyboard** and find **Dictation**.
   - If Dictation also uses Fn, turn it off or change its shortcut.
   - In this lesson, WeChat Input Method is the only voice typing tool you rely on.
2. **Voice input in the WeChat app**
   - The WeChat app's voice input shortcut may also use Fn.
   - In WeChat's settings, turn off or change any voice input shortcut that clashes with Fn.
   - You don't need to turn off WeChat's voice messages. Just stop WeChat from using the same key.
3. **Other input methods**
   - Before you start, check that the current input source is WeChat Input Method.
   - If macOS already uses Fn, choose another key in WeChat Input Method's settings and write down the key you chose in the checklist.

#### Checklist

- [ ] I can explain the difference between WeChat Input Method and voice input in the WeChat app.
- [ ] WeChat Input Method is installed and added to the macOS input sources list.
- [ ] Microphone access is allowed.
- [ ] I know what Fn actually does: hold to talk, or press once to start and once more to stop.
- [ ] Scenario A: when I finish speaking, the text goes into the text box I'm using.
- [ ] Scenario B: after switching to another window on the desktop, I come back, press Fn, and the text still goes into the original text box.
- [ ] Clashing shortcuts for macOS Dictation and the WeChat app are turned off or changed.
- [ ] I've checked any AI-tidied text myself and haven't sent it without checking.

### Check MacTeX

This section only uses TeXShop, which is already installed on your Mac. You don't need DeepSeek Harness.

1. Download the [Chinese manual practice project (ZIP)](../../../assets/topics/word-to-latex/examples/chinese-manual.zip) and the [test file](../../../assets/topics/word-to-latex/examples/mom-mactex-test.tex). Unzip the ZIP into **Documents**, and put the test file in the same place in **Documents**.
2. Double-click the test file to open it in TeXShop. Click **Typeset** in the toolbar and wait for the preview window. If you can see 「MacTeX 练习」 ("MacTeX practice") with a line of Chinese text underneath, Chinese typesetting is working.
3. In TeXShop, open `chinese-manual/main.tex` from the unzipped folder. The first line of the file tells TeXShop to use XeLaTeX, so just click **Typeset** to compile it. The table of contents may be empty the first time. Click **Typeset** again to fill it in.
4. In the preview, check the cover, the table of contents and the two Chinese chapters, 「准备设备」 ("Preparing the equipment") and 「记录与复查」 ("Recording and reviewing"). Once you can see the PDF you've just made, this check is done. You won't add annotations to the PDF in this lesson.
5. If typesetting fails, look at the first error in TeXShop's log window and note the file name and message. Check that MacTeX is installed and that you opened TeXShop from **Applications**. If you can't fix it, write the error down and we'll look at it together next lesson.

If any basic steps are still unfinished, note which step to start from next time. Keep using the Doubao desktop app (ByteDance's AI assistant) whenever it helps. You'll practise choosing tools and writing prompts properly in the [Getting started with AI](../ai/01-models-and-tools.md) topic.

For reference: [Schedule a regular meeting in Tencent Meeting](https://meeting.tencent.com/support/topic/392/index.html) (in Chinese) · [WeChat Input Method website](https://wetype.weixin.qq.com/) (in Chinese) · [Apple Keyboard settings, including Dictation](https://support.apple.com/en-gb/guide/mac-help/-kbdm162/mac) · [MacTeX graphical tools](https://www.tug.org/mactex/gui-link.html)
