# Competitor research — 7 Dec 2026

Live SERP + Amazon + sitemap scraping (Google via browser, amazon.com, sitemaps).
Pinterest search requires login, so the Pinterest section reuses the 5 Dec top-10 scrape
in `docs/pin-playbook.md`.

**Honest caveat:** Google now puts an AI Overview in position 1 for most of these queries, so
"position 2" below is effectively the first real organic result. Positions are desktop, signed-out.

---

## 1. The headline finding: we are not ranking for anything

| Target keyword | Our position | Rahmly | First real result |
|---|---|---|---|
| teaching salah by age | **not in top 20** | — | darularqam.org |
| how to stop yelling at your kids islam | **not in top 20** | 6 | ayeina.com |
| toddler tantrums islamic gentle parenting | **not in top 20** | **4** | infaq.org.au |
| muslim mom burnout | **not in top 20** | 6 | happymuslimmom.com |
| gentle parenting in islam | **not in top 20** | — | alhakam.org |
| ramadan planner for kids | **not in top 20** | — | pinterest.com |

- `site:islamicparenting101.com` returns **11 pages, and most are nav/legal** (About, Contact,
  Disclaimer, Terms, Resources, Printables, Book). Our ~24 articles are largely **not indexed**.
- We do rank #3 and #9 for the exact brand string `"islamic parenting 101"` — but note
  **involvedfather.com owns the same phrase** at position 2 and 8 (they run an "Islamic Parenting 101"
  course). Brand search is contested.
- GA4 agrees: **8 organic sessions in 9 days.**

**Read:** this is not a content-quality problem, it is an *indexation + authority* problem.
The site is 3–4 weeks old in Google's eyes. Nothing we publish will rank until the existing
24 articles get crawled.

---

## 2. The direct competitor: rahmly.com

Closest match to our positioning — "Islamic Parenting, Pregnancy to 18: Sourced Guides".

| | Rahmly | Us |
|---|---|---|
| Sitemap URLs | **151** | **38** |
| Actual guides | **~140** | ~24 |
| Email capture | yes | no |
| Shop | yes | yes |
| App | yes (Android) | PWA only |
| Word count on home | 2,442 | 867 |
| Ranking on our topics | 4–6 | not top 20 |

**Rahmly has already written almost our entire article list**, verbatim in intent:
`gentle-parenting-in-islam`, `how-to-stop-yelling-at-your-kids-islam`,
`toddler-tantrums-islamic-gentle-approach`, `muslim-mom-burnout-and-guilt`,
`how-to-teach-a-child-to-pray-age-by-age`, `ramadan-activities-for-kids`,
`kids-first-fast-ramadan-guide`, `raising-muslim-kids-in-the-west`.

**Their URL architecture is the lesson:** everything lives under `/guides/<topic>/`
with keyword-slug paths, grouped by 15 hub categories
(`/guides/salah-worship/`, `/guides/emotions-discipline/`, `/guides/parent-wellbeing/` …).
We use flat root-level `.html` files with 4 topic hubs that are thin.

**Their uncovered gaps** (topics we could take first): body safety for Muslim kids,
talking to kids about online pornography, first phone / social media for teens,
my teen stopped praying, co-parenting after divorce, single Muslim parent,
raising a child with special needs, Christmas at school, Halloween,
Islamophobia and bullying, non-Muslim family and convert parents.

---

## 3. Everyone else ranking (by query cluster)

**Anger / discipline cluster** — ayeina.com (58 blog links, shop, courses, email list,
established brand), halalparenting.com, productivemuslim.com, infaq.org.au,
raisingmuslimkidlets.wordpress.com. `rahmly` 6th.

**Salah teaching** — darularqam.org, qafschool.com, mysalahmat.com, dar-ahlullah.com,
jamiahafs.com, jeddahmom.com, nooracademy.com, getsajdah.com. Product-led sites
(mysalahmat = a physical salah mat) rank with commercial intent.

**Tantrums** — infaq.org.au, mindful-muslimah.com, rahmly.com.

**Mom burnout** — happymuslimmom.com, ruhcare.com, awazthevoice.in, rahmly.com,
muslimfamilyhub.org.

**Ramadan planner** — Pinterest (position 1), kohlchildrensmuseum.org, twinkl.co.uk,
understandquran.com, islam4kids.org. **This SERP is winnable** — no strong blog owns it.

**Blog-shaped competitors with real infrastructure:**
- **ayeina.com** — 85 links, 58 blog links, shop + courses + email. The authority in this niche.
- **muslimfamilyhub.org** — 32 links, email capture, "Keeping Your Cup Full" burnout article.
- **ruqayasbookshelf.com** — children's book shop + blog + email.
- **islam4kids.org** — activities + printables + courses.
- **salaam-mummy.com** — small, but ranks #1 for "islamic parenting tips blog".

---

## 4. Amazon: the book field is winnable

Leader: **Positive Parenting in the Muslim Home** (ASIN 0974295051)
- **147 reviews, 4.7★**, BSR **#595,582 Books / #3,657 Parenting**, **439 pages**, $30

Our **Hearts Before Habits** (B0HT85P9R2 paperback / B0HHDYLG3W Kindle):
- **0 reviews**, **76 pages**, $30

**Review counts across the whole niche (honest numbers):**

| Book | Reviews | Stars |
|---|---|---|
| My First Book of Duas | 181 | 4.8 |
| Positive Parenting in the Muslim Home | 147 | 4.7 |
| Raising a Jihadi Generation | 116 | 4.8 |
| How to Talk to your Muslim Child about Sex | 53 | 4.6 |
| Meeting the Challenge of Parenting in the West | 47 | 4.8 |
| The Muslim Parents Handbook (2026) | 26 | 4.7 |
| A Practical Guide to Raising Muslim Children in the West | 19 | 4.5 |
| Children of Faith (2026) | 2 | 5.0 |
| Islamic Guide to Parenting (2026) | 2 | 5.0 |
| Raising Children the Prophet's Way (2026) | **0** | — |
| Raising Young Muslims (2026) | **0** | — |
| **Hearts Before Habits** | **0** | — |

**Two things stand out:**
1. **The category leader has only 147 reviews.** This is a thin niche — 20–30 reviews would put
   us in the top 5. It is not a moat, it is a gap everyone is failing to close.
2. **Price/content mismatch:** we charge **$30 for 76 pages**; the leader charges $30 for
   **439 pages**. Same price, ~6× less content. That is the single biggest conversion risk on
   `/book.html`. Either drop the price or make the page justify it (the $7 planner and free kit
   are doing the heavy lifting instead).

Fresh 2026 entrants (Children of Faith, Islamic Guide to Parenting, Raising Children the
Prophet's Way, Raising Young Muslims) are all sitting at 0–2 reviews — the shelf is being
flooded right now, and none of them have traction either.

---

## 5. What this means — ranked by leverage

1. **Get the 24 existing articles indexed.** Nothing else matters for SEO until this happens.
   Submit the sitemap to Google Search Console (owner click, one time), and keep the
   IndexNow Zap firing. Expected: indexing, not ranking, in 1–2 weeks.
2. **Rahmly proved the format works and is stealable.** Move to `/guides/<keyword-slug>/`
   URL structure with hub categories — but **only if we're willing to 301**, since we already
   have 24 URLs. Cheaper path: keep flat URLs, add real hub pages that interlink.
3. **Fill the gaps Rahmly doesn't cover** (body safety, first phone, teen stopped praying,
   non-Muslim family, special needs). These are also the highest-intent "worried parent" searches.
4. **Ramadan planner SERP is the winnable one** — no blog owns it, and we have the printable
   plus the article. Pinterest already holds position 1 for that exact query, which is why
   the pin strategy is correct.
5. **Amazon: reviews are the whole game.** 20–30 reviews = top 5 in this niche. Our current
   funnel (free kit → email → 2 subscribers) is not producing them. Review copies to the
   Facebook group warm-up audience is the cheapest path — **but no review-for-gift** per policy;
   free book with no strings is allowed.
6. **Reprice or reframe the book.** $30 / 76 pages against $30 / 439 pages is a visible
   mismatch to anyone who comparison-shops.
7. **No competitor has an email list worth fearing**, and 3 of 4 have capture forms we lack.
   MailerLite launch (T3) is still the right call.

---

## 6. Open questions for the owner

- Do we want the `/guides/` URL migration (better SEO, needs 301s) or stay flat?
- Book price: drop it, or add pages?
- Which 3 gap topics do we write first?

**Answered (7 Dec, owner said "do it yourself"):** stay flat URLs (build hubs instead), price unchanged
(/book.html to justify it), and the 3 gap topics were written the same day:
`body-safety-for-muslim-kids`, `first-phone-social-media-for-teens`, `when-your-teen-stops-praying`
(all ≥1,800 words, every hadith/ayah verified live on sunnah.com / quran.com before publishing).

---

## 7. What are they earning? (8 Dec 2026, estimates only)

No competitor publishes revenue, and Similarweb/Semrush credits are exhausted, so these are
rough, labelled estimates, not facts.

- **Book leader (Positive Parenting in the Muslim Home):** Amazon BSR ~#595k Books (snapshot
  of 5 Dec; another retailer showed ~#465k). Rule of thumb at that rank: roughly 5–15 copies a
  month on Amazon.com, i.e. **about $30–$100 a month in royalties**, plus other retailers and
  the audiobook. It has 147 reviews; it is not a big earner, it is just the biggest in a small niche.
- **Ayeina:** blog since 2015, team (editor, social media manager, VA), ads on the blog,
  gratitude journals and a course bundle sold through third-party stores. Likely income is
  ads + digital products, probably a few hundred to low thousands of dollars a month. No numbers found.
- **Rahmly:** shop + Android app + email; pricing not found. Unknown.
- **Takeaway:** the niche pays small amounts per product. The money is in **many cheap digital
  products + email list + ads**, not one book. Our $7 planner and list plan fit that model.

### 7b. Read directly from their sites (8 Dec 2026)
- **Rahmly:** 119 free guides, "no ads, no trackers", so **no ad income**. Money = iOS app Premium:
  **$9.99/year or $29.99 once** (3-day trial); Android still in beta. No shop page found (404).
  Revenue depends on app subscribers, which are not public.
- **Ayeina:** 15,000 Facebook fans, 65,940 followers (Facebook page), 28,000 Instagram followers.
  Co-founder says they started with $100 and now have "10+ books, courses, and more"; sells a
  lifetime-access Islamic Productivity Course (price not shown on page, non-refundable, WhatsApp
  group support). Courses/e-store pages exist; prices are behind the store.
- Estimate stays rough: Ayeina likely earns from course sales + books + ads/affiliates on a
  ~94K combined audience; Rahmly from app subs. Neither number is verifiable.
