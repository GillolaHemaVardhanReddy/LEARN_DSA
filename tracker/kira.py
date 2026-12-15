#!/usr/bin/env python3
"""
KIRA TRACKER — the judge is the only input.

It never asks "did you study?". It reads hemavardhan2076's LeetCode submissions
and knows. There is nothing to self-report, so there is nothing to lie to.

  morning   09:00 IST  -> pushes THE PROBLEM (name, bound, brute cost, blank ONE LINE)
  evening   21:00 IST  -> reads the judge, pushes the verdict (receipts, never guilt)
  status                -> prints state, pushes nothing

A unit = one problem SUBMITTED to the judge that day (ledger law, ENGINE §5).
WA and TLE count. Only an untouched day is empty.
"""

import json, os, ssl, sys, urllib.request
from datetime import datetime, timedelta, timezone, date

USER      = "hemavardhan2076"
IST       = timezone(timedelta(hours=5, minutes=30))
DEADLINE  = date(2027, 2, 15)
HERE      = os.path.dirname(os.path.abspath(__file__))
STATE     = os.path.join(HERE, "state.json")
QUEUE     = os.path.join(HERE, "queue.json")
TOPIC     = os.environ.get("NTFY_TOPIC", "")
GRAPHQL   = "https://leetcode.com/graphql/"

def _ssl_ctx():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()

SSLCTX = _ssl_ctx()

# his own record, quoted back when he goes dark -- receipts, not reassurance (ENGINE §5b)
RECEIPTS = [
    "You derived prefix+hash from scratch on 10-03. Your own table, your own invariant.",
    "The bucket O(n) came back cold on 12-07 after 37 days off. Rust is not loss.",
    "2/4 in a rated Weekly, top 27.6%, both first-submission. 10-18.",
    "An unseen medium cold, TLE to AC in 102 seconds. 10-10.",
    "You diagnosed C++ negative % yourself on 12-07 and built ((s%k)+k)%k off one table.",
]


# ---------- judge ----------

def gql(query, variables):
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(GRAPHQL, data=body, headers={
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://leetcode.com/u/%s/" % USER,
    })
    with urllib.request.urlopen(req, timeout=20, context=SSLCTX) as r:
        return json.load(r)["data"]


def fetch_submissions(limit=20):
    """Every recent submission -- Accepted or not. Public, no auth."""
    q = ("query r($u:String!,$l:Int){recentSubmissionList(username:$u,limit:$l)"
         "{id title titleSlug timestamp statusDisplay}}")
    try:
        return gql(q, {"u": USER, "l": limit})["recentSubmissionList"] or []
    except Exception as e:
        print("judge unreachable: %s" % e, file=sys.stderr)
        return []


# ---------- state ----------

def ist_day(ts):
    return datetime.fromtimestamp(int(ts), IST).date().isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"days": {}, "done": []}


def save_state(s):
    with open(STATE, "w") as f:
        json.dump(s, f, indent=1, sort_keys=True)


def merge(state, subs):
    """Fold the judge into durable history. The API only returns the last 20
    submissions, so state.json is what makes last-30 survive a busy week."""
    days = state.setdefault("days", {})
    done = set(state.setdefault("done", []))
    added = 0
    for s in subs:
        d = ist_day(s["timestamp"])
        slugs = days.setdefault(d, [])
        if s["titleSlug"] not in slugs:
            slugs.append(s["titleSlug"])
            added += 1
        if s["statusDisplay"] == "Accepted":
            done.add(s["titleSlug"])
    state["done"] = sorted(done)
    return added


def today():
    return datetime.now(IST).date()


def units_in(state, n):
    d0 = today()
    return sum(len(state["days"].get((d0 - timedelta(days=i)).isoformat(), []))
               for i in range(n))


def units_today(state):
    return state["days"].get(today().isoformat(), [])


def empty_run(state):
    """Consecutive untouched days ending YESTERDAY. Today is still open.
    Bounded by the first day on record -- no history means no drought, not a 60-day one."""
    if not state["days"]:
        return 0
    floor = min(state["days"])
    n, d = 0, today() - timedelta(days=1)
    while d.isoformat() >= floor and not state["days"].get(d.isoformat()):
        n, d = n + 1, d - timedelta(days=1)
    return n


# ---------- the push ----------

def push(title, body, priority="default", tags="", click=""):
    if not TOPIC:
        print("[no NTFY_TOPIC -- dry run]\n== %s ==\n%s" % (title, body))
        return
    h = {"Title": title, "Priority": priority, "Markdown": "no"}
    if tags:
        h["Tags"] = tags
    if click:
        h["Click"] = click
    req = urllib.request.Request("https://ntfy.sh/%s" % TOPIC,
                                 data=body.encode("utf-8"), headers=h)
    with urllib.request.urlopen(req, timeout=20, context=SSLCTX) as r:
        r.read()
    print("pushed: %s" % title)


# ---------- modes ----------

def next_problem(state):
    with open(QUEUE) as f:
        q = json.load(f)["problems"]
    done = set(state.get("done", []))
    left = [p for p in q if p["slug"] not in done]
    return (left[0] if left else None), len(left)


def weeks_left():
    return max(0, (DEADLINE - today()).days) // 7


def morning(state):
    p, left = next_problem(state)
    if not p:
        push("Kira: the queue is dry",
             "No problem queued. Open Kira and pick today's rep -- the route says "
             "problems are chosen on the day, never stacked ahead.",
             priority="high", tags="warning")
        return
    url = "https://leetcode.com/problems/%s/" % p["slug"]
    body = (
        "%s  %s\n"
        "%s  |  brute costs %s\n\n"
        "THE ONE LINE -- write it before any code:\n"
        "Find [how many / which / the best] ____ , picks [contiguous / any order] , "
        "n ≤ ____ ⇒ brute costs ____ .\n\n"
        "%s\n"
        "Tap to open. 10 min on the phone with no code is still a kept day."
        % (p["id"], p["name"], p["n"], p["brute"], p.get("note", ""))
    )
    if left < 2:
        body += "\n\n(queue down to %d -- tell Kira to refill)" % left
    push("Today: %s" % p["name"], body, tags="boxing_glove", click=url)


def evening(state):
    got = units_today(state)
    l7, l30 = units_in(state, 7), units_in(state, 30)
    tail = "last-7 %d  |  last-30 %d  |  %d weeks to Feb 15" % (l7, l30, weeks_left())

    if got:
        names = ", ".join(s.replace("-", " ") for s in got)
        push("Kept. %d unit%s on the judge" % (len(got), "" if len(got) == 1 else "s"),
             "%s\n\n%s\nNothing resets to zero." % (names, tail),
             priority="low", tags="white_check_mark")
        return

    run = empty_run(state)
    if run == 0:
        head = "Judge is empty today"
        msg = ("One problem. Any size. A MICRO is 10 minutes on the phone -- the ONE LINE "
               "and the approach, no code -- and it counts as a full unit.\n\n" + tail)
        pr, tg = "high", "warning"
    elif run == 1:
        head = "Two dark days"
        msg = ("A missed day costs exactly 1. Two cost 2. There is no catch-up and no debt "
               "-- but the only thing that moves last-7 is a submission.\n\n"
               "MICRO: 10 min, phone, ONE LINE + approach, no code. That is a kept day.\n\n" + tail)
        pr, tg = "high", "warning"
    else:
        head = "%d days dark" % (run + 1)
        msg = ("%s\n\nThis is the pattern, not a verdict -- name it and move. One submission "
               "tonight ends it. MICRO counts.\n\n%s"
               % (RECEIPTS[run % len(RECEIPTS)], tail))
        pr, tg = "urgent", "rotating_light"

    p, _ = next_problem(state)
    click = "https://leetcode.com/problems/%s/" % p["slug"] if p else ""
    if p:
        msg += "\n\nQueued: %s %s -- tap to open." % (p["id"], p["name"])
    push(head, msg, priority=pr, tags=tg, click=click)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "status"
    state = load_state()
    added = merge(state, fetch_submissions())
    save_state(state)
    print("merged %d new submission(s) | today=%d last-7=%d last-30=%d empty-run=%d"
          % (added, len(units_today(state)), units_in(state, 7),
             units_in(state, 30), empty_run(state)))
    if mode == "morning":
        morning(state)
    elif mode == "evening":
        evening(state)
    elif mode != "status":
        sys.exit("unknown mode: %s" % mode)


if __name__ == "__main__":
    main()
