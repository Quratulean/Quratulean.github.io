# Facebook + Instagram Growth & Book-Selling System

Standalone document, written 2 Dec 2026. Companion to `docs/book-500-system.md` (royalty
math & checkpoints) — this file is the **social engine**: what posts, where, when, why it
converts, and the automations that run it. Owns the Facebook Page + Instagram growth goal.

**Goals**
1. Sell *Hearts Before Habits* through Facebook groups + Page (feeding the $500-by-28-Feb target).
2. Grow the Page (8 followers today → 100 by 28 Feb) and Instagram in parallel.
3. Build the trust that makes strangers buy: authority + proof + warmth, never hype.

---

## 1. The psychology (why people buy from a small Page)

| Principle | How we use it | Where |
|---|---|---|
| **Reciprocity** | Give the exact script/du'a in the post itself — no "DM me for it" (we can't DM anyway). They get value free → trust forms → book is the natural next step | every value post |
| **Authority** | The book's own framework (4 C's), Quran/Sunnah references, "as seen on islamicparenting101.com" — consistent expert voice, zero income claims | profile, bio, P2/P3 copy |
| **Social proof** | Real reviews only (Amazon TOS: no paid/swapped reviews). First 3–5 reviews are the conversion switch — review-ask goes to buyers, not friends | W3 review push |
| **Vulnerability/story** | "I wrote this because I yelled and then cried" — the founder story converts better than features for this audience | story posts (S1–S3) |
| **Loss aversion, gently** | "The 30-day plan starts whenever you open it" — never fake scarcity, never deadlines we don't honour | gift-angle posts |
| **Consistency** | Same voice, same time daily, one offer per message — familiarity = safety = purchase | daily rhythm |
| **80/20 rule** | 80% pure value, 20% book offer. A pitch-heavy Page dies; a value Page with a clear book button sells while you sleep | content mix |

**Hard rules (from the growth-sales skill):** one offer per message · no income claims ·
no fake reviews · no personal outreach · honest numbers only · problem-first, her voice.

---

## 2. What runs automatically (zero daily effort)

| Automation | Schedule | What it does | Status |
|---|---|---|---|
| **Daily Facebook run** (OpenCode automation) | 11:00 IST daily | Picks next group + copy from §4 rotation → posts in group (checks promo rules; falls back to article link if links forbidden) → posts today's Page post → verifies live → logs to §6 | ✅ live (first run done manually 2 Dec; automation from 3 Dec) |
| Daily Pinterest pin | ~10:17 IST | Article pin → book CTA box | ✅ running (queue drains ~7 Dec — extend) |
| Daily IndexNow (Zapier) | 09:00 UTC | 33 URLs pinged to Bing/Yandex/DuckDuckGo | ✅ running |
| **Instagram cross-post Zap** (Zapier) | Mon/Wed/Fri 17:00 IST | Instagram `publish_media_v2` — cross-posts the day's visual + caption (the daily run owns the Page post; no double-posting) | 🔓 needs her 1-click connect (T1) |
| Page metrics read (Zapier) | weekly Sunday | `page_post_metrics` → followers + post reach numbers land in §6 | after T1 |

**What automation can never do (and why the strategy compensates):** Facebook has no
public "post in group as Page" API for Zapier, so group posting runs through the daily
OpenCode automation in your logged-in browser instead — same effect, verified each run.

---

## 3. Group rotation (the daily run's target list)

Rules the automation follows: 1 post/day max, never the same group twice within 4 days,
check each group's promo rules before posting, value-first copy in groups that forbid
promotion (share the article instead), and skip any group where a previous post got
zero reach twice in a row.

| # | Group | Members | Fit | Post style |
|---|---|---|---|---|
| 1 | USA Muslim Parents Hub | 24.0K | parents, US, resource-sharing | P2 problem-led (posted 2 Dec ✓) |
| 2 | Muslims | 11K+ | broad Muslim community | P1 launch / P4 low-cost |
| 3 | Islamic group | 9K+ | general Islamic | P3 what's-inside |
| 4 | UK USA Canada Muslims | 15K+ | English-speaking parents | P2 / P5 |
| 5 | American Muslims | 14K+ | US audience | P1 / P6 |
| 6 | Muslims of UK, USA, Australia and Europe | 17K+ | wide English reach | P3 / P5 |
| 7 | Muslims Community In USA | 10K+ | US | P4 / P6 |
| 8 | Muslim group in uk | 7K+ | UK | P2 |
| 9 | Muslims In Canada | 9K+ | Canada | P3 |
| 10 | USA Muslims | 8K+ | US | P1 |

*(sizes from your group list, 2 Dec — re-check if a group's rules change; remove any group
that removes posts or restricts links.)*

---

## 4. Copy bank — groups (rotated by the daily run)

Same copy as `book-500-system.md` §7 (P1–P6), plus these trust-first variants:

**T1 — the "I was that mom" story (best converter for groups):**
I used to think gentle parenting meant never correcting my kids. Then I found the middle
path: correction WITH connection. That's chapter 2 of my book — the 4 C's, with the exact
words I use when my kids refuse salah or melt down at maghrib. Hearts Before Habits,
Kindle $4.99: https://www.amazon.com/dp/B0HHDYLG3W?tag=islamicparent-20

**T2 — free-value first (for strict groups, no book link):**
5 du'as I whisper over my kids before Fajr — the one for the child who is afraid of the
dark: "Allahumma inni a'udhu bi kalimatillahit-tammati min sharri ma khalaq" ✨ Full
list of age-by-age salah tips free here: https://islamicparenting101.com/teaching-salah-by-age.html

**T3 — the myth-bust (high comment = free reach):**
"Being strict makes kids obey." Actually — fear makes kids hide, not obey. The hadith
teaches gentleness in correction; my book's 4 C's turn that into scripts you can say on a
bad day. Hearts Before Habits: https://www.amazon.com/dp/B0HHDYLG3W?tag=islamicparent-20

---

## 5. Page & Instagram calendar (Page posts run daily via §2's automation; IG via the Zap after T1)

**Page pillars:** Mon value script · Tue story · Wed book (pitch) · Thu du'a/printable
giveaway · Fri reel/animation · Sat community question · Sun rest/review.
Instagram = same visual + caption, links in bio only (IG captions don't hyperlink).

**Page copy bank (ready for the Zap):**
- **Mon:** "The exact words I use when my child refuses to pray: 'You don't have to feel
  like it to do it — and I'll do it beside you.' Connection before correction, every time.
  More scripts in Hearts Before Habits: [book link]"
- **Tue (story):** "I wrote this book at 11pm, after a day I wasn't proud of. Every page
  is what I wish someone had told me that morning. 🤍"
- **Thu (giveaway):** "Free: the 30-day calm-mama plan as a printable — grab it at
  islamicparenting101.com/free-starter-kit (no book needed, it's genuinely free)."
- **Sat (question):** "What's the hardest moment of your parenting day — Fajr wake-ups,
  tantrums, or sibling fights? 👇 I'll reply to each with a script."

---

## 6. Animated posts (Reels/video) — the psychology of motion

Motion stops the scroll: movement in the first 0.5s, text burned in (85% watch muted),
one idea per clip, hook ≤2s, soft CTA in last 2s. Brand palette (terracotta/cream) so the
animation *is* the brand.

| # | Animation | Psychology lever | Length |
|---|---|---|---|
| A1 | Kinetic type: "you're not failing — you're running on empty" words assemble line by line, then book cover | pattern interrupt + resonance (she feels seen) | 12s |
| A2 | 4 C's wheel spins in: Connection → Character → Consciousness → Correction, each with a 1-line payoff | chunking (frameworks feel trustworthy = authority) | 15s |
| A3 | Script swap animation: ✗ "Because I said so" morphs into ✓ "I won't let you hit — I know you're angry" | contrast effect: shows the transformation she wants | 12s |
| A4 | Page-turn reveal of the book + real interior spread + price | ownership simulation: seeing the inside = "I already have it" | 10s |
| A5 | Du'a card animation (Arabic fades in, transliteration, meaning) with soft nasheed-free ambience | reciprocity + sacred value; saves/shares are the algorithm fuel | 15s |

Pipeline: Claude renders each as a 1080×1920 MP4 with `tools/make_reel.py` (pure code — no
video-model credits needed), then posts it as a Page Reel from the browser (or the Zap
publishes it once the IG connect is live). One animation per week minimum.
**A1: DONE 2 Dec — published as Page Reel, verified in search.**

---

## 7. Tracking (real numbers only — from Meta, KDP, GA4)

| Date | Page followers | IG followers | Group posts (n) | GA4 book_clicks | KDP royalty | Note |
|---|---|---|---|---|---|---|
| 2 Dec | 8 | — | 1 (USA Muslim Parents Hub ✓ verified in search) | tracking live | $0 | system built, Zaps staged |
| 2 Dec | 8 | — | — (Page day) | — | — | Page text post published ✓ ("Your post has been published") + **first animated Reel published ✓** (A1 kinetic type, 0:14, verified in search) — generator: `tools/make_reel.py` |
| | | | | | | |

---

## 8. Owner tasks (≤3, paste into Claude in Chrome one at a time)

**T1 — connect Facebook + Instagram to Zapier (one click, unlocks Page & IG auto-posting):**
```
Open these two links in turn and click "Allow"/"Connect" for the Facebook and Instagram accounts you use for Islamic Parenting 101: https://mcp.zapier.com/api/v1/connect-auth/FacebookV2CLIAPI?accountId=29431812 and https://mcp.zapier.com/api/v1/connect-auth/InstagramBusinessCLIAPI?accountId=29431812 — then reply "connected".
```
Send back: "connected".

**T2 — invite followers (the #1 Page growth lever, 3 minutes):**
```
Open your Facebook Page → click "Invite friends to like your Page" (top checklist) → select all friends → Send Invites.
```
Send back: how many invites were sent.

**T3 — send the MailerLite launch broadcast (still the biggest revenue lever, 2 minutes):**
```
Open MailerLite → Campaigns → open the draft "Book launch + Ramadan Planner" → check the Amazon + Payhip links → send it now to group "Starter Kit". Reply with the confirmation.
```
Send back: the confirmation screenshot.

---

## 9. Success checks (weekly, Sunday)

- Group posts live: 7/7 days (the daily run logs here)
- Page followers: +10/week target → 100 by 28 Feb
- GA4 `outbound_click` with `link_type: book` — which posts/pages actually drive clicks
- First review on Amazon by 21 Dec (W3 checkpoint in book-500-system.md)
- If a group removes a post or restricts links → remove it from §3 permanently
