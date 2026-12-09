# Islamic Parenting 101 — project handoff for Claude Code

Owner: Tabasum Majeed. Goal: sell the book *Hearts Before Habits* (Islamic parenting, for Muslim mothers) and grow Pinterest (digitalallio428) + this blog (https://islamicparenting101.com — custom domain since 2026-11-24 via `CNAME`; old https://quratulean.github.io redirects; GitHub Pages from `main`).
Working rule from the owner: do everything online; don't pile files on her computer. Never enter her passwords; she handles sign-ups/verification clicks/CAPTCHAs.
**Owner preference (2026-11-24): every task she must do herself is given as a ready-to-paste message for the Claude in Chrome extension** (one code block per task; it signs her in nowhere and stops for passwords, payments, tax/ID details and CAPTCHAs, which she does), plus one line saying what to send back.

## Skills (in .claude/skills/)
- `islamic-parenting-blog` — write/publish ~2,000-word SEO articles (read `docs/blog-content-plan.md` first).
- `pinterest-project-manager` — status, weekly report, pin pipeline, posting to Pinterest.
- `pinterest-viral-pins` — design pins (render.js / animate.js).
- `islamic-parenting-design` — design any non-pin visual (printables, trackers, worksheets, badges, certificates, infographics, email headers, social graphics, logo variants), using the published "Islamic Parenting 101" design system. Templates in its `templates/`.
- `growth-sales-manager` — the overseer and sales expert: weekly review, funnel fixes, sales copy and offers, owner tasks; keeps `docs/sales-log.md`.
- `islamic-parenting-seo` — keyword research, on-page audit (one-command checker inside), technical SEO, domain move steps, Pinterest SEO, AdSense/affiliate readiness.

## Site system
- Articles live in `posts/<slug>.md` (front matter: title, description, date, kicker, type: pillar|cluster, pillar: <slug>, keywords).
- Images: `python3 tools/featured.py [slug]` draws each article's featured image (`img/articles/<slug>.jpg`, 1200x800, used on cards, article top and og:image) and a tall Pinterest version (`pins/<slug>.jpg`, 1000x1500, used by "Save to Pinterest"). New article → add its headline + icon to `ART` in that script, run it, then publish.py. Needs `pip install markdown` and Playwright.
- Build (always this order): `python3 tools/publish.py` (articles, sitemap, robots, articles.json) → `python3 tools/pages.py` (free-starter-kit, thank-you, contact) → `python3 tools/blog.py` (blog home index.html, Blog page articles.html with search + topic filter, topic-*.html pages, feed.xml RSS) → `python3 tools/site.py` (privacy, disclaimer, terms, resources = Amazon affiliate page, 404, shared footer, AdSense/GA head block, ads.txt). Then `python3 tools/check_meta.py` (local pre-push check, same limits as the daily live SEO checker: title ≤60ch, description ≤165ch, one h1 — generators also raise on violations). Then commit + push to `main`.
- Amazon Associates (US) tracking id `islamicparent-20` is ON in `amazon_tag` (2026-11-24); no Amazon.in account yet.
- Google Search Console: verified (HTML tag), sitemap.xml submitted, status Success, 31 pages found (2026-11-24).
- Money switches live in `tools/site.json`: `adsense_client` (ca-pub-…), `amazon_tag` (Associates id), `ga4_id`, `shop_url`. Empty = off. Fill in when the owner's accounts are approved, rebuild, push.
- Own domain: the scripts read `CNAME`. Only add `CNAME` after DNS points to GitHub Pages (steps in the SEO skill).
- Voice: "The Wise Older Sister"; tagline *Heart first. Habit second.* Only well-attributed Quran/hadith; contested fiqh/aqidah neutral; "ask a qualified scholar".
- 14 articles live (4 pillars + 10 clusters). 12 are ~1,000–1,300 words and still need expanding to ~2,000 (same slugs). Status table: `docs/blog-content-plan.md`.

## Forms and email
- Email sign-up: MailerLite (account 2818911, embed form `JjOyLM`, group "Starter Kit") — `forms.js` + `tools/pages.py`.
- Contact form: Formspree `https://formspree.io/f/mljbopga` (messages go to quratt428@gmail.com).
- Free gift PDF: `gift/calm-mama-starter-kit.pdf` (source was /home/claude/gift/kit.py — not in repo).
- Welcome automation "Welcome Series - Calm Mama Starter Kit" is ACTIVE in MailerLite (4 emails: day 0, 2, 4, 7). Sender: islamicparentingresearchteam@gmail.com (verified).
- Double opt-in is OFF on the "Free Starter Kit" form (2026-11-24, owner request) so the welcome email sends immediately; reCAPTCHA stays on. Form redirect URL = https://quratulean.github.io/thank-you.html (PDF download there). Live test confirmed: welcome email arrives (lands in Gmail Promotions, which is normal for a Gmail sender; a custom-domain sender later will help).
- Earlier test sign-ups that stayed "unconfirmed" will not get the series; re-sign-up fixes it.

## Accounts
- Pinterest digitalallio428 — **Business account**, display name "Islamic Parenting 101 | Hearts Before Habits", website quratulean.github.io **claimed** (p:domain_verify meta already inserted by tools/publish.py and tools/pages.py; content "7ef4da08a9bc8f1ef568d82c019d2f69"). Profile logo: `img/logo-v2.jpg` (the round H&H mark). 13 boards exist.
- GitHub Quratulean/Quratulean.github.io; GoDaddy: **islamicparenting101.com** registered 2026-11-24, expires 2027-11-24, auto-renew OFF (consider moving to Cloudflare Registrar before renewal), privacy on. DNS at GoDaddy: 4 A records @ → 185.199.108-111.153, CNAME www → quratulean.github.io (verified via dns.google); Canva connected.
- Zapier Pinterest connection: "digitalallio428 #2" (selected_api PinterestCLIAPI) — used by the pinterest-project-manager skill to post pins via `create_pin`.
- KDP: both formats submitted 2026-11-24, status "In review" (up to 72 h). Paperback $14.99 (8.5x11, standard color, 76 pp). Kindle $4.99 (70% royalty). Worldwide rights. No KDP Select. AI disclosure: texts "some sections, extensive editing"; cover one/few AI-generated images, minimal editing; tool "Claude"; translations none. **Kindle edition LIVE (2026-11-29)**: ASIN B0HHDYLG3W, link https://www.amazon.com/dp/B0HHDYLG3W?tag=islamicparent-20 (now on book.html). Paperback link (ASIN B0HT85P9R2, owner-supplied 2026-11-30, not verified from the sandbox) is on book.html: https://www.amazon.com/dp/B0HT85P9R2?tag=islamicparent-20.

## Brand / design system
- Published as a Claude design-system artifact titled "Islamic Parenting 101": tokens (cream #FBF5EC, terracotta #A8553F, mustard #D9A94A, sage #4F7358, blush #F3D9CF, dusty blue #4E7388, plus Playfair Display + Lato), the brand book (README), and components Cover / PinCard / ArticleHero / BrandButton. Any new output should reach for those tokens and components first.
- Round profile logo (H&H monogram) source: `img/logo-v2.jpg` (also uploaded to the design system under assets/Logos). Featured "Heart first. Habit second." cover pin: `img/pin-cover.jpg`.

## Pins posted (2026-11-24)
- "Teaching Salah by Age" — pin 943504190726399898, board Teaching Kids Salah & Quran, link /teaching-salah-by-age.html.
- "Heart First. Habit Second. Islamic Parenting 101" (brand cover pin) — pin 943504190726404005, board Hearts Before Habits Islamic Parenting Book, link / (home).
- Article pins (2026-11-24): "Ramadan with Kids" 943504190726405824 and "Teach Kids to Fast" 943504190726405830 (board Ramadan with Kids); "Gentle Parenting in Islam" 943504190726405837 (board Gentle Muslim Parenting). Posting works with Zapier `create_pin` (the raw POST /v5/pins request returned "Invalid request body").
- 2026-11-24 (evening): "How to Stop Yelling at Your Kids: 7 Sunnah Steps" 943504190726414880 and "10 Phrases Every Child Needs to Hear" 943504190726414883 (board Gentle Muslim Parenting), images served from islamicparenting101.com. The daily task skips them and starts from the du'as pin.
- Scheduled task "Post daily Pinterest pin" (trig_01SkptkeMEhU4TnNWULzw7gc) runs daily ~10:17 Asia/Kolkata starting 2026-11-25 and posts the next unposted pin from a 13-pin queue (yelling, phrases, duas, quote, fajr, mama, quran, tantrums, burnout, allah, discipline, guide, phrases article pin), then idles. Idempotent: checks the board before posting.
- OpenCode automations (2026-12-05): **"Daily SEO health check (hardened)"** `aut_245e89e6b001RQ9k9aFYktJeXC` — cron `0 9 * * *` Asia/Kolkata, code action, crawls all sitemap URLs (status/canonical/og:h1/title/desc/JSON-LD/speed), robots.txt, sitemap, github.io 301, GA4 tag; **retries each fetch 3x (700ms pause, also on 5xx) and reports real error messages** so network blips don't false-alarm; **silent when green**, messages the session only when something breaks, weekly all-clear on run 7 (replaces `aut_237d3ad29001k7999CIqAtEuuJ`, which false-alarmed 5 Dec). **"Daily Facebook book-selling run (US-first, engagement-first)"** `aut_2413c74fc001yPkkrjSJmAqK4H` — cron `30 11 * * *` Asia/Kolkata, **warm-up rule** (new group = §4b comments only for first 2 days, no links), posts to a US group + Page pillar post (scheduled 8pm US Eastern via Business Suite) + **invites post-reactors who don't follow (L4, never personal friends — owner rule 3 Dec)** + **1 engagement comment in a second US group (§4b, no promotion)**, verifies and logs to `docs/facebook-growth-system.md` §7. (Recreated 4 Dec with engagement-first steps; replaces `aut_23b9c58c2001oWmz6s8yCKfOeo`, which replaced `aut_2369245ca001JaD4A1X0h2QFyl`.)

- GA4 via Zapier (connected 2026-12-05, account `majeedt779@gmail.com`): app `GoogleAnalytics4CLIAPI`, account `accounts/417453211`, property `properties/565843542` (islamicparenting101.com, tag G-NT6C4KH815). Pull traffic with `runReport` (action `runReport` on `execute_zapier_write_action`) — pass `accountId` + `propertyId` when resolving `metrics`/`dimensions` enums via inspect. Raw GET on this app is broken (params land in JSON body). Baseline 5 Dec (30d, 5 Nov–5 Dec): 66 sessions — direct 45, google 7, facebook 9, github.io 4; US 28 / India 23; top pages: / (35), /ramadan-planner.html (25), /book.html (21), /printables.html (21); 0 conversions.
- Canva via Zapier (connected 2026-12-05, "Tabasum Majeed"): app `App205891CLIAPI`, 12 actions incl. create_design, autofill, upload asset, export (export needs `format__quality: 1-100`). Owner's 4 pin designs export at 1000x1500; their style (cream+terracotta+sage watercolor florals, serif) is the approved standard for all future pins. Design titles in her account don't match contents — identify by export, not title.

## Paid product
- Payhip product: https://payhip.com/b/Cj8vS (stored as `_payhip_url_pending_payments` in tools/site.json). Owner confirmed payments connected 2026-11-30; `shop_url` is SET to that URL and the Ramadan page buy button is live. Payhip banner/cover images: `img/payhip/`. MailerLite launch campaign "Book launch + Ramadan Planner" is a DRAFT to group Starter Kit (only 2 subscribers on 2026-11-30); owner sends it.
- **Ramadan Family Planner & Kids Activity Pack** (19 pages, A4 + Letter, $7). Source: `tools/ramadan_pack.py <out_dir>` then `node tools/render_pack.js <out_dir>`. The PDFs are the product: NEVER commit them to this public repo; the owner uploads them to the shop (Payhip planned). Sales page `ramadan-planner.html` (built by `tools/site.py`); its buy button uses `shop_url` in `tools/site.json` (empty = "launching soon" → free kit sign-up). Previews in `img/shop/`. Ramadan articles show a promo box (publish.py).

## Open work
0. Money goal: $500 by 31 Dec 2026 — plan and owner actions in `docs/money-plan-december.md`.
0b. Domain follow-ups: owner ticks "Enforce HTTPS" in repo Settings → Pages once the certificate is ready; re-claim islamicparenting101.com on Pinterest (new p:domain_verify code needed — add it next to the old one in publish.py/pages.py); Google Search Console tag added 2026-11-24 (`google_verify` in tools/site.json; owner clicks Verify + submits sitemap.xml). Live check 2026-11-24: https://islamicparenting101.com serves the site with a valid certificate; www and quratulean.github.io 301 to it. Both scheduled tasks were updated 2026-11-24 to islamicparenting101.com URLs: daily pin (trig_01SkptkeMEhU4TnNWULzw7gc, ~10:17 IST) and weekly report (trig_01SbdEs8techgi9BthtbDfeH, Mondays 08:31 IST; now also checks Payhip/Amazon/book status and gives owner tasks as Claude in Chrome messages).
1. (Done) MailerLite sign-up works end to end. Optional: add a "check Promotions/Spam" note on thank-you + sign-up pages (tools/pages.py).
2. Expand the 12 short articles to ~2,000 words.
3. Kindle link is on book.html. Still to do: add the paperback link when live; update MailerLite welcome email 4 (owner, via Claude in Chrome); post the book promo pin was POSTED 2026-11-30 (pin 943504190726577594, board Hearts Before Habits Islamic Parenting Book). Launch messages are in `docs/launch-messages.md` (owner has no WhatsApp: use MailerLite broadcast + personal email + groups).
4. Google Search Console + sitemap submission; later, domain islamicparenting101.com.
5. Weekly Monday report (also a scheduled task in her Claude account) — now covers Pinterest analytics (unlock after a few weeks of data).

See `docs/research-weeks1-3.md` (SERP research) and `docs/content-gaps.md` (ranked gap list, write in that order), `docs/audience.md` (research) and `docs/content-plan-dec-feb.md` (Dec–Feb plan).
See `docs/` for the content plan and the Amazon sales outlook, and the project doc `claude/publishing-and-launch-status.md` for the live KDP state.

## Pinterest queue (updated 2026-12-02)
- Scheduled task trig_01SkptkeMEhU4TnNWULzw7gc now runs 5x/day (IST 07:17, 10:17, 18:17, 21:17, 00:17), posting ONE pin per run from `docs/pin-queue.json` (47 pins, ~10 days; first unposted by title on its board). Rebuild the queue with `python3 tools/featured.py && python3 tools/pin_variants.py && python3 tools/pin_queue.py`, push, and add new articles to ART/PIN (featured.py), HOOK (pin_variants.py), BOARD/TAGS (pin_queue.py).
- Pin designs: A = `pins/<slug>.jpg`, B = `-b` (dark question hook), C = `-c` (blush list), products `pins/product-{planner,book}-{a,b,c}.jpg`. Animated MP4s: `python3 tools/animate_pin.py <slug>` -> `pins/video/<slug>.mp4` (Zapier cannot upload video; owner uploads in Pinterest).
- New Ramadan keyword cluster published 2026-12-02: ramadan-planner-for-kids, ramadan-activities-for-muslim-kids, ramadan-family-routine (the last two ~1,400 words; expand to ~1,900).

## Update 2026-12-08 (read first in a new session)
- **Article rules:** `docs/article-rules.md` (research incl. Pinterest Trends and Google Search Console, rich content, source check with `tools/check_refs.py` / `tools/find_hadith.py`, human voice, plagiarism check, SEO, publish + IndexNow + Google submission). Never write Quran/hadith from memory.
- **Research docs:** `docs/pinterest-research.md`, `docs/search-console-research.md` (both have a Claude-in-Chrome owner task; first results collected 2026-12-08, 6 URLs still to request indexing), `docs/competitor-research.md`.
- **Site:** 33+ articles; new `trending.html` (built by `tools/site.py`, in sitemap and footer). Pin queue is 51 pins (`docs/pin-queue.json`); never rename posted pin titles. The live queue comes from `tools/pin_batch.py` plus the vision pins: do NOT run the old `pin_queue.py` rebuild (it overwrites it); patch unposted entries in the JSON instead.
- **IndexNow:** key file `b5daa27b440ab1db977e4cacd961ed6c.txt`; POST sitemap URLs to https://www.bing.com/indexnow after publishing.
- **Pending owner items:** reconnect the Pinterest Zapier connection; profile photos; send the MailerLite launch email; Google "Request indexing" (about 10 a day).
- **Browser tasks:** a cloud session cannot use Claude in Chrome. Run those in a Claude Code session on the owner's computer (desktop app) in this repo.
- **2026-12-09:** Local scheduled task `ip101-indexing-analytics` (owner's computer, daily ~11:34 IST, Auto mode) requests indexing for up to 10 unindexed URLs in Search Console via Claude in Chrome, checks GA4 (Zapier runReport, Chrome fallback), and pushes `docs/indexing-log.md` + `docs/analytics-log.md`. Add new articles to the sitemap; the task picks them up as `pending` automatically.
- **2026-12-09:** 7 "heart message" pins in the owner's preferred style (cinematic photo, headline with one red word, heart divider, script *love* line): `tools/pin_heart.py` (local Chrome render), photos `img/heart/`, pins `pins/heart/`, queue n52-58. Make more of this style by adding entries to PINS in that script.
