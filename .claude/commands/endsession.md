---
description: Save progress to the five files and ship it (add + commit + push, verified)
---
One atomic move:
1. `dashboard/TODAY.md` — resume line, this week, last-7/last-30, next contest, hottest tag.
2. `dashboard/LEDGER.md` — **append** one row per unit (date · problem · judge id · size · tags · what he led). Newest at the bottom. Fetch the judge id via MCP; never invent one.
3. `dashboard/TAGS.md` — tags fired/held, any modality finding, experiment notes.
4. `dashboard/ROUTE.md` — only if the week's mix changed. **Sunday night: the hottest tag rewrites next week's mix, out loud.**
5. `git add -A && git commit -m "…" && git push origin main`
**Verify `git status -sb` shows no "ahead by N" and zero `??` lines. Never say "saved" without that check.**
End with the single highest-ROI objective for tomorrow — and what **he** led today.
