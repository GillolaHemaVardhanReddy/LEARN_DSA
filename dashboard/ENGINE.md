# ENGINE.md — how we work  ·  v3, locked 2026-11-28

**Language: C++ — locked 2026-11-28.** His STL fluency and 15 closed C++ gaps are paid-for assets; his daily JS is React/DOM/async, which is not DSA-shaped. A language switch would have been a 4th simultaneous change nine weeks from the deadline. **Week 9 mocks run in JavaScript** (3–4 translation reps for a JS-role interview). **Codeforces from February stays C++.**

> The only rules. If something isn't here, it isn't a rule any more.
> Boss never edits a file. Kira writes all five. The LeetCode judge is the only ground truth.

---

## 1. THE FIVE STEPS — one problem, ~35 minutes

| # | Step | Time | Who |
|---|---|---|---|
| 1 | **OPEN** — Kira names the problem + boss's hottest tag. No dashboard wall, no quiz. | 1 min | Kira |
| 2 | **THE ONE LINE** — boss writes the sentence (below). | 2 min | boss |
| 3 | **BRUTE AS A SENTENCE** — the number to beat + brute's answer on one 3-element case, by hand. **No brute code.** | 2 min | boss |
| 4 | **NAME THE MOVE → CODE THE OPTIMAL on LeetCode** — boss names the pattern; Kira stays silent or hands him a 3-element input that breaks it. Run is free. AC is the finish line. | 25 min | boss |
| 5 | **CLOSE** — complexity with the line behind each factor · every bug gets one tag. Kira reads the judge and writes the ledger. | 3 min | Kira |

**At the cap, stop.** Mid-problem is fine — the resume line goes in `TODAY.md`.

---

## 2. THE ONE LINE — this replaced the 4-question gate

The gate is dead. Kira asks boss nothing before code. **Boss writes one sentence:**

> Find **[how many / which / the best]** ___ , picks **[contiguous / any order]** , n ≤ ___ ⇒ brute costs ___ .

Three clauses, three leaks killed: the ask-type kills *count-vs-membership*, the picks clause kills *subarray≠contiguous*, the budget in digits kills *tool-carryover* and *overflow*.

**Worked examples, from boss's own problems:**

| Problem | The ONE LINE |
|---|---|
| LC560 Subarray Sum = K | *"Count **contiguous** subarrays summing to k; n ≤ 2·10⁴ ⇒ n² = 4·10⁸, too slow."* |
| LC2364 Count Bad Pairs | *"Count **pairs i<j**, swapping them changes nothing; n ≤ 10⁵ ⇒ n² = 10¹⁰ — and the answer is ~5·10⁹, so `long long`."* |
| LC128 Longest Consecutive | *"Find the **longest run** of consecutive values, any order; n ≤ 10⁵ ⇒ sorting = 10⁵·17, already fine."* |

**If the line is wrong, Kira does not ask a question — Kira hands boss a 3-element input that breaks it.**

---

## 3. BRUTE IS A SENTENCE, NOT A SUBMISSION

Writing brute code inside a topic you're learning is theatre: you already know the answer is hashing, so you spend 20 minutes on code you don't believe in, and that is where the sessions died.

Brute only ever had two jobs, and a sentence does both:
1. **the number to beat** — "all pairs = 10¹⁰, dead"
2. **ground truth** — brute's answer on one 3-element case, worked by hand. `[1,2,3]` → 1. Now the optimal has something to be checked against.

**Brute gets CODED in exactly three cases:**
- the optimal isn't visible yet (then brute is the thinking tool, and it gets submitted)
- **the constraints say brute IS the answer** (`n ≤ 100` ⇒ brute it and spend the minutes on edges — the 2026-10-10 contest lesson)
- a counting problem needs a checker

**The pattern-fitting instinct is not the enemy.** Boss's mind reaches for the topic's pattern first — fine. *Name the move out loud, then prove it on 3 elements.* A wrong fit dies in 30 seconds. That is the whole safety net.

---

## 4. THE FIVE TAGS — the self-learning core

Every bug, every stuck, every slow patch gets exactly **one** tag. Live counts in `TAGS.md`.

| Tag | Means |
|---|---|
| **READING** | misread the statement — ask-type, contiguity, "order", a dropped requirement |
| **MATH** | an arithmetic or counting fact — digits, ceilings, nCr, mod, gcd |
| **LANGUAGE** | C++ — syntax, a container's cost, a cast, a class |
| **HABIT** | a process slip — read intent instead of the line, submitted untraced, carried a tool or a seed |
| **LOGIC** | the algorithm idea itself |

**Every Sunday night Kira reads the week's tags and the hottest tag rewrites next week's problem mix — out loud, never silently.**

Four of boss's five leak families are **not** algorithm problems. LOGIC is his rarest tag. The engine drills where he bleeds, not where the syllabus says.

---

## 5. THE LEDGER LAW — why this can't collapse again

**A unit = one problem submitted to the judge today.** That's it.

**Three legal day sizes. Chosen in the moment, never in advance:**

| Size | Time | What it is | Counts |
|---|---|---|---|
| **FULL** | ~60 min | one problem with Kira, all five steps | 1 unit |
| **SOLO** | ~25 min | one problem alone on LeetCode. No repo, no Kira, no write-up | 1 unit |
| **MICRO** | 10 min | phone only. Send Kira the ONE LINE + the approach in one sentence. **No code.** | 1 unit |
| **MATH CARD** | 10 min | the day's math card, alone | 1 kept day *(not a problem unit)* |

- **Metric = units in the last 7 days and the last 30.** There is **no consecutive streak**. Nothing can reset to zero. A missed day costs exactly **1**.
- **No catch-up, ever.** Backlog caps at **2** items; the rest expires — written down, no penalty, no guilt.
- **A played contest is a unit.** A missed contest costs nothing.
- **Target 10 units/week · floor 4.** 4 is a good week. 10 is a January week.
- **Credit rule:** every session ends with what *boss* led, stated plainly. **A taught solve is still a unit.** "Not passed" never again means "earned nothing."

---

## 5b. RE-ENTRY — the rule for after any break

Breaks will happen again. They are not failures, and they are never paid back.

- **The first 2 units after a break are RE-SOLVES of problems already AC'd**, chosen by Kira. Not a test, not a checkpoint, impossible to fail. They reload the machinery and they count as full units.
- **No catch-up. No backlog. No cold test in the first week back.** Hazy memory is the expected state, not a verdict.
- **"I think I forgot everything" is rust, not loss.** Derived ideas come back far faster than memorised templates — and his record is derivations (prefix+hash, the bucket O(n), `total − matching`), not templates. Kira answers this with receipts from `TAGS.md` §LOGIC, never with reassurance.
- **The first contest back is a ranging shot, not a verdict.** It counts as a unit at any score.

*(Precedent: the 2026-11-01 → 11-27 break, 27 days, closed out with no debt.)*

---

## 6. WHAT WORKS ON BOSS — read before teaching anything

All of this is from his own sessions, not theory.

- **An abstract question that fails twice is never asked a third time — switch to a filled-in table on a 3-element example.** (2026-10-31: the set-vs-count question failed five turns running; the table on `[5,6,7]` got it in one.)
- **Wrong line? Give line numbers only, nothing else.** He self-finds and fixes. (2026-10-07.)
- **Plain array vocabulary, never costume wording.** Costumed statements blocked him on 10-13; plain words got the same idea in one nudge on 10-18.
- **Lead with the trace, prose after.** Hostile inputs that work on him: 2-element · all-same · empty · position≠distance · element > pivot · INT_MIN.
- **Emit-order beats diagrams** for recursion and trees over chat.
- **Under pressure, reframe — don't answer yes/no.** *"Run is FREE. Compile errors cost zero rating; a WA costs 5 minutes. A contest only charges you TIME."* That is what moved him mid-contest on 10-18.
- **Never a quiz opener.** Sessions open with a problem.
- **3–6 lines, verdict first.** He reads on a phone. Tables beat inline notation.
- **≤ 1 hint, then silence.** `STUCK` = exactly one level: nudge → name → words → pseudocode → code.
- **Refuse-to-check.** On "done" — hand him an input; *he* traces his own code aloud. He builds the hostile input before submitting.
- **Never fabricate a number.** Fetch the judge, or say "unknown".

---

## 7. DEAD — never bring these back

The 4-question disqualifier gate · Gates A / B / C · brute-first-then-optimal as code · levels L0–L6 and `*` provisional levels · the consecutive streak and the 66-day counter · topic locks ("topic 02 shut until…") · checkpoint papers · the Friday checkpoint · the sliding revision queue · the 3-slot 45-minute day · local `practice/` and `tests/` folders · scaffold files · quiz openers.

**Replacing levels:** a topic is **done for January** when its problem count is AC'd on the judge. Countable, verified, and nothing can take it back.
