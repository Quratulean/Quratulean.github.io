# Handoff: Islamic Parenting 101 (owner: Tabasum Majeed), 7 Dec 2026

Read `CLAUDE.md` first: it holds the full project state, accounts, build steps and brand.

## Goal
Sell the book *Hearts Before Habits* (Kindle $4.99, paperback $14.99 on Amazon) and the $7 Ramadan Family Planner (https://payhip.com/b/Cj8vS). Grow the blog (https://islamicparenting101.com), Pinterest (digitalallio428), email list (MailerLite) and Facebook Page. $500 by 31 Dec 2026 is a stretch. Ramadan starts about 8 Feb 2027.

## Rules
- Voice: "The Wise Older Sister". Tagline: Heart first. Habit second.
- Only well-attributed Quran/hadith; contested fiqh stays neutral; say "ask a qualified scholar".
- Short answers. Any task the owner must do herself is a ready-to-paste message for the Claude in Chrome extension, plus one line on what to send back. She never shares passwords.
- Never commit the planner PDFs to this public repo.

## Done recently
- Planner pins redesigned; 72-pin Pinterest queue (about 15 days); checklist infographic pins for every article.
- Ramadan routine and activities articles expanded to about 2,000 words; new article live: ramadan-gift-ideas-for-kids (1,932 words). Each article gets a quoted-sentence originality search.
- Home and planner page conversion fixes; free starter kit is the main home call to action.
- Payhip store banner and About text: `img/payhip/store-banner.jpg`, `docs/payhip-store.md` (owner applied via Chrome).
- One Canva infographic exported to her Google Drive. Higgsfield connected read-only, free plan, 0 credits.

## Findings (5 Dec)
No sales yet. 66 visits in 30 days: direct 45, Facebook 9, Google 7, github.io 4, Pinterest 0. The planner page gets attention but no sales. The launch email to the Starter Kit group was never sent.

## Next
1. Owner sends the launch email in MailerLite (draft: `docs/launch-messages.md`).
2. Write 4 Ramadan articles: countdown calendar, meal plan, toddlers, Eid activities.
3. Expand about 10 short articles to about 2,000 words (get-kids-up-for-fajr first).
4. More infographics (Canva or the pin pipeline).
5. Check the Payhip store after the owner's design update.
6. Confirm the Facebook Page link (footer uses profile id 61573040110829; Zapier shows 560116793851331, probably the same Page).
7. Early honest Amazon reviews only (no paid or swapped reviews).
8. January: book plus planner bundle offer.

## Build
`python3 tools/publish.py && python3 tools/pages.py && python3 tools/blog.py && python3 tools/site.py`, then commit and push to `main`. New articles: add to ART/PIN (featured.py), HOOK/HOOK_D/ITEMS_D (pin_variants.py), BOARD (pin_queue.py).
