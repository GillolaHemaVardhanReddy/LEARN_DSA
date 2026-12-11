# TODAY — the front door  ·  Kira reads this FIRST, boss glances

**🎯 DEADLINE: Mon 2027-02-15** *(moved from 01-31 by boss, 12-07)* — DSA interview rounds + best LC rank. 10 weeks, week 10 = buffer. See `ROUTE.md`.

**🏁 NEXT CONTEST: Sun Dec 13, 08:00 IST — LC Weekly.** First one back = a ranging shot, not a verdict. Counts as a unit at any score. Next Biweekly ≈ Sat Dec 19, 20:00 (verify on leetcode.com).

**⏯️ RESUME — unit 4 = LC2352 Equal Row and Column Pairs, MID-PROBLEM** (https://leetcode.com/problems/equal-row-and-column-pairs/). Started 12-07 evening as a MICRO, not finished. **Already his:** the ONE LINE ("how many row-column pairs equal, n ≤ 200, brute n³" — first line sent this week ✓) · string key per row/col · found the `"1,11"` vs `"11,1"` collision fix himself (add `,`) · **pairs per key = rows × cols** (after misreading it as 2P2 — broken on a 3-rows/1-col table). **Still owed, then code it:** (1) the approach in one sentence — what goes in the map, what each column does · (2) **200³ in digits** (asked twice — next time hand it as a filled table, never a 3rd abstract ask). Re-tests **CPP_GAPS #18** (a string key costs its length). That closes hashing 4/4. **Then two pointers ×6.**

**📍 WEEK 1 of 10** (Dec 6 – Dec 12) · Hashing **3/4** · Two pointers **0/6**. The old week 1 (Nov 29 – Dec 5) closed at 0 — no debt.

**🗣️ LANGUAGE: C++, locked 2026-11-28.** Week 9 mocks run in JavaScript. Codeforces from February stays C++.

**📊 LEDGER:** last-7 **3** · last-30 **3** · target **10/week**, floor 4. 12-07: LC560 ✓ · LC347 ✓ (re-solves) · **LC974 ✓ fresh**.

**🧮 MATH CARD, week 1:** digits & budgets — 10⁵ ⇒ 10¹⁰ · `int` ≈ 2.1·10⁹ · `long long` ≈ 9.2·10¹⁸ · **widen BEFORE the arithmetic** · **NEW: C++ `x % k` lies in (−k, k) ⇒ `((x % k) + k) % k`.** 10 min, phone, daily.

**🔴 HOTTEST TAG: READING** — but it went **untested on 12-07: the ONE LINE was skipped on 3/3 units** (HABIT, asked 4 times). The line IS the reading fix. Also live: **C++ JS-bleed** (`for x in`, `vector(n, [])`) · **CPP_GAPS #20** cast placement · **#21** negative `%`.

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

**🚧 Open:** the mobile tracker (sitting 1 = TODAY + LEDGER + MATH CARD) — app name and icon still undecided, boss's call. Remote push parked by boss on 11-28.
