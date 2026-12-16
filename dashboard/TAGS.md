# TAGS.md — the engine's brain  ·  seeded 2026-11-28 from boss's real sessions

> Every bug, stuck or slow patch gets exactly **one** tag. Kira writes this; boss never edits it.
> **Every Sunday night: the hottest tag rewrites next week's problem mix, out loud.**
> Nothing here is theory — every row is a dated event from his own sessions.

## Live counts

| Tag | Open | Closed | Last fired | Status |
|---|---|---|---|---|
| **READING** | 3 | 1 | 2026-10-31 | 🔴 hot — **still untested**: the ONE LINE was skipped on all 3 units on 12-07, and no units since |
| **MATH** | 3 | 1 | 2026-12-07 | 🔴 hot — fired 12-07 (negative remainder range) |
| **LANGUAGE** | 3 | 4 | 2026-12-07 | 🟡 3 new on 12-07 — one is **JS bleeding into C++** (`for x in`) |
| **HABIT** | 4 | 1 | 2026-12-16 | 🔴 **HOTTEST (overtook READING 12-16)** — two whole sessions on the tracker, **zero units**; plus the ONE LINE skipped 3/3 on 12-07 |
| **LOGIC** | 1 | — | 2026-12-07 | 🟢 still his rarest — one fire, and he derived the math himself; only the "equality = lookup" step needed a table |

---

## READING — misread the statement 🔴

| Item | Born | Last | The fix |
|---|---|---|---|
| **"order" read as ascending/descending** | 2026-10-31 | 🔴 10-31 | In counting, "order" means only: *does `(0,1)` differ from `(1,0)`?* Nothing to do with sorting. **If swapping the two indices doesn't change the answer, it's a combination.** `i<j` in a statement is not a condition — it is the problem naming each pair once |
| **"subarray" read as "any picks"** | 2026-10-23 | 🟢 held ×2 (10-29, 10-30) | subarray / substring ⇒ **contiguous** ⇒ no sorting allowed |
| **"membership" swallows "how many times"** | 2026-10-10 | 🟢 held ×3 (10-13, 10-23, 10-31) | *"a set would just say yes it exists at least once"* — his own words, and they are exact. **The idea is solid; the plain question is what fails. Ask it as a filled-in table, never as a sentence** |
| ~~dropped a bolded requirement~~ | 2026-10-10 | — | the ONE LINE's first clause now carries the requirement |

**All four are vocabulary, not reasoning.** This is exactly what the ONE LINE's three clauses exist to catch.

## MATH — arithmetic and counting facts 🔴

| Item | Born | Last | The fix |
|---|---|---|---|
| **Overflow magnitude** | 2026-07-06 | 🔴 **10-31, after two explicit warnings** | **WIDEN BEFORE THE ARITHMETIC, not at the return.** `int` ≈ 2.1·10⁹ · `long long` ≈ 9.2·10¹⁸. The tell: this only fires when he thinks he is nearly done |
| **nCr / nPr not known** | 2026-10-31 | 🔴 **12-07 again** (LC2352: reached for 2P2 where the count is rows × cols — every row pairs with every column, nothing is arranged) | `nPr = n!/(n−r)!` · `nCr = nPr/r!` · pairs ⇒ `nC2 = n(n−1)/2`. Week 2's math card |
| **Negative remainder range** | 2026-12-07 | 🔴 12-07 (LC974) | `x % k` in C++ lies in **(−k, k)**. Normalise with `((x % k) + k) % k` — one `+k` is enough only **after** the first `%`. He fixed `(x+k)%k` himself once shown −3 with k=2 |
| ~~budget in digits~~ | 2026-08-10 | 🟢 banked 3/3 by 10-09 | now the last clause of every ONE LINE |

## LANGUAGE — C++ 🟡 *(these get TOLD, never derived)*

| # | Gap | Status |
|---|---|---|
| 16 | `map`'s `operator[]` **inserts** on read; a per-operation cost is part of the bound | 🟢 closed 10-10 |
| 17 | `map.count(key)` returns **0 or 1**, not the frequency | 🟢 closed 10-09 |
| 18 | a **string key costs its length** to hash | 🟡 open — re-test rides on the next string problem |
| 19 | had never written a C++ **class** — it cost him a Weekly Q3 | 🟢 closed 10-12 (BusBooking AC, first submission) |
| 21 | C++ `%` **keeps the sign** (`-3 % 2 == -1`; Python gives 1) | 🔴 open, born 12-07 — he diagnosed it himself on LC974 |
| 22 | **JS bleed:** `for (auto x in v)` and `vector(n, [])` — JS/Python syntax typed into C++ | 🔴 open, born 12-07 (LC347). Compiler catches it — told, not derived |
| 20 | cast **syntax** for multi-word types **and placement** — `(long long)x * y`, *before* the arithmetic | 🔴 open, born 10-31 |

*Older closed gaps (#1–15: `npos`, empty-container `.back()`, comparators, `vector` vs `map` `operator[]`, bucket slot types, sentinels) live in `archive/CPP_GAPS.md`.*

## HABIT — process slips 🟡

| Item | Last | The fix |
|---|---|---|
| **Carries a tool OR a seed into the wrong problem** | 🔴 10-31 — carried the empty-prefix seed `check[0]=1` into a *label* problem, inventing a ghost index. **He caught it himself** off one hostile input | the budget clause of the ONE LINE. `n ≤ 100` does not mean "find the O(n)" — it means **brute it and spend the minutes on edges** |
| **Skips the ONE LINE, goes straight to code** | 🔴 born 12-07 — 3 of 3 units, asked 4 times · 🟢 **held once** 12-07 evening on LC2352, unprompted | the line is the READING fix; skipping it means READING is never tested. Next session: **no code is looked at until the line is sent** |
| **Off-by-one on a reverse loop** (12-07 LC347: start `n+1` on a size-`n+1` vector, `j++` going down) | 🔴 12-07 — fixed himself off one "trace j with n=3" | last valid index = size − 1 · a loop going down uses `--` |
| **Builds the tool instead of doing the rep** | 🔴 born 12-15, fired again 12-16 — two full sessions (tracker build, voice rewrite, Blender question) with **0 units on the judge**; 8 dark days. Kira named it **three times** in-session and it did not convert | the tool is now DONE and armed — there is nothing left to build, so the dodge has lost its cover. **Next session: no tracker edits until a submission id exists for that day.** The system's own words, written into `voice.json` on 12-15: *"Problem kastam kadu — start cheyadam kastam."* |
| **Reads his INTENT, not his line** | 🟢 held 10-08, 10-10 · 🔴 4th fire 10-07 | before writing any `+=`/`++`, say what the right-hand side **IS** — a count? a 1? a max? — then write it. On a wrong line Kira gives **line numbers only** |
| ~~Premature "done" / judge-as-debugger~~ | ✅ **CLOSED 2026-10-18** on four holds, two in a rated contest | *"Run is FREE. Compile errors cost zero rating; a WA costs 5 minutes. A contest only charges you TIME."* One post-close practice fire (10-27); a 3rd re-opens it |

## LOGIC — the algorithm idea itself 🟢 *his rarest tag*

Receipts, all unaided, all on the judge:

- **2026-10-03** — derived **prefix + hash** from scratch on LC560: his own table, his own identity `sum(i..j) = P[j] − P[i−1]`, his own growing-map invariant.
- **2026-09-29** — derived the **bucket O(n)** for LC347 unaided: *"count can't be bigger than the length of the array"* ⇒ the count is the index.
- **2026-10-05** — the `a+b = −(c+d)` split for LC454, unaided, priced n⁴ → n² in digits.
- **2026-10-31** — **`answer = all pairs − matching pairs`** on LC2364, found it himself; diagnosed a ghost index off one hostile input; cross-checked `0+1+2 = 3 = 3C2` on his own.
- **2026-10-18** — rated Weekly: **2/4, top 27.6 %, both first-submission**, Q1 in 4 minutes of thought.

- **2026-12-07** — LC974: derived `p[j] % k == p[i−1] % k` himself, cold, from the LC560 identity. *One LOGIC fire the same day: didn't see that an equality of two prefixes is a map lookup (thought it meant two loops). Asked abstractly twice; the **side-by-side table LC560 vs LC974** landed it.*

**Four of five leak families are not algorithm problems.** The engine drills reading, math and C++ — not the algorithms he keeps proving he can derive.

---

## What works on boss *(modality log — the real self-learning record)*

| Finding | Evidence |
|---|---|
| **An abstract question that fails twice is never asked again — switch to a filled-in table on 3 elements** | 10-31: the set-vs-count question failed **five turns running**; the table on `[5,6,7]` got it in one |
| **Wrong line ⇒ line numbers only, nothing else** | 10-07: he self-found and AC'd |
| **Plain array vocabulary, never costume wording** | 10-13 costume statement blocked him; 10-18 plain words got the same idea in one nudge |
| **Lead with the trace; prose after** | hostile inputs that land: 2-element · all-same · empty · position≠distance · element > pivot · INT_MIN |
| **Under pressure: reframe, don't answer yes/no** | 10-18, mid-rated-contest, four refusals — the reframe is what moved him |
| **Emit-order beats diagrams** | recursion/tree checks over chat |
| **Never a quiz opener** | his instruction, 2026-09-25 |
| **3–6 lines, verdict first, tables over inline notation** | he reads on a phone |

## Experiments running
- **E1 (from 2026-11-28):** the ONE LINE replaces the 4-question gate. **Measure:** READING fires per 10 problems. Baseline = 4 open READING items in ~20 problems. He can veto it any time.
- **E2 (from 2026-11-28):** brute as a sentence, not code. **Measure:** minutes to first optimal submission, and whether LOGIC stays at zero.
- **E3 (from 2026-12-16):** **the tracker as an external mechanism for the HABIT leak.** Hourly judge-driven pushes, 09:00–21:00 IST, silence bought by one submission. **Hypothesis:** adherence fails at *starting*, not at tracking or at motivation-in-session — so pressure applied when Kira is absent is what moves last-7. **Measure:** units in the 7 days from 12-16 vs the 3 of the previous 30. **Kill criterion:** if last-7 is still ≤ 1 on 12-23, the mechanism is wrong and we stop blaming the habit.
| **Side-by-side table "the problem you just solved vs this one"** bridges a new problem to an old move in one shot | 12-07 LC974: "two loops?" asked twice; the LC560/LC974 four-row table ended it |
| **My example must not have a coincidence in it** | 12-07: on `[2,3,5]` all matching remainders were 0, so he read the rule as "== 0". A second table where the pair is 1s fixed it. Pick 3-element examples where the thing being shown is **not** 0 / not all-same |
| **"Trace j with n=3" finds loop-bound bugs without naming them** | 12-07 LC347: both bugs on line 15 fixed himself off that one sentence |
| ⚠️ **Naming the dodge does NOT convert it — three times, 12-15/16** | Kira named the tool-building dodge at every turn and boss kept going (he overrode once explicitly, which ENGINE honours). **Finding: a named dodge needs a MECHANISM, not a third naming.** The tracker is that mechanism — it is the first thing in this system that applies pressure when Kira is not in the room. Measure it: does last-7 move in the 7 days from 12-16? |
| ✅ **He ships real engineering fast when he owns the idea** | 12-15/16: the whole tracker — judge-driven, no self-report, stateless non-repeating voice, hourly CI — specified, built, measured and shipped in two sittings, and **he caught the register problem himself** ("sentences not good, too vague"), which was the correct critique. Same energy, pointed at LC2352, closes hashing in 10 minutes |
| ⚠️ **Session length** | 12-07 ran ~12:50 → 19:55 (with breaks) for 3 units. Plan said 2 blocks + a break. Hold the cap |
