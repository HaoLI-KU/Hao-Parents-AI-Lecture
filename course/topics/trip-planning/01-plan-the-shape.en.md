---
title: You ask, the AI brings options
summary: Write down what 3 people need and send one prompt. The AI checks the greenhouse, narrows down Japanese restaurants and suggests afternoon plans. All you do is choose, and you know what it handed back.
zh_hash: 5f5aef9319
---
This lesson covers round one only. You write down your conditions and send one message. The AI looks things up, narrows down the options and reports back. Then you choose lunch, dinner and the afternoon. The example is a day out in Shanghai for 3 people on 26 December, starting from Zhongshan Park station (中山公园站).

**Who does what in this lesson**

| Who | What they do | What they hand back |
|---|---|---|
| **You** | Write the conditions card, send the first prompt, choose from the options | Three choices: lunch, dinner and the afternoon |
| **AI (DeepSeek)** | Checks the greenhouse's opening hours, tickets and booking for the day; narrows down Japanese restaurants by price per person and waiting time; suggests lunch and afternoon options | A greenhouse fact sheet and three sets of options |
| **Plugin scripts** | Not used in this round. They don't search the web, and they don't understand taste | — |

First finish [Lesson 2 of Getting started with AI](../ai/02-harness-setup.md), and check that 境内旅行规划 · Trip Planner CN is installed and turned on. The plugin doesn't run by itself. Naming it in your prompt is the most reliable way to use it; if you don't, the AI may still load it, but there's no guarantee.

### 1. You write the conditions card

| Condition | What the example says |
|---|---|
| People | 3 (including me) |
| Date | Saturday 26 December |
| Times | Leave Zhongshan Park station at 9:00; be back at Zhongshan Park station before 20:00 |
| Must see | Shanghai Greenhouse Garden (上海温室花园) |
| Lunch | Near the Greenhouse Garden |
| Dinner | Japanese food in Changning District (长宁区), under 150 yuan per person, ideally no more than a 15-minute wait |
| Afternoon | Left open, waiting for options |
| Preferences | Not too hyped on social media, bookable, an easy pace |

The more specific your conditions, the less the AI has to guess. Price per person, waiting time and any foods you avoid matter most. If you leave them out, it won't know how to narrow down the options.

### 2. You send this message to the AI

```text
On Saturday 26 December, three of us are leaving from Zhongshan Park metro station (中山公园站) at 9:00. We need to be back at Zhongshan Park station before 20:00.
We've decided to visit the Shanghai Greenhouse Garden (上海温室花园), and we'll have lunch near the greenhouse. For dinner we'd like Japanese food in Changning District (长宁区): three people, under 150 yuan per person, consistently good reviews, not too hyped on social media, ideally no more than a 15-minute wait, and bookable if possible.
We're not sure about greenhouse tickets, booking, how best to see the three halls, or what else we could do near the greenhouse in the afternoon.
Please use the Trip Planner CN plugin (境内旅行规划) to do four things first. Don't plan the day hour by hour yet, and don't make a web page:
1) Check the greenhouse's opening hours, ticket prices and how to book for that day, and suggest a 2–2.5 hour route through the halls.
2) Suggest 3 Japanese restaurants in Changning. For each one, give the price per person, signature dishes, the pros and cons that come up again and again in reviews, and how hard it is to get a table. Say which one suits three people who want to take their time.
3) Suggest 2–3 afternoon plans near the greenhouse or on the way back to Changning. Say how long each takes, whether it needs booking and roughly what it costs.
4) Suggest 2–3 lunch options in or near the greenhouse. Say whether each is inside the park, the price per person and whether there's usually a queue.
If you can't find something, write "to check". Don't make it up. Don't book a table or buy tickets for me yet.
```

### 3. The AI checks the greenhouse, narrows down restaurants and offers options

> **What the AI does**: reads the park's official FAQ and ticket pages, and checks the opening hours, prices and booking method for 26 December. It narrows down Japanese restaurants in Changning to those under 150 yuan per person with no more than a 15-minute wait. Then it suggests lunch and afternoon options near the greenhouse.
>
> **What it doesn't do**: it doesn't book tables or buy tickets. Anything it can't find is marked "to check", not made up.
>
> **What it hands back**: a greenhouse fact sheet, 3 Japanese restaurants, 2–3 lunch options and 2–3 afternoon options.

To see how much it managed, look at what it hands back:

| The AI hands back | What it looks like in the example |
|---|---|
| Greenhouse fact sheet | Saturday 26 December, open 09:00–21:00, last entry 20:30; weekend ticket 128 yuan per person; book through the official WeChat mini program (a small app inside WeChat); route through the halls: Hall 1 → Hall 2 → Hall 3 |
| Japanese restaurant options | Weizang (味藏) about 120–150 yuan, Niao'an (鸟安) about 120–150 yuan, Zhuzi (筑紫) about 160 yuan, each with notes on booking and queues |
| Lunch options | Yuepu Canteen (悦璞食堂, inside the greenhouse), Dingdang Jungle (叮当丛林, at the visitor centre), Jiangnan Xiaoyan (江南晓宴, about 189 yuan; you have to leave the park) |
| Afternoon options | Shen Garden (申园) + the riverside, Twin Hills (双子山) + the riverside, or just the riverside |

The key point here: **the AI offers options; it doesn't choose for you**. It sets out prices, times and queues clearly, and the choice is yours.

### 4. You make the choices

| You choose | Why |
|---|---|
| Lunch: Yuepu Canteen | It's inside Hall 2 of the greenhouse, so there's no need to leave, which saves time |
| Dinner: Weizang | Under 150 yuan per person, takes bookings, and it's a long-established izakaya where three people can take their time |
| Afternoon: Shen Garden + the riverside | On the way, flat walking, and you can finish before 16:30 |
| Back-up: Twin Hills + the riverside | For good weather, if you feel like a climb. Ask the AI to put it on a 注 (note) card |

When choosing, look at just three things: **is there enough time, can everyone manage the walking, and is it within budget?** Taste, and whether you actually want to go, are up to you. The AI doesn't decide for you.

### 5. You reply once more to start round two

```text
Let's go with Yuepu for lunch, Weizang for dinner, and Shen Garden plus the riverside in the afternoon. Please plan it hour by hour, with travel, time at each stop and some buffer for every part of the day.
Mark which figures are estimates and which are confirmed, and give me a plan for rain and a plan for running late. Write up Twin Hills plus the riverside as the back-up option.
```

Once you've sent this, move on to Lesson 2: the AI lays out the timeline, and you check it and make the bookings.

- [ ] The conditions card is done, with the number of people, date, times, price per person and waiting time.
- [ ] You sent the first prompt, and it clearly said "don't plan hour by hour yet, and don't make a web page".
- [ ] You can say what the AI handed back and what it doesn't do.
- [ ] You've chosen lunch, dinner and the afternoon, and written down why.
- [ ] You've sent your choices back to start round two.
