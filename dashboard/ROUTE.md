# ROUTE.md — 9 weeks to 2027-01-31  ·  13 topics · 90 problems

> **Target:** mid-range company SDE interview rounds, **end of January 2027**.
> **Secondary:** best possible LeetCode rank/title by the same date.
> **Rate:** 10 units/week (floor 4). A played contest is one of the week's 10.
> **Language: C++, locked 2026-11-28.** Week 9's mocks run in **JavaScript** (translation reps for a JS-role interview). Codeforces from February stays C++.
> **No ladders ahead.** This file names the topic and the count. The *problems* are chosen one at a time,
> on the day — because 46 of 105 pre-built scaffolds died unfinished in v1.

---

## The 9 weeks

| Wk | Dates (Sun → Sat) | Topics | Problems |
|---|---|---|---|
| **1** | **Nov 29 – Dec 5** | Hashing *(close it out — speed only)* · **Two pointers** | 4 + 6 |
| 2 | Dec 6 – Dec 12 | Sliding window · Prefix sums | 6 + 4 |
| 3 | Dec 13 – Dec 19 | Prefix + **difference arrays** · Binary search **+ search-on-answer** | 2 + 8 |
| 4 | Dec 20 – Dec 26 | Sorting + comparators · Strings I | 6 + 4 |
| 5 | Dec 27 – Jan 2 | Stacks + monotonic · Strings II | 7 + 3 |
| 6 | Jan 3 – Jan 9 | Queues + deque *(+ the JS heap/ordered-set template, one session)* · **Linked lists I** | 5 + 5 |
| 7 | Jan 10 – Jan 16 | Linked lists II · Recursion + memo | 3 + 7 |
| 8 | Jan 17 – Jan 23 | Recursion close · Backtracking · Bits | 1 + 6 + 3 |
| 9 | Jan 24 – Jan 30 | Bits close · **MIXED COLD + mock interviews** | 1 + 9 |
| — | **Sun Jan 31** | last LC Weekly · ready | — |

**Totals:** hashing 4 · two pointers 6 · sliding window 6 · prefix+difference 6 · binary search 8 · sorting 6 · strings 7 · stacks 7 · queues/deque 5 · linked lists 8 · recursion 8 · backtracking 6 · bits 4 · mixed+mocks 9 = **90**

**Why this order:** weeks 1–3 rebuild what boss already owns (L4-level: hashing, two pointers, window, prefix, binary search) — fast wins and speed, which is what contests and interviews actually charge for. Weeks 4–6 open the genuinely new ground (sorting machinery, strings, **linked lists** from zero) early enough to have room. Weeks 7–9 are the heavy thinking topics plus cold mixed work, because by then the reading and math leaks should be closed.

---

## The math lane — 10 minutes daily, OUTSIDE the 90

Boss asked for this; he likes it. It pays twice: it closes the **MATH** tag *and* it is what contests actually charge for. **On a buried day, the math card alone is a kept day.**

| Wk | Card |
|---|---|
| 1 | digits & budgets (10⁵ ⇒ 10¹⁰) · `int` ≈ 2.1·10⁹ · `long long` ≈ 9.2·10¹⁸ · widen BEFORE the arithmetic |
| 2 | **nCr / nPr** · pairs = n(n−1)/2 · when order matters and when it doesn't |
| 3 | logs, powers of 2, why binary search is 17 steps at 10⁵ |
| 4 | GCD / LCM / Euclid |
| 5 | primes, factorisation, the sieve |
| 6 | modular arithmetic — add, multiply, inverse |
| 7 | parity & invariants (the CP workhorse) |
| 8 | XOR properties and bit tricks |
| 9 | pigeonhole · expected value · mixed aptitude |

---

## Contests — the use, not the training

**LC Weekly · every Sunday 08:00 IST** — Nov 29 · Dec 6 · 13 · 20 · 27 · Jan 3 · 10 · 17 · 24 · 31
**LC Biweekly · alternate Saturdays 20:00 IST** — Dec 5 · Dec 19 · Jan 2 · Jan 16 · Jan 30
*(derived from the 2026-09-12 anchor + 14 days — Kira verifies on leetcode.com before each Saturday, never asserts)*

- ~**15 contests** in the window. **Attendance optional, zero penalty for a miss.** A played contest is a unit.
- Kira during a live rated contest: **triage only** (in scope / off-map). No hints, no debugging, no syntax, no compile help.
- One upsolve per weekend, and it counts inside the week's 10.

**Rating status (fetched 2026-11-28, not guessed):** 3 contests attended, rating still the **1500 placeholder** — LC's first 5 contests are Phase 1 (percentile only); **real Elo starts at contest #6.** Best result so far: **2026-10-18 Weekly, 2/4, rank 8116/29,425 = top 27.6 %, both problems first-submission.**

**The title lever is not rating-chasing — it is 3 solves instead of 2.** Knight ≈ top 25 % (~1850). Reachable, not promisable. What is promisable: ~8 rated contests before Jan 31 if he plays them.

---

## Week 1 — the only week with detail

- **Sun Nov 29, 08:00 IST — LC Weekly.** Read all 4, hold 2, both first-submission (that is the 10-18 standard).
- Then **problem 1 of 90**. **He is 28 days off the judge and says his memory is hazy — so units 1 and 2 are RE-SOLVES of problems he has already AC'd** (`ENGINE.md` §5b): **LC560** Subarray Sum = K, then **LC347** bucket. Not tests. They reload the machinery and they count as full units.
- Units 3–4: fresh hashing mediums (or the contest upsolve if one is in reach). **Then two pointers.**
- **Hashing's 4 problems are speed problems, not a test.** The topic has 15+ judge ACs behind it. There is nothing left to prove and nothing to pass — we close it and move.
- **Two pointers opens this week.** No gate, no lock, no permission needed.
