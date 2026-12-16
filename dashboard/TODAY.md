# TODAY — the front door  ·  Kira reads this FIRST, boss glances

**🎯 DEADLINE: Mon 2027-02-15** *(moved from 01-31 by boss, 12-07)* — DSA interview rounds + best LC rank. 10 weeks, week 10 = buffer. See `ROUTE.md`.

**🏁 NEXT CONTEST: Sat Dec 19, 20:00 IST — LC Biweekly**, then **Sun Dec 20, 08:00 IST — LC Weekly** (verify on leetcode.com before each). Dec 13 Weekly **not played**. First one back = a ranging shot, not a verdict. Counts as a unit at any score.

**⏯️ RESUME — unit 4 = LC2352 Equal Row and Column Pairs, MID-PROBLEM** (https://leetcode.com/problems/equal-row-and-column-pairs/). Started 12-07 as a MICRO, untouched since. **Already his:** the ONE LINE ("how many row-column pairs equal, n ≤ 200, brute n³" — first line sent that week ✓) · string key per row/col · the `"1,11"` vs `"11,1"` collision fix found himself (add `,`) · **pairs per key = rows × cols**. **The 200³ budget was handed as a filled table on 12-15 — 200×200×200 = 8·10⁶, never ask it abstractly again.** **ONE step owed, then code:** the approach in one sentence — *what goes into the map, and what does each column do with it?* Re-tests **CPP_GAPS #18** (a string key costs its length). That closes hashing 4/4. **Then two pointers (LC167, LC11 — already queued in `tracker/queue.json`).**

**📍 WEEK 2 of 10** (Dec 13 – Dec 19) · Hashing **3/4** · Sliding window **0/6** · Prefix sums **0/4**. **Week 1 closed at 3/10** (floor is 4) — no catch-up, no debt; the backlog cap of 2 carries LC2352 + one two-pointer, the rest expired.

**🗣️ LANGUAGE: C++, locked 2026-11-28.** Week 9 mocks run in JavaScript. Codeforces from February stays C++.

**📊 LEDGER:** last-7 **0** · last-30 **3** · **8 days dark** (last submission 12-07 19:52) · target **10/week**, floor 4. Read off the judge 2026-12-16 07:54 IST, not asserted.

**🧮 MATH CARD, week 1:** digits & budgets — 10⁵ ⇒ 10¹⁰ · `int` ≈ 2.1·10⁹ · `long long` ≈ 9.2·10¹⁸ · **widen BEFORE the arithmetic** · **NEW: C++ `x % k` lies in (−k, k) ⇒ `((x % k) + k) % k`.** 10 min, phone, daily.

**🔴 HOTTEST TAG: HABIT** (overtook READING on 12-16) — **two full sessions, 15 and 16 Dec, spent building the tracker; zero units on the judge.** Kira named the dodge three times and it did not convert. READING is still open underneath and **still untested** — the ONE LINE was skipped 3/3 on 12-07, and the line IS the reading fix. Also live: **C++ JS-bleed** (`for x in`, `vector(n, [])`) · **CPP_GAPS #20** cast placement · **#21** negative `%`.

**⏱️ CAP:** 12-07 ran ~12:50 → 19:55 for 3 units. More time = a second block after a break, never one long session.

**✍️ THE ONE LINE** *(boss writes it before any code, Kira asks nothing)*:
> Find **[how many / which / the best]** ___ , picks **[contiguous / any order]** , n ≤ ___ ⇒ brute costs ___ .

**🟢 IF HE SAYS HE FORGOT EVERYTHING — the receipts, not reassurance:** he derived **prefix + hash** from scratch (10-03, his own table and invariant) · the **bucket O(n)** unaided (09-29) · **`total − matching`** himself (10-31) · **2/4 in a rated Weekly, top 27.6 %, both first-submission** (10-18) · an unseen medium **cold, TLE→AC in 102 s** (10-10) · **12-07: LC560 + LC347 AC cold after 37 days off, then derived LC974's `p[j]%k == p[i−1]%k` himself.** **LOGIC is his rarest leak tag.** Rust ≠ loss.

**📱 PHONE ACCESS — LIVE, verified 2026-11-28.** Termius (Android, S24 Ultra) → Tailscale → SSH. Host `100.82.114.39`, user `hemavardhang`, port 22. Then **one word: `kira`** — it pulls the repo, opens the persistent tmux session and resumes Kira. Detach = **Ctrl-b** then **d**; the session survives the phone locking. **Rule: one Kira at a time** — don't run `kira` on the phone while a laptop session is live.
**⚠️ The Mac must be AWAKE for the phone to connect.** Measured 2026-11-28: AC sleep = **1 minute** (`ttyskeepawake` keeps an *already-open* session alive, but a sleeping Mac can't be reached). **Still to flip: System Settings → Battery → Options → "Prevent automatic sleeping on power adapter when the display is off" = ON**, and stay plugged in when out.
**🔑 Owed (2 min):** key-only SSH login so no password travels — generate a key in Termius, paste the public half into `~/.ssh/authorized_keys`.
**🔒 Known gotcha, solved:** Claude's token lives in the **macOS login keychain** (no `~/.claude/.credentials.json`), and an SSH session can't read it ⇒ `claude` asks to log in. The `kira()` function now runs `security unlock-keychain` automatically when `$SSH_CONNECTION` is set. Fallback if the keychain ever refuses a non-GUI process: `claude setup-token` on the Mac, exported as `CLAUDE_CODE_OAUTH_TOKEN`.
**⏰ Owed (10 s, at the Mac):** `sudo pmset repeat wakeorpoweron MTWRFSU 07:30:00` — the Mac wakes itself at 07:30 daily, 30 min before the contest, so the phone can always reach it. Remote wake-from-sleep is otherwise impossible here: only 2 tailnet nodes, nothing on the Mac's LAN to send a WoL packet.
**⚠️ Three machines, one repo — PULL before the block, PUSH after it.** *(the `kira` function now pulls automatically)*

**🗂️ WHERE THINGS ARE:** `ENGINE.md` the rules · `ROUTE.md` the 9 weeks · `LEDGER.md` every unit · `TAGS.md` the brain · `archive/` the old system + all receipts · `resources/` books + C++ notes.

**✅ THE TRACKER — BUILT AND LIVE 2026-12-15/16.** `tracker/` + `.github/workflows/kira.yml`. Runs on **GitHub Actions, not the Mac**, hourly **09:00 → 21:00 IST**, and pushes to the **ntfy** app on the S24.
- **The judge is the only input** — `recentSubmissionList` for `hemavardhan2076`, public, no auth. No checkbox, nothing to self-report, nothing to lie to. WA and TLE count as units (ENGINE §5).
- **A submission today stops every further push that day.** Submitting buys silence — that is the whole reward loop.
- 09:00 pushes the problem itself (id, bound, brute cost, blank ONE LINE, tap-to-open); 10–20 rotate roast / budget check / ONE LINE / math card / **his own receipts** / the problem card; 21:00 is the verdict, only if the day is still empty.
- **Voice:** `tracker/voice.json`, 70 Telugu templates × 24 tails = **1,632 combos** filled with live judge numbers (`{n7} {days} {weeks} {id} {bound} {brute}`). Measured: first repeat on day 96, deadline is day 62. Boss can add lines any time.
- **Queue:** `tracker/queue.json`, **max 3** (ROUTE's no-ladder law) — warns when under 2. Now holds LC2352 · LC167 · LC11.
- ⚠️ **The repo is PUBLIC — the ntfy topic lives ONLY in the `NTFY_TOPIC` repo secret, never in a tracked file.** Rotate with `gh secret set NTFY_TOPIC --body "kira-$(openssl rand -hex 8)"` then re-subscribe in the app.
- Fire one by hand: **Actions → kira tracker → Run workflow → `poke`**. Locally: `python3 tracker/kira.py status`.
