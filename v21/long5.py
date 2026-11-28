"""Long video 5 (16:9): CASE from zero — simple vs searched CASE, first TRUE wins, missing ELSE, CASE + NULL, DECODE,
ORA-00932 (mixed types), CASE in aggregates / ORDER BY, PL/SQL CASE statement + ORA-06592. v2.1 engine, beginner-first.
python3 v21/long5.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

ORD = [("101", "N", "50"), ("102", "S", "320"), ("103", "D", "1200"), ("104", "C", "80")]
NAMES = {"N": "New", "S": "Shipped", "D": "Delivered", "C": "Cancelled"}
SIZE = {"50": "small", "320": "medium", "1200": "big", "80": "small"}
EMPB = [("Ali", "200"), ("Sara", "NULL"), ("Rauf", "0"), ("Leyla", "NULL")]
NUL = lambda rows: (lambda i, c: PURP if str(rows[i][c]) == "NULL" else None)


def orders(g, x, y, a=1.0, ra=None, hl=(), dim=(), extra=None, cw=(140, 150, 170), fs=34, rh=70, name="orders", ecol=None, lift=None):
    head = ["id", "status", "amount"]; rows = [list(r) for r in ORD]; cws = list(cw)
    for ex in (extra or []):
        head.append(ex[0]); cws.append(ex[2])
        for i, r in enumerate(rows): r.append(ex[1][i])
    cc = lambda i, c: (PURP if rows[i][c] == "NULL" else (ecol(i, c) if ecol and c >= 3 else None))
    return table3d(g, x, y, head, rows, cws, rh=rh, a=a, fs=fs, col=CYAN, ra=ra, hl=hl, dim=dim, name=name, ccol=cc, lift=lift)


def ok(g, cx, cy, good, a, r=24):
    S.check(g, cx, cy, good, a, r)


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    tb = orders(g, 110, 300, a=g.on(0), ra=lambda i: g.on(0, .3 + i * .2))
    if g.b == 0:
        for i in range(4):
            q = tb.cell(i, 1); g.glow(q, YEL, g.on(0, 1.4 + i * .3) * (.45 + .2 * math.sin(g.t * 4)))
        pill(g, 400, tb.bottom + 70, "N? S? D? C?", YEL, g.on(0, 2.4), 36)
    if g.b >= 1:
        arrow(g, (680, 470), (860, 470), WHITE, g.on(1, .2), g.at(1, .2, .7), 5, 18)
        table3d(g, 900, 300, ["id", "status_name", "size"], [(r[0], NAMES[r[1]], SIZE[r[2]]) for r in ORD], [130, 300, 200], rh=70,
                a=g.on(1, .6), fs=34, col=GREEN, ra=lambda i: g.on(1, .9 + i * .25), name="what the manager wants")
    if g.b >= 2:
        r = (720, 680, 1200, 820)
        box(g, r, YEL, g.on(2, .4), None, None)
        tx(g, 960, 750, "CASE", S.XB(84), YEL, g.on(2, .5), "mm")
        g.glow(r, YEL, g.on(2, .7) * (.45 + .2 * math.sin(g.t * 4)))
        tx(g, 1260, 750, "= if / else in SQL", S.SB(38), WHITE, g.on(2, 1.0), "lm")


# ------------------------------------------------------------------ 2 sorting desk
RULES = [("amount ≥ 1000", "BIG", RED), ("amount ≥ 100", "MEDIUM", ORANGE), ("else", "SMALL", GREEN)]


def c_desk(g):
    for k, (cond, out, col) in enumerate(RULES):
        al = g.on(0, .5 + k * .4); y = 270 + k * 170
        lit = (g.b == 1 and k == 1) or (g.b == 2 and k == 1) or (g.b == 3 and k == 2)
        r = box(g, (720, y, 1260, y + 130), col if lit else PURP, al, ("WHEN " if k < 2 else "") + cond, "→ " + out, 36, 30)
        if lit: g.glow(r, col, .55)
        bx = (1420, y + 10, 1760, y + 120)
        g.d.rounded_rectangle(bx, 20, fill=mix(CARD, al), outline=mix(col, al * .8), width=3)
        tx(g, 1590, y + 65, out + " box", S.SB(32), col, al, "mm")
        arrow(g, (1270, y + 65), (1410, y + 65), OFFB, al * .6, 1, 3, 12)
    tx(g, 990, 230, "top → bottom", S.SB(30), SOFT, g.on(0, 1.8), "mm")
    # the order card travelling down the desk
    if g.b >= 1:
        p1 = g.at(1, .8, 1.6); p2 = g.at(1, 2.6, 3.4)
        y = 335 + 170 * p2 if g.b == 1 else 505
        x = 420
        if g.b >= 2:
            f = g.at(2, .6, 1.6) if g.b == 2 else 1; x = 420 + (1590 - 420) * E.ep(f, 0, 1, "in_out_cubic"); y = 505
        if g.b < 3 or True:
            chip(g, x, y, 300, 100, "order 102 · 320", CYAN, g.on(1, .2), 32)
        if g.b == 1:
            ok(g, 690, 335, False, g.on(1, 1.6), 22)
            ok(g, 690, 505, True, g.on(1, 3.4), 22)
    if g.b >= 2:
        pill(g, 990, 820, "first YES wins — the worker stops checking", ORANGE, g.on(2, 1.8), 32)
    if g.b >= 3:
        chip(g, 420, 675, 300, 100, "order 101 · 50", CYAN, g.on(3, .2), 32)
        ok(g, 690, 675, True, g.on(3, 1.0), 22)


# ------------------------------------------------------------------ 3 simple CASE
SIMPLE = ["SELECT id,", "       CASE status", "         WHEN 'N' THEN 'New'", "         WHEN 'S' THEN 'Shipped'",
          "         WHEN 'D' THEN 'Delivered'", "         ELSE 'Cancelled'", "       END AS status_name", "FROM   orders;"]


def c_simple(g):
    cd = sql_exec(g, 90, 220, SIMPLE, a=g.on(0), fs=32, typed=g.at(0, .1, 1.4) if g.b == 0 else 1, w=820)
    hl = {0: [1], 1: [2, 3, 4], 2: [5, 6]}.get(g.b, [])
    for k, li in enumerate(hl):
        g.glow(cd.line(li), YEL, g.on(g.b, .3 + k * .9) * .55)
    rows = [(r[0], r[1], NAMES[r[1]] if g.b >= 3 else "") for r in ORD]
    tb = table3d(g, 1000, 260, ["id", "status", "status_name"], rows, [130, 150, 300], rh=72, a=g.on(0, .6), fs=34, col=CYAN,
                 name="result", ra=lambda i: g.on(0, .8 + i * .15),
                 lift=(lambda i: g.at(3, .3 + i * .4, .7 + i * .4)) if g.b == 3 else None)
    if g.b >= 3:
        g.glow(tb.col(2), GREEN, g.on(3, .3) * .5)
        pill(g, 1290, tb.bottom + 70, "a brand-new column", GREEN, g.on(3, 2.0), 32, fill=True)
    if g.b == 0:
        pill(g, 1290, 700, "CASE  column  WHEN value THEN result", YEL, g.on(0, 1.8), 30)


# ------------------------------------------------------------------ 4 searched CASE
SEARCHED = ["SELECT id, amount,", "       CASE", "         WHEN amount >= 1000 THEN 'big'", "         WHEN amount >= 100  THEN 'medium'",
            "         ELSE 'small'", "       END AS size_label", "FROM   orders;"]


def c_searched(g):
    cd = sql_exec(g, 90, 220, SEARCHED, a=g.on(0), fs=32, typed=g.at(0, .1, 1.4) if g.b == 0 else 1, w=860)
    if g.b == 0:
        g.glow(cd.line(1), YEL, g.on(0, 1.6) * .55)
        for li in (2, 3): g.glow(cd.line(li), CYAN, g.on(0, 2.4) * .45)
    if g.b == 1:
        for k, s in enumerate((">  <  >=", "AND · OR", "IS NULL", "BETWEEN · LIKE")):
            chip(g, 1180 + (k % 2) * 330, 320 + (k // 2) * 120, 300, 86, s, CYAN, g.on(1, .3 + k * .5), 32)
    if g.b >= 2:
        rows = [(r[0], r[2], SIZE[r[2]]) for r in ORD]
        szc = {"big": RED, "medium": ORANGE, "small": GREEN}
        table3d(g, 1020, 260, ["id", "amount", "size_label"], rows, [130, 170, 260], rh=72, a=g.on(2, .1), fs=34, col=CYAN, name="result",
                ra=lambda i: g.on(2, .3 + i * .5), ccol=lambda i, c: szc[rows[i][2]] if c == 2 else None)
    if g.b >= 3:
        r = box(g, (1000, 650, 1820, 800), YEL, g.on(3, .3), "simple: one value, equality", "searched: any condition → use it when in doubt", 34, 28)


# ------------------------------------------------------------------ 5 first TRUE wins
def c_order(g):
    bad = ["CASE", "  WHEN amount >= 100  THEN 'medium'", "  WHEN amount >= 1000 THEN 'big'", "  ELSE 'small'", "END"]
    good = ["CASE", "  WHEN amount >= 1000 THEN 'big'", "  WHEN amount >= 100  THEN 'medium'", "  ELSE 'small'", "END"]
    cb = sql_exec(g, 90, 230, bad, a=g.on(0), fs=32, typed=g.at(0, .3, 1.6) if g.b == 0 else 1, w=820)
    tx(g, 500, 205, "rules swapped", S.SB(30), RED, g.on(0, .2), "mm")
    if g.b >= 1:
        chip(g, 300, cb.bottom + 70, 340, 90, "order 103 · 1200", CYAN, g.on(1, .2), 32)
        g.glow(cb.line(1), RED, g.on(1, 1.0) * .6)
        ok(g, 870, (cb.line(1)[1] + cb.line(1)[3]) / 2, True, g.on(1, 1.4), 22)
        r = box(g, (520, cb.bottom + 25, 900, cb.bottom + 115), RED, g.on(1, 2.0), "'medium'  ✗", None, 36)
        tx(g, 500, cb.bottom + 150, "the 'big' rule is never checked", S.SN(28), SOFT, g.on(1, 2.8), "mm")
    if g.b >= 2:
        cg = sql_exec(g, 1010, 230, good, a=g.on(2, .2), fs=32, w=820, done=[1])
        tx(g, 1420, 205, "most specific first", S.SB(30), GREEN, g.on(2, .3), "mm")
        g.glow(cg.line(1), GREEN, g.on(2, 1.0) * .6)
        box(g, (1240, cg.bottom + 25, 1620, cg.bottom + 115), GREEN, g.on(2, 1.4), "'big'  ✓", None, 36)
        pill(g, 960, 820, "Oracle stops at the FIRST true WHEN", YEL, g.on(2, 2.4), 34, fill=True)


# ------------------------------------------------------------------ 6 missing ELSE
NOELSE = ["SELECT id,", "       CASE status", "         WHEN 'N' THEN 'New'", "         WHEN 'S' THEN 'Shipped'",
          "         WHEN 'D' THEN 'Delivered'", "       END AS status_name", "FROM   orders;"]


def c_else(g):
    cd = sql_exec(g, 90, 230, NOELSE, a=g.on(0), fs=32, w=820)
    if g.b == 0:
        ph = cd.line(5); g.glow(ph, RED, g.on(0, .8) * .5)
        tx(g, 660, (ph[1] + ph[3]) / 2, "← where is the ELSE?", S.SB(30), RED, g.on(0, .8), "lm")
    rows = [(r[0], r[1], NAMES[r[1]] if r[1] != "C" else "NULL") for r in ORD]
    tb = table3d(g, 1020, 260, ["id", "status", "status_name"], rows, [130, 150, 300], rh=72, a=g.on(0, .4), fs=34, col=CYAN,
                 name="result", ccol=NUL(rows), hl=(3,) if g.b >= 1 else ())
    if g.b >= 1:
        g.glow(tb.cell(3, 2), PURP, g.on(1, .8) * (.5 + .2 * math.sin(g.t * 4)))
        pill(g, 1310, tb.bottom + 70, "no match + no ELSE → NULL", PURP, g.on(1, 1.4), 32, fill=True)
    if g.b >= 2:
        box(g, (1020, 750, 1820, 860), YEL, g.on(2, .4), "good habit: always write an ELSE", None, 34)


# ------------------------------------------------------------------ 7 CASE and NULL
def c_null(g):
    tb = table3d(g, 90, 260, ["name", "bonus"], EMPB, [190, 170], rh=72, a=g.on(0), fs=34, col=CYAN, name="employees", ccol=NUL(EMPB))
    if g.b >= 1:
        bad = ["CASE bonus", "  WHEN NULL THEN 'no bonus'", "  ELSE 'has bonus'", "END"]
        cd = sql_exec(g, 560, 230 if g.b < 3 else 230, bad, a=g.on(1, .1), fs=32, w=700)
        lab = ["has bonus"] * 4
        x0 = 1330
        for i in range(4):
            q = tb.row(i); cy = (q[1] + q[3]) / 2
            wrong = EMPB[i][1] == "NULL"
            if g.b < 3:
                chip(g, x0 + 200, cy, 360, 64, "'has bonus'", RED if wrong else WHITE, g.on(1, 1.4 + i * .2), 30)
                if wrong: ok(g, x0 + 420, cy, False, g.on(1, 2.4), 20)
        if g.b == 2:
            g.glow(cd.line(1), RED, g.on(2, .3) * .6)
            box(g, (560, 560, 1260, 700), PURP, g.on(2, .6), "bonus = NULL  →  UNKNOWN", "never TRUE, so ELSE wins", 36, 28)
    if g.b >= 3:
        good = ["CASE", "  WHEN bonus IS NULL THEN 'no bonus'", "  ELSE 'has bonus'", "END"]
        sql_exec(g, 560, 520, good, a=g.on(3, .2), fs=32, w=840, done=[1])
        for i in range(4):
            q = tb.row(i); cy = (q[1] + q[3]) / 2
            v = "'no bonus'" if EMPB[i][1] == "NULL" else "'has bonus'"
            chip(g, 1640, cy, 340, 64, v, GREEN, g.on(3, 1.2 + i * .25), 30)


# ------------------------------------------------------------------ 8 DECODE
def c_decode(g):
    if g.b <= 1:
        cd = sql_exec(g, 110, 250, ["SELECT id,", "       DECODE(status, 'N', 'New',", "                      'S', 'Shipped',",
                                    "                      'D', 'Delivered',", "                      'Cancelled') AS status_name", "FROM   orders;"],
                      a=g.on(0, .1), fs=34, w=1100)
        tx(g, 1500, 300, "Oracle-only, older code", S.SB(32), ORANGE, g.on(0, 1.0), "mm")
    if g.b == 1:
        for k, (li, lab, col) in enumerate(((1, "value to check + pair", CYAN), (2, "search → result", CYAN), (3, "search → result", CYAN), (4, "default", GREEN))):
            r = cd.line(li); al = g.on(1, .3 + k * .7)
            g.glow(r, col, al * .45)
            tx(g, 1260, (r[1] + r[3]) / 2, "← " + lab, S.SB(28), col, al, "lm")
    if g.b >= 2:
        sql_exec(g, 110, 240, ["DECODE(bonus, NULL, 'no bonus', 'has bonus')"], a=g.on(2, .1), fs=36, w=1100, done=[0])
        box(g, (110, 400, 1210, 520), GREEN, g.on(2, .9), "DECODE: NULL matches NULL", "Sara and Leyla → 'no bonus'", 36, 28)
    if g.b >= 3:
        for k, (t1, c1) in enumerate((("DECODE: equality only · Oracle-only", ORANGE), ("CASE: any condition · standard SQL", GREEN))):
            chip(g, 660, 620 + k * 110, 1100, 90, t1, c1, g.on(3, .3 + k * .8), 34)


# ------------------------------------------------------------------ 9 one data type
def c_types(g):
    L = ["SELECT CASE", "         WHEN amount >= 1000 THEN 'big'", "         ELSE 0", "       END", "FROM   orders;"]
    cd = sql_exec(g, 110, 230, L, a=g.on(0), fs=34, typed=g.at(0, .2, 1.6) if g.b == 0 else 1, w=980,
                  run=3 * g.at(1, 0, .6) if g.b == 1 else None)
    if g.b == 0:
        g.glow(cd.line(1), CYAN, g.on(0, 1.8) * .5); g.glow(cd.line(2), ORANGE, g.on(0, 2.6) * .6)
        tx(g, 1260, (cd.line(1)[1] + cd.line(1)[3]) / 2, "← text", S.SB(32), CYAN, g.on(0, 1.8), "lm")
        tx(g, 1260, (cd.line(2)[1] + cd.line(2)[3]) / 2, "← number", S.SB(32), ORANGE, g.on(0, 2.6), "lm")
    if g.b >= 1:
        r = box(g, (110, cd.bottom + 30, 1500, cd.bottom + 140), RED, g.on(1, .8), "ORA-00932: inconsistent datatypes: expected CHAR got NUMBER", None, 34, fill=(40, 16, 26))
        g.glow(r, RED, g.only(1, 1, 1.0) * .5)
    if g.b >= 2:
        for k, (t1, sub) in enumerate((("ELSE 'small'", "all text"), ("ELSE TO_CHAR(amount)", "convert the number"))):
            chip(g, 420 + k * 760, 760, 620, 90, t1, GREEN, g.on(2, .4 + k * .9), 34)
            tx(g, 420 + k * 760, 830, sub, S.SN(28), SOFT, g.on(2, .6 + k * .9), "mm")


# ------------------------------------------------------------------ 10 CASE anywhere: aggregates + ORDER BY
def c_anywhere(g):
    if g.b <= 1:
        sql_exec(g, 90, 230, ["SELECT COUNT(CASE WHEN status = 'D' THEN 1 END)          AS delivered,",
                              "       SUM  (CASE WHEN status = 'C' THEN amount ELSE 0 END) AS lost",
                              "FROM   orders;"], a=g.on(0, .1), fs=30, w=1350, typed=g.at(0, .2, 1.8) if g.b == 0 else 1)
        chip(g, 1640, 280, 260, 80, "delivered = 1", GREEN, g.on(0, 2.2), 30)
        chip(g, 1640, 380, 260, 80, "lost = 80", ORANGE, g.on(0, 2.6), 30)
    if g.b == 1:
        for i, (idv, st, amt) in enumerate(ORD):
            v = "1" if st == "D" else "NULL"
            al = g.on(1, .3 + i * .35); y = 500 + i * 86
            chip(g, 330, y, 300, 70, f"{idv} · {st}", CYAN, al, 30)
            arrow(g, (500, y), (620, y), OFFB, al, 1, 3, 12)
            chip(g, 760, y, 220, 70, v, GREEN if v == "1" else PURP, al, 30)
        box(g, (960, 520, 1800, 680), YEL, g.on(1, 2.0), "no ELSE → NULL, and COUNT skips NULLs", "one pass over the table, many counters", 34, 28)
    if g.b >= 2:
        sql_exec(g, 90, 230, ["SELECT id, status FROM orders", "ORDER  BY CASE status WHEN 'N' THEN 1", "                     WHEN 'S' THEN 2",
                              "                     WHEN 'D' THEN 3", "                     ELSE 4 END;"], a=g.on(2, .1), fs=32, w=1000, done=[4])
        for i, (idv, st, amt) in enumerate(ORD):
            chip(g, 1480, 280 + i * 110, 420, 90, f"{idv} · {NAMES[st]}", [CYAN, YEL, GREEN, RED][i], g.on(2, 1.4 + i * .3), 32)
        tx(g, 1480, 740, "your own sort order", S.SB(32), GREEN, g.on(2, 2.8), "mm")


# ------------------------------------------------------------------ 11 PL/SQL CASE statement
PLSQL = ["DECLARE", "  v_status CHAR(1) := 'C';", "BEGIN", "  CASE v_status", "    WHEN 'N' THEN DBMS_OUTPUT.PUT_LINE('New');",
         "    WHEN 'S' THEN DBMS_OUTPUT.PUT_LINE('Shipped');", "  END CASE;", "END;"]


def c_plsql(g):
    L = PLSQL if g.b < 2 else PLSQL[:6] + ["    ELSE NULL;   -- do nothing"] + PLSQL[6:]
    cd = sql_exec(g, 90, 220, L, a=g.on(0), fs=30, w=1000, typed=g.at(0, .2, 1.8) if g.b == 0 else 1,
                  run=8 * g.at(1, 0, .8) if g.b == 1 else None)
    if g.b == 0:
        g.glow(cd.line(3), YEL, g.on(0, 2.0) * .5); g.glow(cd.line(6), YEL, g.on(0, 2.6) * .5)
        tx(g, 1150, (cd.line(6)[1] + cd.line(6)[3]) / 2, "← END CASE", S.SB(30), YEL, g.on(0, 2.6), "lm")
    if g.b >= 1:
        r = box(g, (1130, 240, 1830, 400), RED, g.on(1, 1.0), "ORA-06592", "CASE not found while executing CASE statement", 40, 26, fill=(40, 16, 26))
        g.glow(r, RED, g.only(1, 1, 1.2) * .5)
        box(g, (1130, 430, 1830, 540), PURP, g.on(1, 2.2), "SQL CASE expression → NULL", None, 32)
        box(g, (1130, 560, 1830, 670), RED, g.on(1, 2.6), "PL/SQL CASE statement → error", None, 32)
    if g.b >= 2:
        g.glow(cd.line(6), GREEN, g.on(2, .4) * .6)
        pill(g, 1480, 760, "fix: always add an ELSE", GREEN, g.on(2, 1.2), 34, fill=True)


# ------------------------------------------------------------------ 12 recap
WORDS = [("simple CASE", "CASE col WHEN value THEN …"), ("searched CASE", "WHEN any condition THEN …"), ("order", "first TRUE WHEN wins"),
         ("no ELSE", "SQL → NULL · PL/SQL → ORA-06592"), ("NULL", "WHEN NULL never matches → IS NULL"), ("DECODE", "Oracle-only · NULL = NULL"),
         ("types", "one data type → else ORA-00932"), ("anywhere", "SELECT · COUNT / SUM · ORDER BY")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, 1.0), (0, 2.6), (0, 4.4), (1, .3), (1, 2.4), (2, .2), (2, 1.8), (2, 3.6)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [YEL, CYAN, ORANGE, PURP, PURP, ORANGE, RED, GREEN][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "Window functions from zero", S.XB(70), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "Where do you use CASE at work? Tell me in the comments.", S.SN(38), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("Codes nobody understands", WHITE, c_hook, [
        "Here's an orders table. The status column is full of short codes: {N|en}, {S|ess}, {D|dee}, and {C|see}. What do they mean?",
        "Your manager wants a report with real words, like *Delivered*, and a label that says which orders are *big*.",
        "You need an *if, else* inside your query. In SQL, that's *CASE*. Let's learn it from zero."],
     [(0, .3, "click", dict(tone=1.0)), (0, 1.4, "data", dict(dur=1.2, amp=.15)), (1, .6, "whoosh", dict(amp=.3)),
      (2, .4, "impact", dict(amp=.35))]),
    ("A sorting desk", ORANGE, c_desk, [
        "Think of a sorting desk. Each order arrives, and a worker checks a list of rules, from *top to bottom*.",
        "Order one oh two, amount three hundred twenty. Rule one: at least a thousand? *No*. Rule two: at least one hundred? *Yes*.",
        "The first rule that says yes *wins*. The order goes into the medium box, and the worker stops checking.",
        "And if no rule matches, like an order of fifty, the *else* rule catches it. That's exactly how CASE works."],
     [(0, .5, "click", dict(tone=1.0)), (0, .9, "click", dict(tone=1.1)), (0, 1.3, "click", dict(tone=1.2)), (1, 1.6, "error", dict(amp=.2)),
      (1, 3.4, "success", dict(amp=.3)), (2, .6, "whoosh", dict(amp=.3)), (3, 1.0, "success", dict(amp=.3))]),
    ("Simple CASE", CYAN, c_simple, [
        "The first form is the *simple CASE*. You write CASE, then the column you want to check: status.",
        "Then one WHEN for each value. When {N|en}, then New. When {S|ess}, then Shipped. When {D|dee}, then Delivered.",
        "*ELSE* catches everything else. *END* closes the CASE, and AS gives the new column a name.",
        "Oracle runs it for *every row*, and you get a brand new column with real words."],
     [(0, .1, "data", dict(dur=1.3, amp=.15, rate=20)), (1, .3, "click", dict(tone=1.0)), (1, 1.2, "click", dict(tone=1.1)),
      (1, 2.1, "click", dict(tone=1.2)), (2, .3, "click", dict(tone=1.3)), (3, .3, "riser", dict(dur=1.2, amp=.2)), (3, 2.0, "success", dict(amp=.3))]),
    ("Searched CASE", GREEN, c_searched, [
        "The second form is the *searched CASE*. Nothing after the word CASE. Instead, every WHEN has its *own condition*.",
        "So you can use greater than, less than, AND, OR, even IS NULL. Anything that is true or false.",
        "Twelve hundred is *big*. Three hundred twenty is *medium*. Fifty and eighty are *small*.",
        "Simple CASE checks one value for equality. Searched CASE can check *anything*. When in doubt, use searched."],
     [(0, .1, "data", dict(dur=1.3, amp=.15, rate=20)), (1, .3, "click", dict(tone=1.0)), (1, .8, "click", dict(tone=1.1)),
      (1, 1.3, "click", dict(tone=1.2)), (1, 1.8, "click", dict(tone=1.3)), (2, .3, "data", dict(dur=1.8, amp=.18)), (3, .3, "impact", dict(amp=.3))]),
    ("First TRUE wins", RED, c_order, [
        "Now a classic beginner mistake. What if we swap the two rules, and check one hundred *first*?",
        "Order one oh three has twelve hundred. Is it at least one hundred? Yes. So it's labelled *medium*, and the big rule is never even checked.",
        "Oracle stops at the *first* true WHEN. So put the most specific rule first: big, then medium, then small."],
     [(0, .3, "data", dict(dur=1.2, amp=.15, rate=20)), (1, 1.0, "click", dict(tone=1.1)), (1, 2.0, "error", dict(amp=.3)),
      (2, .2, "whoosh", dict(amp=.3)), (2, 1.4, "success", dict(amp=.3))]),
    ("Forgot the ELSE?", PURP, c_else, [
        "What happens if you forget the {ELSE|else part}?",
        "Order one oh four has status {C|see}. No WHEN matches it, so CASE returns *NULL*. No error, just an empty value.",
        "Sometimes that's what you want. But usually it's a bug that hides quietly. Good habit: always write an *ELSE*."],
     [(0, .8, "click", dict(tone=.9)), (1, .8, "sub_hit", dict(amp=.35)), (2, .4, "success", dict(amp=.3))]),
    ("CASE and NULL", PURP, c_null, [
        "Remember NULL from the last video? Let's label who has no bonus.",
        "With a simple CASE: when NULL, then no bonus. But look: Sara and Leyla get *has bonus*. Why?",
        "Simple CASE compares with *equals*. And bonus equals NULL is *unknown*, never true. So the WHEN never matches, and ELSE wins.",
        "The fix: a searched CASE with *IS NULL*. Now Sara and Leyla are labelled correctly."],
     [(0, .2, "whoosh", dict(amp=.3)), (1, 1.4, "data", dict(dur=1.0, amp=.15)), (1, 2.4, "error", dict(amp=.3)),
      (2, .6, "sub_hit", dict(amp=.3)), (3, .2, "data", dict(dur=1.0, amp=.15)), (3, 1.2, "success", dict(amp=.35))]),
    ("DECODE: the old way", ORANGE, c_decode, [
        "In older Oracle code you'll often see *DECODE*. It's Oracle's own function, and it works like a simple CASE.",
        "First the value to check. Then pairs: search, result. Search, result. The last lonely value is the *default*.",
        "One big difference: DECODE treats two NULLs as *equal*. So DECODE bonus, NULL, no bonus, works where simple CASE failed.",
        "But DECODE only checks equality, and it exists only in Oracle. For new code, CASE is clearer, and it's standard SQL."],
     [(0, .1, "data", dict(dur=1.2, amp=.15)), (1, .3, "click", dict(tone=1.0)), (1, 1.0, "click", dict(tone=1.1)),
      (1, 1.7, "click", dict(tone=1.2)), (1, 2.4, "click", dict(tone=1.3)), (2, .9, "success", dict(amp=.3)), (3, .3, "click", dict(tone=1.0)),
      (3, 1.1, "impact", dict(amp=.3))]),
    ("One data type", RED, c_types, [
        "Every result of a CASE must have the *same data type*. Look at this one: THEN gives *text*, but ELSE gives a *number*.",
        "Oracle refuses with {*ORA-00932*|O R A zero zero nine three two}: inconsistent data types. Expected CHAR, got NUMBER.",
        "The fix: make every result the same type. Use text everywhere, or convert numbers with *TO_CHAR*."],
     [(0, .2, "data", dict(dur=1.4, amp=.15, rate=20)), (0, 2.6, "click", dict(tone=.9)), (1, 0, "click", dict(tone=1.0)),
      (1, .8, "error", dict(amp=.35)), (2, .4, "success", dict(amp=.3))]),
    ("CASE anywhere", CYAN, c_anywhere, [
        "CASE isn't only for SELECT columns. Put it inside an *aggregate*, and you can count by condition.",
        "Rows that don't match give NULL, and COUNT *skips* NULLs. One delivered order. And the cancelled money: eighty.",
        "In *ORDER BY*, CASE gives you a custom sort order: new first, then shipped, then delivered, then the rest."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (0, 2.2, "click", dict(tone=1.1)), (0, 2.6, "click", dict(tone=1.2)),
      (1, .3, "click", dict(tone=1.0)), (1, 2.0, "impact", dict(amp=.3)), (2, .1, "whoosh", dict(amp=.3)), (2, 1.4, "data", dict(dur=1.2, amp=.18))]),
    ("PL/SQL: the CASE statement", YEL, c_plsql, [
        "One more thing for PL/SQL. Inside a block there's also a CASE *statement*. It runs code, and it ends with *END CASE*.",
        "Here the status is {C|see}, and no WHEN matches. In SQL that would just give NULL. But this statement *fails*: {*ORA-06592*|O R A zero six five nine two}, CASE not found.",
        "Same fix as always: add an ELSE, even if it does nothing. ELSE NULL."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (1, 0, "click", dict(tone=1.0)), (1, 1.0, "error", dict(amp=.35)),
      (2, .4, "success", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. Simple CASE checks one value. Searched CASE checks any condition. And the first true WHEN wins.",
        "Without ELSE, SQL gives NULL, and PL/SQL raises an error. WHEN NULL never matches, so use IS NULL.",
        "DECODE is Oracle's older version. Keep one data type for all results. And CASE works in SELECT, in aggregates, and in ORDER BY.",
        "Next video: *window functions*, from zero. If this helped, subscribe, and tell me: where do you use CASE at work?"],
     [(0, 1.0, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .2, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL5"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long5_case.mp4", mode, seed=5)
