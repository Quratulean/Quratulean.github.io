# Facebook + Instagram Growth & Book-Selling System

Standalone document, written 2 Dec 2026. Companion to `docs/book-500-system.md` (royalty
math & checkpoints) — this file is the **social engine**: what posts, where, when, why it
converts, and the automations that run it. Owns the Facebook Page + Instagram growth goal.
**§10 = the research pass** (who's already winning in this niche, their numbers, and the
2026 algorithm facts the plan is built on).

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
| **Daily Facebook run** (OpenCode automation `aut_2413c74fc001yPkkrjSJmAqK4H`) | 11:30 IST daily | Picks next **US-first** group + copy from §4 rotation → **warm-up check** (new group = §4b engagement comment only, no links, first 2 days) → posts in established groups (checks promo rules; falls back to article link if links forbidden) → posts today's Page post **scheduled 8pm US Eastern** via Business Suite → **invites post-reactors who don't follow (L4)** → **1 §4b comment in a second US group (no promotion)** → verifies live → logs to §7 | ✅ live (first run 2 Dec; US-first 3 Dec; reactor invites 3 Dec; engagement-first 4 Dec) |
| Daily Pinterest pin | ~10:17 IST | Article pin → book CTA box | ✅ running (queue drains ~7 Dec — extend) |
| Daily IndexNow (Zapier) | 09:00 UTC | 33 URLs pinged to Bing/Yandex/DuckDuckGo | ✅ running |
| **Instagram cross-post Zap** (Zapier) | Mon/Wed/Fri 17:00 IST | Instagram `publish_media_v2` — cross-posts the day's visual + caption (the daily run owns the Page post; no double-posting) | 🔓 needs her 1-click connect (T1) |
| Page metrics read (Zapier) | weekly Sunday | `page_post_metrics` → followers + post reach numbers land in §6 | after T1 |

**What automation can never do (and why the strategy compensates):** Facebook has no
public "post in group as Page" API for Zapier, so group posting runs through the daily
OpenCode automation in your logged-in browser instead — same effect, verified each run.

---

## 3. Group rotation (the daily run's target list) — **US-first**

Rules the automation follows: 1 post/day max, never the same group twice within 4 days,
check each group's promo rules before posting, value-first copy in groups that forbid
promotion (share the article instead), and skip any group where a previous post got
zero reach twice in a row.
**Note (owner 4 Dec): US-first = which groups we POST in first (biggest groups + Amazon US
counts toward $500). The audience itself is ALL Muslim mothers everywhere — see
`docs/audience-persona.md`. Copy must speak to any Muslim mother, not only Americans.**

**Engagement-first rule (owner request 4 Dec — no promotion right away):**
- **New group = warm-up first.** Day 1: read pinned rules, react to 2–3 recent posts, leave
  **1 helpful comment** from the §4b bank (zero links, zero mention of the site/book).
  Day 2: 1 more comment. Day 3+: first value post (T2, article link only if rules allow).
  A book pitch (T1/T3) goes only where rules explicitly allow promo **and** only after the
  group has seen 2 value posts from us.
- **Daily run also engages a second group** (different from today's posting group): 1
  helpful comment there → presence builds across multiple groups without spamming any one.
- **Traffic path:** comment/post value → someone asks "where's that from?" or clicks the
  profile → article link (T2) → islamicparenting101.com → GA4 `book_clicks`. Groups feed
  the articles; articles feed the book. Never a bare book link as the first touch.

**US-audience rule (owner request 2 Dec):** post into a US group at least 5 days out of 7;
UK/Canada groups are overflow only.

| # | Group | Members (verified in Facebook search, 2 Dec 2026) | Fit | Status |
|---|---|---|---|---|
| 1 | Muslims Community USA | **469.6K** (90+ posts/day) | US, very active | member ✓ (posted 3 Dec, 8 Dec T3 → next post ≥12 Dec; group now shows "pending admin approval" on the composer) |
| 2 | Muslims In USA | **253.0K** | US, active | member ✓ (posted 4 Dec — Rule 3 no-promo, T2 value copy). **⚠ 8 Dec: URL unverified — `groups/muslimsinus/` returned "content isn't available" (same symptom as 5 Dec rate limit) and numeric `736478747104609` is a DIFFERENT 68.6K group where we are NOT joined. Re-verify the real ID/URL before the next post here.** **⚠ 9 Dec: re-verification FAILED again** — same-origin fetch of vanity URL still "unavailable"; `736478747104609` confirmed private "Group by Ferhat Saoudi — Muslims in USA" 68.6K + Join button (not ours); exact-phrase group search, "Your groups" membership list and post search (`"teaching-salah-by-age"`) contain no 253K "Muslims In USA" → **held indefinitely; only the owner can recover the URL from her own Facebook history/notifications.** |
| 3 | USA muslim families | **33.4K** (10+ posts/day) | US families | ✅ joined 2 Dec · warm-up Day 1 comment 5 Dec → next allowed = comment Day 2 on 6 Dec, first POST 7 Dec |
| 4 | USA Muslim Parents Hub (`groups/707198048840749`) | **25.6K** (11 Dec) | US parents, resource-sharing | member ✓ (posted 2 Dec, 6 Dec, 11 Dec T3 ✓ search-verified → **next post ≥15 Dec**; URL recovered 11 Dec — vanity `usamuslimparentshub` 404s, find via group search) |
| 5 | Muslims Community In USA (`groups/361818367508004`) | **161.6K** (11 Dec) | US | member ✓ (8 Dec comment auto-declined → **Day 1 redo ✓ 11 Dec**; **Day 2 comment ✓ 12 Dec** (Annisa Irani Abbas daughter-practices thread, 269 chars, verified 2:59 PM); **⚠ group rules: "Do not promote anything or you will be blocked!" → NO links/promo EVER — §4b value comments only**) |
| 6 | Muslim Parent And Their Children (`groups/901953573210283`) | **19.0K** (12 Dec) ("Group by Skyline poultry farms", About = "Parenting skills", 128 posts/day) | parenting | member ✓ · warm-up **Day 1 comment 9 Dec** ✓ → **Day 2 comment ✓ 11 Dec** → **first POST ✓ 12 Dec** (T2 value, search-verified) → **next post ≥16 Dec** |
| 7 | American Muslims | **872.7K** (872.7K verified 9 Dec; older note said 14K — wrong) | broad US | member ✓ (9 Dec: About checked → only rule "Respect everyone's post"; feed/search = general chat + ads, no parenting-struggle posts found → engagement deferred to a day with better posts) |
| 8 | Muslims of UK, USA, Australia and Europe | **955K** (a second group of that name: 77K) | wide English reach | member ✓ |
| 9 | Muslims In Canada | 9K+ (unverified) | Canada — overflow | check |
| 10 | Muslim group in uk | 7K+ (unverified) | UK — overflow | member ✓ |
| 11 | Muslims of Ireland (`groups/1067279138018862`) | unverified | Ireland — overflow (discovered 9 Dec via notification "Welcome to Muslims of Ireland!", joined ~3 Dec) | member ✓ · never engaged → warm-up required before any post |

*(Sizes re-verified 2 Dec — the earlier table undercounted several groups badly. Any group
that removes a post or restricts links comes out permanently. Overflow groups only get
posted when a US group's rules block the day's copy.)*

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

### 4b. Engagement bank — comments for warm-up days (NO links, NO promotion)

Owner rule 4 Dec: engage first, promote never-until-trusted. These reply to common group
posts as a helpful member. 1 per group per day max, never under our own posts.

- **Tantrum post:** "The script that saved me: get down to their level and name it —
  'You're SO angry. I'd be angry too.' Nine times out of ten the volume drops before the
  feeling does. It gets easier, honestly."
- **Yelling-guilt post:** "You're asking this, which means you care — that already puts
  you ahead. What helped me: repair beats perfection. 'Mama shouted and that wasn't kind,
  I'm sorry' teaches them more than never shouting would."
- **Salah-refusal post:** "We stopped the battle by making the mat a happy place first —
  no forcing, just us praying beside them with their own little mat. A year later mine
  asks ME when it's time."
- **Fajr-struggle post:** "Same house, same struggle. Smaller du'a + earlier bedtime did
  more than any alarm. Be gentle on yourself — a family that tries is already blessed."
- **Sibling-fighting post:** "What worked here: separate one-on-one time first, then
  fairness talks later. They fight less when their cup is full."
- **General/new-member post:** "Salaam everyone — mum of [X], here to learn. My biggest
  lesson so far: connection before correction, every time. Looking forward to learning
  from you all."

---

## 5. Page & Instagram calendar (Page posts run daily via §2's automation; IG via the Zap after T1)

**Page pillars:** Mon value script · Tue story · Wed book (pitch) · Thu du'a/printable
giveaway · Fri reel/animation · Sat community question · Sun rest/review.
Instagram = same visual + caption, links in bio only (IG captions don't hyperlink).
**Timing (§10.2 rule 10):** group run + Page post land **11:30am IST** (the 11am–1pm
"lunch" peak) · IG cross-post Zap at **5:00pm IST** (the 5–7pm evening window) — both
chosen from 2026 engagement data, not guesswork.

**Page copy bank (ready for the Zap):**
- **Mon:** "The exact words I use when my child refuses to pray: 'You don't have to feel
  like it to do it — and I'll do it beside you.' Connection before correction, every time.
  More scripts in Hearts Before Habits: [book link]"
- **Tue (story):** "I wrote this book at 11pm, after a day I wasn't proud of. Every page
  is what I wish someone had told me that morning. 🤍"
- **Thu (giveaway):** "Free: the 30-day calm-mama plan as a printable — grab it at
  islamicparenting101.com/free-starter-kit (no book needed, it's genuinely free)."
- **Fri (reel/animation note — added 4 Dec, first use scheduled Sat 5 Dec 6:30am IST):**
  "You don't have to feel like it to do it — and I won't ask you to do it alone. Connection
  before correction, every time. 🤍\n\nThat's the thought behind this week's 12-second
  animation: \"you're not failing — you're running on empty.\" Watch it on our page, then
  send it to a mama who needs to hear it today.\n\n— Tabasum"
- **Sat (question):** "What's the hardest moment of your parenting day — Fajr wake-ups,
  tantrums, or sibling fights? 👇 I'll reply to each with a script."
- **Sun (rest/review — added 12 Dec, first use scheduled Mon 13 Dec 6:30am IST):**
  "Sunday reminder: you don't have to win today. Put down one thing that can wait — the
  dishes, the to-do list, the guilt. Ten quiet minutes for you isn't selfish; it's how you
  come back patient tomorrow. What are you resting from this week? 👇"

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
| 2 Dec | 8 | — | 3 groups joined (US-first): Muslims Community USA 469.6K ✓, Muslims In USA 253K ✓, USA muslim families 33.4K ✓ — verified "You can now post and comment" | — | $0 | research pass done → §10; real group sizes logged in §3 |
| 3 Dec | 8 | — | 1 (Muslims Community USA 469.6K ✓ verified in search, posted as Page identity, no group rules against promo) | — | $0 | **first automated run** ✓ · group copy T1 · Page: Thu giveaway pillar **SCHEDULED** (native scheduler via Meta Business Suite) for **Fri 4 Dec 6:30am IST = Thu 3 Dec 8:00pm US Eastern**, Public, IG deselected (not an IG day), Story share default-on · note: facebook.com Page composer button un-clickable (browser hit-test failure) → Business Suite is the reliable scheduler path |
| 4 Dec | 8 | — | **0 — BLOCKED** (planned: Muslims In USA 253K, row 2, copy T2) | — | $0 | **no posting path available in this session**: browser tool removed from the harness + Zapier Facebook Pages still 0 connections (owner T1 pending) → group post, verify, Fri reel/animation Page post and reactor invites all skipped, nothing fake-logged · next run 5 Dec 11:30 IST will retry row 2 + T2 (row 1 locked out until 7 Dec by the 4-day rule) |
| 4 Dec (retry, 12:30–14:00 IST) | 8 | — | 1 posted (Muslims In USA 252.9K, row 2 ✓, copy T2 271/271 chars byte-exact, posted as Page identity; group rules checked first → Rule 3 "no promotions" so value-first free-article copy only, no book link) | — | $0 | **run completed**: ① Thu giveaway pillar **CONFIRMED PUBLISHED** (search-verified: "Free: the 30-day calm-mama plan…" + free-starter-kit link preview live) ② group T2 **POSTED** — in-feed confirmed at submission; post-hoc verification blocked: `facebook.com/groups/*` returned "content isn't available" for ~2h (session rate limit — unrelated groups loaded fine) + post search index lag, so live-check re-attempted 5 Dec ③ Fri reel/animation pillar **SCHEDULED** via Business Suite: **Sat 5 Dec 6:30am IST = Fri 4 Dec 8:00pm US Eastern**, FB + IG both, calendar-verified with full copy ④ reactor invites: **0** — no reaction notifications exist (honest zero, nothing to invite) |
| 5 Dec | 8 | — | **0 — BLOCKED** (planned: USA muslim families 33.4K, row 3 = warm-up Day 1 → one §4b comment only, no group post yet; copy T3 held) | — | $0 | **no posting path in this session**: browser namespace removed from the harness again (system-update 5 Dec) + Zapier Facebook Pages still 0 connections (owner T1 pending) → skipped: ① warm-up comment in USA muslim families ② Sat question pillar scheduling (Sun 6 Dec 6:30 IST = Sat 5 Dec 8pm US Eastern) ③ reactor invites ④ second-group engagement comment ⑤ deferred live re-check of the 4 Dec T2 post — nothing fake-logged · next run 6 Dec 11:30 IST retries all of it (row 1 stays locked until 7 Dec) |
| 5 Dec (retry, 12:30–13:00 IST, browser restored) | 8 | — | 1 warm-up **comment** (USA muslim families 34.0K, row 3 = Day 1 → comment-only per engagement-first rule; §4b salah comment on a member's "How to make kids love Salah?" post, no links, no mention of site/book; **verified in-feed**: "Islamic Parenting 101 · Saturday, December 5, 2026 at 12:30 PM") | — | $0 | **run completed**: ① Sat question pillar **SCHEDULED** via Business Suite: **Sun 6 Dec 6:30am IST = Sat 5 Dec 8:00pm US Eastern**, FB date+time set to 6 Dec 06:30 (IG date/time fields set too; text-only post → IG skipped by composer, no media), calendar-verified with byte-exact copy ② reactor invites: **0** — every reaction on the 4 recent Page posts is the Page's own Like (honest zero) ③ second-group engagement comment **POSTED** in USA Muslim Parents Hub 24.5K (§4b tantrum comment on a member's "Tired of the tantrums?" post, no links; verified in-feed "12:50 PM") ④ deferred re-check of 4 Dec T2: group located (`groups/736478747104609` "Muslims in USA") but in-group search returns nothing even for "Fajr" (search limited) + global post-search still index-lag → remains "confirmed at submission, re-verify later" ⑤ copy T3 held (no group post on warm-up days) |
| 6 Dec (22:00–22:40 IST) | 8 | — | 1 posted (USA Muslim Parents Hub 24.7K, row 4 ✓ unlocked today; group rules checked first → no promo restrictions; engagement-first → value post #2 with copy T2, **271/271 bytes byte-exact**, posted as Page identity, article link only, no book pitch) | — | $0 | **run completed**: ① group T2 **POSTED + search-verified** (`facebook.com/search/posts?q="Allahumma inni a'udhu bi kalimatillahit-tammati"` → first result ours, in-group, salah-article link preview live) ② Mon value-script pillar **SCHEDULED** via Business Suite: **Tue 7 Dec 6:30am IST = Mon 6 Dec 8:00pm US Eastern**, FB date/time 7 Dec 06:30 (IG fields set too; text-only → IG skipped by composer, same as prior runs), **calendar-verified** with 261/261 byte-exact copy ③ reactor invites: **0** — no reaction notifications exist and the only reaction on recent Page posts is the Page's own Like (honest zero) ④ second-group §4b comment: **NOT POSTED — browser detached mid-run** (browser namespace removed + "No browser is attached" at the moment of submit; comment text had been filled **312/312 exact** into Angel Biha's "kids in public school" member question in USA muslim families — the Post-comment click never ran, so **no comment exists**; draft may still sit in the box) · next run retries it first (still comment-only territory) ⑤ SEO 09:00 checker: 4/4 ENOTFOUND = local DNS blip (direct fetches 200 for robots/sitemap/homepage/github.io) — no generator fix needed |
| 7 Dec (11:30–12:20 IST) | 8 | — | 1 posted (USA muslim families 34.4K, row 3 ✓ first post today — warm-up Day 1–2 done 5–6 Dec; group About checked → no written promo rules + academy link promos common in feed → value post with link OK; copy T2 **271/271 bytes byte-exact**, posted as Page identity, salah-article link only, no book pitch) | — | $0 | **run completed**: ① group T2 **POSTED + search-verified** (`facebook.com/search/posts?q="Allahumma inni a'udhu bi kalimatillahit-tammati"` → first result ours, in USA muslim families, Page identity + salah-article preview) ② Tue story pillar **SCHEDULED** via Business Suite: **Tue 8 Dec 6:30am IST = Mon 7 Dec 8:00pm US Eastern**, FB+IG date/time 8 Dec 06:30, copy **120/120 byte-exact** ("I wrote this book at 11pm…") — **verified in Content → Scheduled: exactly 1 row, 8 December 06:30**; note: first Schedule attempt silently left a duplicate (Mon value-script copy, already published that morning) that the week calendar view didn't render — caught via the Scheduled list, duplicate **deleted** (Actions → Delete post), re-verified 1 row ③ reactor invites: **0** — notifications show only system/welcome notices, no reaction invites exist (honest zero) ④ second-group §4b comment: **POSTED + verified in-thread** — retry of the 6 Dec unsubmitted comment: Angel Biha's "only hijabi in public school" post in USA muslim families, new reply written for the post (462/462 exact, no links, no site/book mention), **"Islamic Parenting 101 · Monday, December 7, 2026 at 12:17 PM"** ⑤ 6 Dec value-script pillar confirmed **PUBLISHED** 7 Dec 06:30 (live on Page) |
| 8 Dec | 8 | — | 1 posted (Muslims Community USA 469.4K, row 1 ✓ unlocked since 7 Dec — last post 3 Dec; group About checked first → no written promo rules, Houston TX; composer shows "pending admin approval"; copy T3 **264/264 bytes byte-exact**, posted as Page identity, book link last) | — | $0 | **run completed**: ① group T3 **POSTED + search-verified** (`facebook.com/search/posts?q="fear makes kids hide"` → first result ours, in Muslims Community USA, Amazon book preview live) ② Wed book-pitch pillar **SCHEDULED** via Business Suite: **Wed 9 Dec 6:30am IST = Tue 8 Dec 8:00pm US Eastern**, copy **P5 242/242 byte-exact** (date pickers needed calendar-click, spinbuttons click+Ctrl+A+digits), FB+IG date/time both set to 9 Dec 06:30 (text-only → IG skipped by composer), **content-calendar-verified: exactly 1 row, 9 December 06:30, no duplicates**; Tue story pillar confirmed **PUBLISHED** 8 Dec 06:30 in Content → Published ③ reactor invites: **0** — reactions dialog shows the only reactor is the Page's own Like, no invite notifications exist (honest zero) ④ second-group §4b comment: **POSTED + verified in-thread** in **Muslims Community In USA 160.9K** (row 5) on Mohammad Ishaq Hijazi's new-member post — §4b general/new-member comment **142/142 exact** with the `[X]` kid-count clause dropped (no verified count exists anywhere in the repo; no fabrication), **"Islamic Parenting 101 · Tuesday, December 8, 2026 at 7:35 PM"** ⑤ **rotation intel**: `groups/736478747104609` = "Muslims in USA" but only **68.6K + Join group (not our member — different group from row 2)**, and vanity `groups/muslimsinus/` returns "content isn't available" (same symptom as 5 Dec session rate limit) → **row 2 URL must be re-verified before its next post (unlocked 8 Dec but held)** ⑥ feeds checked and skipped for engagement (academy promos only): Muslim Parent And Their Children 18.8K, USA Muslim Parents Hub 25K, American Muslims 872.5K, USA muslim families (New posts sort) ⑦ unread notification queued for next run: Al Irshad Quran Academy commented on our USA Muslim Parents Hub post (7 Dec) |
| 9 Dec | 8 | — | **0 posts** — no group unlocked: rows 1/3/4 4-day-locked (posted 8/7/6 Dec), row 2 unlocked but URL still unverified → held, rows 5–8 never-posted → warm-up comment-only | — | $0 | **run completed**: ① **row 2 URL re-verification FAILED again** (vanity `groups/muslimsinus/` same-origin fetch status 200 but "content isn't available"; `736478747104609` = private "Group by Ferhat Saoudi — Muslims in USA" 68.6K + Join button, not ours; exact-phrase group search, Page timeline, post search `"teaching-salah-by-age"` → only USA Muslim Parents Hub hit, "Your groups" list has no "Muslims In USA") → **held; owner must reopen the group from her own Facebook history to recover the URL** ② Wed book-pitch pillar (P5) confirmed **PUBLISHED** 9 Dec 06:30 in Content → Published ③ Thu giveaway pillar **SCHEDULED** via Business Suite: **Thu 10 Dec 6:30am IST = Wed 9 Dec 8:00pm US Eastern**, copy **147/147 byte-exact** (exact reuse of the 4 Dec giveaway caption incl. full https URL), FB+IG date/time both 10 Dec 06:30 (fill on spinbuttons mangled time to 00:00 → fixed with click + Ctrl+A + digit presses), **content-calendar-verified: exactly 1 row, 10 December 06:30, no duplicates** ④ reactor invites: **0** — Reactions dialog on today's P5 post: only reactor = Page's own Like (honest zero) ⑤ §4b comment **POSTED + verified in-thread** in **Muslim Parent And Their Children 18.8K** (row 6, warm-up Day 1: About checked → "Parenting skills", no promo rules; reacted to 3 recent posts first — Sitra Yusuf, My Adab Books, Hope To Help You; §4b sibling-fighting comment on Sitra Yusuf's "to handle sibling fights the Islamic way" post, **116/116 exact**, no links, Page identity), **"Islamic Parenting 101 · Wednesday, December 9, 2026 at 3:24 PM"** ⑥ **row 5 intel**: notification "Your comment was automatically declined in Muslims Community In USA" (19h ago) → 8 Dec §4b comment was auto-declined after appearing in-thread → redo warm-up Day 1 there on 10 Dec ⑦ new group noticed: **Muslims of Ireland** joined ~3 Dec (`groups/1067279138018862`) → added as row 11, non-US overflow only ⑧ row 7 American Muslims checked: About = only "Respect everyone's post"; search/feed = general chat + ads, no parenting-struggle posts → engagement deferred ⑨ unread notifications: Bint E Ishaq mentioned us on our USA muslim families comment ("Mashallah what a good way" — positive, no action needed); Al Irshad Quran Academy comment = promo, ignored ⑩ **repo recovery**: temp wipe deleted `ip101-clone` → fresh clone from GitHub (HEAD `81acc9d`, upstream moved ahead), git identity re-set, all docs intact; note this run's §3/§7 edits are the first commits on the recovered clone |
| 10 Dec | 8 (9 Dec last seen) | — | **0 — BLOCKED** (planned: USA Muslim Parents Hub 25K, row 4 — unlocked today after 6 Dec post; copy T3 value-first) | — | $0 | **no group-posting path in this session**: browser namespace removed from harness again (system-update 10 Dec) + Zapier has **no Facebook Groups app at all** (discover: 0 results; only Facebook Pages, Page-scoped) → group post, post-verify, reactor invites and engagement comment all skipped, nothing fake-logged · deferred to next run: ① row 4 post (still ≥4 days from 6 Dec on 11 Dec) ② row 6 warm-up **Day 2 comment** (owed today) ③ row 5 warm-up Day 1 redo (owed today) · **run completed via Zapier instead**: ① **Zapier Facebook Pages now LIVE with 4 connections** (owner connected; default quratt428@gmail.com) — read + write both validated: page enum `560116793851331` = Islamic Parenting 101 ② Thu giveaway pillar confirmed **PUBLISHED 10 Dec 06:30 IST** via Zapier read (`post_by_you`, created_time 2026-12-10T01:00:03Z, byte-exact 147/147 + "Free Calm Mama Starter Kit" link card) and P5 confirmed published 9 Dec 01:00Z ✓ ③ Fri reel/animation pillar **SCHEDULED for Fri 11 Dec 06:30 IST** via one-off automation **`aut_25eb06b630010xqXhU2bzIElvZ`** (Code Mode fires Zapier `facebook_pages_create_page_post` at 06:30 IST; failure path sends this session a retry prompt) — write path pre-validated with a **draft test** (draft id `560116793851331_122207319410768003` sits in Business Suite → Content → Drafts, same reel copy, safe for owner to delete or ignore) ④ reactor invites: **0** (no browser; Zapier FB Pages has no invite action) ⑤ engagement comments: **0** (same reason) |
| 11 Dec | 8 | — | 1 posted (USA Muslim Parents Hub 25.6K, row 4 ✓ ≥4 days since 6 Dec; About re-checked → no written promo rules;2 value posts seen → copy T3 book pitch **264/264 byte-exact**, Page identity, one paste) | — | $0 | **run completed**: ① group T3 **POSTED + search-verified** (`facebook.com/search/posts?q="fear makes kids hide"` → first result ours in USA Muslim Parents Hub + Amazon book preview; bonus: "Al Irshad Quran Academy commented on your post" notification) ② **Fri reel pillar posted manually via Zapier** (`facebook_pages_create_page_post`, id `560116793851331_122207421848768003`, 11:41) — the one-shot automation `aut_25eb06b630010xqXhU2bzIElvZ` **FAILED 07:30 IST** ("Unknown Code Mode tool: zapier.execute_zapier_write_action" — Code Mode code actions can't call Zapier; status paused → **retired/deleted 11 Dec**; future scheduled Page posts = prompt-type automations or live-session Zapier calls) — documented immediate-post fallback per §10.4 ③ **Sat question pillar SCHEDULED** via Business Suite: **Sun 12 Dec 6:30am IST = Sat 11 Dec 8:00pm US Eastern**, FB+IG date/time both 12 Dec 06:30, copy **130/130 byte-exact**, **Content → Scheduled verified: exactly 1 row, no duplicates** (list was empty before) ④ reactor invites: **0** — reel-note post (11:41) has no reactions yet, giveaway post Reactions dialog shows only the Page's own Like (honest zero) ⑤ §4b comments ×2: **row 6 Day 2 ✓** — ZippyCamel7318's "boarding school in USA for 13yo" post (a day old), tailored reply **455/459** (chars/bytes), **"Islamic Parenting 101 · Friday, December 11, 2026 at 12:12 PM"**; **row 5 Day 1 redo ✓** — first fill landed in the NEXT post's comment box (Global Muslim Ummah thread) → **deleted via Edit-or-delete → confirm Delete**, redo as a **reply to Zaid's comment inside Annisa Irani Abbas's "3.5yo started school" thread**, **275/275**, **"Friday, December 11, 2026 at 4:23 PM"** ⑥ **rule intel**: row 5 group rules dialog = **"Do not promote anything or you will be blocked!" → NO links/promo EVER — §4b value comments only** (discovered 11 Dec) ⑦ URLs recovered + stored in §3: row 4 `groups/707198048840749`, row 5 `groups/361818367508004`, row 6 `groups/901953573210283` |
| 12 Dec | 8 | — | 1 posted (Muslim Parent And Their Children 19.0K, row 6 ✓ first post — About re-checked → "Parenting skills" only, no promo rules; warm-up Day 1–2 done 9/11 Dec; copy T2 value **271/275 chars/bytes** byte-match prior runs, Page identity, salah-article link preview) | — | $0 | **run completed**: ① group T2 **POSTED + search-verified** (`facebook.com/search/posts?q="Allahumma inni a'udhu bi kalimatillahit-tammati"` → result shows our post in Muslim Parent And Their Children) ② **Sat question pillar CONFIRMED PUBLISHED** 12 Dec 06:30 IST (Zapier read: `created_time 2026-12-12T01:00:04Z`, id `560116793851331_122207502242768003`, copy exact 130/130) ③ **Sun rest/review pillar SCHEDULED** via Business Suite: **Mon 13 Dec 6:30am IST = Sun 12 Dec 8:00pm US Eastern**, FB+IG date/time both 13 Dec 06:30, copy **240/245 chars/bytes** (new Sun copy written this run, added to §5 bank), **Content → Scheduled verified: exactly 1 row "13 December 06:30", no duplicates** (list was empty before) ④ reactor invites: **0** — Sat question post has 1 reaction and the Reactions dialog shows only the Page's own Like (honest zero) ⑤ §4b comment **POSTED + verified in-thread** (row 5 Day 2 ✓, doubles as the second-US-group comment): Annisa Irani Abbas's "special practices as a mother who has a daughter" post (2 days old) in Muslims Community In USA, tailored bedtime check-in reply **269/274**, **"Islamic Parenting 101 · Saturday, December 12, 2026 at 2:59 PM"** ⑥ **row 3 intel**: USA muslim families feed/search = academy promos + spam, no fresh parenting-struggle posts found → skipped for engagement this run ⑦ **rotation**: row 6 posted 12 Dec → next post ≥16 Dec; row 5 comment done → next comment/post per 4-day rule |
| 13 Dec | 8 | — | **0 — run blocked** (browser namespace removed from harness 13 Dec + Zapier namespace also removed → no group-posting path; nothing attempted, nothing fake-logged) | — | $0 | **run skipped — tool outage only**: Sun rest/review pillar **CONFIRMED PUBLISHED** on schedule via Zapier read (`created_time 2026-12-13T01:00:13Z` = 06:30 IST, id `560116793851331_122207606408768003`, copy exact 240/245 chars/bytes) — it had been scheduled 12 Dec and fired on its own; no group post, no comment, no invite possible this day; 14 Dec run picks the log back up |
| 14 Dec | 8 | — | **0 — no posting path** (browser namespace still absent → group post + search-verification impossible; Zapier has no Facebook Groups app) — rotation unchanged: row 1 eligible (last post 8 Dec), rows 3/4 ≥15 Dec, row 6 ≥16 Dec, rows 7/8 still warm-up | — | $0 | **run completed (partial — only the Page pillar had a path)**: ① group post: **BLOCKED, not attempted** (browser gone + no Groups app in Zapier) ② **Mon value-script pillar POSTED IMMEDIATELY via Zapier** (`facebook_pages_create_page_post`, id `560116793851331_122207716562768003`, `created_time 2026-12-14T06:07:55Z` = 11:37 IST / 1:07 AM EST) — **§10.4 fallback**: Business Suite unreachable without the browser and Zapier's create-page-post has no schedule field → immediate post instead of the 8pm EST slot; copy **261/263 chars/bytes byte-exact** (matches the 261-char copy calendar-verified on 6 Dec), **verified live via Zapier read: exact match** ③ reactor invites: **0 — blocked** (needs browser; Zapier has no invite API) ④ engagement comment: **0 — blocked** (needs browser) ⑤ Sat + Sun pillars both confirmed published on time via Zapier read ⑥ follower count: not readable without browser (last known 8) |
| 15 Dec | 8 | — | **0 — no posting path** (browser namespace absent + Zapier namespace removed again 15 Dec → group post/search-verify impossible; rotation unchanged: row 1 eligible, rows 3/4 ≥15 Dec → row 3/4 both eligible again but unreachable, row 6 ≥16 Dec, rows 7/8 warm-up) | — | $0 | **run completed (partial — automation-scheduling was the only tool path)**: ① group post: **BLOCKED, not attempted** (no browser, no Groups app anywhere) ② **Tue story pillar POSTED via fired automation** `aut_2784af5c60018RBJPPWRb1ykee` (post `560116793851331_122207922308768003`, `created_time 2026-12-16T05:00:11Z` = 10:30 IST — trigger was 06:30 IST, automation fired ~4h late so the 8pm EST slot slipped to ~2:00am EST; copy byte-exact, **verified via Zapier read: exact string match**; Zapier was absent at session start and became available when the trigger fired — prompt automation proved to be the right call, the only path that day) — created because Business Suite (browser) and live Zapier calls were both unavailable now; prompt-type automation = the sanctioned path for scheduled Page posts (decision 11 Dec) ③ reactor invites: **0 — blocked** (browser needed) ④ engagement comment: **0 — blocked** (browser needed) ⑤ Mon value-script pillar confirmed **PUBLISHED** 14 Dec 06:07 UTC via Zapier read (posted immediately that run as §10.4 fallback) ⑥ follower count: not readable without browser (last known 8) |
| 16 Dec | 8 | — | **0 — no group path** (browser namespace still absent → group post + search-verify impossible; Zapier back but has no Facebook Groups app; rotation unchanged: row 1 eligible since 12 Dec, rows 3/4 since 15 Dec, row 6 since 16 Dec, rows 7/8 still warm-up) | — | $0 | **run completed (Page pillar only)**: ① group post: **BLOCKED, not attempted** (nothing fake-logged) ② **Wed book-pitch pillar POSTED IMMEDIATELY via Zapier** — §10.4 fallback (Business Suite needs the browser; Zapier's create-page-post has no schedule field): id `560116793851331_122207925152768003`, `created_time 2026-12-16T06:01:14Z` = 11:31 IST / 1:01 AM EST, copy **P5 242/242 chars byte-exact** (same copy calendar-verified 8 Dec), **verified via Zapier read: exact string match** ③ **Tue story pillar also landed this morning** — the 15 Dec one-shot automation fired 10:30 IST instead of 06:30 (4h late, ~2:00am EST): `...122207922308768003` → two pillar posts ~1h apart today, timing flagged honestly; prompt automation still proved to be the only path that existed on 15 Dec ④ reactor invites: **0 — blocked** (browser needed) ⑤ engagement comment: **0 — blocked** (browser needed) ⑥ follower count: not readable without browser (last known 8) |
| 17 Dec | 8 | — | **0 — no group path** (browser namespace absent both 17–18 Dec; Zapier present but no Facebook Groups app; rotation unchanged: row 1 eligible since 12 Dec, rows 3/4 since 15 Dec, row 6 since 16 Dec, rows 7/8 still warm-up) | — | $0 | **run delivered late (17+18 Dec prompts arrived together on 18 Dec)**: ① group post: **BLOCKED, not attempted** (nothing fake-logged) ② **Thu giveaway pillar POSTED via Zapier** (`facebook_pages_create_page_post`, id `560116793851331_122208125738768003`, `created_time 2026-12-18T06:02:06Z` = 11:32 IST / 1:02 AM EST on 18 Dec — one day after its 17 Dec run-day; §10.4 immediate-post fallback since Business Suite needs the browser and Zapier's create-page-post has no schedule field; copy **147/147 chars byte-exact**, same giveaway caption as 4/9 Dec incl. full https URL, **verified via Zapier read: exact string match**; dedupe pre-checked — no calm-mama post existed since 16 Dec) ③ reactor invites: **0 — blocked** ④ engagement comment: **0 — blocked** ⑤ follower count: not readable without browser (last known 8) |
| 18 Dec | 8 | — | **0 — no group path** (browser namespace still absent → group post + search-verify impossible; rotation unchanged: row 1 eligible since 12 Dec, rows 3/4 since 15 Dec, row 6 since 16 Dec, rows 7/8 warm-up) | **Fri reel pillar POSTED via fired automation** `aut_287bf039f001tvCZaRYA7Byk44` (post `560116793851331_122208225776768003`, `created_time 2026-12-19T05:07:50Z` = 10:37 IST — trigger was 06:30 IST, automation fired ~4h late so the Fri 8pm EST slot slipped to ~12:07am EST; copy **313/322 chars/bytes byte-exact**, **verified via Zapier read: exact string match**; dedupe pre-checked — no "running on empty" post existed since 18 Dec; Zapier was absent when this run created the automation and present when the trigger fired — prompt automation again proved to be the only viable path) | $0 | **run completed (partial — Page pillar only)**: ① group post: **BLOCKED, not attempted** ② Thu giveaway pillar posted (see 17 Dec row — both pillars handled in this consolidated pass) ③ Fri reel pillar scheduled for its correct slot tomorrow morning (avoids a same-day double post; last time two pillars landed 1h apart it was flagged) ④ reactor invites: **0 — blocked** (browser needed) ⑤ engagement comment: **0 — blocked** (browser needed) ⑥ follower count: not readable without browser (last known 8) |
| 19 Dec | 8 | — | **0 — no group path** (browser namespace absent again → group post + search-verify impossible; Zapier present but no Facebook Groups app; rotation unchanged: row 1 eligible since 12 Dec, rows 3/4 since 15 Dec, row 6 since 16 Dec, rows 7/8 warm-up) | — | $0 | **run completed (Page pillar only)**: ① group post: **BLOCKED, not attempted** (nothing fake-logged) ② **Sat question pillar POSTED IMMEDIATELY via Zapier** — §10.4 fallback (Business Suite needs the browser; Zapier's create-page-post has no schedule field): id `560116793851331_122208228152768003`, `created_time 2026-12-19T06:00:33Z` = 11:30 IST / 1:00 AM EST, copy **129/129 chars byte-exact** (same copy calendar-verified 12 Dec), **verified via Zapier read: exact string match**; dedupe pre-checked (no question post in feed) ③ **Fri reel pillar also landed this morning** — the 18 Dec one-shot automation fired ~4h late (trigger 06:30 IST, actual 10:37 IST): `...122208225776768003` → **two pillar posts ~53 min apart today** (reel 05:07Z + question 06:00Z), timing flagged honestly, same pattern as 16 Dec; **recurring lesson: prompt automations fire ~4h late — live-session Zapier posting at run time is the more reliable path for exact slots** ④ reactor invites: **0 — blocked** (browser needed) ⑤ engagement comment: **0 — blocked** (browser needed) ⑥ follower count: not readable without browser (last known 8) |
| 20 Dec | 8 | — | **0 — no group path** (browser namespace absent → group post + search-verify impossible; Zapier back again after being removed 20 Dec morning — namespace flapping daily, only live-session calls work; rotation unchanged: row 1 eligible since 12 Dec, rows 3/4 since 15 Dec, row 6 since 16 Dec, rows 7/8 warm-up) | — | $0 | **run completed (Page pillar only)**: ① group post: **BLOCKED, not attempted** (nothing fake-logged) ② **Sun rest/review pillar POSTED IMMEDIATELY via Zapier** — §10.4 fallback (Business Suite needs the browser; Zapier's create-page-post has no schedule field): id `560116793851331_122208331646768003`, `created_time 2026-12-20T06:00:47Z` = 11:30 IST / 1:00 AM EST, copy **240/245 chars/bytes byte-exact** (same copy published 13 Dec), **verified via Zapier read: exact string match**; dedupe pre-checked (no Sunday-reminder post in feed since 13 Dec) ③ single pillar post today (no double — 19 Dec's pair was the late automation) ④ reactor invites: **0 — blocked** (browser needed) ⑤ engagement comment: **0 — blocked** (browser needed) ⑥ follower count: not readable without browser (last known 8) |
| 21 Dec | 8 | — | **0 — no group path** (browser namespace absent → group post + search-verify impossible; Zapier present but flaky — write call ended in ECONNRESET; rotation unchanged: rows 1/3/4/6 eligible, rows 7/8 warm-up) | — | $0 | **run aborted mid-pillar (connection error) — retroactively verified 22 Dec**: ① group post: **BLOCKED, not attempted** ② **Mon value-script pillar POSTED** — the Zapier write call raised `ECONNRESET` so the run reported failure and never logged, but a feed read on 22 Dec proves Facebook had accepted it: id `560116793851331_122208465734768003`, `created_time 2026-12-21T12:18:04Z` = 17:48 IST / 12:18 PM EST, copy **261/263 chars/bytes byte-exact — exact string match confirmed** (single post, no duplicate from the reset) → logged here with the real outcome rather than as a failure ③ reactor invites: **0 — blocked** ④ engagement comment: **0 — blocked** ⑤ follower count: not readable without browser (last known 8) |
| 22 Dec | 8 | — | **0 — no group path** (browser namespace absent; Zapier back after flapping off again — namespace toggles daily, live-session calls only; rotation unchanged: rows 1/3/4/6 eligible, rows 7/8 warm-up) | — | $0 | **run completed (Page pillar only)**: ① group post: **BLOCKED, not attempted** (nothing fake-logged) ② **Tue story pillar POSTED IMMEDIATELY via Zapier** — §10.4 fallback (Business Suite needs the browser; Zapier's create-page-post has no schedule field): id `560116793851331_122208567656768003`, `created_time 2026-12-22T06:01:25Z` = 11:31 IST / 1:01 AM EST, copy **119/122 chars/bytes byte-exact** (same copy published 16 Dec), **verified via Zapier read: exact string match**; dedupe pre-checked (no 11pm-story post since 16 Dec) ③ 21 Dec's Mon pillar retroactively confirmed posted + exact (see row above) ④ reactor invites: **0 — blocked** (browser needed) ⑤ engagement comment: **0 — blocked** (browser needed) ⑥ follower count: not readable without browser (last known 8) |
| 23 Dec | 8 | — | **0 — no group path** (browser namespace absent → group post + search-verify impossible; Zapier flapped off→on again same day, live-session calls only; rotation unchanged: rows 1/3/4/6 eligible, rows 7/8 warm-up) | — | $0 | **run completed (Page pillar only)**: ① group post: **BLOCKED, not attempted** (nothing fake-logged) ② **Wed book-pitch pillar POSTED IMMEDIATELY via Zapier** — §10.4 fallback (Business Suite needs the browser; Zapier's create-page-post has no schedule field): id `560116793851331_122208684650768003`, `created_time 2026-12-23T08:31:22Z` = 14:01 IST / 3:31 AM EST (later slot than usual — this run fired mid-afternoon), copy **P5 242/244 chars/bytes byte-exact** (same copy published 8/16 Dec), **verified via Zapier read: exact string match**; dedupe pre-checked (no P5 post since 16 Dec) ③ reactor invites: **0 — blocked** (browser needed) ④ engagement comment: **0 — blocked** (browser needed) ⑤ follower count: not readable without browser (last known 8) |

---

## 8. Owner tasks (≤3, paste into Claude in Chrome one at a time)

**T1 — connect Facebook + Instagram to Zapier (one click, unlocks Page & IG auto-posting):**
```
Open these two links in turn and click "Allow"/"Connect" for the Facebook and Instagram accounts you use for Islamic Parenting 101: https://mcp.zapier.com/api/v1/connect-auth/FacebookV2CLIAPI?accountId=29431812 and https://mcp.zapier.com/api/v1/connect-auth/InstagramBusinessCLIAPI?accountId=29431812 — then reply "connected".
```
Send back: "connected".

**T2 — cross-promote the Page from Instagram (1 minute, permanent):**
```
Open Instagram → Profile → Edit profile → in the Website field paste: https://www.facebook.com/profile.php?id=61573040110829 → Save. (If there is no Website field, paste it as the first line of your bio instead.)
```
Send back: "done".

*(Old T2 "invite friends" removed on owner request 3 Dec — growth now comes from reactor invites + cross-channel links, not her personal friend list.)*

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

---

## 10. Research pass (2 Dec 2026): who's already doing this, and what the 2026 data says

Sources: live Facebook/Instagram search, Social Insider & Sprout Social 2025 benchmarks
(via TrueFuture Media), Pulpi.ai Facebook Organic Growth 2026, Cropink/Later 2025 studies.

### 10.1 Benchmark — the accounts already winning in this niche

**Facebook Pages (search "islamic parenting"):**

| Page | Followers | What they do right |
|---|---|---|
| Islamic Parenting Network | **121K** | Founded 2011 (15 yrs of consistency), links own site, Educational Consultant category, 98% recommend (21 reviews), video-led |
| Islamic Parenting (IslamicParenting101) | **48K** | Education website category — authority label, big email/site asset behind it |
| Islamic Parenting Guide | 8.2K | Long-form education |
| Islamic Parenting Tips | 4.3K | Short tips |
| Islamic Parenting Page | 1.2K | Community |
| **Ours** | **8** | Only one in the top 15 with an actual **book** + free site with 33 pages |

**Instagram (muslim mom / parenting):** `@_holisticmuslimah` 86K (604 posts, follows only
29), `@muslimmamas` 21K (2,098 posts), `@muslimmummy` 7.1K (5,971 posts), `@the.muslimmom`
8K (44 posts, faceless niche page). Pattern: **high volume + faceless + broadcast** — the
winners post constantly and barely follow anyone back.

**What this tells us:** nobody in the top of this niche is doing daily value +
psychology-driven animation + a book funnel. The 121K page grew on consistency + video
since 2011. Our unfair advantages: a real book, 33 pages of free SEO content, and a daily
posting machine they don't have. We don't need to out-post them — we need 100 real
followers who trust us.

### 10.2 The 2026 rules the plan is built on (from the data)

**Facebook**
1. Page reach for small Pages is near zero on its own — **reach lives in Groups + Reels**
   (hence §3's daily group run and §6's animations).
2. Facebook **suppresses external links** in reach ranking → never post a bare link as the
   whole post; upload video natively, put links in the first comment or in body text after
   the hook.
3. **Text + single-image "community" posts** (questions, opinions, stories) outperform
   promotional posts dramatically → §5's Sat question post is a reach play, not filler.
4. A **branded Group** gets far more organic reach than a Page — create
   "Islamic Parenting 101 — Parents" once the Page passes ~50 followers (owner task, Q1).
5. Reply to every comment within 24 hours — early engagement is the ranking signal.

**Instagram**
6. Reels get **2.25× the reach of photos**; carousels get the most *saves*; static = least.
   Mix: **3–4 Reels + 2–3 carousels + 1–2 static per week** (our A1–A5 pipeline + cross-post Zap).
7. **Under-5K accounts average 3.79% engagement vs 0.9% for 200K+** — small is the
   advantage. Don't imitate mega-accounts.
8. **The first 3 seconds decide everything:** up to 50% of viewers drop off there; Reels
   with >60% 3-second hold get **5–10× more reach**. → Every animation must open on the
   hook text in ≤1.5s, movement in the first 0.5s, no logo intro (already §6's rule).
9. Optimal length: 7–15s for hooks/trending, 15–30s for tips, 30–60s for teaching.
   Completion rate beats length — a 12s reel at 80% watch beats a 60s reel at 30%.
10. Best posting windows: **11am–1pm and 5–7pm local**; highest average views 10pm–12am.
    → Page/IG posts land 5:30pm IST; the daily run posts to groups at 11:30am.
11. Face-in-frame lifts retention 35% — we're faceless, so compensate with **constant
    motion + burned-in text** (already the house style).

**Book selling**
12. Authors in 2026 sell through groups treated as *communities, not broadcast channels*:
    value-first posts where promo is banned (our T2 copy), full pitch only where allowed.

**Organic Page growth without ads (researched 3 Dec 2026 — replaces the invite-friends lever)**
13. The algorithm distributes content to **non-followers** based on watch time, comments and
    private shares — an 8-follower Page is not a ceiling; reach lives in Reels + Groups (rule 1).
14. **Invite post reactors**, not friends: click the reactions list on a Page post → Invite
    the people who reacted but don't follow. They already raised a hand; conversion is far
    higher than a cold friend blast, and it keeps the personal network out of the business.
15. Put **external links in the first comment**, not the post body — outbound links in the
    body are reach-ranked down. (Group posts: value text in the post, book/article link last
    or in comments per group rules.)
16. **Reply to every comment fast** (rule 5) — early back-and-forth is a ranking signal and
    the single cheapest engagement play.
17. **Cross-promote every channel you own:** site footer now links the Page (generator fix),
    IG bio links the Page (owner T2), email list signs off with the Page link, Pinterest
    profile links the site. Zero-cost distribution from traffic you already have.

### 10.3 The growth plan (how 8 → 100 by 28 Feb)

| Lever | Mechanism | Expected contribution | When |
|---|---|---|---|
| **L1 Daily group run** (§3) | Value/pitch posts in 10 groups → bio/Page link → profile visit → follow | the main source: 1–3 follows/day on good days | running now (3 Dec) |
| **L2 Reels 3×/week** (§6) | A1–A5 animations, hook ≤1.5s, native upload (rule 2) → Reels are the only surface that reaches non-followers | +2–5 per reel that lands; a single good one can do +20 | A1 done; A2 next |
| **L3 Community posts** (§5) | Sat question + Tue story — text posts get reach the promo posts don't; reply to every comment in 24h (rule 5) | +1–2/week | weekly |
| **L4 Reactor invites + cross-channel links** | Daily run: on recent Page posts, open the reactions list and **Invite** anyone who reacted but doesn't follow (warm — they already engaged; never personal friends, owner rule 3 Dec). Site footer now links the Page (generator fix, live on every page); IG bio link = owner T2; welcome comment (not a DM) for every new follower | +1–3/week compounding; replaces the old invite-friends lever | running |
| **L5 Cross-post to IG** (§2) | Same visual Mon/Wed/Fri via Zap → IG is the second discovery engine | +1–2/week | after T1 |
| **L6 Own Group (Q1)** | Branded group = durable reach the algorithm favors (rule 4); members get the book offer first | compounding, Feb | when Page ≥50 |

**Rules that keep it honest:** no follow-for-follow, no buying followers, no DM outreach
(she can't message anyway), **no inviting personal friends (owner rule 3 Dec)** — reactor
invites only go to people who already engaged with Page content; every follower comes from
content that helped someone.

**Weekly check (§9):** if L1 gives zero new followers two weeks running → swap group list;
if Reels give zero reach → the hook is the problem, fix the first 1.5s before making more.

### 10.4 US audience — where the Americans are, and when they're awake

Owner requirement: **US-first audience.** Three levers, all live:

1. **Groups (biggest lever).** The three groups joined on 2 Dec add **756K US members**
   to the rotation (§3) — now 6 of the top 8 groups are US-specific. Group posts are where
   US parents actually discover a new Page.
2. **Timing.** IST → US Eastern is **−10.5h**, so:
   | Our post time | US time | Verdict |
   |---|---|---|
   | 11:30 IST (daily run) | 1:00am ET / 10:00pm PT | West Coast evening ✓, East Coast asleep |
   | 5:00–6:30pm IST (IG Zap) | 6:30–8:00am ET | **US morning scroll — best window** |
   | 8:00pm ET target for Page posts | 5:30am IST next day | **US prime time — set via Meta's native scheduler** |

   Because browser automation only runs while her PC is on (daytime IST), the daily run
   will use Facebook's **native "Schedule" composer** so Page posts land at 8:00pm ET
   regardless. If the scheduler flow ever fails, it posts immediately and logs the
   fallback in §7.
3. **Content & SEO.** Site, book and copy are already US-English with US pricing
   (Amazon .com, $4.99 Kindle). GA4 `outbound_click` + a weekly country breakdown in §9
   confirms whether US share is rising; if a UK/CA group outperforms US two weeks running,
   it still doesn't displace a US group — US stays ≥5 posts/week.

### 10.5 Instagram (the second engine)

**Where it stands:** the Instagram account is **not connected yet** — Zapier IG auth is
task T1. Nothing posts to IG until that click happens (or she logs instagram.com into the
browser, which also lets the daily run post directly, no Zapier needed).

**The plan once connected:**
- **3 posts/week (Mon/Wed/Fri)** = the same animation/visual the Page gets, caption
  rewritten for IG (line breaks, 20–25 niche hashtags: #islamicparenting #muslimmoms
  #gentleparenting #raisingmuslimkids), **link in bio** → book link (IG captions don't
  hyperlink).
- **Format mix (rule 6–7):** Reels for discovery (2.25× reach of photos), 1 carousel/week
  for saves, 1 static/story for warmth. 3–4 Reels + 2–3 carousels + 1–2 static per week.
- **Hook discipline (rule 8):** first 1.5s = the hook text, movement at 0.5s, no logo
  intro. Under-5K accounts get 3.79% engagement — that's our edge, use it.
- **Timing (rule 10):** 18:30 IST = **8:00am ET** US morning window.
- **Growth mechanics:** no follow-for-follow, no bought followers, no mass-DMs. Followers
  come from Reels reach + the FB Page's reactor-invite loop + link-in-bio from every group post.
- **Weekly:** read follower + reach numbers into §7; if a Reel beats 2× median reach,
  make the next animation in that style.
