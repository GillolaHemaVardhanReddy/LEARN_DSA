# The tracker — built 2026-12-15

**It never asks whether you studied. It reads the judge.**

No checkbox, no "mark complete", no streak to protect. The only input is
`recentSubmissionList` for `hemavardhan2076` — every submission, Accepted or not —
so a unit is counted exactly as `ENGINE.md` §5 defines it: *one problem submitted
to the judge that day.* WA and TLE count. Only an untouched day is empty.
**Nothing to self-report means nothing to lie to.**

## Every hour, 09:00 → 21:00 IST

**The rule that makes it survivable: the moment the judge shows a submission today,
the pokes STOP.** One "kept ra" push, then silence until tomorrow. *Submitting buys
silence* — that's the whole reward loop. A nagger you can't switch off gets muted in a week.

| Hour | What arrives |
|---|---|
| **09:00** | **The problem itself** — id, `n ≤ …`, what brute costs, the blank ONE LINE, tap-to-open |
| **10:00 – 20:00** | rotating: roast · budget check (`n ≤ 10⁵, brute n² ⇒ ?`) · the ONE LINE · a math-card fact · **one of your own receipts** · the problem card again |
| **21:00** | the verdict — only if the day is still empty |

Mood climbs with the clock: `cold` (9–12) → `warm` (13–17) → `hot` (18–21, priority high).
Empty days in a row sharpen it; at 3+ it stops roasting and quotes your own record back.

## The voice — `voice.json`

60 Telugu lines × 24 tails = **1,296 combinations**, picked by a seeded permutation
indexed by (day, hour). Stateless, deterministic, and **measured: the first repeat
falls on day 86 — the deadline is day 62. You will not see the same line twice before Feb 15.**

`voice.json` is plain JSON on purpose. **Add your own lines** — every line you add
pushes the repeat horizon further out.

## Setup — 2 steps, one time

1. Install **ntfy** on the S24 (Play Store / F-Droid, free, no account).
2. Subscribe to the topic Kira gave you **in chat**.
   **This repo is PUBLIC — the topic name is the only password, so it lives in the
   `NTFY_TOPIC` repo secret and nowhere in these files.** Rotate any time:
   `gh secret set NTFY_TOPIC --body "kira-$(openssl rand -hex 8)"`, then re-subscribe.

Fire one by hand: **Actions → kira tracker → Run workflow → `poke`**.

## The queue — `queue.json`

**At most 3 problems.** `ROUTE.md` forbids a ladder (46 of 105 pre-built scaffolds died
unfinished in v1), so the tool *warns* when fewer than 2 are left instead of stacking
ahead. Kira refills it in session.

## `state.json`

Durable judge history, `IST date → [slugs]`, committed only when it changes.
The API hands back only the last 20 submissions; this file is what makes **last-30**
survive a busy week.

## Known limits

- GitHub's cron can run **5–30 min late**. A nudge, not an alarm clock.
- Runs on GitHub, not the Mac — **it works while the Mac is asleep.**
- `LEDGER.md` is still the record of record. The tracker counts; Kira writes.

## Local

```sh
python3 tracker/kira.py status                 # numbers only, pushes nothing
NTFY_TOPIC=… python3 tracker/kira.py poke
```
