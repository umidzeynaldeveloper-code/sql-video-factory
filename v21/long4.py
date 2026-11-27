"""Long video 4 (16:9): NULL logic from zero — three-valued logic, IS NULL, NOT IN trap, NVL/COALESCE, aggregates,
Oracle's '' = NULL (ORA-01400), NULLS FIRST/LAST. v2.1 engine, beginner-first.
python3 v21/long4.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

EMP = [("Ali", "1000", "200"), ("Sara", "1200", "NULL"), ("Rauf", "900", "0"), ("Leyla", "1100", "NULL")]
NUL = lambda rows: (lambda i, c: PURP if str(rows[i][c]) == "NULL" else None)
TV = {"TRUE": GREEN, "FALSE": RED, "UNKNOWN": PURP}


def emp(g, x, y, a=1.0, ra=None, hl=(), dim=(), extra=None, cw=(200, 180, 180), name="employees", fs=34, rh=70, lift=None):
    head = ["name", "salary", "bonus"]; rows = [list(r) for r in EMP]; cws = list(cw)
    if extra:
        head.append(extra[0]); cws.append(extra[2])
        for i, r in enumerate(rows): r.append(extra[1][i])
    return table3d(g, x, y, head, rows, cws, rh=rh, a=a, fs=fs, col=CYAN, ra=ra, hl=hl, dim=dim, name=name, ccol=NUL(rows), lift=lift)


def tv(g, cx, cy, v, a=1.0, fs=32, fill=False):
    return pill(g, cx, cy, v, TV.get(v, WHITE), a, fs, fill=fill)


def qbox(g, r, a, label, t):
    """the closed box with a question mark"""
    if a <= 0: return
    x0, y0, x1, y1 = r; d = g.d; wob = 6 * math.sin(t * 2.2)
    d.rounded_rectangle((x0 + 18, y0 + 18, x1 + 18, y1 + 18), 26, fill=mix((5, 7, 16), a))
    d.rounded_rectangle((x0, y0 + wob, x1, y1 + wob), 26, fill=mix(mix(PURP, .22, CARD), a), outline=mix(PURP, a), width=5)
    d.line((x0, y0 + 90 + wob, x1, y0 + 90 + wob), fill=mix(PURP, a), width=4)
    tx(g, (x0 + x1) / 2, (y0 + y1) / 2 + 40 + wob, "?", S.XB(170), PURP, a, "mm")
    tx(g, (x0 + x1) / 2, y1 + 50, label, S.SB(32), WHITE, a, "mm")
    g.glow((x0, y0 + wob, x1, y1 + wob), PURP, a * (.35 + .2 * math.sin(t * 3)))


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    typed = g.at(0, .2, 1.8) if g.b == 0 else 1
    run = 3 * g.at(2, 0, .8) if g.b == 2 else None
    cd = sql_exec(g, 120, 250, ["SELECT name", "FROM   employees", "WHERE  bonus <> 200;"], a=g.on(0, 0, .3), fs=42, typed=typed,
                  run=run, done=[2] if g.b >= 3 else (), w=800)
    tb = emp(g, 1060, 280, a=g.on(0, .4), ra=lambda i: g.on(0, .6 + i * .2), hl=(1, 2, 3) if g.b == 1 else ())
    if g.b == 1:
        pill(g, 1380, tb.bottom + 60, "expected: 3 rows", YEL, g.on(1, .6), 32)
    if g.b >= 2:
        r = box(g, (120, 560, 920, 700), RED, g.on(2, .9), "1 row:  Rauf", "Sara and Leyla are missing!", 40, 30)
        g.glow(r, RED, g.only(2, 3, 1.0) * .5)
        for i in (1, 3):
            q = tb.row(i); pill(g, q[2] + 80, (q[1] + q[3]) / 2, "?", RED, g.on(2, 1.4 + .3 * (i == 3)), 34, fill=True)
    if g.b >= 3:
        for i in (1, 3):
            g.glow(tb.cell(i, 2), PURP, (.5 + .3 * math.sin(g.t * 4)) * g.on(3, .4))
        pill(g, 1380, tb.bottom + 60, "both bonuses are NULL", PURP, g.on(3, .6), 32, fill=True)


# ------------------------------------------------------------------ 2 what is NULL
def c_what(g):
    items = [("0", "zero", "a real number", GREEN), ("' '", "a space", "a real character", CYAN), ("NULL", "no value", "missing · unknown", PURP)]
    for k, (big, nm, sub, col) in enumerate(items):
        al = g.on(k, .2)
        x0 = 170 + k * 540; r = (x0, 250, x0 + 480, 560)
        if al <= 0: continue
        box(g, r, col, al, None, None)
        tx(g, x0 + 240, 360, big, S.XB(96) if k != 1 else S.MB(96), col, al, "mm")
        tx(g, x0 + 240, 470, nm, S.SB(38), WHITE, al, "mm")
        tx(g, x0 + 240, 520, sub, S.SN(30), SOFT, al, "mm")
        if k == 2 and g.b >= 2: g.glow(r, PURP, g.on(2, .5) * (.5 + .2 * math.sin(g.t * 4)))
    if g.b >= 3:
        term(g, "NULL", "a missing or unknown value — not zero, not a space", g.on(3, .2), y=640, col=PURP)


# ------------------------------------------------------------------ 3 closed box + three values
def c_box(g):
    qbox(g, (220, 260, 600, 600), g.on(0), "Sara's bonus", g.t)
    if g.b >= 1:
        arrow(g, (640, 430), (820, 430), WHITE, g.on(1, .2), g.at(1, .2, .7), 5, 18)
        chip(g, 960, 430, 260, 90, "= 200 ?", YEL, g.on(1, .5), 40)
        arrow(g, (1100, 430), (1240, 430), WHITE, g.on(1, 1.4), g.at(1, 1.4, 1.9), 5, 18)
        tx(g, 1500, 430, "I don't know", S.XB(56), PURP, g.on(1, 2.0), "mm")
    if 2 <= g.b <= 2:
        for k, v in enumerate(("TRUE", "FALSE", "UNKNOWN")):
            tv(g, 760 + k * 400, 690, v, g.on(2, .4 + k * .6), 48, fill=True)
    if g.b >= 3:
        ex = [("5 = 5", "TRUE"), ("5 = 6", "FALSE"), ("NULL = 5", "UNKNOWN"), ("NULL = NULL", "UNKNOWN")]
        for k, (e, v) in enumerate(ex):
            al = g.on(3, .3 + k * .9); x = 650 + (k % 2) * 620; y = 600 + (k // 2) * 120
            chip(g, x + 150, y, 300, 84, e, WHITE, al, 36)
            tv(g, x + 440, y, v, al, 32, fill=True)


# ------------------------------------------------------------------ 4 WHERE keeps only TRUE
RES = ["FALSE", "UNKNOWN", "TRUE", "UNKNOWN"]


def c_where(g):
    sc = None
    if g.b == 0: sc = 4 * g.at(0, .8, g.bl - .2)
    tb = table3d(g, 110, 300, ["name", "salary", "bonus"], [list(r) for r in EMP], [190, 170, 170], rh=72, a=g.on(0), fs=34, col=CYAN,
                 name="WHERE bonus <> 200", ccol=NUL(EMP), scan=sc)
    show = {0: g.b >= 1, 2: g.b >= 1, 1: g.b >= 2, 3: g.b >= 2}
    dl = {0: .6, 2: 2.6, 1: .6, 3: 1.2}
    for i in range(4):
        if not show[i]: continue
        q = tb.row(i); cy = (q[1] + q[3]) / 2
        bt = 1 if i in (0, 2) else 2
        tv(g, 790, cy, RES[i], g.on(bt, dl[i]), 30, fill=True)
    if g.b >= 3:
        a = g.on(3, .3)
        gx = 1010; g.d.rounded_rectangle((gx - 10, 290, gx + 10, 640), 8, fill=mix(YEL, a))
        tx(g, gx, 262, "WHERE", S.MB(32), YEL, a, "mm")
        for i in range(4):
            q = tb.row(i); cy = (q[1] + q[3]) / 2
            if RES[i] == "TRUE":
                flow(g, [(920, cy), (gx + 40, cy), (1300, cy)], GREEN, a=g.on(3, 1.2), n=4, speed=.9)
            else:
                xm = g.on(3, 1.2)
                if xm > 0: S.check(g, gx - 50, cy, False, xm, 22)
        r = box(g, (1330, 420, 1800, 560), GREEN, g.on(3, 1.8), "result: Rauf", "only TRUE gets through", 40, 28)
        g.glow(r, GREEN, g.only(3, 3, 2.0) * .5)
        pill(g, 1120, 760, "FALSE → out    UNKNOWN → out", RED, g.on(3, 2.6), 34)


# ------------------------------------------------------------------ 5 IS NULL
def c_isnull(g):
    blocks = [(["SELECT name FROM employees", "WHERE  bonus = NULL;"], "no rows selected", RED, 0),
              (["SELECT name FROM employees", "WHERE  bonus IS NULL;"], "Sara, Leyla", GREEN, 2),
              (["SELECT name FROM employees", "WHERE  bonus <> 200 OR bonus IS NULL;"], "Sara, Rauf, Leyla", GREEN, 3)]
    for k, (L, res, col, bt) in enumerate(blocks):
        if g.b < bt: continue
        y = 220 + k * 205; act = g.b == bt
        cd = sql_exec(g, 110, y, L, a=g.on(bt, 0), fs=36, typed=g.at(bt, .1, 1.3) if act else 1,
                      done=[1] if (not act or g.at(bt, 1.4, 1.5) > 0) and col == GREEN else (), w=1000)
        r = box(g, (1170, y + 10, 1810, y + 130), col, g.on(bt, 1.5), res, None, 38)
        if k == 0 and g.b >= 1:
            tx(g, 1490, y + 160, "no error — just nothing", S.SB(28), SOFT, g.on(1, .2), "mm")
        if act: g.glow(r, col, g.only(bt, bt, 1.7) * .5)


# ------------------------------------------------------------------ 6 AND / OR / NOT
LOGIC = [("TRUE  AND UNKNOWN", "UNKNOWN", 1), ("FALSE AND UNKNOWN", "FALSE", 1), ("TRUE  OR  UNKNOWN", "TRUE", 2),
         ("FALSE OR  UNKNOWN", "UNKNOWN", 2), ("NOT UNKNOWN", "UNKNOWN", 3)]


def c_logic(g):
    if g.b == 0:
        qbox(g, (760, 260, 1160, 600), g.on(0, .2), "could be TRUE … or FALSE", g.t)
        return
    for k, (e, v, bt) in enumerate(LOGIC):
        if g.b < bt: continue
        al = g.on(bt, .3 + (k % 2) * 1.6) if bt < 3 else g.on(3, .3); y = 250 + k * 112
        chip(g, 700, y, 640, 90, e, WHITE, al, 38)
        arrow(g, (1040, y), (1180, y), OFFB, al, 1, 5, 16)
        r = tv(g, 1390, y, v, al, 38, fill=True)
        if g.b == bt and al > 0: g.glow((390, y - 46, 1590, y + 46), TV[v], g.only(bt, bt, (.3 + (k % 2) * 1.6)) * .25)
    if g.b >= 1:
        tx(g, 1700, 250 + 56, "can the ? change it?", S.SB(30), PURP, g.on(1, .1), "mm")


# ------------------------------------------------------------------ 7 NOT IN trap
def c_notin(g):
    L = ["SELECT name FROM customers", "WHERE  id NOT IN (SELECT customer_id FROM orders);"]
    if g.b <= 3:
        sql_exec(g, 160, 210, L, a=g.on(0), fs=36, typed=g.at(0, .2, 1.8) if g.b == 0 else 1, w=1600)
    if 1 <= g.b <= 3:
        tx(g, 160, 410, "subquery returns:", S.SB(32), SOFT, g.on(1, .1), "lm")
        for k, v in enumerate(("1", "2", "NULL")):
            chip(g, 560 + k * 170, 410, 140, 74, v, PURP if v == "NULL" else CYAN, g.on(1, .4 + k * .5), 34)
        tx(g, 1080, 410, "(an order with no customer)", S.SN(28), PURP, g.on(1, 1.8), "lm")
    if 2 <= g.b <= 3:
        parts = [("3 <> 1", "TRUE"), ("AND  3 <> 2", "TRUE"), ("AND  3 <> NULL", "UNKNOWN")]
        tx(g, 160, 530, "customer 3:", S.SB(32), SOFT, g.on(2, .1), "lm")
        for k, (e, v) in enumerate(parts):
            x = 420 + k * 460; al = g.on(2, .5 + k * 1.0)
            chip(g, x + 170, 530, 330, 80, e, WHITE, al, 34)
            tv(g, x + 170, 620, v, al, 30, fill=True)
    if g.b == 3:
        r = box(g, (520, 690, 1400, 800), RED, g.on(3, .6), "= UNKNOWN  →  no rows at all", None, 40)
        g.glow(r, RED, g.only(3, 3, .8) * .5)
    if g.b >= 4:
        tx(g, 960, 230, "two safe ways", S.SB(40), GREEN, g.on(4, .1), "mm")
        sql_exec(g, 110, 300, ["SELECT name FROM customers c", "WHERE NOT EXISTS (", "  SELECT 1 FROM orders o", "  WHERE  o.customer_id = c.id);"],
                 a=g.on(4, .3), fs=32, done=[3], w=830)
        sql_exec(g, 980, 300, ["SELECT name FROM customers", "WHERE id NOT IN (", "  SELECT customer_id FROM orders", "  WHERE  customer_id IS NOT NULL);"],
                 a=g.on(4, 1.6), fs=32, done=[3], w=830)


# ------------------------------------------------------------------ 8 math + NVL / COALESCE
TOT1 = ["1200", "NULL", "900", "NULL"]; TOT2 = ["1200", "1200", "900", "1100"]


def c_math(g):
    fixed = g.b >= 2
    col4 = ("salary + bonus" if not fixed else "+ NVL(bonus, 0)", TOT2 if fixed else TOT1, 300)
    tb = emp(g, 110, 280, a=g.on(0), extra=col4, cw=(180, 170, 170), name="employees", fs=34,
             lift=(lambda i: g.at(2, .6 + i * .2, 1.0 + i * .2) if g.b == 2 and i in (1, 3) else 0.0))
    if g.b == 0:
        g.glow(tb.cell(0, 3), GREEN, g.on(0, .8) * .6)
    if g.b == 1:
        for i in (1, 3): g.glow(tb.cell(i, 3), PURP, g.on(1, .4 + .4 * (i == 3)) * .7)
        box(g, (1060, 300, 1810, 460), PURP, g.on(1, .9), "1200 + NULL = NULL", "any math with NULL gives NULL", 44, 30)
    if g.b >= 2:
        sql_exec(g, 1060, 300, ["SELECT salary + NVL(bonus, 0)", "FROM   employees;"], a=g.on(2, .1), fs=34, done=[1], w=760)
        tx(g, 1440, 480, "NVL(x, 0): if x is NULL → use 0", S.SB(30), GREEN, g.on(2, .9), "mm")
    if g.b >= 3:
        sql_exec(g, 1060, 540, ["COALESCE(bonus, 0)"], a=g.on(3, .2), fs=34, w=760)
        term(g, "COALESCE", "returns the first value that is NOT NULL (standard SQL)", g.on(3, .9), y=700, col=GREEN)


# ------------------------------------------------------------------ 9 aggregates
AGG = [("COUNT(*)", "4", "counts rows", 0), ("COUNT(bonus)", "2", "only known bonuses", 1), ("AVG(bonus)", "100", "(200 + 0) / 2", 2),
       ("AVG(NVL(bonus, 0))", "50", "(200 + 0 + 0 + 0) / 4", 3)]


def c_agg(g):
    tb = table3d(g, 110, 280, ["name", "bonus"], [(r[0], r[2]) for r in EMP], [200, 180], rh=72, a=g.on(0), fs=34, col=CYAN,
                 name="employees", ccol=NUL([(r[0], r[2]) for r in EMP]), dim=(1, 3) if g.b in (1, 2) else ())
    for k, (f, v, sub, bt) in enumerate(AGG):
        if g.b < bt: continue
        al = g.on(bt, .2); y = 260 + k * 140
        chip(g, 870, y + 50, 440, 86, f, YEL, al, 34)
        tx(g, 1130, y + 50, "=", S.XB(44), WHITE, al, "mm")
        r = (1180, y + 8, 1340, y + 92)
        g.d.rounded_rectangle(r, 18, fill=mix(CARD, al), outline=mix(GREEN if k != 2 else ORANGE, al), width=3)
        tx(g, 1260, y + 50, v, S.XB(44), GREEN if k != 2 else ORANGE, al, "mm")
        tx(g, 1380, y + 50, sub, S.SN(30), SOFT, al, "lm")
        if g.b == bt: g.glow(r, GREEN, g.only(bt, bt, .4) * .5)
    if g.b >= 3:
        pill(g, 1100, 830, "same data, different answer — decide what NULL means", ORANGE, g.on(3, 1.2), 30)


# ------------------------------------------------------------------ 10 Oracle: '' is NULL
def c_empty(g):
    if g.b <= 1:
        chip(g, 560, 330, 280, 120, "''", ORANGE, g.on(0, .2), 70)
        tx(g, 760, 330, "=", S.XB(80), WHITE, g.on(0, .8), "mm")
        chip(g, 990, 330, 320, 120, "NULL", PURP, g.on(0, 1.0), 64)
        tx(g, 1220, 330, "in Oracle", S.SB(40), ORANGE, g.on(0, 1.4), "lm")
    if g.b == 1:
        sql_exec(g, 300, 480, ["SELECT name FROM employees", "WHERE  name = '';"], a=g.on(1, .2), fs=36, w=900)
        box(g, (1260, 490, 1760, 610), RED, g.on(1, 1.2), "no rows — ever", "use IS NULL", 38, 28)
    if g.b >= 2:
        chip(g, 560, 250, 700, 80, "name VARCHAR2(30) NOT NULL", CYAN, g.on(2, .1), 32)
        sql_exec(g, 210, 330, ["INSERT INTO employees (name, salary)", "VALUES ('', 1000);"], a=g.on(2, .4), fs=36, typed=g.at(2, .5, 1.8), w=1000)
        r = box(g, (210, 510, 1710, 630), RED, g.on(2, 2.0), "ORA-01400: cannot insert NULL into (\"APP\".\"EMPLOYEES\".\"NAME\")", None, 34, fill=(40, 16, 26))
        g.glow(r, RED, g.only(2, 2, 2.2) * .5)
    if g.b >= 3:
        pill(g, 960, 720, "other databases: '' is a real value   ·   Oracle: '' is NULL", ORANGE, g.on(3, .3), 32, fill=True)


# ------------------------------------------------------------------ 11 sorting
COLS = [("ORDER BY bonus", ["0", "200", "NULL", "NULL"], 0), ("ORDER BY bonus DESC", ["NULL", "NULL", "200", "0"], 1),
        ("... DESC NULLS LAST", ["200", "0", "NULL", "NULL"], 2)]


def c_sort(g):
    for k, (h, vals, bt) in enumerate(COLS):
        if g.b < bt: continue
        cx = 380 + k * 580; a = g.on(bt, .1)
        chip(g, cx, 270, 500, 84, h, YEL if k < 2 else GREEN, a, 32)
        for j, v in enumerate(vals):
            al = g.on(bt, .5 + j * .3)
            chip(g, cx, 380 + j * 100, 260, 80, v, PURP if v == "NULL" else WHITE, al, 36)
        lab = ["NULLs last", "NULLs first", "you decide"][k]
        pill(g, cx, 800, lab, [PURP, PURP, GREEN][k], g.on(bt, 1.8), 30, fill=k == 2)


# ------------------------------------------------------------------ 12 recap
WORDS = [("NULL", "unknown — not 0, not a space"), ("= NULL", "never TRUE → use IS NULL"), ("WHERE", "keeps only TRUE rows"),
         ("NOT IN", "one NULL → no rows · NOT EXISTS"), ("math", "x + NULL = NULL → NVL / COALESCE"), ("COUNT, AVG", "skip NULLs"),
         ("'' in Oracle", "is NULL → ORA-01400"), ("ORDER BY", "NULLS FIRST / NULLS LAST")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, 1.0), (0, 3.2), (0, 5.4), (1, .3), (1, 2.8), (2, .2), (2, 1.6), (2, 3.6)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0); col = [PURP, RED, YEL, ORANGE, GREEN, CYAN, ORANGE, YEL][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "CASE: if / else inside SQL", S.XB(70), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "Which NULL rule surprised you? Tell me in the comments.", S.SN(38), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("Where did the rows go?", WHITE, c_hook, [
        "You want everyone whose bonus is *not* two hundred. A simple query.",
        "Look at the table. That should be *three* people: Sara, Rauf, and Leyla.",
        "But Oracle returns *one* row. Just Rauf. No error. Sara and Leyla are simply *gone*.",
        "What do they have in common? Their bonus is *NULL*. And NULL follows its own rules. Today we learn them, from zero."],
     [(0, .2, "data", dict(dur=1.5, amp=.15, rate=20)), (1, .6, "click", dict(tone=1.1)), (2, 0, "click", dict(tone=1.0)),
      (2, .9, "error", dict(amp=.3)), (3, .4, "sub_hit", dict(amp=.4))]),
    ("What is NULL?", PURP, c_what, [
        "First: what *is* NULL? Zero is a real value. The bonus is zero, and we know it.",
        "A space is also a real value. It's one character.",
        "*NULL* means there is *no value at all*. The bonus is missing, or unknown.",
        "So NULL is not zero, and not a space. It's a *hole* in the data."],
     [(0, .2, "click", dict(tone=1.0)), (1, .2, "click", dict(tone=1.15)), (2, .2, "impact", dict(amp=.35)), (3, .2, "whoosh", dict(amp=.3))]),
    ("A closed box", ORANGE, c_box, [
        "Think of a *closed box*. Inside is Sara's bonus, but nobody can see it.",
        "Is it equal to two hundred? Maybe. Maybe not. The only honest answer is: *I don't know*.",
        "So SQL doesn't have two answers. It has *three*: true, false, and *unknown*.",
        "Five equals five is true. Five equals six is false. But NULL compared with anything, even with *another* NULL, is *unknown*.",
        "This is called *three valued logic*. Every surprise in this video comes from it."],
     [(0, .1, "whoosh", dict(amp=.3)), (1, .5, "click", dict(tone=1.2)), (1, 2.0, "sub_hit", dict(amp=.35)),
      (2, .4, "click", dict(tone=1.0)), (2, 1.0, "click", dict(tone=1.1)), (2, 1.6, "click", dict(tone=1.2)), (3, .3, "data", dict(dur=3.2, amp=.15)),
      (4, .2, "success", dict(amp=.3))]),
    ("WHERE keeps only TRUE", YEL, c_where, [
        "Now the *WHERE* clause. Oracle checks the condition for *every row*, one by one.",
        "Ali: two hundred is not different from two hundred. *False*. Rauf: zero is different from two hundred. *True*.",
        "Sara and Leyla: NULL compared with two hundred. *Unknown*.",
        "And here's the rule: WHERE keeps only the rows that are *true*. False and unknown are both thrown away. That's why only Rauf came back."],
     [(0, .8, "sweep", dict(amp=.25)), (1, .6, "click", dict(tone=.9)), (1, 2.6, "success", dict(amp=.25)), (2, .6, "click", dict(tone=1.2)),
      (2, 1.2, "click", dict(tone=1.25)), (3, .3, "impact", dict(amp=.3)), (3, 1.2, "data", dict(dur=1.0, amp=.2)), (3, 1.8, "success", dict(amp=.3))]),
    ("IS NULL: the right test", GREEN, c_isnull, [
        "So how do we find the missing bonuses? Many beginners write: bonus *equals* NULL.",
        "No error. Just *no rows*. Because NULL equals NULL is unknown, and unknown never passes.",
        "The right way is *IS NULL*. It's a special test that only answers true or false. Now we get Sara and Leyla.",
        "And to fix our first query, we add: *or bonus is null*. Now all three people come back."],
     [(0, .1, "data", dict(dur=1.2, amp=.15, rate=20)), (0, 1.5, "error", dict(amp=.25)), (2, .1, "data", dict(dur=1.2, amp=.15, rate=20)),
      (2, 1.5, "success", dict(amp=.3)), (3, .1, "data", dict(dur=1.2, amp=.15, rate=20)), (3, 1.5, "success", dict(amp=.35))]),
    ("AND, OR, NOT with unknown", CYAN, c_logic, [
        "What happens when unknown meets *and*, *or*, and *not*? Here's a simple trick: imagine the question mark could be *either* true or false.",
        "True *and* unknown: if the unknown is false, the answer changes. So it stays *unknown*. But false and anything is always *false*.",
        "With *or* it's the other way around. True or anything is always *true*. False or unknown stays *unknown*.",
        "And *not* unknown? Still unknown. Flipping a question mark gives you a question mark."],
     [(0, .2, "whoosh", dict(amp=.3)), (1, .3, "click", dict(tone=1.0)), (1, 1.9, "click", dict(tone=.9)), (2, .3, "click", dict(tone=1.2)),
      (2, 1.9, "click", dict(tone=1.0)), (3, .3, "sub_hit", dict(amp=.3))]),
    ("The NOT IN trap", RED, c_notin, [
        "Now the most famous NULL trap. We want all customers who have *no* orders.",
        "The subquery returns customer ids: one, two... and one order has *no customer*: its customer id is NULL.",
        "NOT IN means: not equal to one, *and* not equal to two, *and* not equal to NULL. For customer three: true, true, and *unknown*.",
        "True and unknown is unknown. So the row is dropped. And the same happens to every customer: *no rows at all*. No error, just an empty result.",
        "The fix: use *NOT EXISTS*, which handles NULL safely. Or remove the NULLs from the subquery with *IS NOT NULL*."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (1, .4, "click", dict(tone=1.0)), (1, .9, "click", dict(tone=1.1)),
      (1, 1.4, "sub_hit", dict(amp=.3)), (2, .5, "click", dict(tone=1.1)), (2, 1.5, "click", dict(tone=1.1)), (2, 2.5, "error", dict(amp=.25)),
      (3, .6, "impact", dict(amp=.35)), (4, .3, "whoosh", dict(amp=.3)), (4, 1.6, "success", dict(amp=.3))]),
    ("NULL in math: NVL and COALESCE", GREEN, c_math, [
        "NULL also spreads through math. Salary plus bonus: for Ali, that's one thousand two hundred.",
        "For Sara: one thousand two hundred plus *something unknown*. So the total is NULL too. Any math with NULL gives NULL.",
        "The fix is *NVL*. It replaces NULL with a value you choose. NVL of bonus, zero, turns the hole into a zero.",
        "*COALESCE* does the same job, and it's standard SQL: it returns the first value that is not NULL."],
     [(0, .8, "click", dict(tone=1.1)), (1, .4, "error", dict(amp=.25)), (2, .1, "whoosh", dict(amp=.3)), (2, .7, "riser", dict(dur=.8, amp=.2)),
      (2, 1.5, "success", dict(amp=.3)), (3, .9, "impact", dict(amp=.3))]),
    ("Aggregates skip NULLs", CYAN, c_agg, [
        "Aggregate functions simply *skip* NULLs. Count star counts rows: four.",
        "Count of bonus counts only the *known* bonuses: two.",
        "Average bonus: two hundred plus zero, divided by *two*, not by four. That's one hundred.",
        "If missing should mean zero, say it: the average of NVL bonus zero is *fifty*. Same data, different answer. You decide what NULL means."],
     [(0, .2, "click", dict(tone=1.0)), (1, .2, "click", dict(tone=1.1)), (2, .2, "click", dict(tone=1.2)), (3, .2, "click", dict(tone=1.3)),
      (3, 1.2, "impact", dict(amp=.3))]),
    ("Oracle only: empty string is NULL", ORANGE, c_empty, [
        "Now something special about Oracle. An *empty string*, two quotes with nothing inside, *is* NULL.",
        "So name equals empty string *never* finds anything. To find missing names, use IS NULL.",
        "And if a column is *NOT NULL*, inserting an empty string fails with {*ORA-01400*|O R A zero one four zero zero}: cannot insert NULL.",
        "In many other databases, an empty string is a real value. In Oracle, it's NULL. Remember this when you move data between systems."],
     [(0, .2, "click", dict(tone=1.0)), (0, 1.0, "sub_hit", dict(amp=.35)), (1, .2, "data", dict(dur=1.0, amp=.15)), (1, 1.2, "error", dict(amp=.25)),
      (2, .5, "data", dict(dur=1.3, amp=.15, rate=20)), (2, 2.0, "error", dict(amp=.35)), (3, .3, "whoosh", dict(amp=.3))]),
    ("Sorting: NULLS FIRST or LAST", YEL, c_sort, [
        "Last rule: sorting. Order by bonus, ascending: zero, two hundred, and the NULLs come *last*.",
        "Sort descending, and it flips: the NULLs come *first*. Oracle sorts NULL as if it were the *biggest* value.",
        "Want them at the end anyway? Just say so: *NULLS LAST*. Or NULLS FIRST, if you want them on top."],
     [(0, .5, "data", dict(dur=1.2, amp=.15)), (1, .5, "data", dict(dur=1.2, amp=.15)), (2, .5, "data", dict(dur=1.2, amp=.15)),
      (2, 1.8, "success", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. NULL means unknown. Comparing with NULL gives unknown, so use IS NULL. And WHERE keeps only true rows.",
        "One NULL in a NOT IN list returns nothing. Math with NULL gives NULL, so use NVL or COALESCE.",
        "Aggregates skip NULLs. In Oracle, an empty string is NULL. And you choose where NULLs go when sorting.",
        "Next video: *CASE*, if and else inside SQL. If this helped, subscribe, and tell me in the comments: which NULL rule surprised you the most?"],
     [(0, 1.0, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .2, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL4"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long4_null_logic.mp4", mode, seed=4)
