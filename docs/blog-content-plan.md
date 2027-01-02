# Islamic Parenting 101 — Blog Content Plan (v1, 23 Nov 2026)

Site: https://quratulean.github.io · Author: Tabasum Majeed · Goal: help Muslim moms → Pinterest traffic → book *Hearts Before Habits* + free printables.

> **Before writing any article, follow `docs/article-rules.md`** (research, richness, source check, human voice, plagiarism check, SEO, Google submission).

## 1. How the keywords were chosen
- Method: live search-result review for each topic (who ranks, what angle they take, what's missing), plus how moms phrase problems (question-style, "how to…", by age, by situation).
- Honest limit: no paid keyword tool is connected, so exact monthly volumes are NOT known. Priorities below are based on (a) topic demand seen across top results, (b) low competition angle (practical + scripts + Sunnah), (c) Pinterest seasonality. Validate after 4–6 weeks with Pinterest Analytics / Google Search Console and re-rank.
- Gap we exploit: top results are either scholarly (long Q&A, few practical steps) or generic parenting lists with a Muslim label. Nobody owns **"practical scripts + Sunnah + warm voice"**. That is our lane.

## 2. Signature voice — "The Wise Older Sister"
- Tagline: **Heart first. Habit second.** (from the book's idea)
- Sounds like: warm, honest, practical, never guilt-tripping; an older sister who has been through it and is not a scholar.
- Always: open with a mom's real moment (2–3 sentences, present tense); short paragraphs; "you"; real scripts in quotes; a **"Try this tonight"** tip box; a table of "Instead of… / Try saying…" or "By age" where it fits; one honest "when it's harder" paragraph (counselor/doctor/scholar referral); close with **"Your one step this week"**; soft book/printable mention once.
- Never: shame, perfection language, fear-based religious pressure, "in today's fast-paced world", invented hadith/statistics, fiqh rulings stated as settled.
- Religious accuracy: Quran by Surah:ayah; hadith by collection; weak/disputed narrations flagged or left out; "ask a qualified scholar" for rulings.

## 3. Pillar → cluster map (hub-and-spoke)
Each pillar ≈ 2,200–2,600 words, targets the broad head term, links to every cluster. Each cluster ≈ 1,800–2,200 words, targets one long-tail term, links up to its pillar + 2 siblings + book/printable.

### Pillar A — Islamic Parenting (the complete guide)  `islamic-parenting-guide`
Head keyword: islamic parenting · related: how to raise muslim children, tarbiyah, parenting in islam, muslim parenting tips
Clusters:
- phrases-every-child-needs-to-hear — 10 phrases every child needs to hear (existing, expand)
- teach-kids-about-allah — how to teach kids about Allah (love, not fear)
- muslim-mom-burnout — Muslim mom burnout & self-care
- daily-duas-for-kids — daily duas for kids (morning, food, sleep, travel)

### Pillar B — Gentle Parenting in Islam  `gentle-parenting-in-islam`
Head keyword: gentle parenting in islam · related: islamic discipline, positive parenting islam, prophet muhammad ﷺ with children
Clusters:
- how-to-stop-yelling-at-your-kids — 7 Sunnah steps (existing, live)
- how-to-discipline-a-child-in-islam — discipline without hitting or shaming
- toddler-tantrums-islamic-parenting — big feelings, ages 1–4

### Pillar C — Teaching Kids Salah  `teaching-salah-by-age`  (existing slug, expand)
Head keyword: how to teach kids salah · related: teach child to pray, salah for kids by age, age 7 prayer
Clusters:
- get-kids-up-for-fajr — Fajr without fights
- teach-quran-to-kids-at-home — Quran at home, any age
- (cross-link) daily-duas-for-kids

### Pillar D — Ramadan with Kids  `ramadan-with-kids`  (existing slug, expand)
Head keyword: ramadan with kids · related: ramadan activities for kids, ramadan for toddlers, ramadan kindness calendar
Clusters:
- teach-kids-to-fast-ramadan — gradual fasting by age
- (cross-link) get-kids-up-for-fajr, daily-duas-for-kids, printables.html

(Later waves: Eid, Dhul Hijjah/Qurbani, back-to-school, teens & hijab talk, bedtime routine, sibling rivalry, screen time, Islamic names, new Muslim parents.)

## 4. Keyword map (primary · secondary · intent)
| Slug | Primary keyword | Secondary keywords | Intent |
|---|---|---|---|
| islamic-parenting-guide | islamic parenting | how to raise muslim children, tarbiyah, muslim parenting tips | Learn / pillar |
| gentle-parenting-in-islam | gentle parenting in islam | islamic discipline, positive parenting islam | Learn / pillar |
| teaching-salah-by-age | how to teach kids salah | teach child to pray, salah by age, prayer at age 7 | How-to / pillar |
| ramadan-with-kids | ramadan with kids | ramadan activities for kids, ramadan for toddlers | Seasonal / pillar |
| how-to-stop-yelling-at-your-kids | how to stop yelling at your kids | anger in islam, calm parenting | Problem-solving |
| how-to-discipline-a-child-in-islam | how to discipline a child in islam | islamic discipline without hitting, time out islam | Problem-solving |
| toddler-tantrums-islamic-parenting | toddler tantrums islam | big emotions toddler muslim | Problem-solving |
| get-kids-up-for-fajr | get kids up for fajr | child fajr prayer, fajr routine | Problem-solving |
| teach-quran-to-kids-at-home | teach quran to kids at home | quran for children, learn quran kids | How-to |
| daily-duas-for-kids | daily duas for kids | dua before eating kids, sleeping dua children | List / printable |
| teach-kids-to-fast-ramadan | how to teach kids to fast | kids fasting ramadan age, practice fast | Seasonal how-to |
| teach-kids-about-allah | how to teach kids about allah | explain allah to child, love of allah | How-to |
| muslim-mom-burnout | muslim mom burnout | self care muslim mothers, mom guilt islam | Support |
| phrases-every-child-needs-to-hear | phrases every child needs to hear | words of affirmation kids islam | List / shareable |

## 5. Internal-linking rules (enforced by tools/publish.py)
1. Every cluster has `pillar:` in front matter → shows a "Part of the guide" box at the top and a link to the pillar.
2. Every pillar lists all its clusters automatically ("In this guide") and links to each in-text.
3. "Keep reading" = siblings in the same pillar first, then newest.
4. In the body: each article links to its pillar once (descriptive anchor, not "click here"), 2 sibling articles where natural, `book.html` once, `printables.html` when relevant.
5. Never leave an orphan: every new article must be linked from its pillar and at least 2 others.
6. Never change a published slug; add a redirect page if one must move.

## 6. Cadence & seasonal calendar
- Now–Dec: publish waves 1–2 (pillars + clusters). 
- Weekly after: 2 new cluster articles + 1 refresh of an older article (add internal links, update date if materially changed).
- Pinterest: every article gets 3 pin designs (different hooks), posted over 3 weeks; pins link to the article, never the homepage.
- Seasonal: Ramadan 2027 is expected around early–mid February 2027 (moon sighting decides), so Ramadan pins should start by late December; Eid article + printable by mid-Jan; Dhul Hijjah/Qurbani wave in spring; back-to-school wave in July.
- Monthly review (first Monday): top articles by outbound clicks, saves; update titles/pins of the 3 weakest; plan next month's 8 topics.

## 7. Article checklist (quality gate)
Main keyword in title, first 100 words, one H2, description · 1,900–2,500 words · scripts + a table + tip box · accurate sources · pillar link + 2 siblings + book once · "Your one step this week" · phone + desktop render check · tracker updated.

## 8. Religious sources — where every Quran ayah & hadith comes from (owner rule 4 Dec)

**Verified live 4 Dec 2026 — these three sites work and are the only citation sources:**

| Source | Use for | URL format (verified) | Gives |
|---|---|---|---|
| **quran.com** | Every Quran quote | `quran.com/31/18` → loads `quran.com/luqman/18` | Arabic + English translation + Ibn Kathir tafsir |
| **sunnah.com** | Every hadith | `sunnah.com/bukhari:6131` | Full hadith text, narrator, book/chapter, hadith number |
| **islamqa.info** | Rulings/questions (cite as "scholars say", never as our own ruling) | `islamqa.info/en/answers/<number>` | Scholar Q&A with references |

**Rules:**
1. Never write a hadith or ayah from memory — open the source, read the full text, quote
   it faithfully (no paraphrase inside quotation marks).
2. Cite in text as: "the Prophet ﷺ said … (Sahih al-Bukhari 6131)" / "… (Quran 31:18)" —
   collection + number, exactly as the source site numbers it.
3. Weak/disputed narrations: check the grade on sunnah.com (Bukhari/Muslim = strong;
   single-collection hadiths: note the collection honestly, e.g. "in Sunan Abi Dawud").
   If the grade is doubtful — leave it out entirely.
4. Add the source link in the article (e.g. link the citation to sunnah.com/quran.com) —
   readers can verify = trust + it's what our articles already promise.
5. Fi qh/rulings: state as "scholars differ" + "ask a qualified scholar" — never settled.

## 9. Originality — 100% human, zero plagiarism (owner rule 4 Dec)

**How we prove it (free, no CAPTCHA, ran live 4 Dec):**
- Every article is written fresh in Tabasum's voice (§2) — never copied, never spun.
- **Quoted-sentence search:** take 3 distinctive sentences from the finished article, search
  each in quotes on Bing. Result 4 Dec: **1 hit each = only the search echo itself**, 0 other
  web copies for `teaching-salah-by-age`, `how-to-stop-yelling-at-your-kids`,
  `toddler-tantrums-islamic-parenting`. → original.
- Paid checkers (smallseotools, duplichecker) exist but sit behind bot-protection/CAPTCHA —
  if she ever wants a formal report, it's a 2-minute owner paste; the quoted-search is our
  standing weekly check (add to §9 Sunday review: 1 random article, 3 sentences).
- **Never:** spin/rephrase someone else's article, copy du'a lists from other blogs, use
  AI-generated "hadith", or paste text without rewriting in our voice. Borrowed *ideas* are
  fine (topics are common); borrowed *sentences* are not.

## Status log
| Date | Slug | Type | Words | Status |
|---|---|---|---|---|
| 2026-12-09 | sibling-rivalry-islamic-parenting | cluster (gentle-parenting-in-islam) | 2,352 | live, IndexNow sent |
| 2026-12-09 | prepare-for-ramadan-with-kids | published, cluster: ramadan-with-kids |
| 2026-12-10 | how-to-make-eid-special-for-kids | cluster (ramadan-with-kids) | 2,206 | live, IndexNow sent |
| 2026-12-11 | no-time-for-ibadah-as-a-mom | cluster (islamic-parenting-guide) | 2,196 | live, IndexNow sent |
| 2026-12-14 | teach-kids-about-sadaqah-in-ramadan | cluster (ramadan-with-kids) | 2,367 | live, IndexNow sent, 3 pins queued |
| 2026-12-20 | 7-7-7-rule-of-parenting-in-islam | cluster (islamic-parenting-guide) | 2,717 | live, IndexNow sent, 3 pins queued |
| 2026-12-20 | ramadan-traditions-for-kids | cluster (ramadan-with-kids) | 2,367 | live, IndexNow sent, 3 pins queued |
| 2026-12-20 | gentle-parenting-for-muslim-dads | cluster (gentle-parenting-in-islam) | 2,664 | live, IndexNow sent, free PDF printables/muslim-dad-guide.pdf, 3 pins queued |
| 2026-12-21 | how-strict-should-muslim-parents-be | cluster (gentle-parenting-in-islam) | 2,441 | live, IndexNow sent, 3 pins queued |
| 2026-12-22 | welcoming-a-newborn-in-islam | cluster (islamic-parenting-guide) | 2,551 | live, IndexNow sent, 3 pins queued |
| 2026-12-23 | raising-muslim-kids-in-the-west | cluster (islamic-parenting-guide) | 2,300 | live, IndexNow sent, 3 pins queued |
| 2026-12-24 | new-year-goals-for-muslim-moms | cluster (islamic-parenting-guide) | 2,355 | live, IndexNow sent, 3 pins queued |
| 2026-12-24 | muslim-child-asks-about-christmas | cluster (islamic-parenting-guide) | 2,438 | live, IndexNow sent, 3 pins queued |
| 2026-12-25 | winter-break-activities-for-muslim-kids | cluster (islamic-parenting-guide) | 2,234 | live, IndexNow sent, 3 pins queued |
| 2026-12-25 | screen-time-for-muslim-kids | cluster (gentle-parenting-in-islam) | 2,181 | live, IndexNow sent, 3 pins queued |
| 2026-12-25 | child-refuses-quran-class | cluster (teaching-salah-by-age) | 2,066 | live, IndexNow sent, 3 pins queued |
| 2026-12-25 | best-islamic-parenting-books | cluster (islamic-parenting-guide) | 1,954 | live, IndexNow sent, 3 pins queued |
| 2026-12-25 | last-10-nights-of-ramadan-with-kids | cluster (ramadan-with-kids) | 2,393 | live, IndexNow sent, 3 pins queued |
| 2026-12-25 | ramadan-good-deeds-for-kids | cluster (ramadan-with-kids) | 2,286 | live, IndexNow sent, 3 pins queued |
| 2026-12-28 | suhoor-ideas-for-picky-kids | cluster (ramadan-with-kids) | 2,433 | live, IndexNow sent, 3 pins queued |
| 2026-12-30 | ramadan-shopping-list-for-families | cluster (ramadan-with-kids) | 2,233 | live, IndexNow sent, 3 pins queued |
| 2027-01-02 | ramadan-letter-to-teacher | cluster (ramadan-with-kids) | 1,830 | live, IndexNow sent, 3 pins queued |
