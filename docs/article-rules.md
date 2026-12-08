# Article rules — Islamic Parenting 101 (owner rules, 8 Dec 2026)

One page. Every article follows ALL of it, in this order. The older rules (§7–9 of
`docs/blog-content-plan.md`) stay in force; this page adds research-first, richness, SEO and
Google submission.

## A. Research first (before writing a word)
- **Google Search Console check.** Real data beats guesses: the queries people already find us with, impressions, clicks, average position and pages not indexed. Search Console has no API I can reach, so the owner pastes the numbers (message in `docs/search-console-research.md`). Use it to (1) write articles for queries where we show at positions 8 to 30, (2) improve titles on pages with many impressions and few clicks, (3) fix pages marked "Discovered, not indexed".
- **Pinterest trends check.** Read `docs/pinterest-research.md` and refresh it (Pinterest ideas pages, the yearly Parenting and Ramadan trend reports, search autocomplete). Pick topics that match a rising term, use that exact term in the title and first 100 words, and note the trend in the research file. Source list for me: trends.pinterest.com (Pinterest Trends), pinterest.com/ideas, the yearly Parenting and Ramadan trend reports. Checked 8 Dec: these hosts are now reachable from my sandbox, but Trends and the ideas pages load their data with JavaScript behind a login, so I cannot read the numbers myself. Fallback: the owner opens trends.pinterest.com in Chrome and pastes the top terms (ready message in `docs/pinterest-research.md`).
1. **Who ranks:** search the exact mom phrase on Google/Bing. Open the top 5. Write down what each
   covers, what they miss, how long they are. Our angle = what is missing (scripts, Sunnah, a plan).
2. **What moms ask:** note the "People also ask" questions, Pinterest ideas/related searches and
   Reddit/Facebook-group wording (`docs/pinterest-research.md`, `docs/reddit-research.md`,
   `docs/audience.md`). Use their words in headings.
3. **Gap check:** `docs/content-gaps.md` + `docs/competitor-research.md`. Do not write what
   rahmly/ayeina already own unless we add something real (a plan, a script, a table, a printable).
4. **Sources:** collect the Quran/hadith references and any real study FIRST (see C).
5. Save 5 bullet notes of the research in the commit message or `docs/research-log.md`.

## B. Content must be rich (a reader should not need a second article)
- 1,900–2,500 words (pillars 2,300–2,800). Never padded.
- Every article has: a real-moment opening (not "In today's world"), 1 table, 1–2 scripts
  (`<div class="script">`), 1 "Try this tonight" tip box, an age breakdown, common mistakes,
  an honest "when it is harder / seek help" section, "Your one step this week".
- At least 3 concrete specifics a competitor lacks (an exact script, a 2-week plan, a
  troubleshooting table, numbers, a worked example).
- 3+ internal links (pillar once, 2 siblings), book once, printable/planner when it fits.
- FAQ block of 3–5 real questions at the end (also gives rich-result chances).

## C. Religious accuracy (non-negotiable)
- **Never quote from memory.** Open quran.com / sunnah.com, read the full text, quote exactly,
  cite collection + number. Run `python3 tools/check_refs.py posts/<slug>.md` — it checks every
  Quran ayah automatically and lists every hadith for the manual sunnah.com check.
- Weak or disputed grade → leave it out or say so honestly. Rulings → "scholars differ; ask a
  qualified scholar". No invented "Islamic proverbs".
- Only state a statistic if we have the source link. Otherwise "research suggests" or leave it out.

## D. 100% human voice (honest: no tool can *guarantee* passing every AI detector)
- Voice: "The Wise Older Sister". Warm, direct, a little humor, short paragraphs.
- Include something only a real mother would say: a small believable scene, a specific time of
  day, a real objection ("but my 4-year-old won't sit still"). Ask the owner for one true
  personal line per article when possible (marked `<!-- owner: add real story -->`).
- Vary sentence length. Contractions. Occasional fragment. No lists of adjectives.
- **Banned phrases:** "In today's fast-paced world", "navigate", "delve", "tapestry", "it is
  important to note", "unlock", "game-changer", "journey" (overused), "Moreover/Furthermore"
  chains, "In conclusion".
- Read the draft aloud once; fix anything that sounds like a brochure.

## E. Plagiarism check (before publish — free, no CAPTCHA)
1. Pick 3 distinctive sentences (not Quran/hadith) from the finished article.
2. Search each in quotes on Bing/Google. Only our own search echo may appear.
3. Any other hit → rewrite that passage from scratch (never swap synonyms).
4. Record "originality checked: date, 3 sentences, 0 copies" in the commit message.
5. Optional formal report (owner, 2 minutes): paste the text into a free checker.

## F. SEO (on page)
- Main keyword in: title (≤60–65 chars), meta description (140–160), first 100 words, one H2,
  URL slug, image alt text. 4–6 related terms spread naturally (no stuffing).
- Headings answer real questions; table of contents is automatic.
- Image: featured image + alt text; Pinterest pin made from `tools/featured.py`.
- Run `python3 tools/publish.py` (adds Article + Breadcrumb schema, canonical, sitemap).
- Link the article from its pillar page and 2 siblings (no orphans); add to the topic hub.

## G. Publish, then submit (every article, same day)
1. Build in order: `publish.py → pages.py → blog.py → site.py`; check word count printed.
2. Commit + push to `main`; confirm the live URL returns 200.
3. **Bing / Yandex / Seznam:** IndexNow POST (key file in repo root) — I do this myself.
4. **Google Search Console:** Google has no write API we can use, so this is an owner task.
   Give her the ready Claude-in-Chrome message (below) — URL Inspection → "Request indexing"
   for each new URL (limit about 10 a day), and confirm `sitemap.xml` shows "Success".
5. Make 2–3 pins for the article (new photos, different layouts), add to `docs/pin-queue.json`.
6. Log it in `docs/blog-content-plan.md` status table.

### Owner message for Google Search Console (paste into Claude in Chrome)
```
Open https://search.google.com/search-console and select the property islamicparenting101.com.
For each URL below: paste it in the top "Inspect any URL" bar, wait for the result, and if it says
"URL is not on Google" click "Request indexing" (do not click anything else). If it asks for a
CAPTCHA or sign-in, stop and tell me. Then open Sitemaps and tell me the status of sitemap.xml.
URLs: <list the new article URLs>
Send me back: for each URL, "indexed", "requested" or the error text.
```
