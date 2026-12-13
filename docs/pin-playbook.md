# Pinterest Pin Playbook — what works (5 Dec 2026)

Two sources: **live top-10 for "islamic parenting tips"** (scraped from Pinterest search 5 Dec 2026,
saved in `research-pins/` + `rank-pins-grid.jpg` in the owner's Default Project) and the
**GenSumo 2026 benchmark study** (148,000+ pins). Owner approved the Canva style
(cream + terracotta + sage + watercolor florals + serif) as the standard after rejecting
all earlier code-drawn styles — this doc is the bridge: her style + research structure.

## What the live top-10 shows (format patterns)

| # | Pin | Format |
|---|-----|--------|
| 1 | Helping Kids Build Trust in Allah (Tawakkul) | 4-box grid + reflection quote, cream/florals |
| 2 | Build Your Child's Love for Allah | **numbered list (3 steps)** |
| 3 | The Tawakkul Parenting Toolkit | **Q&A script table** "when child says X → teach Y" |
| 4 | Positive Parenting Tips from the Sunnah | simple checklist + icons |
| 5 | 5 Things Your Muslim Child Needs to Hear | **numbered list + photo + "Save This Pin" CTA** |
| 6 | How to Talk to Your Child After a Mistake | infographic: "say this instead of" + 4 steps + CTA |
| 7 | Parents' Duties in Islam | elegant list with icons + source refs |
| 8 | 7-7-7 Model of Raising Children | **age-stage framework (0-7 / 7-14 / 14-21)** |
| 9 | 7-7-7 Rule in Islam | same topic, minimal table — **topic ranked TWICE** |
| 10 | Gentle Islamic Parenting Principles | 6-box grid + icons, cream/terracotta |

**Conclusions:**
1. **7 of 10 are numbered/list/checklist pins.** Numbered hooks win: "5 Things", "7 Steps", "4 Steps".
2. **Age-stage frameworks rank** (7-7-7 appeared twice for one query — same topic can rank with 2 pins).
3. **"What to say" scripts/Q&A** (pins 3, 6) are a distinct high-ranking format.
4. **CTAs on the image work**: "Save This Pin", "Full guide →".
5. **Cream + florals + serif (pins 1, 10) = the owner's exact Canva style already ranks top-10.**
   No style change needed — keep her style, add research structure.

## GenSumo benchmark numbers (148k pins, 2026)

- 2:3 vertical 1000×1500 = **+45% impressions, +22% clicks** vs square (all our pins comply).
- **Warm/light backgrounds = +38% saves** vs dark (cream complies).
- **Text overlay 5–8 words = +110% clicks** vs no text.
- Static pins = **3× more outbound clicks** than video (we do static — correct for traffic).
- **Keyword title 40–60 chars = +67% impressions**; title with a number = +28% CTR; question = +18%.
- Description 200–350 chars, **keyword in line 1, CTA = +41% clicks**; 2–3 hashtags max (9+ = penalty).
- **Alt text = +118% outbound clicks** — always fill it.
- Posting **3–5 pins/day for 90 days = +22% per-pin impressions**; best windows **Sun–Tue 9–11pm** (account tz).
- Boards: keyword board title = +41%; 50+ pins/board = +29%; 10–30 active boards = 2.4× impressions.
- Median pin lifespan **16 weeks**; 60% of saves come from pins >1 year old → evergreen compounding.
- New pin baseline: 200–500 impressions/30 days; results take **3–6 months**.

## Owner style spec (from her 4 Canva designs — DO NOT drift)

- Background cream `#F9F0E1` (sampled from her export).
- Watercolor floral corners: `img/pins/floral-{tl,tr,bl,br}.png` (extracted from her own design — reuse freely).
- Headline: Playfair Display 800, terracotta `#A8553F` or brown, generous line-height, sentence case.
- Kicker/eyebrow: small caps, letterspaced ~0.18em, terracotta.
- Accent rows/cards: her age-row palette terracotta / mustard / sage / blush, rounded 20px, dark-brown text.
- CTA: pill button, terracotta bg, white text; footer "islamicparenting101.com" or "ISLAMIC PARENTING 101".
- Ornament: small gold arabesque divider between headline and body.

## Implementation

- Variant **`e`** in `tools/pin_variants.py` = this style + research structure (kicker, numbered rows,
  CTA pill, brand footer). Render with `python tools/pin_variants.py <slug>` → `pins/<slug>-e.jpg`.
- Titles/descriptions/alt text for publishing follow the formulas above (keyword 40–60 chars, number or
  question, description 200–350 chars with CTA in line 1, alt text = natural sentence + keyword).

## Owner's 4 Canva masters published to Pinterest (7 Dec 2026)

Hosted in `pins/canva-*.jpg` (1000x1500, 2:3) so Pinterest can fetch a stable URL. All four
published via `create_pin` with keyword titles 40-60 chars and 200-350 char descriptions:

| Pin ID | Image | Board | Title | Link |
|--------|-------|-------|-------|------|
| 943504190726787479 | canva-ramadan-planner-for-kids.jpg | Ramadan with Kids | Ramadan Planner for Kids: Plan a Calm, Joyful Month | /ramadan-planner-for-kids.html |
| 943504190726787499 | canva-ramadan-planner-pack.jpg | Free Islamic Parenting Printables | Ramadan Planner Printable: 19 Pages, Just  | /ramadan-planner.html |
| 943504190726787497 | canva-teaching-salah-by-age.jpg | Teaching Kids Salah & Quran | Teaching Salah by Age: A Gentle, No-Yelling Roadmap | /teaching-salah-by-age.html |
| 943504190726787498 | canva-ramadan-with-kids.jpg | Ramadan with Kids | Ramadan with Kids: 7 Gentle Traditions to Try | /ramadan-with-kids.html |

**Alt text NOT set on these four** (gap below) - add in the Pinterest UI if the owner wants the
+118% outbound-click lift.

### Zapier Pinterest gap (fix at source)

- `pinterest_create_pin` has **no `alt_text` parameter**, so every pin published through Zapier
  ships with `alt_text: null`. Research puts alt text at **+118% outbound clicks** - biggest gap.
- `PATCH /v5/pins/{id}` (raw request) *would* set it, but that call **stales the Zapier connection**
  every time, which then blocks the daily pin-queue Zap until the owner reconnects. Do not retry it.
- Owner ask: add `alt_text` to the Zapier Pinterest create_pin action, or reconnect at
  `https://mcp.zapier.com/api/v1/connect-auth/PinterestCLIAPI?accountId=29350088`.

## Update 7 Dec 2026 (owner feedback)
Owner approved photo-led pins with real stock photos (no people from her side, never her own photo). Flat flat-colour list pins are out as the default.
Layout families to rotate: photo+card, full-bleed dark quote, arch frame, instead-of/try-this table, scrapbook checklist, 3-photo collage + giant number, flat floral infographic. See `tools/pin_photo.py`, `tools/pin_creative.py`, `.claude/skills/pinterest-viral-pins/SKILL.md`.

## Update 13 Dec 2026: real data
See docs/pin-data-2026-12-13.md. Short version: our own 65 pins are too new to judge (1,140 impressions, 3 saves in 90 days). In the niche (802 top pins), make/do topics (Ramadan recipes, crafts, toddler activities, lunchbox) get 10-100x the saves of advice topics. The winners are real photos of the finished thing, and dense illustrated cheat sheets with 12-40 items. Sparse 5-tip cards and moody stock-mom photos lose.
