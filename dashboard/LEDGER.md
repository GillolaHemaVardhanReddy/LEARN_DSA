# LEDGER.md — append-only  ·  the judge is the only entry

> Kira writes one row per unit, newest at the BOTTOM. Append-only, so a bad three-machine sync cannot corrupt it.
> **A unit = one problem submitted to the judge that day.** A played contest is a unit.
> Size: **FULL** (all five steps with Kira) · **SOLO** (alone, no write-up) · **MICRO** (phone, ONE LINE only, no code) · **MATH** (card only — a kept day, not a problem unit).
> Tags: READING · MATH · LANGUAGE · HABIT · LOGIC. Blank = clean.

## Carried forward from v2 (2026-09-27 → 2026-10-31) — verified on the judge 2026-11-28

**15 distinct problems AC'd:** LC49 · LC347 · LC128 · LC560 · LC454 · LC205 · LC187 · LC930 · LC1248 · LC2364 · Design Bus Seat Booking · Maximum Product Pair With Target Sum · Three Fibonacci Sum · Last Visited Cell in a Directional Grid · Minimum Deletions to Make Array Sharp.
**3 contests played live** (Biweekly 193 · Weekly 523 · Weekly 524). Best: **2026-10-18, 2/4, rank 8116/29,425 = top 27.6 %, both first-submission.**
**Break:** 2026-11-01 → 2026-11-27, 27 days, no units. Closed out — not carried as debt, no catch-up owed.

## Ledger

| # | Date | Problem | Judge | Size | Tags | What boss led |
|---|---|---|---|---|---|---|
| | | | | | | *old week 1 (Nov 29 – Dec 5): 0 units, closed, no debt · route re-dated 12-07: week 1 = Dec 6 – Dec 12* |
| 1 | 2026-12-07 | LC560 Subarray Sum Equals K — RE-SOLVE (§5b) | AC 2211298041 · 12:56 IST | FULL | — (skipped ONE LINE; allowed on a re-solve) | the whole solve, cold, first submission: seed `check[0]=1`, lookup-before-insert. Complexity unprompted: flagged that an ordered `map` adds a log n per op |
| 2 | 2026-12-07 | LC347 Top K Frequent — RE-SOLVE (§5b), bucket | AC 2211312194 · 13:20 IST | FULL | LANGUAGE ×2 (`bct(n+1, [])` · `for x in` = JS bleed) · HABIT ×2 (loop start `n+1` past the end · `j++` on a descending loop) | the bucket O(n) recalled cold; both line-15 bugs found and fixed himself off one "trace j with n=3" nudge. ONE LINE skipped twice — not yet sent |
| 3 | 2026-12-07 | LC974 Subarray Sums Divisible by K — FRESH | AC 2211568519 · 19:52 IST | FULL | LANGUAGE (C++ `%` keeps the sign) · MATH (`(sum+k)%k` fails below −k) · LOGIC (didn't see an equality as a map lookup — needed the LC560 side-by-side table) · HABIT (ONE LINE skipped, 3rd time) | derived `p[j]%k == p[i−1]%k` himself; sensed the miss on the hostile input before being told; diagnosed negative `%` himself; built `((s%k)+k)%k` off one table |

## Weekly roll-up

| Week | Units | Last-7 at close | Contest | Hottest tag | Next week's adjustment |
|---|---|---|---|---|---|
| old 1 · Nov 29 – Dec 5 | 0 | 0 | none played | — | route slid one week, no debt |
| 1 · Dec 6 – Dec 12 | **3** | 3 | Weekly 12-13 **not played** | HABIT (ONE LINE skipped 3/3) | floor 4 missed by 1 · backlog cap 2 carries LC2352 + one two-pointer, rest expired |
| 2 · Dec 13 – Dec 19 | *open* — **0 so far** | | Biweekly 12-19 · Weekly 12-20 | **HABIT** | 12-15 and 12-16 both went to building the tracker, zero units. No row below: **a unit is a submission, and there was none.** |
