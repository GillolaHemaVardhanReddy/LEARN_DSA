#!/usr/bin/env python3
"""
KIRA TRACKER -- the judge is the only input.

It never asks "did you study?". It reads hemavardhan2076's LeetCode submissions
and knows. Nothing to self-report means nothing to lie to.

  auto      what the hour says (this is what the workflow runs)
  poke      force an hourly push
  evening   force the 21:00 verdict
  status    print the numbers, push nothing

Hourly, 09:00 -> 21:00 IST. THE RULE THAT MAKES IT SURVIVABLE:
the moment the judge shows a submission today, the pokes STOP. Submitting buys silence.

A unit = one problem SUBMITTED to the judge that day (ENGINE 5). WA and TLE count.
"""

import collections, json, os, random, ssl, sys, urllib.request
from datetime import datetime, timedelta, timezone, date

USER     = "hemavardhan2076"
IST      = timezone(timedelta(hours=5, minutes=30))
DEADLINE = date(2027, 2, 15)
HERE     = os.path.dirname(os.path.abspath(__file__))
STATE    = os.path.join(HERE, "state.json")
QUEUE    = os.path.join(HERE, "queue.json")
VOICE    = os.path.join(HERE, "voice.json")
TOPIC    = os.environ.get("NTFY_TOPIC", "")
GRAPHQL  = "https://leetcode.com/graphql/"
EPOCH    = date(2026, 12, 15)          # day 0 of the tracker
HOURS    = list(range(9, 22))          # 09:00 .. 21:00 IST
MOOD_HOURS = {"cold": [9, 10, 11, 12], "warm": [13, 14, 15, 16, 17], "hot": [18, 19, 20, 21]}

RECEIPTS = [
    "Nuvvu prefix+hash ni sonthanga derive chesav ra -- 10-03, nee table, nee invariant.",
    "Bucket O(n) 37 rojula gap taruvata kuda cold ga gurthu vachindi -- 12-07. Rust ante loss kadu.",
    "Rated Weekly lo 2/4, top 27.6%, rendu first-submission -- 10-18. Adi nuvve ra.",
    "Unseen medium, cold, TLE nunchi AC ki 102 seconds -- 10-10.",
    "C++ negative % ni nuvve diagnose chesav, ((s%k)+k)%k ni oka table tho build chesav -- 12-07.",
    "LOGIC nee rarest leak tag ra. Algorithm nee problem kadu -- reading, math, C++ ne.",
]

BUDGETS = [
    ("n <= 10^5", "brute n^2", "10^10 -- chaala ekkuva, 10^8 varake"),
    ("n <= 10^3", "brute n^2", "10^6 -- parledu, nadusthundi"),
    ("n <= 200",  "brute n^3", "8 x 10^6 -- nadusthundi"),
    ("n <= 10^9", "O(n) kuda", "ledu ra -- log n leda math matrame"),
    ("n <= 10^4", "brute n^2", "10^8 -- hairline, constant chusko"),
    ("n <= 20",   "brute 2^n", "10^6 -- subset/backtracking adigindi ani artham"),
    ("sum <= 10^9 x 10^5", "int lo pedithe", "overflow ra -- long long, arithmetic KI MUNDE"),
]

MATH = [
    "Pairs out of n = n(n-1)/2. Order akkarledu appudu.",
    "Order akkarlekapothe nCr, order kavalante nPr. nPr = nCr x r!",
    "n(n-1)/2 at n = 10^5 => 5 x 10^9. int lo padadhu ra -- long long.",
    "int ~ 2.1 x 10^9. long long ~ 9.2 x 10^18. Widen cheyyi arithmetic KI MUNDE.",
    "C++ lo x % k is in (-k, k). Negative ki ((x % k) + k) % k.",
    "10^5 input ki binary search 17 steps. Anthe. Adi power of logs.",
]


# ---------- judge ----------

def _ctx():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()

SSLCTX = _ctx()


def fetch_submissions(limit=20):
    q = ("query r($u:String!,$l:Int){recentSubmissionList(username:$u,limit:$l)"
         "{id title titleSlug timestamp statusDisplay}}")
    body = json.dumps({"query": q, "variables": {"u": USER, "l": limit}}).encode()
    req = urllib.request.Request(GRAPHQL, data=body, headers={
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://leetcode.com/u/%s/" % USER,
    })
    try:
        with urllib.request.urlopen(req, timeout=20, context=SSLCTX) as r:
            return json.load(r)["data"]["recentSubmissionList"] or []
    except Exception as e:
        print("judge unreachable: %s" % e, file=sys.stderr)
        return []


# ---------- state (judge history only -- the voice needs none) ----------

def now_ist():    return datetime.now(IST)
def today():      return now_ist().date()
def ist_day(ts):  return datetime.fromtimestamp(int(ts), IST).date().isoformat()


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"days": {}, "done": []}


def merge(state, subs):
    """Fold the judge into durable history. The API hands back only the last 20
    submissions; this file is what makes last-30 survive a busy week.
    Returns how many of the new ones are from TODAY."""
    days, done, fresh = state.setdefault("days", {}), set(state.setdefault("done", [])), 0
    for s in subs:
        d = ist_day(s["timestamp"])
        slugs = days.setdefault(d, [])
        if s["titleSlug"] not in slugs:
            slugs.append(s["titleSlug"])
            if d == today().isoformat():
                fresh += 1
        if s["statusDisplay"] == "Accepted":
            done.add(s["titleSlug"])
    state["done"] = sorted(done)
    return fresh


def save_state(s):
    with open(STATE, "w") as f:
        json.dump(s, f, indent=1, sort_keys=True)


def units_in(state, n):
    d0 = today()
    return sum(len(state["days"].get((d0 - timedelta(days=i)).isoformat(), []))
               for i in range(n))

def units_today(state):
    return state["days"].get(today().isoformat(), [])

def empty_run(state):
    """Consecutive untouched days ending YESTERDAY -- bounded by the first day on
    record, so an empty history means no drought rather than a 60-day one."""
    if not state["days"]:
        return 0
    floor, n, d = min(state["days"]), 0, today() - timedelta(days=1)
    while d.isoformat() >= floor and not state["days"].get(d.isoformat()):
        n, d = n + 1, d - timedelta(days=1)
    return n


# ---------- the voice: a seeded permutation, so no line repeats for ~114 days ----------

def voice():
    with open(VOICE) as f:
        return json.load(f)


def slot():
    """A global push counter: every (day, hour) gets its own index, forever."""
    h = now_ist().hour
    i = HOURS.index(h) if h in HOURS else 0
    return (today() - EPOCH).days * len(HOURS) + i


def mood_slot(m):
    """Per-mood counter, so each mood's pool is walked ONCE through before it cycles.
    A global counter wraps the pools unevenly and starts repeating early -- measured."""
    hs = MOOD_HOURS[m]
    h = now_ist().hour
    i = hs.index(h) if h in hs else 0
    return (today() - EPOCH).days * len(hs) + i


def ctx(state, p=None, left=0):
    """Every line is a template. These are the only facts it may speak -- all from the judge."""
    return collections.defaultdict(str, {
        "n7": units_in(state, 7), "n30": units_in(state, 30),
        "days": empty_run(state), "weeks": weeks_left(), "left": left,
        "id": p["id"] if p else "the queued problem", "prob": p["name"] if p else "it",
        "bound": p["n"] if p else "its bound", "brute": p["brute"] if p else "more than it should",
    })


def fill(line, c):
    try:
        return line.format_map(c)
    except Exception:
        return line          # a bad placeholder must never silence the push


def roast(mood, c):
    """Walk a fixed shuffle of every line x tail combo. Stateless and non-repeating:
    the same slot always yields the same line, and the cycle outlasts the route."""
    v = voice()
    combos = [(a, b) for a in range(len(v[mood])) for b in range(len(v["tail"]))]
    rnd = random.Random("kira-%s" % mood)      # fixed seed => stable order
    rnd.shuffle(combos)
    a, b = combos[mood_slot(mood) % len(combos)]
    return fill("%s %s" % (v[mood][a], v["tail"][b]), c)


def mood():
    h = now_ist().hour
    if h <= 12: return "cold"
    if h <= 17: return "warm"
    return "hot"


# ---------- the push ----------

def push(title, body, priority="default", tags="", click=""):
    if not TOPIC:
        print("[dry run]\n== %s ==\n%s\n" % (title, body))
        return
    h = {"Title": title, "Priority": priority}
    if tags:  h["Tags"] = tags
    if click: h["Click"] = click
    req = urllib.request.Request("https://ntfy.sh/%s" % TOPIC,
                                 data=body.encode("utf-8"), headers=h)
    with urllib.request.urlopen(req, timeout=20, context=SSLCTX) as r:
        r.read()
    print("pushed: %s" % title)


def next_problem(state):
    with open(QUEUE) as f:
        q = json.load(f)["problems"]
    left = [p for p in q if p["slug"] not in set(state.get("done", []))]
    return (left[0] if left else None), len(left)


def problem_card(p):
    return ("%s  %s\n%s  |  brute costs %s\n\n"
            "THE ONE LINE -- code ki munde:\n"
            "Find [how many / which / the best] ____ , picks [contiguous / any order] , "
            "n <= ____ => brute costs ____ .\n\n%s" % (
                p["id"], p["name"], p["n"], p["brute"], p.get("note", "")))


def weeks_left():
    return max(0, (DEADLINE - today()).days) // 7


def tail_numbers(state):
    return "last-7 %d | last-30 %d | %d weeks to Feb 15" % (
        units_in(state, 7), units_in(state, 30), weeks_left())


# ---------- what each hour actually says ----------

def poke(state):
    p, left = next_problem(state)
    url = "https://leetcode.com/problems/%s/" % p["slug"] if p else ""
    h, m = now_ist().hour, mood()
    c = ctx(state, p, left)
    line = roast(m, c)
    pri = {"cold": "default", "warm": "default", "hot": "high"}[m]

    if h == 9 and p:                                   # the day opens with the problem
        push("%s · %s" % (p["id"], p["name"]),
             "%s\n\n%s\n\nTap chesi open chey. Phone lo 10 nimishalu, code lekunda -- adi kuda kept day."
             % (line, problem_card(p)),
             priority="high", tags="boxing_glove", click=url)
        if left < 2:
            push("Queue dry", "Inka %d problem(s) ne unnai -- Kira ki cheppu refill cheyamani." % left,
                 priority="low", tags="warning")
        return

    kind = ["roast", "budget", "roast", "oneline", "roast", "math",
            "roast", "receipt", "roast", "card", "roast", "budget"][slot() % 12]

    if kind == "budget":
        n, br, ans = BUDGETS[slot() % len(BUDGETS)]
        body = "%s, %s => entha?\n\n%s\n\n%s" % (n, br, ans, line)
        title = "Budget check"
    elif kind == "math":
        body = "%s\n\n%s" % (MATH[slot() % len(MATH)], line)
        title = "Math card · 10 min"
    elif kind == "receipt":
        body = "%s\n\n%s" % (RECEIPTS[slot() % len(RECEIPTS)], line)
        title = "Nee sontha record"
    elif kind == "oneline":
        body = ("Find [how many / which / the best] ____ , picks [contiguous / any order] , "
                "n <= ____ => brute costs ____ .\n\nIdi rayyi, aa taruvate code. %s" % line)
        title = "THE ONE LINE"
    elif kind == "card" and p:
        body = "%s\n\n%s" % (problem_card(p), line)
        title = "Still open · %s" % p["name"]
    else:
        body = "%s\n\n%s" % (line, tail_numbers(state))
        title = {"cold": "Day open · last-7 = %d",
                 "warm": "Half the day gone · last-7 = %d",
                 "hot":  "Last window · last-7 = %d"}[m] % units_in(state, 7)

    if p and kind != "card":
        body += "\n\nQueued: %s %s" % (p["id"], p["name"])
    push(title, body, priority=pri, tags="boxing_glove", click=url)


def praise(state):
    got = units_today(state)
    v = voice()
    line = fill("%s %s" % (v["done"][slot() % len(v["done"])],
                           v["tail"][(slot() * 7) % len(v["tail"])]), ctx(state))
    names = ", ".join(s.replace("-", " ") for s in got)
    push("Kept · %d unit%s · last-7 = %d" % (
             len(got), "" if len(got) == 1 else "s", units_in(state, 7)),
         "%s\n\nJudge: %s\n%s\n\nIka ee roju notification ledu. Nuvvu sampadinchav."
         % (line, names, tail_numbers(state)),
         priority="low", tags="white_check_mark")


def verdict(state):
    """21:00 IST. Only speaks when the day is empty -- a kept day was already praised."""
    if units_today(state):
        print("kept today -- staying quiet")
        return
    run, p = empty_run(state), next_problem(state)[0]
    url = "https://leetcode.com/problems/%s/" % p["slug"] if p else ""
    if run == 0:
        title, extra, pri = "Today = 0", "Oka missed day cost exactly 1. Antha ne, kani 1 kuda ekkuve.", "high"
    elif run == 1:
        title, extra, pri = "Day 2 dark", "Catch-up ledu, debt ledu ra. Kani last-7 ni kadipedi submission okkate.", "high"
    else:
        title, extra, pri = ("Day %d dark · last-7 = %d" % (run + 1, units_in(state, 7)),
                             "%s\n\nIdi pattern ra, verdict kadu. Peru pettu, munduku padu."
                             % RECEIPTS[run % len(RECEIPTS)], "urgent")
    body = "%s\n\n%s\n\nMICRO: 10 nimishalu, phone, ONE LINE + approach, code ledu. Adi full unit.\n\n%s" % (
        roast("hot", ctx(state, p)), extra, tail_numbers(state))
    if p:
        body += "\n\nQueued: %s %s -- tap chey." % (p["id"], p["name"])
    push(title, body, priority=pri, tags="rotating_light", click=url)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "status"
    state = load_state()
    fresh = merge(state, fetch_submissions())
    save_state(state)
    h = now_ist().hour
    print("%s IST h=%d | today=%d fresh=%d last-7=%d last-30=%d empty-run=%d" % (
        now_ist().strftime("%F %H:%M"), h, len(units_today(state)), fresh,
        units_in(state, 7), units_in(state, 30), empty_run(state)))

    if mode == "status":
        return
    if mode == "poke":
        return poke(state)
    if mode == "evening":
        return verdict(state)
    if mode != "auto":
        sys.exit("unknown mode: %s" % mode)

    # auto: the hour decides, and a submission buys silence
    if units_today(state):
        if fresh:
            praise(state)                 # the first run that SEES the submission
        else:
            print("already kept today -- silent")
        return
    if h >= 21:
        verdict(state)
    else:
        poke(state)


if __name__ == "__main__":
    main()
