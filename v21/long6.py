"""Long video 6 (16:9): window functions from zero — OVER(), PARTITION BY, ROW_NUMBER / RANK / DENSE_RANK, top-N per group
(ORA-30483), order of execution, running totals, the RANGE-vs-ROWS default trap, LAG / LEAD. v2.1 engine, beginner-first.
python3 v21/long6.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

SALES = [("Ali", "North", "500"), ("Sara", "North", "900"), ("Rauf", "North", "900"), ("Leyla", "South", "700"), ("Nigar", "South", "300")]
REGC = {"North": CYAN, "South": ORANGE}
DAYS = [("Mon", "100"), ("Tue", "250"), ("Wed", "150"), ("Thu", "400")]


def sales(g, x, y, a=1.0, extra=None, ra=None, hl=(), dim=(), cw=(180, 170, 160), fs=34, rh=68, name="sales", ecol=None, lift=None, scan=None):
    head = ["seller", "region", "amount"]; rows = [list(r) for r in SALES]; cws = list(cw)
    for ex in (extra or []):
        head.append(ex[0]); cws.append(ex[2])
        for i, r in enumerate(rows): r.append(ex[1][i])
    def cc(i, c):
        if c == 1: return REGC[rows[i][1]]
        if c >= 3 and ecol: return ecol(i, c)
        if c >= 3 and rows[i][c] == "NULL": return PURP
        return None
    return table3d(g, x, y, head, rows, cws, rh=rh, a=a, fs=fs, col=CYAN, ra=ra, hl=hl, dim=dim, name=name, ccol=cc, lift=lift, scan=scan)


def ok(g, cx, cy, good, a, r=24):
    S.check(g, cx, cy, good, a, r)


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    tb = sales(g, 110, 280, a=g.on(0), ra=lambda i: g.on(0, .3 + i * .15))
    if g.b == 0:
        pill(g, 400, tb.bottom + 70, "best seller in each region?", YEL, g.on(0, 1.6), 34)
    if g.b >= 1:
        sql_exec(g, 760, 260, ["SELECT region, MAX(amount)", "FROM   sales", "GROUP  BY region;"], a=g.on(1, .1), fs=34, w=760,
                 typed=g.at(1, .2, 1.4) if g.b == 1 else 1)
        table3d(g, 840, 500, ["region", "MAX(amount)"], [("North", "900"), ("South", "700")], [200, 260], rh=68, a=g.on(1, 1.6), fs=34,
                col=PURP, name="GROUP BY result", ccol=lambda i, c: REGC[("North", "South")[i]] if c == 0 else None)
    if g.b >= 2:
        box(g, (1360, 500, 1820, 680), RED, g.on(2, .3), "who sold it?", "the names are gone", 38, 30)
    if g.b >= 3:
        r = (720, 740, 1820, 860)
        box(g, r, GREEN, g.on(3, .3), "keep every row  +  add a calculated column", None, 36)
        g.glow(r, GREEN, g.on(3, .6) * (.4 + .2 * math.sin(g.t * 4)))


# ------------------------------------------------------------------ 2 analogy: exam papers
def c_paper(g):
    # left: GROUP BY = papers collected, only the average on the board
    al = g.on(0, .2)
    tx(g, 480, 250, "GROUP BY", S.MB(40), PURP, al, "mm")
    for k in range(5):
        dy = 30 * g.at(0, 1.0, 2.0) * k
        r = (330 + k * 12 - 0, 320 + k * 10 - dy * 0 + 0, 630 + k * 12, 380 + k * 10)
        if g.b == 0:
            r = (330, 300 + k * 70 - k * 55 * g.at(0, 1.4, 2.4), 630, 356 + k * 70 - k * 55 * g.at(0, 1.4, 2.4))
        else:
            r = (330, 300 + k * 15, 630, 356 + k * 15)
        g.d.rounded_rectangle(r, 10, fill=mix(CARD, al), outline=mix(PURP, al * .7), width=2)
        tx(g, r[0] + 20, (r[1] + r[3]) / 2, SALES[k][0], S.SB(28), WHITE, al * (1 if g.b == 0 and g.at(0, 1.4, 2.4) < .5 else .25), "lm")
    box(g, (300, 560, 660, 680), PURP, g.on(0, 2.6), "class average: 660", "one row — the papers are gone", 34, 26)
    if g.b >= 1:
        a1 = g.on(1, .2)
        tx(g, 1360, 250, "window function", S.MB(40), GREEN, a1, "mm")
        for k, (n, reg, amt) in enumerate(SALES):
            y = 300 + k * 92; r = (1060, y, 1560, y + 76)
            g.d.rounded_rectangle(r, 12, fill=mix(CARD, a1), outline=mix(GREEN, a1 * .7), width=2)
            tx(g, 1080, y + 38, f"{n}  ·  {amt}", S.SB(30), WHITE, a1, "lm")
            note = g.on(1, 1.2 + k * .3)
            if note > 0:
                g.d.rounded_rectangle((1590, y + 8, 1790, y + 68), 10, fill=mix(YEL, note))
                tx(g, 1690, y + 38, ["avg 660", "avg 660", "avg 660", "avg 660", "avg 660"][k] if g.b == 1 else f"place {['4', '1', '1', '3', '5'][k]}",
                   S.SB(26), INK, note, "mm")
    if g.b >= 2:
        pill(g, 960, 820, "every paper stays  ·  a sticky note is added", GREEN, g.on(2, .6), 34, fill=True)


# ------------------------------------------------------------------ 3 OVER()
TOT = ["3300"] * 5; PCT = ["15%", "27%", "27%", "21%", "9%"]


def c_over(g):
    cd = sql_exec(g, 90, 230, ["SELECT seller, amount,", "       SUM(amount) OVER () AS total", "FROM   sales;"], a=g.on(0), fs=34, w=900,
                  typed=g.at(0, .2, 1.6) if g.b == 0 else 1)
    if g.b == 0:
        g.glow(cd.line(1), YEL, g.on(0, 1.8) * .6)
        tx(g, 1040, (cd.line(1)[1] + cd.line(1)[3]) / 2, "← the magic word: OVER", S.SB(32), YEL, g.on(0, 1.8), "lm")
    if g.b >= 1:
        ex = [("total", TOT, 160)] + ([("share", PCT, 150)] if g.b >= 3 else [])
        tb = sales(g, 110, 470, a=g.on(1, .1), extra=ex, cw=(170, 150, 150), fs=32, rh=62, name="result",
                   ecol=lambda i, c: YEL if c == 3 else GREEN, lift=(lambda i: g.at(1, .4 + i * .2, .8 + i * .2)) if g.b == 1 else None)
        if g.b == 2:
            g.glow(tb.col(3), YEL, g.on(2, .2) * .6)
            box(g, (1130, 470, 1820, 640), YEL, g.on(2, .5), "empty OVER () = the whole table", "3300 on every row — no row disappeared", 34, 26)
        if g.b >= 3:
            sql_exec(g, 1130, 480, ["ROUND(100 * amount /", "      SUM(amount) OVER ()) || '%'"], a=g.on(3, .2), fs=30, w=690, done=[1])
            tx(g, 1475, 660, "each row vs. the total", S.SB(30), GREEN, g.on(3, 1.0), "mm")


# ------------------------------------------------------------------ 4 PARTITION BY
RT = ["2300", "2300", "2300", "1000", "1000"]


def c_part(g):
    cd = sql_exec(g, 90, 230, ["SELECT seller, region, amount,", "       SUM(amount) OVER (PARTITION BY region) AS region_total", "FROM   sales;"],
                  a=g.on(0), fs=32, w=1200, typed=g.at(0, .2, 1.8) if g.b == 0 else 1)
    if g.b == 0:
        g.glow(cd.line(1), CYAN, g.on(0, 2.0) * .55)
    ex = [("region_total", RT if g.b >= 2 else [""] * 5, 230)]
    tb = sales(g, 110, 450, a=g.on(0, .4), extra=ex, cw=(170, 160, 150), fs=32, rh=62, name="result",
               ecol=lambda i, c: REGC[SALES[i][1]])
    if g.b >= 1:
        for (i0, i1, reg) in ((0, 2, "North"), (3, 4, "South")):
            r0, r1 = tb.row(i0), tb.row(i1)
            rr = (r0[0] - 14, r0[1] - 6, r1[2] + 14, r1[3] + 6)
            g.d.rounded_rectangle(rr, 16, outline=mix(REGC[reg], g.on(1, .4 + .6 * (reg == "South"))), width=4)
            tx(g, rr[2] + 30, (rr[1] + rr[3]) / 2, f"partition: {reg}", S.SB(32), REGC[reg], g.on(1, .4 + .6 * (reg == "South")), "lm")
    if g.b >= 2:
        g.glow(tb.col(3), YEL, g.only(2, 2, .3) * .5)
    if g.b >= 3:
        box(g, (1110, 650, 1820, 800), GREEN, g.on(3, .3), "like GROUP BY …", "… but every row stays", 36, 30)


# ------------------------------------------------------------------ 5 ROW_NUMBER + ties
RN = ["4", "1", "2", "3", "5"]


def c_rownum(g):
    cd = sql_exec(g, 90, 230, ["SELECT seller, amount,", "       ROW_NUMBER() OVER (ORDER BY amount DESC) AS rn", "FROM   sales;"], a=g.on(0), fs=32, w=1150,
                  typed=g.at(0, .2, 1.8) if g.b == 0 else 1)
    if g.b == 0:
        g.glow(cd.line(1), YEL, g.on(0, 2.0) * .55)
    order = [1, 2, 3, 0, 4]
    rows = [(SALES[i][0], SALES[i][2], RN[i] if g.b >= 1 else "") for i in order]
    tb = table3d(g, 110, 450, ["seller", "amount", "rn"], rows, [200, 170, 120], rh=64, a=g.on(0, .4), fs=32, col=CYAN, name="result",
                 ccol=lambda i, c: YEL if c == 2 else None, ra=lambda i: g.on(0, .6 + i * .12))
    if g.b >= 2:
        for i in (0, 1): g.glow(tb.row(i), RED, g.on(2, .3) * (.4 + .2 * math.sin(g.t * 4)))
        box(g, (760, 450, 1820, 590), RED, g.on(2, .6), "900 = 900: who is 1st?", "Oracle picks one — it can change between runs", 36, 28)
    if g.b >= 3:
        sql_exec(g, 760, 640, ["ROW_NUMBER() OVER (ORDER BY amount DESC, seller)"], a=g.on(3, .2), fs=30, w=1060, done=[0])
        tx(g, 1290, 800, "add a tie-breaker → always the same order", S.SB(30), GREEN, g.on(3, 1.0), "mm")


# ------------------------------------------------------------------ 6 RANK vs DENSE_RANK
def c_rank(g):
    order = [1, 2, 3, 0, 4]
    cols = [("ROW_NUMBER", ["1", "2", "3", "4", "5"], 0, YEL), ("RANK", ["1", "1", "3", "4", "5"], 1, ORANGE), ("DENSE_RANK", ["1", "1", "2", "3", "4"], 2, GREEN)]
    head = ["seller", "amount"]; cw = [180, 160]
    shown = [c for c in cols if g.b >= c[2]]
    for c in shown: head.append(c[0]); cw.append(240)
    rows = []
    for k, i in enumerate(order):
        rows.append([SALES[i][0], SALES[i][2]] + [c[1][k] for c in shown])
    tb = table3d(g, 110, 260, head, rows, cw, rh=72, a=g.on(0), fs=34, col=CYAN, name="ORDER BY amount DESC",
                 ccol=lambda i, c: shown[c - 2][3] if c >= 2 else None)
    if g.b == 0:
        tx(g, 1600, 330, "unique numbers", S.SB(32), YEL, g.on(0, .8), "mm")
    if g.b == 1:
        for i in (0, 1): g.glow(tb.cell(i, 3), ORANGE, g.on(1, .4) * .6)
        g.glow(tb.cell(2, 3), RED, g.on(1, 1.6) * .7)
        tx(g, 1610, 400, "ties share a place,", S.SB(32), ORANGE, g.on(1, .6), "mm")
        tx(g, 1610, 450, "then a GAP: no 2", S.SB(32), RED, g.on(1, 1.6), "mm")
    if g.b >= 2:
        g.glow(tb.cell(2, 4), GREEN, g.on(2, 1.0) * .7)
        tx(g, 1630, 500, "ties share, no gap", S.SB(30), GREEN, g.on(2, .8), "mm")
    if g.b >= 3:
        pill(g, 960, 760, "a race: two runners share gold → RANK gives the next one bronze, DENSE_RANK gives silver", YEL, g.on(3, .3), 30)


# ------------------------------------------------------------------ 7 top-N per group + ORA-30483
def c_topn(g):
    bad = ["SELECT seller, region, amount", "FROM   sales", "WHERE  RANK() OVER (PARTITION BY region", "                    ORDER BY amount DESC) = 1;"]
    if g.b <= 1:
        cd = sql_exec(g, 90, 230, bad, a=g.on(0), fs=32, w=1000, typed=g.at(0, .2, 2.0) if g.b == 0 else 1,
                      run=4 * g.at(1, 0, .6) if g.b == 1 else None)
        if g.b == 0:
            for li in (2, 3): g.glow(cd.line(li), YEL, g.on(0, 2.2) * .5)
            tx(g, 1160, 330, "best seller per region", S.SB(32), YEL, g.on(0, .6), "lm")
            tx(g, 1160, 380, "= rank 1 inside each region", S.SN(30), SOFT, g.on(0, 1.0), "lm")
        if g.b == 1:
            r = box(g, (90, 520, 1500, 640), RED, g.on(1, .8), "ORA-30483: window functions are not allowed here", None, 36, fill=(40, 16, 26))
            g.glow(r, RED, g.only(1, 1, 1.0) * .5)
            tx(g, 800, 690, "allowed only in the SELECT list (and ORDER BY)", S.SB(32), SOFT, g.on(1, 1.8), "mm")
    if g.b >= 2:
        good = ["SELECT seller, region, amount", "FROM  (SELECT s.*,", "              RANK() OVER (PARTITION BY region", "                           ORDER BY amount DESC) AS rk",
                "       FROM   sales s)", "WHERE  rk = 1;"]
        cd = sql_exec(g, 90, 220, good, a=g.on(2, .1), fs=30, w=1000, done=[5])
        for li in (1, 2, 3, 4): g.glow(cd.line(li), GREEN, g.on(2, 1.0) * .35)
        tx(g, 1120, 300, "1. compute the rank inside", S.SB(30), GREEN, g.on(2, 1.0), "lm")
        tx(g, 1120, 350, "2. filter it outside", S.SB(30), GREEN, g.on(2, 1.6), "lm")
    if g.b >= 3:
        rows = [("Sara", "North", "900"), ("Rauf", "North", "900"), ("Leyla", "South", "700")]
        table3d(g, 1120, 450, ["seller", "region", "amount"], rows, [170, 150, 150], rh=62, a=g.on(3, .2), fs=30, col=GREEN, name="result",
                ccol=lambda i, c: REGC[rows[i][1]] if c == 1 else None, ra=lambda i: g.on(3, .4 + i * .3))
        tx(g, 1350, 740, "RANK keeps both North winners", S.SB(30), ORANGE, g.on(3, 1.6), "mm")


# ------------------------------------------------------------------ 8 order of execution
STEPS = [("FROM", "read sales"), ("WHERE", "filter rows"), ("GROUP BY", "make groups"), ("HAVING", "filter groups"), ("SELECT", "window functions"), ("ORDER BY", "sort the result")]


def c_order(g):
    for k, (s, sub) in enumerate(STEPS):
        x0 = 90 + k * 295; al = g.on(0, .2 + k * .35)
        win = k == 4; wh = k == 1
        col = YEL if win and g.b >= 1 else (RED if wh and g.b >= 1 else CYAN)
        r = box(g, (x0, 330, x0 + 260, 480), col, al, s, sub, 36, 26)
        if k < 5: arrow(g, (x0 + 262, 405), (x0 + 292, 405), OFFB, al, 1, 4, 12)
        if g.b >= 1 and (win or wh): g.glow(r, col, g.on(1, .3 + .8 * win) * .55)
        tx(g, x0 + 130, 300, str(k + 1), S.XB(36), DIM, al, "mm")
    if g.b >= 1:
        tx(g, 90 + 295 + 130, 540, "WHERE runs here …", S.SB(32), RED, g.on(1, .3), "mm")
        tx(g, 90 + 4 * 295 + 130, 540, "… RANK is made here", S.SB(32), YEL, g.on(1, 1.1), "mm")
    if g.b >= 2:
        box(g, (360, 640, 1560, 780), GREEN, g.on(2, .3), "WHERE can't filter a value that doesn't exist yet", "so: compute in a subquery, filter outside", 36, 28)


# ------------------------------------------------------------------ 9 running total
RUN = ["100", "350", "500", "900"]


def c_running(g):
    cd = sql_exec(g, 90, 230, ["SELECT day, amount,", "       SUM(amount) OVER (ORDER BY day_no) AS running_total", "FROM   daily_sales;"], a=g.on(0), fs=32, w=1150,
                  typed=g.at(0, .2, 1.8) if g.b == 0 else 1)
    if g.b == 0:
        g.glow(cd.line(1), YEL, g.on(0, 2.0) * .55)
    rows = [(d, a, RUN[i] if g.b >= 1 else "") for i, (d, a) in enumerate(DAYS)]
    tb = table3d(g, 110, 450, ["day", "amount", "running_total"], rows, [140, 170, 260], rh=66, a=g.on(0, .4), fs=32, col=CYAN, name="result",
                 ccol=lambda i, c: GREEN if c == 2 else None, lift=(lambda i: g.at(1, .5 + i * .7, .9 + i * .7)) if g.b == 1 else None)
    if g.b >= 1:
        pmax = 900.0
        for i, (d, a) in enumerate(DAYS):
            al = g.on(1, .5 + i * .7) if g.b == 1 else 1
            x0 = 900 + i * 230; h = 270 * int(RUN[i]) / pmax
            g.d.rounded_rectangle((x0, 820 - h * al, x0 + 150, 820), 10, fill=mix(GREEN, al * .8))
            tx(g, x0 + 75, 820 - h * al - 26, RUN[i], S.MB(30), GREEN, al, "mm")
            tx(g, x0 + 75, 850, d, S.SB(28), SOFT, al, "mm")
    if g.b >= 2:
        pill(g, 1360, 440, "ORDER BY inside OVER = add up row by row", YEL, g.on(2, .3), 30)


# ------------------------------------------------------------------ 10 RANGE vs ROWS
TIE = [("Mon", "100"), ("Tue", "200"), ("Tue", "50"), ("Wed", "150")]
RANGE = ["100", "350", "350", "500"]; ROWS = ["100", "300", "350", "500"]


def c_range(g):
    cd = sql_exec(g, 90, 220, ["SUM(amount) OVER (ORDER BY day_no)"], a=g.on(0), fs=32, w=900)
    show_r = g.b >= 1; show_w = g.b >= 3
    head = ["day", "amount"] + (["default"] if show_r else []) + (["ROWS"] if show_w else [])
    cw = [140, 160] + ([200] if show_r else []) + ([200] if show_w else [])
    rows = [[d, a] + ([RANGE[i]] if show_r else []) + ([ROWS[i]] if show_w else []) for i, (d, a) in enumerate(TIE)]
    tb = table3d(g, 110, 380, head, rows, cw, rh=70, a=g.on(0, .3), fs=34, col=CYAN, name="two sales on Tuesday",
                 ccol=lambda i, c: (RED if (c == 2 and i in (1, 2)) else (ORANGE if c == 2 else GREEN)) if c >= 2 else None)
    if g.b == 0:
        for i in (1, 2): g.glow(tb.cell(i, 0), YEL, g.on(0, .9) * .6)
    if g.b in (1, 2):
        for i in (1, 2): g.glow(tb.cell(i, 2), RED, g.on(1, .6) * (.45 + .2 * math.sin(g.t * 4)))
        tx(g, 980, 470, "Tuesday already counts", S.SB(32), RED, g.on(1, .9), "lm")
        tx(g, 980, 520, "BOTH Tuesday rows", S.SB(32), RED, g.on(1, .9), "lm")
    if g.b == 2:
        box(g, (980, 600, 1820, 760), ORANGE, g.on(2, .3), "default = RANGE … CURRENT ROW", "rows with the same value are added together", 34, 26)
    if g.b >= 3:
        sql_exec(g, 1050, 380, ["SUM(amount) OVER (", "  ORDER BY day_no, id", "  ROWS BETWEEN UNBOUNDED PRECEDING", "       AND CURRENT ROW)"],
                 a=g.on(3, .3), fs=28, w=780, done=[3])
        tx(g, 1440, 640, "really one row at a time", S.SB(30), GREEN, g.on(3, 1.2), "mm")


# ------------------------------------------------------------------ 11 LAG / LEAD
PREV = ["NULL", "100", "250", "150"]; CHG = ["NULL", "+150", "-100", "+250"]


def c_lag(g):
    cd = sql_exec(g, 90, 220, ["SELECT day, amount,", "       LAG(amount) OVER (ORDER BY day_no) AS prev,", "       amount - LAG(amount) OVER (ORDER BY day_no) AS change",
                               "FROM   daily_sales;"], a=g.on(0), fs=30, w=1220, typed=g.at(0, .2, 2.0) if g.b == 0 else 1)
    show_c = g.b >= 2
    head = ["day", "amount", "prev"] + (["change"] if show_c else [])
    rows = [[d, a, PREV[i] if g.b >= 1 else ""] + ([CHG[i]] if show_c else []) for i, (d, a) in enumerate(DAYS)]
    def cc(i, c):
        v = rows[i][c]
        if v == "NULL": return PURP
        if c == 3: return GREEN if v.startswith("+") else RED
        if c == 2: return YEL
        return None
    tb = table3d(g, 110, 480, head, rows, [140, 170, 170, 180][:len(head)], rh=62, a=g.on(0, .4), fs=32, col=CYAN, name="result", ccol=cc)
    if g.b == 1:
        for i in (1, 2, 3):
            a0 = tb.cell(i - 1, 1); a1 = tb.cell(i, 2)
            path(g, [(a0[2] - 10, (a0[1] + a0[3]) / 2), (a0[2] + 30, (a0[1] + a0[3]) / 2 + 20), (a1[0] + 10, (a1[1] + a1[3]) / 2)], YEL,
                 a=g.on(1, .4 + i * .5), rv=g.at(1, .4 + i * .5, .9 + i * .5), w=3, head=10)
        tx(g, 900, 540, "first row: no previous day → NULL", S.SB(30), PURP, g.on(1, 2.2), "lm")
    if g.b >= 3:
        box(g, (900, 520, 1820, 660), CYAN, g.on(3, .2), "LEAD(amount) = the NEXT row's value", "LAG looks back · LEAD looks ahead", 34, 28)


# ------------------------------------------------------------------ 12 recap
WORDS = [("OVER ()", "a calculation, rows stay"), ("PARTITION BY", "groups without collapsing"), ("ROW_NUMBER", "1, 2, 3 … add a tie-breaker"),
         ("RANK / DENSE_RANK", "ties: gap / no gap"), ("top-N per group", "subquery, then WHERE"), ("ORA-30483", "no window functions in WHERE"),
         ("running total", "use ROWS, not the default"), ("LAG / LEAD", "previous / next row")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, 1.0), (0, 2.6), (0, 4.2), (1, .3), (1, 2.2), (1, 3.6), (2, .2), (2, 2.0)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [YEL, CYAN, YEL, ORANGE, GREEN, RED, GREEN, CYAN][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "LIKE: why a leading % is slow", S.XB(66), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "Which window function do you use most? Tell me in the comments.", S.SN(36), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("Who sold the most?", WHITE, c_hook, [
        "Here's a sales table. Your manager asks a simple question: who is the *best seller* in each region?",
        "GROUP BY gives you the biggest amount per region: nine hundred and seven hundred.",
        "But *who* sold it? GROUP BY squeezes many rows into one, and the names are gone.",
        "You want to keep *every row*, and add a calculated column next to it. That's what *window functions* do. Let's learn them from zero."],
     [(0, .3, "click", dict(tone=1.0)), (1, .2, "data", dict(dur=1.2, amp=.15, rate=20)), (1, 1.6, "whoosh", dict(amp=.3)),
      (2, .3, "error", dict(amp=.3)), (3, .3, "impact", dict(amp=.35))]),
    ("Exam papers", ORANGE, c_paper, [
        "Think of exam papers. With *GROUP BY*, the teacher collects all the papers and writes only the class average on the board. The papers are gone.",
        "With a *window function*, every student keeps their own paper. The teacher just adds a *sticky note*: the class average, or your place in the class.",
        "Rows stay. A new value is added. That's the whole idea."],
     [(0, 1.4, "whoosh", dict(amp=.3)), (0, 2.6, "sub_hit", dict(amp=.3)), (1, .2, "whoosh", dict(amp=.3)), (1, 1.2, "click", dict(tone=1.0)),
      (1, 1.5, "click", dict(tone=1.1)), (1, 1.8, "click", dict(tone=1.2)), (2, .6, "success", dict(amp=.3))]),
    ("The OVER clause", YEL, c_over, [
        "Every window function has the word *OVER*. Here: sum of amount, over, empty brackets.",
        "Oracle adds up the whole table, and puts the answer on *every row*.",
        "Empty brackets mean: the window is the *whole table*. Thirty three hundred on each row, and no row disappeared.",
        "Now you can compare each row with the total. Sara and Rauf each made twenty seven percent of all sales."],
     [(0, .2, "data", dict(dur=1.4, amp=.15, rate=20)), (0, 1.8, "sub_hit", dict(amp=.3)), (1, .4, "riser", dict(dur=1.0, amp=.2)),
      (2, .5, "click", dict(tone=1.1)), (3, .2, "data", dict(dur=1.0, amp=.15)), (3, 1.0, "success", dict(amp=.3))]),
    ("PARTITION BY", CYAN, c_part, [
        "Inside OVER, you can add *PARTITION BY*. It splits the rows into groups, here by region.",
        "North is one group. South is another.",
        "Now the sum is calculated *per group*: twenty three hundred for North, one thousand for South.",
        "It's like GROUP BY, but every row stays in the result."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (1, .4, "whoosh", dict(amp=.25)), (1, 1.0, "whoosh", dict(amp=.25)),
      (2, .3, "riser", dict(dur=.8, amp=.2)), (3, .3, "success", dict(amp=.3))]),
    ("ROW_NUMBER", YEL, c_rownum, [
        "Now let's number the rows. {*ROW_NUMBER*|row number}, over, order by amount descending.",
        "The biggest amount gets one, the next gets two, and so on. Every row gets a *unique* number.",
        "But look: Sara and Rauf both have nine hundred. Who is first? Oracle simply *picks one*, and it can change between runs.",
        "The fix: add a *tie breaker* to the order by, like the seller name. Now the order is always the same."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (1, .3, "click", dict(tone=1.0)), (2, .3, "error", dict(amp=.3)),
      (3, .2, "data", dict(dur=1.0, amp=.15)), (3, 1.0, "success", dict(amp=.3))]),
    ("RANK and DENSE_RANK", ORANGE, c_rank, [
        "Three functions number rows. {*ROW_NUMBER*|row number} always gives unique numbers: one, two, three.",
        "*RANK* gives ties the *same* place. Sara and Rauf are both first. And the next seller is *third*: place two is skipped.",
        "{*DENSE_RANK*|dense rank} also shares the place, but leaves *no gap*. The next seller is second.",
        "Think of a race. Two runners share gold. RANK gives the next runner bronze. Dense rank gives silver."],
     [(0, .8, "click", dict(tone=1.0)), (1, .4, "click", dict(tone=1.1)), (1, 1.6, "sub_hit", dict(amp=.3)), (2, .8, "click", dict(tone=1.2)),
      (3, .3, "success", dict(amp=.3))]),
    ("Top-N per group", RED, c_topn, [
        "Back to the question: the best seller in each region. That's rank one, inside each region. So let's put RANK in the WHERE clause.",
        "Oracle refuses: {*ORA-30483*|O R A three zero four eight three}. Window functions are not allowed here. They're only allowed in the SELECT list.",
        "The fix: compute the rank *inside* a subquery, and filter it *outside*.",
        "And because we used RANK, both North winners come back: Sara and Rauf. Plus Leyla for South."],
     [(0, .2, "data", dict(dur=1.8, amp=.15, rate=20)), (1, 0, "click", dict(tone=1.0)), (1, .8, "error", dict(amp=.35)),
      (2, .1, "whoosh", dict(amp=.3)), (2, 1.0, "click", dict(tone=1.1)), (2, 1.6, "click", dict(tone=1.2)), (3, .4, "data", dict(dur=1.0, amp=.18)),
      (3, 1.6, "success", dict(amp=.3))]),
    ("Why? The order Oracle works in", GREEN, c_order, [
        "Why the error? Because Oracle does not run your query top to bottom. It reads from, then where, then group by, then having, then select, then order by.",
        "WHERE runs at step *two*. But the rank is only created at step *five*, in the SELECT.",
        "WHERE can't filter a value that doesn't exist yet. So you compute it in a subquery first, and filter outside."],
     [(0, .2, "click", dict(tone=.9)), (0, .55, "click", dict(tone=1.0)), (0, .9, "click", dict(tone=1.1)), (0, 1.25, "click", dict(tone=1.2)),
      (0, 1.6, "click", dict(tone=1.3)), (0, 1.95, "click", dict(tone=1.4)), (1, .3, "sub_hit", dict(amp=.3)), (1, 1.1, "impact", dict(amp=.3)),
      (2, .3, "success", dict(amp=.3))]),
    ("Running totals", CYAN, c_running, [
        "Window functions are perfect for *running totals*. Sum of amount, over, order by day.",
        "Monday: one hundred. Tuesday adds two fifty: three fifty. Wednesday: five hundred. Thursday: nine hundred.",
        "An ORDER BY inside OVER means: add up from the first row, until the current row."],
     [(0, .2, "data", dict(dur=1.6, amp=.15, rate=20)), (1, .5, "click", dict(tone=1.0)), (1, 1.2, "click", dict(tone=1.1)),
      (1, 1.9, "click", dict(tone=1.2)), (1, 2.6, "click", dict(tone=1.3)), (2, .3, "success", dict(amp=.3))]),
    ("The ROWS trap", RED, c_range, [
        "Now a hidden trap. What if there are *two* sales on Tuesday?",
        "Look at the running total. On the first Tuesday row, it's already three fifty. It counted *both* Tuesday rows at once!",
        "That's because the default window is *RANGE*, up to the current row. Rows with the same day are treated as one step.",
        "The fix: say *ROWS* between unbounded preceding and current row, and make the order unique. Now it really goes one row at a time."],
     [(0, .3, "click", dict(tone=1.0)), (1, .6, "error", dict(amp=.3)), (2, .3, "sub_hit", dict(amp=.3)), (3, .3, "data", dict(dur=1.2, amp=.15)),
      (3, 1.2, "success", dict(amp=.35))]),
    ("LAG and LEAD", PURP, c_lag, [
        "Last one: *LAG*. It gives you the value from the *previous* row.",
        "Tuesday's previous value is Monday's one hundred. And Monday has no previous day, so LAG returns *NULL*.",
        "Subtract, and you get the change from day to day: plus one fifty, minus one hundred, plus two fifty.",
        "{*LEAD*|leed} does the opposite: it looks at the *next* row."],
     [(0, .2, "data", dict(dur=1.8, amp=.15, rate=20)), (1, .9, "click", dict(tone=1.0)), (1, 1.4, "click", dict(tone=1.1)),
      (1, 1.9, "click", dict(tone=1.2)), (1, 2.2, "sub_hit", dict(amp=.25)), (2, .3, "riser", dict(dur=.8, amp=.2)), (3, .2, "whoosh", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. OVER turns a function into a window function, and every row stays. PARTITION BY makes groups. Row number gives unique numbers, so add a tie breaker.",
        "RANK leaves gaps after ties, dense rank doesn't. For the top seller per group, use a subquery, because window functions are not allowed in WHERE.",
        "For running totals, say ROWS instead of the default. And LAG and {LEAD|leed} look at the previous and the next row.",
        "Next video: *LIKE*, and why a percent sign at the start makes your query slow. If this helped, subscribe, and tell me which window function you use most."],
     [(0, 1.0, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .2, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL6"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long6_window_functions.mp4", mode, seed=6)
