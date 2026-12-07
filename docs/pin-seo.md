# Pinterest SEO rules for our pins (7 Dec 2026)

Pinterest is a visual search engine: keywords + saves + clicks rank pins, not followers. Pins live ~4 months, so good wording compounds.
Method: Pinterest search autocomplete + Guided Search bubbles + Trends (owner-side tools; no volume is invented here).
Benchmarks come from `docs/pin-playbook.md` (GenSumo, 148k pins). Sources are not re-verified.

## Rules (applied by `seo()` in `tools/pin_queue.py` to every queue pin after n=40)
1. Title: keyword phrase FIRST, hook second (`Keyword | Benefit`), 40-60 characters, a number when natural.
2. Description 200-350 chars: keyword in the first sentence, plain sentences, one CTA ("Save this pin and read the full guide at islamicparenting101.com."), max 3 hashtags.
3. On-pin text: the same keyword phrase as the title (5-8 words), and the site link at the bottom.
4. Pin -> Board -> Page use the same phrase; one board per topic, never a generic board.
5. Fresh pins only: new design/hook per article, no duplicate re-uploads. Ramadan content starts 45-90 days ahead (now).
6. Alt text on every pin (not settable through Zapier `create_pin`; add by hand or in a Claude-in-Chrome pass).
7. Never keyword-stuff.

## Pins n<=40 stay untouched
The daily task dedups by title; changing a title already posted would re-post it. Rebuild with `python3 tools/pin_queue.py`.
