# The tracker — built 2026-12-15

**It never asks whether you studied. It reads the judge.**

There is no checkbox, no "mark complete", no streak to protect. The only input is
`recentSubmissionList` for `hemavardhan2076` — every submission, Accepted or not —
so a unit is counted exactly the way `ENGINE.md` §5 defines it: *one problem
submitted to the judge that day.* WA and TLE count. Only an untouched day is empty.
Nothing to self-report means nothing to lie to.

## The two pushes

| When | What arrives |
|---|---|
| **09:00 IST** | **The problem itself** — id, name, `n ≤ …`, what brute costs, the blank ONE LINE, and a tap that opens LeetCode. Not a nag: the start. |
| **21:00 IST** | **The judge, read back.** Submitted → the titles, quietly, with last-7. Nothing → the escalation below. |

**Escalation (empty days in a row, not a guilt scale):**

| Run | Tone |
|---|---|
| today only | one problem, any size — MICRO is 10 min on the phone, no code, still a full unit |
| 2 days | a missed day costs exactly 1; no catch-up, no debt — but only a submission moves last-7 |
| 3+ | **one of your own receipts quoted back**, then: name the pattern and move |

## Setup — 3 steps, one time

1. **Install `ntfy`** on the S24 (Play Store / F-Droid, free, no account).
2. **Subscribe to the topic:** `kira-dsa-f7f0739f50`
   *(a random topic name is the only password — don't paste it anywhere public)*
3. **The repo secret is set:** `NTFY_TOPIC`. Re-set it with
   `gh secret set NTFY_TOPIC --body "kira-dsa-f7f0739f50"`

Fire one by hand: **Actions → kira tracker → Run workflow → `morning` / `evening`.**

## The queue

`queue.json` holds **at most 3** problems. `ROUTE.md` forbids a ladder — 46 of 105
pre-built scaffolds died unfinished in v1 — so the tool *warns* when fewer than 2
are left instead of stacking ahead. Kira refills it in session.

## state.json

Durable judge history, `IST date → [slugs]`, committed by the workflow on every run.
The API only hands back the last 20 submissions; this file is what makes **last-30**
survive a busy week. It also keeps the repo active, so GitHub never auto-disables the
schedule for inactivity.

## Known limits

- GitHub's cron can run **5–30 min late**. It is a nudge, not an alarm clock.
- Runs on GitHub, not the Mac — **it works while the Mac is asleep.**
- `LEDGER.md` is still the record of record. The tracker counts; Kira writes.

## Local

```sh
python3 tracker/kira.py status      # print the numbers, push nothing
NTFY_TOPIC=… python3 tracker/kira.py evening
```
