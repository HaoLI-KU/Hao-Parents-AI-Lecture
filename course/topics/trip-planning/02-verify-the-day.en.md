---
title: The AI plans the hours, you check and book
summary: Send back your choices, and the AI lays out an hour-by-hour timeline with plans for rain and running late. You open the key metro changes, check opening times and bookings, and decide about Twin Hills.
zh_hash: 6eccf8c959
---
Round two: you just tell the AI your choices, and it draws up the timetable. Checking and booking are your job. This is the round where it's easiest to mistake an "estimate" for something "confirmed", so be clear which figures you can trust and which you need to open and check yourself.

**Who does what in this lesson**

| Who | What they do | What they hand back |
|---|---|---|
| **You** | Send back your choices; open the maps and check; book Weizang (味藏) and buy tickets; decide whether to go to Twin Hills (双子山) | A day you can actually follow |
| **AI (DeepSeek)** | Plans the hours, works out the walking, writes the rain and running-late plans, puts Twin Hills on the 注 (note) card, and marks each figure as an estimate or confirmed | A timeline and a fact sheet |
| **Plugin (scripts)** | Works out distances between map points, makes a map link for each part of the day, and looks up sunrise and sunset. It doesn't know whether a place is open | Check results |

### 1. You send the second prompt

```text
Let's go with Yuepu for lunch, Weizang for dinner, and Shen Garden plus the riverside in the afternoon. Please plan it hour by hour, with travel, time at each stop and some buffer for every part of the day.
Mark which figures are estimates and which are confirmed, and give me a plan for rain and a plan for running late. Write up Twin Hills plus the riverside as the back-up option.
```

### 2. The AI lays out the timeline, works out the walking and writes the back-up

> **What the AI does**: fits the morning at the greenhouse, lunch, Shen Garden, the riverside and dinner into an hour-by-hour plan. It adds up the walking outside the park, writes plans for rain and for running late, puts Twin Hills on the note card, and marks each part as "estimate" or "confirmed".
>
> **What it doesn't do**: it doesn't book tables or buy tickets for you, and it doesn't present an estimate as confirmed.
>
> **What it hands back**: a timeline from 09:00 to 20:00, the total walking distance, plans for rain and running late, and a note card.

### 3. The timeline the AI hands back

| Time | Plan |
|---|---|
| 09:00–09:55 | Metro to Houtan (后滩), then walk to the greenhouse |
| 09:55–11:50 | Greenhouse Hall 1, Sand Mirage (海市沙洲), and Hall 2, Cloud Forest (云上森林) |
| 11:50–12:50 | Lunch at Yuepu Canteen (悦璞食堂, inside Hall 2) |
| 12:50–13:30 | Hall 3, Cloud Canyon (云雾峡谷), then leave the greenhouse |
| 13:30–15:10 | Shen Garden (申园) |
| 15:10–16:30 | Stroll along the Houtan riverside |
| 16:30–17:40 | Back to Houtan station, metro to Loushanguan Road (娄山关路), walk to Weizang |
| 17:40–19:30 | Dinner at Weizang |
| 19:30–20:00 | Back to Zhongshan Park station |

It also gives two sets of numbers: about 3.9 km of walking outside the park (about 4.9 km along real streets), plus about 1 km inside the greenhouse; and an estimate in minutes for each journey.

### 4. Your turn: open the three metro journeys

You don't need to open every journey, but these three carry the day, so look at them yourself:

1. **Zhongshan Park → Houtan**: Line 2 to Jing'an Temple (静安寺), then change to Line 7. The interchange passage at Jing'an Temple is long, so allow 8–10 minutes.
2. **Houtan → Loushanguan Road**: Line 7 back to Jing'an Temple, then change to Line 2. You're going the opposite way from the morning, so take care not to miss your stop.
3. **Loushanguan Road → Weizang**: 0.6 km, an 8-minute walk. Follow the map once you're out of the station.

Open the map link for each journey, and check the exit number and direction while you're there. The map gives separate estimated times for driving, public transport and walking, so don't mistake the driving time for the metro time.

### 5. Your turn: check opening times, book a table and buy tickets

- **Greenhouse**: buy 3 weekend tickets in the Shanghai Expo Culture Park (上海世博文化公园) mini program in WeChat. Weekend tickets can sell out in advance, so take a screenshot of the QR code.
- **Shen Garden**: 3 off-season tickets, 20 yuan per person. Last entry is 16:30, so don't plan to arrive after 16:00.
- **Weizang**: book a table for three at 18:00. Without a booking you may have to wait at the weekend, so booking matters more than which restaurant you pick.
- **Twin Hills**: only book if you decide to go. Slots open one day ahead, and if any are left on the day, you can book on the spot.

### 6. Tell "confirmed" from "estimate"

| Item | Figure in the example | Type |
|---|---|---|
| Greenhouse opening hours | 09:00–21:00, last entry 20:30, closed on Mondays | Confirmed (check the notices again a week before you go) |
| Greenhouse tickets | 128 yuan per person, 384 yuan for 3 | Confirmed |
| Shen Garden | 20 yuan per person, last entry 16:30 | Confirmed |
| Weizang dinner service | From 17:30 | Confirmed; check again when you book |
| Metro times | About 40 / 45 minutes | Estimate; open the links to check |
| Walking outside the park | About 3.9 km in a straight line, about 4.9 km by street | Estimate |
| Twin Hills booking | Slots open one day ahead | Rule confirmed; check slots on the day |

The plugin scripts only show that the map points and distances make sense and that the page is complete. **They don't prove a place is open.** Opening times, bookings and ticket prices all need a final check with the official sources, and that's your job.

### 7. Rain and running late: the AI has written them, you confirm

> **If it rains**: swap Shen Garden for the greenhouse visitor centre, or stay longer at Yuepu; cut the riverside short and head to Changning early. Drop Twin Hills (it gets slippery).
>
> **If you're running late**: if you're more than 40 minutes behind, drop the riverside and go straight from Shen Garden back to Houtan station.

Glance at these two lines before you leave, so you don't have to talk it through on the day.

### 8. You reply once more to start round three

Once the tickets are bought and the table is booked, move on to Lesson 3 and send the AI the prompt that asks for a web page using the zine template.

- [ ] You sent the second prompt, and it clearly asked for an hour-by-hour plan, estimates marked and a rain plan.
- [ ] You've opened all three key metro journeys and know the exits and the interchange passage.
- [ ] Tickets for the greenhouse and Shen Garden are bought, and Weizang is booked.
- [ ] You can say which figures are confirmed and which are estimates.
- [ ] You've confirmed the rain and running-late plans.
