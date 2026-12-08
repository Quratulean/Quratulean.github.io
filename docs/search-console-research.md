# Google Search Console research (property: islamicparenting101.com)

Search Console needs the owner's Google login, so I cannot read it. The owner runs one message and sends back the list. Refresh every 2 weeks and log the date below.

## Owner task (about 3 minutes)
Paste into the Claude in Chrome extension:

```
Open https://search.google.com/search-console and choose the property islamicparenting101.com (I am already signed in). Do not enter any passwords.
1. Performance > Search results, date range Last 28 days. Send me the top 25 queries with clicks, impressions, CTR and average position, then the top 15 pages with the same numbers.
2. Indexing > Pages. Send me the counts for Indexed and Not indexed, and each reason listed with its count and a few example URLs.
3. Sitemaps. Send me the status of sitemap.xml and how many pages were discovered.
4. For these URLs, use URL Inspection > Request indexing (about 10 a day, stop if it shows a quota message): https://islamicparenting101.com/trending.html and the 14 newest articles listed in https://islamicparenting101.com/sitemap.xml.
Send me everything as a simple list.
```
Send back: that list.

## How I use it
| Signal | Action |
|---|---|
| Query at position 8 to 30 | Write or expand an article for that query |
| Many impressions, CTR under 2% | Rewrite the title and description |
| "Discovered, not indexed" | Add internal links, request indexing |
| No impressions on a new article | Check it is in the sitemap and linked from its pillar |

## Results 8 Dec 2026 (collected with Claude in Chrome; property is the URL-prefix `https://islamicparenting101.com/`, not a domain property)

### Performance, last 28 days (data to 6 Dec, web search)
Totals: **5 clicks, 391 impressions, CTR 1.3%, average position 16.2.** Only 11 queries have data (Google hides rare queries).

| Query | Clicks | Impr. | CTR | Position |
|---|---|---|---|---|
| islamic parenting | 0 | 5 | 0% | 63.8 |
| childrens dua | 0 | 2 | 0% | 66.5 |
| dua learning for kids | 0 | 2 | 0% | 68.0 |
| parentingmoslemjunkie.blogspot.com | 0 | 1 | 0% | 1.0 |
| islamic guide to parenting | 0 | 1 | 0% | 9.0 |
| daily duas for kids | 0 | 1 | 0% | 16.0 |
| ramadan chart for kids | 0 | 1 | 0% | 47.0 |
| salah kids age | 0 | 1 | 0% | 53.0 |
| duas for children | 0 | 1 | 0% | 66.0 |
| duas for kids | 0 | 1 | 0% | 71.0 |
| muslim parenting books | 0 | 1 | 0% | 81.0 |

| Page (top 15) | Clicks | Impr. | CTR | Position |
|---|---|---|---|---|
| /gentle-parenting-in-islam.html | 2 | 39 | 5.1% | 19.2 |
| /how-to-discipline-a-child-in-islam.html | 1 | 143 | 0.7% | 11.6 |
| /ramadan-with-kids.html | 1 | 27 | 3.7% | 27.4 |
| /ramadan-planner.html | 1 | 21 | 4.8% | 12.7 |
| /get-kids-up-for-fajr.html | 0 | 55 | 0% | 8.4 |
| /daily-duas-for-kids.html | 0 | 28 | 0% | 36.6 |
| /islamic-parenting-guide.html | 0 | 21 | 0% | 42.0 |
| /toddler-tantrums-islamic-parenting.html | 0 | 14 | 0% | 8.5 |
| /teaching-salah-by-age.html | 0 | 14 | 0% | 17.1 |
| /articles.html | 0 | 14 | 0% | 38.0 |
| /resources.html | 0 | 13 | 0% | 28.3 |
| /about.html | 0 | 12 | 0% | 5.8 |
| / (home) | 0 | 11 | 0% | 3.9 |
| /topic-gentle-parenting.html | 0 | 11 | 0% | 25.6 |
| /book.html | 0 | 9 | 0% | 5.1 |

### Indexing > Pages
- **Indexed: 30. Not indexed: 3** (2 reasons).
- Alternate page with proper canonical tag: 1 — `/index.html` (fine: canonical is `/`).
- Discovered - currently not indexed: 2 — `/privacy.html`, `/terms.html` (low value, no action needed).
- Crawled - currently not indexed: 0.

### Sitemaps
- `/sitemap.xml`: submitted 25 Nov, last read 6 Dec, status **Success**, **37 discovered pages** (the sitemap now has 49 URLs; Google has not re-read it since the 7-8 Dec articles).

### URL Inspection > Request indexing (8 Dec)
All 10 were "URL is not on Google / URL is unknown to Google" and are now **requested** (priority crawl queue), no quota message:
trending.html, screen-free-activities-for-muslim-kids, ramadan-vision-board, ramadan-decoration-ideas-for-kids, easy-ramadan-recipes-for-families, when-your-teen-stops-praying, taraweeh-with-toddlers, ramadan-meal-plan-with-kids, ramadan-gift-ideas-for-kids, ramadan-countdown-for-kids.
**Still to request (next day, same message):** first-phone-social-media-for-teens, body-safety-for-muslim-kids, ramadan-planner-for-kids, ramadan-family-routine, ramadan-activities-for-muslim-kids, praying-with-kids-around-you.

### What the numbers say (actions)
| Signal | Page / query | Action |
|---|---|---|
| Many impressions, CTR 0.7% | /how-to-discipline-a-child-in-islam.html (143 impr., pos 11.6) | Rewrite title + description first; push to page 1 with internal links |
| Position 8 to 30, 0 clicks | /get-kids-up-for-fajr.html (55, pos 8.4), /toddler-tantrums (14, pos 8.5), /teaching-salah-by-age (14, pos 17.1) | Expand to ~2,000 words, sharper titles |
| Query at position 9 | "islamic guide to parenting" | Use the phrase in the pillar `/islamic-parenting-guide.html` title/H2 (now pos 42) |
| Dua cluster (6 queries, pos 16 to 71) | childrens dua, dua learning for kids, duas for kids/children | Expand `/daily-duas-for-kids.html` with those exact phrases; consider a "duas for kids printable" page |
| Query "ramadan chart for kids" (pos 47) | /ramadan-planner.html | Add "Ramadan chart for kids" wording + printable chart |

## Log
| Date | Clicks | Impressions | Indexed pages | Notes |
|---|---|---|---|---|
| 2026-12-08 | 5 | 391 | 30 (3 not indexed) | 28 days; avg pos 16.2; sitemap Success, 37 discovered; 10 URLs requested |
