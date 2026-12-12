---
title: Compare reasoning effort, then read a web page and your calendar
summary: Compare effort levels on the same question, check the usage on the platform, then practise reading a public web page and reading your Mac's calendar without changing it.
zh_hash: fac9ba88a0
---
In Lesson 2 you installed Harness, WeChat Input Method and the plugins. In this lesson you'll use **DeepSeek Harness** to practise with models, reasoning effort and usage on the platform. Then you'll practise two kinds of reading: reading a public web page, and reading the Calendar on your Mac without changing anything.

### 1. Get to know models and reasoning effort

1. Open DeepSeek Harness and start a new, empty practice session.
2. Open the model picker. Check that the provider is DeepSeek, and write down the name of the current model. Go by the list on your Mac. If you can choose `deepseek-flash` and `deepseek-v4-pro`, use Flash for simple practice. Try Pro alongside it when a task needs more complex reasoning.
3. Find **Effort**, the reasoning effort setting. When Harness connects straight to DeepSeek, it may offer `off`, `low`, `high` and `max`. Say out loud what it controls: how much reasoning the model is willing to put in. It has nothing to do with file permissions, and it doesn't switch on web search.
4. Complex questions don't always need the highest level. For simple tidying up, start low. When there are lots of conditions or things to compare, turn it up, and judge from the results whether it was worth it.

[DeepSeek Harness: configuring models](https://deepseek-harness.github.io/deepseek-harness/en/guide/providers.html) · [DeepSeek thinking mode](https://api-docs.deepseek.com/guides/thinking_mode/)

### 2. Compare two levels on the same question

Start two new sessions. Use the same model and exactly the same question in both, and change only the reasoning effort. Practise with the made-up trip below, and don't change any of the conditions in the prompt between the two runs.

```text
I'm planning a half-day family outing. Two older family members don't want to walk much. We'll leave Changning District in Shanghai at 9:30 am and need to be home by 12:30 pm.
First list the three key pieces of information you're still missing, then give me a provisional plan.
Mark any travel time you haven't confirmed as "to check".
Finally, list two things I need to check myself.
```

1. For the first run, choose `low`. Write down four things: the time you sent it, how long the reply took, whether the questions it asked back were to the point, and whether it ignored any of the conditions.
2. For the second run, choose `high` or `max`. Keep everything else the same, and write down the same four things.
3. Put the two results side by side. What matters isn't which one is longer. It's which one uses the conditions more accurately and marks more clearly what still needs checking.

When you plan your own outing, you can change the number of people, the starting point and the times. But when you compare two effort levels, both runs must still use exactly the same wording.

### 3. Find the usage for both runs on the platform

1. On the [DeepSeek Platform](https://platform.deepseek.com/), open the usage or billing page. Choose today's date and the API key you use for Harness.
2. Using the times you wrote down, see whether the platform shows the two requests separately. Read whatever fields the page shows, such as input tokens, output tokens, reasoning tokens, cache or cost. Don't guess the tokens from the number of words on screen.
3. For each request, write down what you can confirm: the model, the effort level, the time taken and the usage. If the details are slow to appear, write down the times and refresh later. Don't send lots of extra tests.
4. Say what you found: "Was the higher level slower? Did it use more tokens? Was its answer to this question really better?" One practice run only tells you about this task, not about every question.

[DeepSeek: tokens and token usage](https://api-docs.deepseek.com/quick_start/token_usage/) · [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/)

### 4. Read a public web page

Pick something you actually need to look up, such as flights, price comparisons or local service information in Shanghai, and dictate it into Harness with WeChat Input Method. For your first try, practise on a public web page that the browser tool can read, using the prompt below. You can change it to another public policy that interests you, but still ask for the link to the original and for anything that needs checking. [Shanghai Municipal People's Government](https://www.shanghai.gov.cn/) (in Chinese)

```text
Using whichever web reading tool you have, find a public service guide about services for older people on the Shanghai Municipal People's Government website (shanghai.gov.cn).
Give me the title (in Chinese, with an English translation), the department that published it, the publication date, the link to the full text and one eligibility condition. Show me where in the text that condition comes from.
First tell me which pages you actually opened and what text you actually read. If you only saw search snippets or couldn't read the full text, say so. Don't fill in the gaps with guesses.
Reply in English. I'll open the original link and check the domain, the date and the eligibility condition myself.
```

Open the same link and check the domain, the date and the eligibility condition. Also check whether Harness really did read the public page. If the tool can't open the full text, open the official page yourself, copy a public passage into the session, and ask Harness to work only from that text. Don't use a page that needs you to sign in and treat it as public reading.

### 5. Read your Mac's calendar without changing it

Harness has no special calendar button. At the moment it works like this: Harness uses Calendar automation (AppleScript) on your Mac to read the data in the Calendar app. **It doesn't sign in to the iCloud website, and it doesn't use ordinary web reading.**

This needs macOS automation permission. Only read: don't create, change or delete any events. Only look up the test event with the title below, and don't export your whole calendar.

1. In Calendar, create a practice event called "Family outing test". Give it a start and end time today, and write them down yourself.
2. Do a read-only permission check. Ask Harness to read only the list of calendars, not what's in any event. If that fails, open **System Settings → Privacy & Security → Automation**. Check that the app actually making the request is allowed to control Calendar. That's either DeepSeek Harness or the Terminal running the command: go by the list on your Mac. Then try again.
3. Send this read-only prompt:

```text
Read the event titled "Family outing test" using macOS Calendar automation on this Mac only.
Don't open the iCloud website, and don't create, change or delete any events.
Tell me its date, start time, end time and time zone, and set it out as a one-line itinerary in time order.
If you can't find it, if you find more than one event with that title, or if you don't have automation permission, tell me what you actually found. Don't pretend you've read it.
```

4. Compare the time and time zone with the original event in Calendar. If permission still doesn't work, open Calendar, copy the text of the test event into the session, and send:

```text
Below is the text of a test event I copied from Calendar. Work only from this text, and don't claim you've read my calendar.
```

5. Check that Harness says clearly that it read the event through Calendar automation on your Mac, rather than saying something vague like "I read your calendar".

### Wrapping up

By the end, you should be able to point out the model name and the Effort setting in Harness, and find at least one matching usage record on the platform. You should also be able to explain how each thing was read: the web page as a public page, and the calendar either through automation on your Mac or from text you copied in yourself.

### Mum's checklist

You both follow the same lesson, and compare reasoning effort on the same made-up question.

1. Find the model name and the Effort setting in Harness.
2. Run this lesson's made-up trip question twice: once with low, and once with high or max.
3. Check the usage for both requests on the DeepSeek Platform.
4. Dictate a prompt with WeChat Input Method, and read a public web page as shown in this lesson. For the calendar, only read the test event on your Mac. Don't create or change anything, and don't use the iCloud website.
