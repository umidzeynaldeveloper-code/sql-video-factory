"""Instagram teasers (9:16, 60–90 s) for the long videos — key chapters re-laid out for portrait + a YouTube call to action.
python3 v21/teasers.py <long4|long5|long6> preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E
from long4 import EMP, NUL, TV, qbox
from long5 import ORD, NAMES, SIMPLE
from long6 import SALES, REGC

W = 1080


def tv(g, cx, cy, v, a=1.0, fs=32, fill=True):
    return pill(g, cx, cy, v, TV.get(v, WHITE), a, fs, fill=fill)


def cta(g, chapters, title):
    """last scene of every teaser: full video on YouTube"""
    p = 1 + .03 * math.sin(g.t * 6); bw, bh = 640 * p, 130 * p; ab = g.on(0, .3)
    g.d.rounded_rectangle((540 - bw / 2, 440 - bh / 2, 540 + bw / 2, 440 + bh / 2), 65, fill=mix(RED, ab))
    tx(g, 540, 440, "▶ YouTube", S.XB(70), WHITE, ab, "mm")
    tx(g, 540, 560, "@UmidZeynalDeveloper", S.SB(44), YEL, g.on(0, .6), "mm")
    tx(g, 540, 640, title, S.SB(36), SOFT, g.on(0, .8), "mm")
    for k, c in enumerate(chapters):
        al = g.on(0, 1.2 + k * .45); y = 740 + k * 96
        g.d.rounded_rectangle((110, y, 970, y + 80), 18, fill=mix(CARD, al), outline=mix(GREEN, al * .7), width=3)
        S.check(g, 160, y + 40, True, al, 20)
        tx(g, 200, y + 40, c, S.SB(32), WHITE, al, "lm")
    tx(g, 540, 1340, "follow for more Oracle, explained visually", S.SN(32), DIM, g.on(0, 2.6), "mm")


def emp_tb(g, y, a, ra=None, hl=()):
    rows = [list(r) for r in EMP]
    return table3d(g, 70, y, ["name", "salary", "bonus"], rows, [340, 300, 300], rh=80, a=a, fs=40, col=CYAN, ra=ra, hl=hl,
                   name="employees", ccol=NUL(rows))


# =================================================================== long4: NULL
def n_hook(g):
    sql_exec(g, 70, 290, ["SELECT name", "FROM   employees", "WHERE  bonus <> 200;"], a=g.on(0), fs=42, w=940,
             typed=g.at(0, .2, 1.8) if g.b == 0 else 1, run=3 * g.at(1, 0, .7) if g.b == 1 else None)
    tb = emp_tb(g, 580, g.on(0, .4), ra=lambda i: g.on(0, .6 + i * .2), hl=(1, 2, 3) if g.b == 0 else ())
    if g.b == 0:
        pill(g, 540, tb.bottom + 70, "expected: 3 rows", YEL, g.on(0, 2.2), 38)
    if g.b >= 1:
        r = box(g, (70, tb.bottom + 40, 1010, tb.bottom + 190), RED, g.on(1, .8), "1 row:  Rauf", "Sara and Leyla are gone — no error", 44, 32)
        g.glow(r, RED, g.only(1, 1, 1.0) * .5)
    if g.b >= 2:
        for i in (1, 3): g.glow(tb.cell(i, 2), PURP, (.5 + .3 * math.sin(g.t * 4)) * g.on(2, .3))
        pill(g, 540, tb.bottom + 260, "their bonus is NULL", PURP, g.on(2, .6), 40, fill=True)


def n_box(g):
    qbox(g, (290, 320, 790, 760), g.on(0), "Sara's bonus", g.t)
    if g.b >= 1:
        chip(g, 540, 900, 340, 100, "= 200 ?", YEL, g.on(1, .3), 46)
        tx(g, 540, 1030, "I don't know", S.XB(64), PURP, g.on(1, 1.2), "mm")
    if g.b >= 2:
        for k, v in enumerate(("TRUE", "FALSE", "UNKNOWN")):
            tv(g, 200 + k * 340 - (20 if k == 2 else 0), 1160, v, g.on(2, .3 + k * .5), 40)
        r = box(g, (100, 1240, 980, 1360), GREEN, g.on(2, 2.0), "WHERE keeps only TRUE", None, 44)
        g.glow(r, GREEN, g.on(2, 2.2) * .5)


def n_fix(g):
    sql_exec(g, 70, 300, ["SELECT name FROM employees", "WHERE  bonus = NULL;"], a=g.on(0), fs=40, w=940, typed=g.at(0, .2, 1.4) if g.b == 0 else 1)
    box(g, (70, 500, 1010, 620), RED, g.on(0, 1.6), "no rows selected", "NULL = NULL is UNKNOWN too", 44, 30)
    if g.b >= 1:
        sql_exec(g, 70, 720, ["SELECT name FROM employees", "WHERE  bonus IS NULL;"], a=g.on(1, .1), fs=40, w=940,
                 typed=g.at(1, .2, 1.4), done=[1] if g.at(1, 1.5, 1.6) > 0 else ())
        r = box(g, (70, 920, 1010, 1040), GREEN, g.on(1, 1.7), "Sara, Leyla", "IS NULL = the right test", 44, 30)
        g.glow(r, GREEN, g.only(1, 1, 1.9) * .5)


def n_cta(g):
    cta(g, ["three-valued logic", "the NOT IN trap", "NVL and COALESCE", "'' is NULL in Oracle", "NULLS FIRST / LAST"], "NULL logic from zero · 6 min")


T4 = [
    ("Where did the rows go?", WHITE, n_hook, [
        "You want everyone whose bonus is *not* two hundred. That should be three people.",
        "Oracle returns *one*. Sara and Leyla are simply gone. No error.",
        "Their bonus is *NULL*. And NULL breaks the normal rules."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (1, .8, "error", dict(amp=.3)), (2, .4, "sub_hit", dict(amp=.4))]),
    ("A closed box", ORANGE, n_box, [
        "Think of NULL as a *closed box*. Nobody knows what's inside.",
        "Is it equal to two hundred? The only honest answer is: *I don't know*.",
        "So SQL has three answers: true, false, and *unknown*. And WHERE keeps only *true*."],
     [(0, .1, "whoosh", dict(amp=.3)), (1, 1.2, "sub_hit", dict(amp=.35)), (2, .3, "click", dict(tone=1.0)), (2, .8, "click", dict(tone=1.1)),
      (2, 1.3, "click", dict(tone=1.2)), (2, 2.0, "impact", dict(amp=.3))]),
    ("IS NULL", GREEN, n_fix, [
        "Writing *equals NULL*? Also nothing. Because NULL equals NULL is unknown too.",
        "The right test is the {*IS NULL*|is null} check. Now Sara and Leyla come back."],
     [(0, .2, "data", dict(dur=1.2, amp=.15, rate=20)), (0, 1.6, "error", dict(amp=.25)), (1, .2, "data", dict(dur=1.2, amp=.15, rate=20)),
      (1, 1.7, "success", dict(amp=.35))]),
    ("Full video on YouTube", YEL, n_cta, [
        "The full video has more NULL rules, like the famous NOT IN trap. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]


# =================================================================== long5: CASE
def c_hook(g):
    rows = [list(r) for r in ORD]
    tb = table3d(g, 70, 380, ["id", "status", "amount"], rows, [300, 300, 340], rh=84, a=g.on(0), fs=42, col=CYAN, name="orders",
                 ra=lambda i: g.on(0, .3 + i * .2))
    if g.b == 0:
        for i in range(4): g.glow(tb.cell(i, 1), YEL, g.on(0, 1.4 + i * .3) * (.45 + .2 * math.sin(g.t * 4)))
        pill(g, 540, tb.bottom + 80, "N?  S?  D?  C?", YEL, g.on(0, 2.4), 44)
    if g.b >= 1:
        r = (240, tb.bottom + 60, 840, tb.bottom + 230)
        box(g, r, YEL, g.on(1, .3), None, None)
        tx(g, 540, (r[1] + r[3]) / 2, "CASE", S.XB(100), YEL, g.on(1, .4), "mm")
        g.glow(r, YEL, g.on(1, .6) * (.45 + .2 * math.sin(g.t * 4)))
        tx(g, 540, r[3] + 70, "= if / else inside SQL", S.SB(44), WHITE, g.on(1, .9), "mm")


def c_simple(g):
    cd = sql_exec(g, 50, 290, SIMPLE, a=g.on(0), fs=33, w=980, typed=g.at(0, .1, 1.6) if g.b == 0 else 1)
    if g.b == 0:
        for k, li in enumerate((2, 3, 4)): g.glow(cd.line(li), YEL, g.on(0, 2.0 + k * .8) * .5)
    rows = [(r[0], r[1], NAMES[r[1]] if g.b >= 1 else "") for r in ORD]
    tb = table3d(g, 70, cd.bottom + 50, ["id", "status", "status_name"], rows, [220, 260, 460], rh=76, a=g.on(0, .5), fs=40, col=CYAN,
                 name="result", lift=(lambda i: g.at(1, .3 + i * .4, .7 + i * .4)) if g.b == 1 else None)
    if g.b >= 1:
        g.glow(tb.col(2), GREEN, g.on(1, .3) * .5)


def c_trap(g):
    bad = ["CASE", "  WHEN amount >= 100  THEN 'medium'", "  WHEN amount >= 1000 THEN 'big'", "  ELSE 'small'", "END"]
    good = ["CASE", "  WHEN amount >= 1000 THEN 'big'", "  WHEN amount >= 100  THEN 'medium'", "  ELSE 'small'", "END"]
    cb = sql_exec(g, 70, 300, bad, a=g.on(0), fs=36, w=940)
    chip(g, 300, cb.bottom + 70, 420, 96, "order · 1200", CYAN, g.on(0, .6), 38)
    g.glow(cb.line(1), RED, g.on(0, 1.8) * .6)
    box(g, (560, cb.bottom + 22, 1010, cb.bottom + 118), RED, g.on(0, 2.4), "'medium'  ✗", None, 40)
    if g.b >= 1:
        cg = sql_exec(g, 70, cb.bottom + 190, good, a=g.on(1, .1), fs=36, w=940, done=[1])
        g.glow(cg.line(1), GREEN, g.on(1, .8) * .6)
        r = box(g, (240, cg.bottom + 30, 840, cg.bottom + 140), GREEN, g.on(1, 1.2), "'big'  ✓", "most specific rule first", 42, 30)


def c_cta(g):
    cta(g, ["searched CASE", "missing ELSE → NULL", "CASE and NULL", "DECODE", "ORA-00932 · ORA-06592"], "CASE from zero · 5 min")


T5 = [
    ("Codes nobody understands", WHITE, c_hook, [
        "Your report shows codes: {N|en}, {S|ess}, {D|dee}, {C|see}. Nobody knows what they mean.",
        "You need an if, else inside SQL. That's *CASE*."],
     [(0, .3, "click", dict(tone=1.0)), (0, 1.4, "data", dict(dur=1.2, amp=.15)), (1, .3, "impact", dict(amp=.35))]),
    ("Simple CASE", CYAN, c_simple, [
        "CASE status. When {N|en}, then New. When {S|ess}, then Shipped. When {D|dee}, then Delivered. Else, Cancelled.",
        "Oracle checks it for *every row*, and you get a new column with real words."],
     [(0, .1, "data", dict(dur=1.5, amp=.15, rate=20)), (0, 2.0, "click", dict(tone=1.0)), (0, 2.8, "click", dict(tone=1.1)),
      (0, 3.6, "click", dict(tone=1.2)), (1, .3, "riser", dict(dur=1.2, amp=.2)), (1, 1.8, "success", dict(amp=.3))]),
    ("First TRUE wins", RED, c_trap, [
        "Careful: the *first* true WHEN wins. Check one hundred first, and twelve hundred becomes *medium*.",
        "Put the most specific rule *first*: big, then medium, then small."],
     [(0, .6, "click", dict(tone=1.0)), (0, 2.4, "error", dict(amp=.3)), (1, .1, "whoosh", dict(amp=.3)), (1, 1.2, "success", dict(amp=.35))]),
    ("Full video on YouTube", YEL, c_cta, [
        "The full video also covers missing ELSE, NULL, DECODE, and two Oracle errors. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]


# =================================================================== long6: window functions
def w_hook(g):
    rows = [list(r) for r in SALES]
    tb = table3d(g, 70, 370, ["seller", "region", "amount"], rows, [340, 300, 300], rh=78, a=g.on(0), fs=40, col=CYAN, name="sales",
                 ra=lambda i: g.on(0, .3 + i * .15), ccol=lambda i, c: REGC[rows[i][1]] if c == 1 else None)
    if g.b == 0:
        table3d(g, 170, tb.bottom + 70, ["region", "MAX(amount)"], [("North", "900"), ("South", "700")], [300, 440], rh=76, a=g.on(0, 1.6),
                fs=40, col=PURP, name="GROUP BY", ccol=lambda i, c: REGC[("North", "South")[i]] if c == 0 else None)
        pill(g, 540, tb.bottom + 330, "who sold it?  the names are gone", RED, g.on(0, 3.0), 38)
    if g.b >= 1:
        r = box(g, (70, tb.bottom + 60, 1010, tb.bottom + 240), GREEN, g.on(1, .3), "keep every row", "+ add a ranking next to it", 48, 36)
        g.glow(r, GREEN, g.on(1, .6) * (.4 + .2 * math.sin(g.t * 4)))


def w_rank(g):
    order = [1, 2, 3, 0, 4]
    cols = [("ROW_NUM", ["1", "2", "3", "4", "5"], 0, YEL), ("RANK", ["1", "1", "3", "4", "5"], 1, ORANGE), ("DENSE", ["1", "1", "2", "3", "4"], 2, GREEN)]
    shown = [c for c in cols if g.b >= c[2]]
    head = ["seller", "amount"] + [c[0] for c in shown]; cw = [220, 180] + [180] * len(shown)
    rows = [[SALES[i][0], SALES[i][2]] + [c[1][k] for c in shown] for k, i in enumerate(order)]
    tb = table3d(g, 70, 380, head, rows, cw, rh=82, a=g.on(0), fs=38, col=CYAN, name="ORDER BY amount DESC",
                 ccol=lambda i, c: shown[c - 2][3] if c >= 2 else None)
    y = tb.bottom + 90
    if g.b == 0: pill(g, 540, y, "ROW_NUMBER: always unique", YEL, g.on(0, 1.0), 40)
    if g.b == 1:
        for i in (0, 1): g.glow(tb.cell(i, 3), ORANGE, g.on(1, .4) * .6)
        g.glow(tb.cell(2, 3), RED, g.on(1, 1.8) * .7)
        pill(g, 540, y, "RANK: ties share 1st, then a GAP", ORANGE, g.on(1, .6), 40)
    if g.b >= 2:
        g.glow(tb.cell(2, 4), GREEN, g.on(2, .9) * .7)
        pill(g, 540, y, "DENSE_RANK: ties share, no gap", GREEN, g.on(2, .5), 40)


def w_topn(g):
    if g.b == 0:
        cd = sql_exec(g, 50, 300, ["SELECT seller, region, amount", "FROM   sales", "WHERE  RANK() OVER (PARTITION BY region", "                    ORDER BY amount DESC) = 1;"],
                      a=g.on(0), fs=33, w=980, run=4 * g.at(0, 2.0, 2.6))
        r = box(g, (50, cd.bottom + 50, 1030, cd.bottom + 230), RED, g.on(0, 2.8), "ORA-30483", "window functions are not allowed here", 52, 34, fill=(40, 16, 26))
        g.glow(r, RED, g.on(0, 3.0) * .5)
    else:
        cd = sql_exec(g, 50, 290, ["SELECT seller, region, amount", "FROM  (SELECT s.*,", "              RANK() OVER (PARTITION BY region",
                                   "                     ORDER BY amount DESC) rk", "       FROM   sales s)", "WHERE  rk = 1;"],
                      a=g.on(1, .1), fs=33, w=980, done=[5])
        for li in (1, 2, 3, 4): g.glow(cd.line(li), GREEN, g.on(1, .8) * .35)
        rows = [("Sara", "North", "900"), ("Rauf", "North", "900"), ("Leyla", "South", "700")]
        table3d(g, 70, cd.bottom + 60, ["seller", "region", "amount"], rows, [340, 300, 300], rh=76, a=g.on(1, 1.4), fs=40, col=GREEN, name="result",
                ccol=lambda i, c: REGC[rows[i][1]] if c == 1 else None, ra=lambda i: g.on(1, 1.6 + i * .3))


def w_cta(g):
    cta(g, ["OVER and PARTITION BY", "ROW_NUMBER and ties", "running totals", "the hidden ROWS trap", "LAG and LEAD"], "window functions from zero · 6 min")


T6 = [
    ("Who sold the most?", WHITE, w_hook, [
        "Who is the best seller in each region? GROUP BY gives you the number, but the *names* are gone.",
        "Window functions keep *every row*, and add a ranking right next to it."],
     [(0, .3, "click", dict(tone=1.0)), (0, 1.6, "whoosh", dict(amp=.3)), (0, 3.0, "error", dict(amp=.25)), (1, .3, "impact", dict(amp=.35))]),
    ("Three ways to rank", ORANGE, w_rank, [
        "{*ROW_NUMBER*|row number}: one, two, three. Always unique.",
        "*RANK*: ties share first place, and then it *skips* to three.",
        "{*DENSE_RANK*|dense rank}: ties share, and there's *no gap*."],
     [(0, .4, "click", dict(tone=1.0)), (1, .4, "click", dict(tone=1.1)), (1, 1.8, "sub_hit", dict(amp=.3)), (2, .5, "click", dict(tone=1.2))]),
    ("Top-N per group", RED, w_topn, [
        "Rank one per region? Put RANK in WHERE, and Oracle says {*ORA-30483*|O R A three zero four eight three}: not allowed here.",
        "The fix: compute the rank in a *subquery*, and filter outside. Both North winners come back."],
     [(0, 2.0, "click", dict(tone=1.0)), (0, 2.8, "error", dict(amp=.35)), (1, .1, "whoosh", dict(amp=.3)), (1, 1.4, "data", dict(dur=1.0, amp=.18)),
      (1, 2.4, "success", dict(amp=.3))]),
    ("Full video on YouTube", YEL, w_cta, [
        "The full video also covers PARTITION BY, running totals, a hidden ROWS trap, and LAG. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]

# ------------------------------------------------------------------ long7 teaser: LIKE
IDX7 = ["Aleks", "Ali", "Alina", "Amir", "…", "Kamal", "…", "Natali", "…", "Sara"]
CODES7 = ["A_1", "AB1", "AX1", "B_2"]


def l_hook(g):
    sql_exec(g, 50, 330, ["SELECT * FROM customers", "WHERE  name LIKE 'Ali%';"], a=g.on(0, .1), fs=36, w=980, done=[1])
    box(g, (50, 520, 1030, 680), GREEN, g.on(0, 1.2), "0.01 s", "starts with Ali", 60, 34)
    if g.b >= 1:
        sql_exec(g, 50, 760, ["SELECT * FROM customers", "WHERE  name LIKE '%ali%';"], a=g.on(1, .1), fs=36, w=980)
        p = g.at(1, .6, 2.4)
        box(g, (50, 950, 1030, 1110), RED, g.on(1, .6), f"{9 * p:.1f} s" if g.b == 1 else "9.0 s", "contains ali", 60, 34)
    if g.b >= 2:
        pill(g, 540, 1230, "one % moved to the front", YEL, g.on(2, .2), 42, fill=True)
        tx(g, 540, 1310, "example timings · 5 000 000 rows", S.SN(28), DIM, g.on(2, .5), "mm")


def l_index(g):
    a0 = g.on(0)
    tx(g, 290, 340, "index on name (sorted)", S.SB(32), CYAN, a0, "mm")
    for i, n in enumerate(IDX7):
        y = 380 + i * 70; r = (70, y, 510, y + 60)
        inr = g.b == 0 and i in (1, 2)
        sc = g.b == 1 and i <= int(10 * g.at(1, .5, 2.8))
        col = GREEN if inr else (RED if sc else (70, 80, 110))
        g.d.rounded_rectangle(r, 10, fill=mix(mix(col, .25, CARD), a0), outline=mix(col, a0), width=2)
        tx(g, 95, y + 30, n, S.MB(32), WHITE, a0, "lm")
    if g.b == 0:
        chip(g, 790, 420, 440, 90, "LIKE 'Ali%'", GREEN, g.on(0, .3), 40)
        tx(g, 790, 520, "jump to Ali,", S.SB(34), SOFT, g.on(0, .8), "mm")
        tx(g, 790, 570, "stop after Alina", S.SB(34), SOFT, g.on(0, 1.0), "mm")
        box(g, (70, 1130, 1010, 1270), GREEN, g.on(0, 1.4), "INDEX RANGE SCAN", "like a phone book: open at A", 46, 32)
    else:
        chip(g, 790, 420, 440, 90, "LIKE '%li'", RED, g.on(1, .1), 40)
        tx(g, 790, 520, "first letter", S.SB(34), SOFT, g.on(1, .5), "mm")
        tx(g, 790, 570, "unknown …", S.SB(34), SOFT, g.on(1, .7), "mm")
        box(g, (70, 1130, 1010, 1270), RED, g.on(1, 1.4), "TABLE ACCESS FULL", "read every page, A to Z", 46, 32)


def l_case(g):
    sql_exec(g, 50, 360, ["WHERE name LIKE 'ali%'"], a=g.on(0, .1), fs=40, w=980)
    box(g, (50, 500, 1030, 660), RED, g.on(0, 1.0), "no rows", "LIKE is case-sensitive", 56, 34)
    if g.b >= 1:
        sql_exec(g, 50, 760, ["WHERE UPPER(name) LIKE 'ALI%'"], a=g.on(1, .1), fs=40, w=980, done=[0])
        box(g, (50, 900, 1030, 1060), GREEN, g.on(1, 1.0), "Ali ✓  Alina ✓", "index it with a function-based index", 52, 32)


def l_escape(g):
    def codes(marks, bt, dly):
        for i, c in enumerate(CODES7):
            y = 700 + i * 100; r = (300, y, 780, y + 82); lit = marks[i]
            g.d.rounded_rectangle(r, 14, fill=mix(CARD, g.on(0)), outline=mix(GREEN if lit else (60, 70, 100), g.on(0)), width=3)
            tx(g, 335, y + 41, c, S.MB(40), GREEN if lit else DIM, g.on(0), "lm")
            S.check(g, 735, y + 41, lit, g.on(bt, dly + i * .25), 22)
    if g.b == 0:
        sql_exec(g, 50, 360, ["WHERE code LIKE 'A_1'"], a=g.on(0, .1), fs=40, w=980)
        pill(g, 540, 560, "_ is a wildcard!", RED, g.on(0, 1.0), 42)
        codes([1, 1, 1, 0], 0, 1.4)
    else:
        sql_exec(g, 50, 360, ["WHERE code LIKE 'A\\_1'", "ESCAPE '\\';"], a=g.on(1, .1), fs=40, w=980, done=[1])
        pill(g, 540, 600, "\\_  = a real underscore", GREEN, g.on(1, .9), 42)
        codes([1, 0, 0, 0], 1, 1.2)


def l_cta(g):
    cta(g, ["% and _ from zero", "LIKE is case-sensitive", "UPPER + function-based index", "ORA-01424 escape trap", "NULL and Oracle Text"], "LIKE from zero · 5 min")


T7 = [
    ("Same LIKE, 900× slower", WHITE, l_hook, [
        "Names that *start* with Ali: one hundredth of a second.",
        "Names that *contain* ali: nine seconds.",
        "One percent sign moved to the front. Why?"],
     [(0, .1, "data", dict(dur=1.0, amp=.15)), (0, 1.2, "success", dict(amp=.3)), (1, .6, "riser", dict(dur=1.8, amp=.2)), (1, 2.4, "error", dict(amp=.3)),
      (2, .2, "impact", dict(amp=.35))]),
    ("Why the index can't help", GREEN, l_index, [
        "An index is a phone book, sorted by name. With Ali percent, Oracle jumps straight to Ali, and stops after Alina.",
        "With percent li, the first letter is unknown. Nowhere to jump. So Oracle reads *every row*."],
     [(0, .3, "click", dict(tone=1.1)), (0, 1.4, "success", dict(amp=.3)), (1, .5, "riser", dict(dur=2.3, amp=.2)), (1, 1.4, "error", dict(amp=.25))]),
    ("Case matters", ORANGE, l_case, [
        "Careful: in Oracle, LIKE is *case sensitive*. The lowercase pattern finds *nothing*.",
        "Wrap the name in UPPER, and search in capitals. And give it a *function based index*, or you're back to a full scan."],
     [(0, 1.0, "error", dict(amp=.3)), (1, .1, "data", dict(dur=1.0, amp=.15)), (1, 1.0, "success", dict(amp=.3))]),
    ("A real underscore", PURP, l_escape, [
        "And a trap: underscore is a *wildcard*. So A B one and A X one match too.",
        "Escape it with a backslash, and say ESCAPE. Now only A underscore one matches."],
     [(0, 1.0, "error", dict(amp=.3)), (1, .1, "data", dict(dur=1.0, amp=.15)), (1, 1.2, "success", dict(amp=.35))]),
    ("Full video on YouTube", YEL, l_cta, [
        "The full video also covers case sensitivity, function based indexes, the ORA zero one four two four trap, and NULL. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]

SETS = {"long4": T4, "long5": T5, "long6": T6, "long7": T7}

if __name__ == "__main__":
    which = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "preview"
    preset = sys.argv[3] if len(sys.argv) > 3 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = f"/home/claude/v21out/outT_{which}"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/en", exist_ok=True)
    st = Stage21(1080, 1920, 30, cfg=cfg)
    run21(SETS[which], st, out, f"/home/claude/en/igteaser_{which}.mp4", mode, seed=40 + int(which[-1]), max_dur=90)
