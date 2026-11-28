# TODAY — the front door  ·  Kira reads this FIRST, boss glances

**🏁 TOMORROW, Sun 2026-11-29, 08:00 IST — LC WEEKLY.** Read all 4, hold 2. **This one is a RANGING SHOT, not a verdict** — he is 28 days off the judge. It counts as a unit at any score, including zero.

**⏯️ RESUME — after the contest: unit 1 of 90 = LC560 Subarray Sum = K, a RE-SOLVE.** He says his memory is hazy, so `ENGINE.md` §5b applies: units 1 and 2 are re-solves of problems he has already AC'd (**LC560**, then **LC347 bucket**). Not tests. Impossible to fail. Full units. Units 3–4 = fresh hashing mediums or the upsolve. **Then two pointers.**

**📍 WEEK 1 of 9** (Nov 29 – Dec 5) · **Hashing ×4** *(2 reloads + 2 fresh — nothing to prove)* · **Two pointers ×6** *(no gate, no lock)*

**🗣️ LANGUAGE: C++, locked 2026-11-28.** Week 9 mocks run in JavaScript. Codeforces from February stays C++.

**📊 LEDGER:** last-7 **0** · last-30 **0** · target **10/week**, floor 4. *There is no streak to break, and the 27-day break is closed out with zero debt.*

**🧮 MATH CARD, week 1:** digits & budgets — 10⁵ ⇒ 10¹⁰ · `int` ≈ 2.1·10⁹ · `long long` ≈ 9.2·10¹⁸ · **widen BEFORE the arithmetic.** 10 min, phone, daily. On a buried day this alone is a kept day.

**🔴 HOTTEST TAG: READING.** Three open — "order" ≠ sorted order · subarray ⇒ contiguous · membership vs how-many-times. The ONE LINE catches all three. Also live: **CPP_GAPS #20** (cast syntax + placement) — we close it this week.

**✍️ THE ONE LINE** *(boss writes it before any code, Kira asks nothing)*:
> Find **[how many / which / the best]** ___ , picks **[contiguous / any order]** , n ≤ ___ ⇒ brute costs ___ .

**🟢 IF HE SAYS HE FORGOT EVERYTHING — the receipts, not reassurance:** he derived **prefix + hash** from scratch (10-03, his own table and invariant) · the **bucket O(n)** unaided (09-29) · **`total − matching`** himself (10-31) · **2/4 in a rated Weekly, top 27.6 %, both first-submission** (10-18) · an unseen medium **cold, TLE→AC in 102 s** (10-10). **LOGIC is his rarest leak tag.** Rust ≠ loss.

**📱 PHONE ACCESS — LIVE, verified 2026-11-28.** Termius (Android, S24 Ultra) → Tailscale → SSH. Host `100.82.114.39`, user `hemavardhang`, port 22. Then **one word: `kira`** — it pulls the repo, opens the persistent tmux session and resumes Kira. Detach = **Ctrl-b** then **d**; the session survives the phone locking. **Rule: one Kira at a time** — don't run `kira` on the phone while a laptop session is live.
**⚠️ The Mac must be AWAKE for the phone to connect.** Measured 2026-11-28: AC sleep = **1 minute** (`ttyskeepawake` keeps an *already-open* session alive, but a sleeping Mac can't be reached). **Still to flip: System Settings → Battery → Options → "Prevent automatic sleeping on power adapter when the display is off" = ON**, and stay plugged in when out.
**🔑 Owed (2 min):** key-only SSH login so no password travels — generate a key in Termius, paste the public half into `~/.ssh/authorized_keys`.
**🔒 Known gotcha, solved:** Claude's token lives in the **macOS login keychain** (no `~/.claude/.credentials.json`), and an SSH session can't read it ⇒ `claude` asks to log in. The `kira()` function now runs `security unlock-keychain` automatically when `$SSH_CONNECTION` is set. Fallback if the keychain ever refuses a non-GUI process: `claude setup-token` on the Mac, exported as `CLAUDE_CODE_OAUTH_TOKEN`.
**⏰ Owed (10 s, at the Mac):** `sudo pmset repeat wakeorpoweron MTWRFSU 07:30:00` — the Mac wakes itself at 07:30 daily, 30 min before the contest, so the phone can always reach it. Remote wake-from-sleep is otherwise impossible here: only 2 tailnet nodes, nothing on the Mac's LAN to send a WoL packet.
**⚠️ Three machines, one repo — PULL before the block, PUSH after it.** *(the `kira` function now pulls automatically)*

**🗂️ WHERE THINGS ARE:** `ENGINE.md` the rules · `ROUTE.md` the 9 weeks · `LEDGER.md` every unit · `TAGS.md` the brain · `archive/` the old system + all receipts · `resources/` books + C++ notes.

**🚧 Open:** the mobile tracker (sitting 1 = TODAY + LEDGER + MATH CARD) — app name and icon still undecided, boss's call. Remote push parked by boss on 11-28.
