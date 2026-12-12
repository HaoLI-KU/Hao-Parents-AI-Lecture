---
title: The AI makes the page, you check and save it
summary: Ask the AI to build a web page with the zine template and hand it back with a KML and an ICS file. You open it, check the cover, the day and the note card, then save all three.
zh_hash: 8529e529cf
---
Round three: you ask for a web page, the AI renders it with the zine template (a small, magazine-style layout), and you check it, save it and share it. By now the plan itself is settled. The web page just puts it on a single page your family can open.

**Who does what in this lesson**

| Who | What they do | What they hand back |
|---|---|---|
| **You** | Ask for a web page; open it and check; save the three files; decide who to send it to | A web page, a KML file and an ICS file |
| **AI (DeepSeek)** | Picks the zine template, renders the page, runs the checks, exports the KML and ICS files | Three files |
| **Plugin (scripts)** | Renders and checks the page. It doesn't publish anything or send it to your family for you | — |

### 1. You send the third prompt

```text
The plan is confirmed. Please turn it into a web page using the zine template, written in Simplified Chinese.
The page should include: a cover, a timeline for the day, a map link for each part of the day, a checklist for before we leave, the plans for rain and for running late, and a 注 (note) card for the back-up afternoon.
When it's done, tell me where the file is, and give me an offline map (KML) and calendar reminders (ICS) with it.
Before you ask me to open it, check it yourself for blank sections, placeholder text and links that don't work.
```

The example page is in Chinese because it's for a Chinese-speaking family. If the people you'll send it to read English, change "Simplified Chinese" to "English".

### 2. The AI renders the zine and produces three files

> **What the AI does**: renders the page with the zine template, puts the back-up afternoon on the note card, runs the page checks, and exports the KML and ICS files.
>
> **What it doesn't do**: it doesn't publish anything online, send it to your family or make bookings.
>
> **What it hands back**: one web page, one KML file and one ICS file.

### 3. You open it and check three places

1. **Cover**: can you take in the date, starting point and route at a glance?
2. **The day**: are the times and transport right for each part? Click two or three map links and check they land on the right place.
3. **Note card**: is the back-up afternoon (Twin Hills (双子山) + the riverside) there, and does it explain the booking and how much walking it involves?

<figure>
<img src="../../../assets/topics/trip-planning/screenshots/03-trip-page-cover.jpg" alt="Cover of the zine-style example page: cobalt-blue paper, the two large characters 温室 (greenhouse) set vertically, and a city-skyline photo with a torn-paper edge on the left" width="1440" height="900" loading="lazy">
<figcaption>The zine cover: cobalt-blue paper, a vertical title in Chinese and a photo with a torn-paper edge. Screenshot of a real result.</figcaption>
</figure>

Then look at it again at phone width. Is any text cut off, and can you tap the buttons? The zine's vertical titles and stickers rearrange themselves on a narrow screen, so don't just check it on the computer.

<figure>
<img src="../../../assets/topics/trip-planning/screenshots/02-day-timeline.jpg" alt="The day section of the zine-style example page: a black section header, the vertical title 温室申园 (Greenhouse, Shen Garden), a fine-line timeline and the 注 (note) card on the right" width="1440" height="2280" loading="lazy">
<figcaption>The day in the zine: section header, vertical title and fine-line timeline, with the note card for the back-up afternoon at the bottom right. Screenshot of a real result.</figcaption>
</figure>

### 4. You save three things

| File | What it's for | How to use it |
|---|---|---|
| Web page (`.html`) | Send it to your family to open in their phone's browser | A single file that works without an internet connection; you can also turn it into one long image first |
| Offline map (`.kml`) | Load all the day's places into a map app | Import them as saved places into Amap (高德地图) or Baidu Maps, the two main map apps in China, or into Organic Maps, as a back-up when the signal is poor |
| Calendar reminders (`.ics`) | Reminders for bookings, tickets and a final check before you set off | Double-click to add them to Calendar; each reminder appears on its date |

All three files from the example are here:

- [Open the zine example page](../../../assets/topics/trip-planning/examples/shanghai-day/trip-zine.html)
- [Download the trip plan (JSON)](../../../assets/topics/trip-planning/examples/shanghai-day/plan.geo.json)
- [Download the offline map (KML)](../../../assets/topics/trip-planning/examples/shanghai-day/trip.kml)
- [Download the calendar reminders (ICS)](../../../assets/topics/trip-planning/examples/shanghai-day/gates.ics)

Keep your own real trips in one fixed folder on your Mac, and don't push them to the public repository. Only the course example goes in `assets/topics/trip-planning/examples/`.

### 5. Three things to look back on

1. **What we got wrong**: the first draft was planned around 5 km of walking. In fact the walking outside the park was about 3.9 km in a straight line, or about 4.9 km by street, so the riverside was kept as a part you can drop.
2. **What to check again before you go**: whether the greenhouse has any temporary closures, whether the Weizang (味藏) booking is confirmed, and whether you can still get a Twin Hills slot.
3. **How to ask fewer questions next time**: put "3 people, 150 yuan per person, 15-minute wait, lunch inside the greenhouse" on the conditions card, and reuse it next time.

- [ ] You've made the web page with the zine template, opened it and checked all three places.
- [ ] You've checked it again on a phone, and the vertical titles and note card aren't cut off.
- [ ] The web page, KML and ICS files are all saved.
- [ ] Your real plans are in a folder on your Mac, not pushed to the public repository.
- [ ] You've written down the three things to look back on.
