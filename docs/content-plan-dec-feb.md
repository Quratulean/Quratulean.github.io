# Content plan 1 Dec 2026 – 28 Feb 2027 (built on docs/audience.md)

Goal chain: pins/articles → email list → $7 Ramadan Planner (peak: Dec–Feb) + the book (Kindle $4.99, paperback $14.99). Ramadan ≈ 8 Feb 2027, Eid ≈ 9–10 Mar. Pinterest needs 45–90 days of lead time, so **Ramadan content goes first**.

## Rules
- 1 pin/day (existing scheduled task). Every pin has a CTA button on the image and a link; ~1 in 4 pins links straight to a product (Payhip planner or book), the rest to articles.
- 1 new article/week + 1 expansion/week (existing 12 short ones → ~2,000 words).
- Every article: mom's moment in her words → script → "Try this tonight" → printable/product box → "Your one step this week".
- Measure at week 4 (3 Jan): Search Console clicks, Pinterest saves/outbound clicks, Payhip sales, list size. Cut what gets zero.

## Calendar
| Weeks | New article (target keyword) | Expansion | Pin angle / product push |
|---|---|---|---|
| 1 (1–7 Dec) | Praying with kids around you (*kids fighting while I pray*) | Fajr | Planner pin R1/R2, book pin |
| 2 (8–14 Dec) | Ibadah guilt: you are doing enough (*Muslim mom guilt*) | Quran at home | Planner: "Ramadan 2027 plan" |
| 3 (15–21 Dec) | Child refuses Quran time (*child hates Quran class*) | Phrases | Book pin: review/excerpt quote |
| 4 (22–28 Dec) | Ramadan activities for kids by age (*ramadan activities for kids*) | Tantrums | Planner: kindness calendar preview |
| 5 (29 Dec–4 Jan) | Taraweeh with kids (*taraweeh with toddlers*) | Allah | New-year "Muslim mom reset" quote pins |
| 6 (5–11 Jan) | Suhoor & iftar ideas for kids (*ramadan suhoor ideas kids*) | Burnout | Free starter-kit pin (list growth) |
| 7 (12–18 Jan) | Strict or gentle? (*how strict should Muslim parents be*) | Discipline | Planner |
| 8 (19–25 Jan) | Kids fitting in vs faith (*raising Muslim kids in the West*) | Salah | Book |
| 9–10 (26 Jan–8 Feb) | Ramadan countdown: 7-day prep + Eid gift ideas | Ramadan guide refresh | Daily planner pins; "starts in X days" |
| 11–13 (Feb) | Ramadan day-by-day for moms; Laylatul Qadr with kids; Eid with kids | - | Planner (last push), then book |

## Email (MailerLite)
- Send launch email now (2 subs). Grow list: every pin variant 1 in 4 → free starter kit. Sequence email 4 → book + planner (reminder set 4 Dec).
- Dec 15: "Ramadan is in 8 weeks" planner email. Jan 25: "2 weeks left" email.

## Outreach (non-WhatsApp)
- Post articles in 3–5 Facebook Muslim-mom groups (read rules first), 1/week, with a real question not a link drop *(owner action)*.
- Ask 5 mothers you know for a review of the book (Amazon review = best conversion lever).

## Honest numbers
Content compounds slowly: expect Google traffic from these new pages only after 2–3 months; Pinterest ramps in 4–8 weeks. December income will come from the existing network, the email list and Pinterest-to-planner, not new SEO.

## Update 2 Dec: Ramadan seasonal keyword cluster (written first, per Search Console/GA4 advice)
Published 2 Dec 2026 (cluster under `ramadan-with-kids`): `ramadan-planner-for-kids` (ramadan planner for kids, ramadan tracker), `ramadan-activities-for-muslim-kids` (ramadan activities for muslim kids, by age), `ramadan-family-routine` (daily schedule, suhoor, taraweeh). The two newer ones are ~1,400 words: expand to ~1,900 in the next review.
Next in the same cluster (high intent, low competition, rank in weeks): ramadan-gift-ideas-for-kids, eid-activities-for-kids, ramadan-countdown-calendar-for-kids, ramadan-meal-plan-for-families, ramadan-for-toddlers.

## Pinterest: 5 pins/day (from 2 Dec)
- 3 designs per article (A = main, B = dark question hook, C = blush "save for later") = 57 pins, about 11 days of unique pins. Regenerate with `python3 tools/featured.py` and `python3 tools/pin_variants.py`.
- Order: Ramadan articles and planner first (seasonal peak), then all others; one pin per article per day at most, different design each time, board matched to topic.
- Animated pins: MP4 (1080x1920) made with `.claude/skills/pinterest-viral-pins/animate.js`. Zapier `create_pin` only takes images, so videos are uploaded by the owner via a Claude in Chrome task or Pinterest's scheduler.
- Follower growth (no personal outreach): consistent pinning, keyword-rich titles/descriptions, board covers and descriptions, join 3-5 relevant group boards, follow relevant accounts/boards (small numbers only, never mass follow/unfollow), rich pins, a free printable pin 1 in 4 to grow the email list.
