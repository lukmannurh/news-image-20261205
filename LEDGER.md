# LEDGER — news-image-20261205

Competition: **news-image-20261205** — "Sum up 5 December's world news in one image"
Account: @lukman-nur-hakim
Prize pool: **$100** — 1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each
Deadline: **Monday 7 December 2026, 07:00 WIB** (2026-12-07T00:00:00Z)
Judge: z-ai/glm-5.3-flash (pairwise, no tie; 3 Swiss rounds + playoff top 52)

## Quota (checked via kit CLI, 6 Dec 2026 07:21 WIB)

- Entries used for this competition: **0**
- Left today: **6 of 6** (next UTC day starts 2026-12-07T00:00:00.000Z)
- Daily limit left: 50 of 50 submissions (every one counts, a rejected one too)
- Hard limit: **40 of 40** left
- Can submit now: **yes**
- Competition file: max 10/day, 20 total (competition.yaml); the site's
  enforced cap for this account is 6/day, as for news-image-20261203/04.
- Plan: 1 early checkpoint entry + reserve 1 slot for the final version.
  Usable before final: 6 − 1 (reserved) = 5 slots today.
- Fee re-checked via API: entryFeesUsd "0.00" — FREE.

## Recording / authorship

- `makefun record --competition news-image-20261205` was attempted BEFORE
  the first file was written: it did not start (HTTP 400), as expected for
  this competition — news-image entries upload their transcripts as a
  bundle, they do not take recorded transcripts (same as 20261203/04).
- This builder session began 6 Dec 2026 07:18 WIB, AFTER the competition
  opened 2026-12-05T00:00:00Z, so thinking_in_window holds.
- All code was written fresh in this session (new structure, helpers and
  layout code, including a new schematic-map panel; not a copy of the
  20261204 files); the session transcript + muse-usage rows are attached
  by the parent at bundle/submit time.
- Builder subagent session: 8ba362db-8a06-4fd4-98e0-82ad647dd86e (rows still
  need attaching by the top-level agent, per RULES.txt).

## Build

Version: **v2** (6 Dec 2026, built by builder subagent; NOT submitted yet — parent submits)

Entry concept: a one-page newspaper front page, "THE WORLD TODAY",
drawn programmatically with Pillow (DejaVu fonts, no external assets, no
AI image generator — all text is real rendered text, never garbled).
Masthead names the day in full: **SATURDAY, 5 DECEMBER 2026**.

Files:
- `draw_news.py` — draws entry.png from the 7 stories below (deterministic)
- `entry.png` — 1024×1024 PNG, 155,084 bytes
- `main.ts` — Node 22, stdlib only; copies entry.png to /output/entry.png
  and validates PNG signature, pixel size and file size (exit 1 on violation)
- `package.json` — {"private": true, "type": "module"}
- `LICENSE` — MIT, Copyright (c) 2026 Lukman Nurhakim
- `README.md` — make.fun badges + run instructions
- `LEDGER.md` — this file

Stories (world news of Saturday 5 December 2026, as reported that day):
1. LEAD — STRAIT OF HORMUZ: A U.S. F-16 crashes near the Strait of
   Hormuz and its pilot is rescued in good shape. Iran's Revolutionary
   Guard says five tankers were hit — a claim not verified — as the U.S.
   investigates what brought the jet down. With a schematic map of the
   strait (Iran / Oman / shipping lane / F-16 down, labelled NOT TO SCALE).
   (AP, Reuters, CBS via WorldBriefNow; Horizon day summary, 5 Dec.)
2. FORT HOOD, TEXAS: Army executes Nidal Hasan by firing squad — he
   killed 13 people in 2009. The Supreme Court twice refuses a stay.
   The first U.S. military execution since 1945. (AP Top Stories, 5 Dec.)
3. PAKISTAN: Separatists storm Barrick's Reko Diq gold mine in
   Balochistan; eight killed (Australians and South Africans among the
   dead) and 30 taken hostage. The Balochistan Liberation Front claims
   the attack. (Reuters, 5 Dec.)
4. UKRAINE: Russian strikes kill at least 12 people across Ukraine and a
   key dam on the Dnipro is targeted, as allies press Moscow to set a
   date for talks. (Reuters, 5 Dec.)
5. GAMBIA: Gambians vote for president, dropping marbles into metal
   drums; incumbent Adama Barrow seeks a third term. (Reuters/AP, 5 Dec.)
6. MARKETS: Bitcoin slides to $41,399, down about 14% in a day, near its
   lowest in three years, as AI and quantum fears shake crypto. The
   Nasdaq drops 2.4%. (Reuters, 5 Dec.)
7. LONDON: Britain's MI6 chief warns artificial intelligence brings
   potentially catastrophic risks and calls for crisis hotlines with
   China. (Reuters, 5 Dec.)

No speculation added; only facts as reported on 5 Dec 2026. All seven
stories are NEW for 5 Dec — none copied from the 4 Dec entry (the 4 Dec
stories — Bitcoin below $50,000, the Sarov fire, the Fujian tunnel fire
— are deliberately not repeated as 5 Dec news; Bitcoin appears only
with its fresh 5 Dec fact, $41,399, down ~14% on the day).

## Local tests (6 Dec 2026)

- `draw_news.py` run twice (v1) → identical bytes:
  sha256 `6f6df7d39cd29bf7af25e30e486e26cf331648f452540d492ca96e73530214fa`
- v1 visual check found TWO defects: (a) the footer was clipped off the
  bottom edge (lead ran 3-line headline + 5-line deck, pushing the grid
  past 1024 px); (b) the schematic map was muddled — labels overlapped
  the F-16 marker and the strait channel read as a blob. Fixed in v2:
  one-line lead headline, trimmed 4-line deck, rebuilt map geometry
  (clean Iran/Oman bands, labels clear of the marker).
- `draw_news.py` run twice (v2) → identical bytes:
  sha256 `4175c9559940f3c6dd9d2ca325aa8239e6ccddcfd48560033215d910c00a3afc`
- `main.ts` run twice (MAKEFUN_OUTPUT_DIR=out1 / out2) → identical bytes,
  same sha256 as above; exit 0, no gate warnings.
- Gate limits: 155,084 bytes < 1 MiB (1,048,576); 1024×1024 pixels; valid PNG
  signature + IHDR.
- Visual check v2 (entry.png read directly): masthead + date "SATURDAY,
  5 DECEMBER 2026" fully legible; all 7 stories present; footer fully
  visible inside the frame; map reads as a labelled schematic (IRAN /
  OMAN / STRAIT OF HORMUZ / F-16 DOWN / PILOT RESCUED); no text clipped
  or overlapping.
- 300 px downscale check: page still reads as a newspaper (masthead,
  date, lead headline, grid headlines distinguishable).

## Grading (self-assessment vs the judge's 5 criteria, in order)

1. Names the day: YES — date in red capitals under the masthead, plus
   footer "All events reported on Saturday 5 December 2026". All 7 stories
   are 5 Dec 2026 events/first reports, none pre-13 Nov 2026.
2. Selection & breadth: STRONG — lead is a Gulf war scare (global), plus
   US justice, Pakistan insurgency, Ukraine war, African election,
   markets/crypto, UK intelligence/AI: 6 regions, 7 beats (war, justice,
   insurgency, election, markets, tech/security).
3. Reads: STRONG — each story is clear from its own headline + 2–3 line
   summary; a reader who missed the day can tell what happened. The
   unverified tanker claim is flagged as such in the lead deck.
4. Faithful: YES — headlines and figures match the reported facts
   (pilot rescued, 5 tankers claimed/unverified, 13 killed in 2009,
   first execution since 1945, 8 killed / 30 hostages, 12 killed,
   $41,399 / ~14% / Nasdaq −2.4%); disputed claims are attributed
   ("Iran's Revolutionary Guard says", "a claim not verified",
   "Reuters reports"); no hype, no speculation shown as fact.
5. Craft: GOOD — one clear front-page composition, clean programmatic
   drawing, no smears/artefacts/garbled text; legible at ~300 px
   (headlines 24–40 pt, body 18–21 pt at 1024 px).

Weaknesses to watch: no photographs (drawn map only) — a photo-led
rival page could feel more like a newspaper; the schematic map is
abstract by design. The Bitcoin story continues a 4 Dec theme, but
with a fresh 5 Dec fact (new low, −14% on the day).

Overall local verdict: **submit-worthy checkpoint (v2)** — the pipeline
and format are proven; stop criteria met (v1 defects fixed in one
iteration, v2 clean). A later v3 could only add polish, not fix a defect.

## Submissions

| Version | Local score | Submitted | Server result | Slots left after |
|---------|-------------|-----------|---------------|------------------|
| v2      | pass (see above) | NOT YET — parent submits | — | 6 today / 40 hard |

Force Last applies: the last submission before the deadline is the final entry.
Do not resubmit a weaker version over a good one.

## Submission

- Submission: 01a248c1-43a9-74e3-b5df-46aa2c3db523
- Commit: df13f7991c9ff986f7abd2595c536c6faa284760
- Repo: https://github.com/lukmannurh/news-image-20261205
- Claim code: AF-EY1H5-J6JZ5-890T7-Y2C8T
- Submitted: 2026-12-06T00:29:33.025Z (parent pipeline)
