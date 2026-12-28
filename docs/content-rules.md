# Owner's content rules (pins and articles)

Set by the owner on 16 Dec 2026. **These override older pin-format advice in any other doc, playbook or task prompt.** Every agent and session reads this before making a pin or planning content.

## The one idea
A pin's job is to get a CLICK to islamicparenting101.com. A pin that gives the whole answer away gets saved and nobody visits. Show the promise, keep the answer on the site. Think YouTube thumbnail.

## Pin layouts
| Layout | What it looks like | Tool | Photos |
|---|---|---|---|
| Side by side | Two photos left and right, big text in the middle | `tools/pin_thumb.py` | `img/thumb/<name>.jpg`, 1000x1500, one Flow image split left/right |
| Top and bottom | Photo on top, photo at the bottom, big text in the middle | `tools/pin_stack.py` | `img/stack/<name>-top.jpg` 1000x580 and `-bot.jpg` 1000x560, cut from one Flow image stacked top/bottom |
| One big photo | One emotional photo, headline on top, button at the bottom | `tools/pin_hook.py` | `img/hook/<name>.jpg`, 1000x1500 |

Add a dict to `PINS` in the tool, run `python tools/<tool> <name>`, then LOOK at the image: no cut-off text, no face hidden behind the text or the button, readable on a phone.

## Headlines (rotate these)
- Listicle: "6 mistakes that make kids hate salah"
- You MUST: "10 sentences your child MUST hear"
- Signs: "Signs you're a burnt-out Muslim mom"
- Do you know: "Do you know the Sunnah way to stop yelling?"
- Curious question: "Which prayer do you teach first? (It isn't Fajr.)"
- Say this instead: "Stop saying 'Go and pray!' Say this instead"

## Every pin must have
1. A number, a question or a worry the mom already has.
2. An open loop in the second line: "Are you doing No. 2?", "How many does yours know?"
3. A terracotta button that says what she gets when she clicks: "See all 6 →".
4. islamicparenting101.com at the bottom.
5. A promise that is TRUE: count the steps/signs/ideas in the live article first. Never a number or claim the page does not deliver.
6. Expressive faces (worried then happy, crying then laughing), warm light, modest dress, mothers in hijab, photos made free in Google Flow.
7. Brand colours, no year, unique description that does not give the answer away.

## Every day: 5 pins go out
- The cloud task posts 5 a day from `docs/pin-queue.json`, every day, whether or not there is a new article. The queue must never run dry.
- Article days (Mon, Wed, Fri): make 3 pins for the new article, one in each layout (queued only after the owner says "publish"), plus 2 for older live pages.
- Other days: make 2 pins for older live pages, or 5 if fewer than 100 pins are waiting.
- Older pages: mostly live articles with few pins, plus one freebie or the $7 Ramadan planner.
- Mix layouts and headline types. Never the same layout or the same link twice in a row.

## Every week: 3 really good articles (owner, 25 Dec 2026; replaces 7 a week)
- Monday, Wednesday and Friday, from `docs/week-plan.md`. Never more than 3 new articles a week from all agents together. A missed article is not caught up on another day.
- Research first: a short brief in `docs/research/<slug>.md` (5 top results read in full, 8 real questions from moms, trustworthy sources for health and child-development claims, checked Quran and hadith, 3 things we add that page 1 lacks). No 3 things = pick another topic.
- At least 2 of the 3 have a click-worthy headline shape: a numbered list, signs, mistakes, "do you know" or a question moms type.
- Plan the article and its pin headline together: if the pin will say "8 signs", the article has 8 signs.
- One free-gift or product box right after the intro or the most helpful section.
- All of `docs/article-rules.md` still applies. Never present a popular saying as hadith; if it is not authentic, say so.

## Queueing
Insert entries in `docs/pin-queue.json` (keep `board_id`, renumber `n`, `day = (n-1)//5+1`, `json.dump(..., ensure_ascii=False, indent=1)`). Never rename or move a posted pin. Never run `tools/pin_queue.py`. Check the image URL returns 200 after pushing.

## What we learned (16 Dec 2026)
- Starting point: 1,477 impressions and 2 outbound clicks in 30 days. Views were coming; clicks were not, because pins gave the answer away.
- Competitors with 28 followers get 25k-66k monthly views with numbered lists and pins that name a mom's worry. Followers don't matter much.
- Owner's picks: two photos side by side or top and bottom with text in the middle, listicles, "you must", signs, "do you know", curious questions.
- First test: compare outbound clicks by layout on 30 Dec 2026 and make more of the winner. Record the result here.
- 20 Dec: too early to compare layouts (click pins started 16 Dec). 30-day outbound clicks: 2, on Ramadan gift ideas and 30 Ramadan activities. Teaching salah leads saves (3) and impressions.
- 28 Dec: first look at layouts, pins posted since 16 Dec. One big photo: 2 outbound clicks from 29 views (one pin, "Stop Saying 'Go and Pray!'"). Side by side: 1 from 14 views (one pin, "6 Mistakes That Can Push Kids Away From Salah"). Top and bottom: 0. Those views belong to the pins that got clicks, not to the whole layout, and most new pins have 10 views or fewer, so **no winner yet**. Look again on 10 Jan.
- 28 Dec: in 30 days, 10 outbound clicks from 4 pins: 30 activities by age (5), gift ideas (2), "Go and Pray!" (2), 6 salah mistakes (1). Salah and Ramadan bring the visits. "Stop saying..." and "mistakes" are the headlines to repeat.
- 28 Dec: pins that give the answer get seen and saved but not visited: "10 Phrases Every Child Needs to Hear" had 229 views and 0 visits, "Teaching Salah by Age: A Gentle Guide" 214 views, 21 pin clicks and 0 visits.
- Pins need weeks: the views in December came mostly from pins posted 3 to 15 Dec and older.
