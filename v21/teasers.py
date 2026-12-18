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

# ------------------------------------------------------------------ long8 teaser: INSERT / UPDATE / DELETE
BASE8 = [["1", "Ali", "London"], ["2", "Sara", "Paris"], ["3", "Rauf", "London"]]


def cust8(g, x, y, rows, a, hl=(), name="customers", cw=(120, 220, 260), fs=38, rh=76):
    return table3d(g, x, y, ["id", "name", "city"], rows, list(cw), rh=rh, a=a, fs=fs, col=CYAN, hl=hl, name=name,
                   ccol=lambda i, c: YEL if (i in hl and c == 2) else None)


def d_hook(g):
    rows = [list(r) for r in BASE8]
    if g.b in (1, 2):
        for r in rows: r[2] = "Rome"
    sql_exec(g, 50, 330, ["UPDATE customers", "SET    city = 'Rome';"], a=g.on(0, .1), fs=40, w=980, typed=g.at(0, .3, 1.8) if g.b == 0 else 1)
    cust8(g, 170, 600, rows, g.on(0), hl=(0, 1, 2) if g.b in (1, 2) else ())
    if g.b in (1, 2):
        tx(g, 540, 990, "3 rows updated.", S.MB(44), RED, g.on(1, .1), "mm")
        pill(g, 540, 1090, "no WHERE → every row", RED, g.on(1, .6), 42)
    if g.b == 2:
        tx(g, 540, 1200, "with 5 000 000 customers?", S.SB(44), ORANGE, g.on(2, .2), "mm")
    if g.b >= 3:
        sql_exec(g, 300, 970, ["ROLLBACK;"], a=g.on(3, .1), fs=44, w=480, done=[0])
        tx(g, 540, 1130, "Rollback complete.", S.MB(44), GREEN, g.on(3, .7), "mm")


def d_habit(g):
    sql_exec(g, 50, 330, ["SELECT COUNT(*) FROM customers", "WHERE  city = 'London';"], a=g.on(0, .1), fs=36, w=980, done=[1])
    tx(g, 540, 520, "1.  COUNT(*) = 2", S.MB(44), CYAN, g.on(0, 1.0), "mm")
    if g.b >= 1:
        sql_exec(g, 50, 630, ["UPDATE customers SET city = 'Rome'", "WHERE  city = 'London';"], a=g.on(1, .1), fs=36, w=980, done=[1])
        tx(g, 540, 820, "2.  2 rows updated.", S.MB(44), GREEN, g.on(1, .9), "mm")
    if g.b >= 2:
        box(g, (90, 930, 990, 1100), YEL, g.on(2, .2), "counts match → COMMIT", "counts differ → ROLLBACK", 48, 36)


def d_commit(g):
    a0 = g.on(0)
    mine = [list(r) for r in BASE8]; mine[1][2] = "Rome"
    theirs = [list(r) for r in BASE8]
    if g.b >= 1: theirs[1][2] = "Rome"
    tx(g, 540, 340, "your session", S.SB(40), GREEN, a0, "mm")
    cust8(g, 170, 430, mine, a0, hl=(1,), name=None, fs=34, rh=66)
    tx(g, 540, 760, "a colleague's session", S.SB(40), CYAN, a0, "mm")
    cust8(g, 170, 850, theirs, a0, hl=(1,) if g.b >= 1 else (), name=None, fs=34, rh=66)
    if g.b == 0:
        pill(g, 540, 1200, "still sees Paris — not committed", ORANGE, g.on(0, 1.4), 38)
    else:
        sql_exec(g, 300, 1160, ["COMMIT;"], a=g.on(1, .1), fs=44, w=480, done=[0])
        tx(g, 540, 1320, "now everybody sees Rome", S.SB(40), GREEN, g.on(1, .8), "mm")


def d_trunc(g):
    box(g, (60, 340, 1020, 700), YEL, g.on(0, .1), None, None)
    tx(g, 540, 400, "DELETE FROM t;", S.MB(48), YEL, g.on(0, .2), "mm")
    for k, s_ in enumerate(("row by row, can use WHERE", "can ROLLBACK")):
        tx(g, 110, 500 + k * 80, "• " + s_, S.SB(40), WHITE, g.on(0, .6 + k * .4), "lm")
    if g.b >= 1:
        box(g, (60, 780, 1020, 1140), RED, g.on(1, .1), None, None)
        tx(g, 540, 840, "TRUNCATE TABLE t;", S.MB(48), RED, g.on(1, .2), "mm")
        for k, s_ in enumerate(("DDL — empties it at once", "commits — no ROLLBACK")):
            tx(g, 110, 940 + k * 80, "• " + s_, S.SB(40), WHITE, g.on(1, .6 + k * .4), "lm")


def d_cta(g):
    cta(g, ["INSERT: name the columns", "ORA-00001 and ORA-01400", "UPDATE / DELETE with WHERE", "row locks", "WHERE col = NULL trap"], "INSERT, UPDATE, DELETE · 5 min")


T8 = [
    ("One missing line", WHITE, d_hook, [
        "You want to move *one* customer to Rome. Update customers, set city equals Rome.",
        "Three rows updated. *Every* customer moved. You forgot the WHERE.",
        "Now imagine five million customers.",
        "Relax. Nothing is final until you commit. *ROLLBACK*, and it's all back."],
     [(0, .3, "data", dict(dur=1.5, amp=.12)), (1, .1, "error", dict(amp=.35)), (2, .2, "riser", dict(dur=1.4, amp=.2)), (3, .1, "click", dict(tone=1.0)),
      (3, .7, "success", dict(amp=.35))]),
    ("SELECT first", CYAN, d_habit, [
        "The habit that saves you: first, test the WHERE with a select. Two rows.",
        "Then run the update with the *same* WHERE. Two rows updated.",
        "Counts match? Commit. They don't? Rollback."],
     [(0, 1.0, "sub_hit", dict(amp=.3)), (1, .9, "success", dict(amp=.3)), (2, .2, "click", dict(tone=1.1))]),
    ("COMMIT", GREEN, d_commit, [
        "Before you commit, your change is *invisible* to everyone else. Your colleague still sees Paris.",
        "Commit, and now everybody sees Rome."],
     [(0, 1.4, "click", dict(tone=.9)), (1, .1, "click", dict(tone=1.1)), (1, .8, "success", dict(amp=.35))]),
    ("DELETE vs TRUNCATE", RED, d_trunc, [
        "And delete versus truncate. Delete goes row by row, and you can roll it back.",
        "Truncate empties the table at once. But it *commits*. No way back."],
     [(0, .2, "sub_hit", dict(amp=.25)), (1, .2, "impact", dict(amp=.3))]),
    ("Full video on YouTube", YEL, d_cta, [
        "The full video also covers insert errors, row locks, and the equals NULL trap. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]

# ------------------------------------------------------------------ long1 teaser: tuning guide
def tuning_hook(g):
    box(g, (90, 340, 990, 560), GREEN, g.on(0, .1), "Friday:  2 s", "monthly report", 64, 34)
    box(g, (90, 620, 990, 840), RED, g.on(0, 1.4), "Monday:  40 min", "same code, nobody changed it", 64, 34)
    if g.b >= 1:
        pill(g, 540, 960, "no guessing, no random hints", YEL, g.on(1, .2), 40, fill=True)
        tx(g, 540, 1060, "fix it step by step", S.SB(44), WHITE, g.on(1, .7), "mm")


def tuning_plan(g):
    sql_exec(g, 50, 330, ["SELECT /*+ GATHER_PLAN_STATISTICS */ …", "", "SELECT * FROM TABLE(", "  DBMS_XPLAN.DISPLAY_CURSOR(", "    format => 'ALLSTATS LAST'));"],
             a=g.on(0, .1), fs=32, w=980, done=[4])
    if g.b >= 1:
        rows = [["HASH JOIN", "8", "2.1M"], ["INDEX RANGE SCAN", "5", "1.9M"], ["TABLE ACCESS FULL", "40K", "38K"]]
        tb = table3d(g, 60, 720, ["operation", "E-Rows", "A-Rows"], rows, [460, 220, 260], rh=78, a=g.on(1, .2), fs=34, col=CYAN,
                     name="real plan", hl=(1,) if g.at(1, 1.4, 1.5) >= 1 else (),
                     ccol=lambda i, c: RED if (i == 1 and c > 0) else None)
        tx(g, 540, tb.bottom + 70, "guessed 5 rows, got 1.9 million", S.SB(40), RED, g.on(1, 1.6), "mm")
        tx(g, 540, tb.bottom + 130, "→ the biggest gap is the problem", S.SB(36), YEL, g.on(1, 2.3), "mm")


def tuning_stats(g):
    box(g, (90, 340, 990, 540), ORANGE, g.on(0, .1), "why was the guess wrong?", "a big load on the weekend, old statistics", 46, 32)
    if g.b >= 1:
        sql_exec(g, 50, 620, ["EXEC DBMS_STATS.GATHER_TABLE_STATS(", "  'APP', 'ORDERS');"], a=g.on(1, .1), fs=36, w=980, done=[1])
        tx(g, 540, 820, "fresh notes about the data → a better plan", S.SB(38), GREEN, g.on(1, 1.0), "mm")


FIXES = [("1", "fix the SQL", GREEN), ("2", "fresh statistics", CYAN), ("3", "the right index", CYAN), ("4", "baseline / SQL patch", PURP), ("5", "hint — last resort", ORANGE)]


def tuning_order(g):
    tx(g, 540, 340, "fix in the right order", S.SB(44), WHITE, g.on(0), "mm")
    for k, (n, t, c) in enumerate(FIXES):
        al = g.on(0, .5 + k * .5); y = 420 + k * 120
        g.d.rounded_rectangle((110, y, 970, y + 96), 20, fill=mix(CARD, al), outline=mix(c, al), width=3)
        badge(g, 170, y + 48, n, c, al, 32)
        tx(g, 230, y + 48, t, S.SB(40), WHITE, al, "lm")
    if g.b >= 1:
        box(g, (90, 1050, 990, 1250), GREEN, g.on(1, .2), "40 min → 2.1 s", "9.8M buffers → 85K", 64, 34)


def tuning_cta(g):
    cta(g, ["get the REAL plan", "read it as a tree", "stale statistics + histograms", "bind peeking", "index ignored? why"], "SQL tuning guide · 6 min")


T1 = [
    ("Same query, 40 min", WHITE, tuning_hook, [
        "A monthly report. Friday: two seconds. Monday: forty minutes. Nobody changed the code.",
        "Let's fix it like in production. No guessing, no random hints."],
     [(0, .1, "sub_hit", dict(amp=.25)), (0, 1.4, "error", dict(amp=.35)), (1, .2, "impact", dict(amp=.3))]),
    ("Get the real plan", CYAN, tuning_plan, [
        "First, get the *real* plan. Gather plan statistics, then {DISPLAY_CURSOR|display cursor} with {ALLSTATS LAST|all stats last}.",
        "Now compare estimated rows with actual rows. Oracle guessed five rows, and got one point nine million. The biggest gap is your problem."],
     [(0, .1, "data", dict(dur=1.4, amp=.12)), (1, .2, "whoosh", dict(amp=.25)), (1, 1.6, "error", dict(amp=.3)), (1, 2.3, "click", dict(tone=1.1))]),
    ("Stale statistics", ORANGE, tuning_stats, [
        "Why was the guess so wrong? A big data load over the weekend, and the statistics were old.",
        "Gather fresh statistics, and the optimizer finally sees the real data."],
     [(0, .1, "sub_hit", dict(amp=.25)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, 1.0, "success", dict(amp=.3))]),
    ("Fix in order", GREEN, tuning_order, [
        "Then fix it in the right order. The SQL first. Then statistics. Then the index. Then a baseline. And a hint only as the last resort.",
        "Result: forty minutes, down to two point one seconds."],
     [(0, .5, "click", dict(tone=1.0)), (0, 1.0, "click", dict(tone=1.1)), (0, 1.5, "click", dict(tone=1.2)), (0, 2.0, "click", dict(tone=1.3)),
      (0, 2.5, "click", dict(tone=1.4)), (1, .2, "success", dict(amp=.35))]),
    ("Full video on YouTube", YEL, tuning_cta, [
        "The full video walks through all eight steps: stale statistics, bind peeking, and why Oracle ignores your index. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]


# ------------------------------------------------------------------ long2 teaser: row-by-row → set-based
def batch_hook(g):
    box(g, (90, 340, 990, 540), WHITE, g.on(0, .1), "2 000 000 payments", "a nightly PL/SQL batch", 56, 34)
    p = g.at(0, 1.0, 2.6) if g.b == 0 else 1
    g.d.rounded_rectangle((90, 640, 990, 720), 20, fill=mix(CARD, g.on(0, .9)), outline=mix(DIM, g.on(0, .9)), width=3)
    g.d.rounded_rectangle((90, 640, 90 + 900 * p, 720), 20, fill=mix(RED, g.on(0, .9)))
    tx(g, 540, 780, "runs 3 h 10 min", S.SB(44), RED, g.on(0, 2.0), "mm")
    g.d.line((90 + 900 * 60 / 190, 610, 90 + 900 * 60 / 190, 750), fill=mix(YEL, g.on(0, 2.4)), width=5)
    tx(g, 90 + 900 * 60 / 190, 590, "window: 1 h", S.SB(34), YEL, g.on(0, 2.4), "mm")
    if g.b >= 1:
        box(g, (90, 900, 990, 1100), GREEN, g.on(1, .3), "same logic → 3 min 40 s", "52× faster, in 6 steps", 52, 34)


def batch_commit(g):
    sql_exec(g, 50, 330, ["FOR r IN (SELECT … FROM payments) LOOP", "  UPDATE accounts …;", "  COMMIT;", "END LOOP;"], a=g.on(0, .1), fs=34, w=980)
    if g.b == 0:
        g.glow((60, 330 + 2 * 52, 1020, 330 + 3 * 52 + 10), RED, g.on(0, 1.2) * .5)
        box(g, (90, 620, 990, 800), RED, g.on(0, 1.4), "COMMIT every row", "52 minutes just waiting for log file sync", 50, 30)
    if g.b >= 1:
        sql_exec(g, 50, 620, ["FETCH c BULK COLLECT INTO t LIMIT 1000;", "FORALL i IN 1 .. t.COUNT", "  UPDATE accounts …;"], a=g.on(1, .1), fs=34, w=980, done=[2])
        box(g, (90, 880, 990, 1060), GREEN, g.on(1, 1.2), "2 000 switches", "instead of 2 000 000", 56, 34)


def batch_join(g):
    box(g, (90, 340, 990, 520), RED, g.on(0, .1), "per row: SELECT rate …", "2 000 000 tiny lookups", 50, 32)
    if g.b >= 1:
        sql_exec(g, 50, 600, ["SELECT p.*, r.rate", "FROM   payments p", "JOIN   rates r ON r.ccy = p.ccy"], a=g.on(1, .1), fs=36, w=980, done=[2])
        box(g, (90, 860, 990, 1040), GREEN, g.on(1, 1.0), "HASH JOIN", "rates are read once", 56, 34)


STEPS2 = [("3h 10m", RED), ("2h 18m", ORANGE), ("38m", YEL), ("14m", YEL), ("6m", CYAN), ("3m 40s", GREEN)]


def batch_steps(g):
    tx(g, 540, 340, "one step at a time", S.SB(44), WHITE, g.on(0), "mm")
    labels = ["start", "commit less", "bulk + forall", "join, not lookup", "one SQL", "parallel"]
    for k, (t, c) in enumerate(STEPS2):
        al = g.on(0, .4 + k * .5); y = 420 + k * 120
        w = 700 * (1 - k * .13)
        g.d.rounded_rectangle((110, y, 110 + w, y + 90), 18, fill=mix(mix(c, .3, CARD), al), outline=mix(c, al), width=3)
        tx(g, 140, y + 45, t, S.MB(40), WHITE, al, "lm")
        tx(g, 960, y + 45, labels[k], S.SN(30), SOFT, al, "rm")
    if g.b >= 1:
        pill(g, 540, 1180, "verify: same counts, same totals", GREEN, g.on(1, .2), 38, fill=True)


def batch_cta(g):
    cta(g, ["measure first", "stop committing every row", "BULK COLLECT + FORALL", "MERGE + error logging", "parallel DML"], "Row-by-row → set-based · 5 min")


T2 = [
    ("Slow-by-slow", WHITE, batch_hook, [
        "A nightly batch. Two million payments. It runs three hours and ten minutes, but the window is one hour.",
        "Same logic, same result: three minutes forty seconds. Here's how."],
     [(0, 1.0, "riser", dict(dur=1.6, amp=.2)), (0, 2.4, "error", dict(amp=.3)), (1, .3, "success", dict(amp=.35))]),
    ("Commit less, batch more", RED, batch_commit, [
        "Problem one: a commit after *every* row. Fifty two minutes, just waiting for log file sync.",
        "Then: bulk collect with a limit, and {*FORALL*|for all}. Two thousand context switches, instead of two million."],
     [(0, 1.2, "error", dict(amp=.3)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, 1.2, "success", dict(amp=.35))]),
    ("Join, don't look up", CYAN, batch_join, [
        "Problem two: for every payment, a separate query to look up the exchange rate. Two million tiny lookups.",
        "Join the rates instead. One hash join, and the rates are read only once."],
     [(0, .1, "error", dict(amp=.25)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, 1.0, "success", dict(amp=.3))]),
    ("Step by step", GREEN, batch_steps, [
        "Step by step: two hours eighteen, thirty eight minutes, fourteen, six, and finally three minutes forty.",
        "And always verify: same counts, same totals."],
     [(0, .4, "click", dict(tone=.9)), (0, .9, "click", dict(tone=1.0)), (0, 1.4, "click", dict(tone=1.1)), (0, 1.9, "click", dict(tone=1.2)),
      (0, 2.4, "click", dict(tone=1.3)), (0, 2.9, "success", dict(amp=.3)), (1, .2, "click", dict(tone=1.1))]),
    ("Full video on YouTube", YEL, batch_cta, [
        "The full video shows all six steps, with the code. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]


# ------------------------------------------------------------------ long3 teaser: how a SELECT runs
STAGES3 = [("PARSE", "the waiter: is the order correct?", CYAN), ("OPTIMIZE", "the head chef: the best way to cook it", YEL),
           ("EXECUTE", "the cooks: do the work", ORANGE), ("FETCH", "the plates: bring it to the table", GREEN)]


def sel_hook(g):
    sql_exec(g, 50, 340, ["SELECT name, city", "FROM   customers", "WHERE  id = 42;"], a=g.on(0, .1), fs=40, w=980, done=[2] if g.b else ())
    if g.b == 0:
        pill(g, 540, 640, "you press Enter …", WHITE, g.on(0, 1.0), 42)
    else:
        box(g, (90, 620, 990, 800), GREEN, g.on(1, .1), "0.01 s later: the answer", "what happened in between?", 56, 34)


def sel_stages(g):
    tx(g, 540, 340, "think of a restaurant", S.SB(44), WHITE, g.on(0), "mm")
    for k, (n, d, c) in enumerate(STAGES3):
        lit = g.b >= 1 or g.at(0, .6 + k * .6, .9 + k * .6) >= 1
        al = g.on(0, .6 + k * .6); y = 420 + k * 190
        g.d.rounded_rectangle((90, y, 990, y + 160), 24, fill=mix(CARD, al), outline=mix(c, al), width=4)
        badge(g, 160, y + 80, k + 1, c, al, 34)
        tx(g, 230, y + 55, n, S.XB(48), c, al, "lm")
        tx(g, 230, y + 112, d, S.SN(32), WHITE, al, "lm")
        if k < 3: arrow(g, (540, y + 162), (540, y + 188), c, al, w=4, head=12)


def sel_parse(g):
    box(g, (90, 340, 990, 560), GREEN, g.on(0, .1), "seen it before?  → soft parse", "reuse the plan from the shared pool: fast", 46, 32)
    box(g, (90, 620, 990, 840), RED, g.on(0, 1.4), "new text?  → hard parse", "build a brand-new plan: slow", 46, 32)
    if g.b >= 1:
        sql_exec(g, 50, 920, ["WHERE id = :id"], a=g.on(1, .2), fs=40, w=980, done=[0])
        tx(g, 540, 1090, "bind variable: one hard parse, then reuse", S.SB(38), YEL, g.on(1, .9), "mm")


def sel_cache(g):
    box(g, (90, 340, 990, 540), ORANGE, g.on(0, .1), "first time: read from disk", "slow — milliseconds per block", 48, 32)
    if g.b >= 1:
        box(g, (90, 620, 990, 820), GREEN, g.on(1, .1), "next time: from memory", "the buffer cache — much faster", 48, 32)
        tx(g, 540, 920, "that's why the 2nd run is faster", S.SB(38), YEL, g.on(1, 1.0), "mm")


def sel_cta(g):
    cta(g, ["parse: syntax + names + rights", "soft vs hard parse", "the optimizer picks a plan", "buffer cache", "fetch in batches"], "How Oracle runs a SELECT · 6 min")


T3 = [
    ("What happens on Enter?", WHITE, sel_hook, [
        "You write a query and press Enter.",
        "A hundredth of a second later, the answer is there. What happened in between?"],
     [(0, .1, "data", dict(dur=1.0, amp=.12)), (1, .1, "success", dict(amp=.3))]),
    ("Four stages", CYAN, sel_stages, [
        "Think of a restaurant. *Parse*: the waiter checks your order. *Optimize*: the head chef picks the best way to cook it.",
        "*Execute*: the cooks do the work. And *fetch*: the plates come to your table."],
     [(0, .6, "click", dict(tone=1.0)), (0, 1.2, "click", dict(tone=1.1)), (0, 1.8, "click", dict(tone=1.2)), (0, 2.4, "click", dict(tone=1.3))]),
    ("Soft vs hard parse", GREEN, sel_parse, [
        "Seen this exact query before? Oracle reuses the plan: a fast *soft* parse. New text? A slow *hard* parse.",
        "That's why bind variables matter: same text, new value. One hard parse, then reuse."],
     [(0, .1, "success", dict(amp=.25)), (0, 1.4, "error", dict(amp=.3)), (1, .2, "data", dict(dur=.8, amp=.12)), (1, .9, "success", dict(amp=.3))]),
    ("Disk vs memory", ORANGE, sel_cache, [
        "And during execute, the first time, Oracle reads the data blocks from disk. That's slow.",
        "The next time, they're already in memory, in the buffer cache. That's why the second run is so much faster."],
     [(0, .1, "sub_hit", dict(amp=.25)), (1, .1, "whoosh", dict(amp=.25)), (1, 1.0, "success", dict(amp=.3))]),
    ("Full video on YouTube", YEL, sel_cta, [
        "The full video explains every stage, slowly, with pictures. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]

# ------------------------------------------------------------------ long9 teaser: views
CUST9 = [["1", "Ali", "London"], ["2", "Sara", "Paris"], ["3", "Rauf", "London"]]


def v_hook(g):
    sql_exec(g, 50, 330, ["SELECT c.name, o.amount", "FROM   customers c", "JOIN   orders o ON o.cust_id = c.id", "WHERE  o.status = 'PAID'"], a=g.on(0, .1), fs=34, w=980)
    if g.b >= 1:
        for k in range(12):
            x = 90 + (k % 4) * 230; y = 640 + (k // 4) * 130
            al = g.on(1, .2 + k * .1)
            g.d.rounded_rectangle((x, y, x + 210, y + 110), 14, fill=mix(CARD, al), outline=mix((70, 80, 110), al), width=2)
            tx(g, x + 105, y + 55, f"report {k + 1}", S.SB(28), SOFT, al, "mm")
        tx(g, 540, 1060, "the same query, copied 12 times", S.SB(40), ORANGE, g.on(1, 1.5), "mm")
    if g.b >= 2:
        pill(g, 540, 1180, "write it once: a VIEW", GREEN, g.on(2, .2), 44, fill=True)


def v_what(g):
    table3d(g, 170, 380, ["id", "name", "city"], CUST9, [120, 220, 260], rh=72, a=g.on(0), fs=36, col=CYAN, name="customers (table)")
    tx(g, 540, 700, "stores the rows", S.SB(38), CYAN, g.on(0, .4), "mm")
    if g.b >= 1:
        sql_exec(g, 50, 800, ["CREATE VIEW london_customers AS", "SELECT * FROM customers", "WHERE  city = 'London';"], a=g.on(1, .1), fs=34, w=980, done=[2])
        box(g, (90, 1020, 990, 1200), PURP, g.on(1, 1.0), "a view stores 0 rows", "only the saved SELECT", 52, 34)


def v_check(g):
    if g.b == 0:
        rows = [list(r) for r in CUST9]
        moved = g.at(0, 1.6, 1.7) >= 1
        if moved: rows[0][2] = "Paris"
        vis = [r for r in rows if r[2] == "London"]
        sql_exec(g, 50, 340, ["UPDATE london_customers", "SET    city = 'Paris'", "WHERE  id = 1;"], a=g.on(0, .1), fs=36, w=980, done=[2] if moved else ())
        table3d(g, 170, 640, ["id", "name", "city"], vis, [120, 220, 260], rh=72, a=g.on(0, .3), fs=36, col=PURP, name="london_customers (view)")
        tx(g, 540, 960, "Ali left the view!", S.SB(42), ORANGE, g.on(0, 2.0), "mm")
    else:
        sql_exec(g, 50, 340, ["… WHERE city = 'London'", "WITH CHECK OPTION;"], a=g.on(1, .1), fs=38, w=980, done=[1])
        box(g, (60, 580, 1020, 800), RED, g.on(1, 1.0), "ORA-01402", "rows must stay inside the view's WHERE", 60, 32, fill=(40, 16, 26))


def v_star(g):
    sql_exec(g, 50, 340, ["CREATE VIEW all_customers AS", "SELECT * FROM customers;"], a=g.on(0, .1), fs=36, w=980, done=[1])
    tx(g, 540, 520, "Oracle saves: id, name, city", S.MB(36), PURP, g.on(0, .9), "mm")
    if g.b >= 1:
        sql_exec(g, 50, 620, ["ALTER TABLE customers ADD email …;"], a=g.on(1, .1), fs=36, w=980, done=[0])
        box(g, (90, 760, 990, 940), RED, g.on(1, .9), "the view: still no email", "the * is expanded at creation", 50, 32)
        tx(g, 540, 1030, "→ CREATE OR REPLACE VIEW again", S.SB(38), YEL, g.on(1, 1.6), "mm")


def v_cta(g):
    cta(g, ["hide joins: write it once", "hide salary: GRANT the view", "DML through a view", "ORA-01732, ORA-42399", "is a view faster?"], "Views from zero · 5 min")


T9 = [
    ("Copied 12 times", WHITE, v_hook, [
        "Paid orders with customer names. A join and a filter.",
        "Now the same query is copied into *twelve* reports. The rule changes, and you edit twelve places.",
        "Or you write it once, and give it a name: a *view*."],
     [(0, .1, "data", dict(dur=1.2, amp=.12)), (1, .2, "whoosh", dict(amp=.25)), (1, 1.5, "error", dict(amp=.25)), (2, .2, "success", dict(amp=.35))]),
    ("What is a view?", CYAN, v_what, [
        "A table *stores* rows.",
        "The view stores only a *query*. Create view london customers, as select from customers, where city equals London. Zero rows of its own."],
     [(0, .4, "sub_hit", dict(amp=.25)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, 1.0, "impact", dict(amp=.3))]),
    ("The disappearing row", ORANGE, v_check, [
        "A strange one. Through the London view, move Ali to Paris. One row updated, and Ali *disappears* from the view.",
        "Add *with check option*, and Oracle refuses: {ORA-01402|O R A zero one four zero two}. Rows must stay inside the view's WHERE."],
     [(0, .1, "data", dict(dur=1.4, amp=.12)), (0, 1.6, "whoosh", dict(amp=.3)), (1, .1, "click", dict(tone=1.0)), (1, 1.0, "error", dict(amp=.35))]),
    ("The SELECT star trap", PURP, v_star, [
        "And a trap: a view with select star. Oracle saves the *real* column list: {id|I D}, name, city.",
        "Add an email column to the table, and the view still has no email. You have to create or replace the view again."],
     [(0, .9, "sub_hit", dict(amp=.25)), (1, .1, "data", dict(dur=.8, amp=.12)), (1, .9, "error", dict(amp=.3)), (1, 1.6, "click", dict(tone=1.1))]),
    ("Full video on YouTube", YEL, v_cta, [
        "The full video also covers security with views, updating through a view, read only views, and whether a view makes your query faster. Watch it on my YouTube channel, and follow for more."],
     [(0, .3, "impact", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.0)), (0, 1.65, "click", dict(tone=1.1)), (0, 2.1, "click", dict(tone=1.2)),
      (0, 2.55, "click", dict(tone=1.3)), (0, 3.0, "click", dict(tone=1.4))]),
]

SETS = {"long1": T1, "long2": T2, "long3": T3, "long4": T4, "long5": T5, "long6": T6, "long7": T7, "long8": T8, "long9": T9}

if __name__ == "__main__":
    which = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "preview"
    preset = sys.argv[3] if len(sys.argv) > 3 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = f"/home/claude/v21out/outT_{which}"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/en", exist_ok=True)
    st = Stage21(1080, 1920, 30, cfg=cfg)
    run21(SETS[which], st, out, f"/home/claude/en/igteaser_{which}.mp4", mode, seed=40 + int(which[-1]), max_dur=90)
