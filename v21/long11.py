"""Long video 11 (16:9): Cursors from zero. SELECT INTO is not enough for many rows, what a cursor is (work area +
pointer), implicit cursors and SQL%ROWCOUNT, explicit cursors (DECLARE / OPEN / FETCH / CLOSE), the full loop with
%ROWTYPE and EXIT WHEN %NOTFOUND, the "last row printed twice" bug, the four attributes, open/close errors
(ORA-06511, ORA-01001, ORA-01000), the cursor FOR loop, cursor parameters, row-by-row cost and BULK COLLECT.
python3 v21/long11.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

ACC = [["1", "Ali", "250"], ["2", "Sara", "-40"], ["3", "Rauf", "80"]]
NB = [["Ali", "250"], ["Sara", "-40"], ["Rauf", "80"]]


def neg(rows, c):
    return lambda i, cc: RED if (cc == c and rows[i][c].startswith("-")) else None


def acc(g, x, y, a=1.0, hl=(), lift=None, dim=(), fs=34, rh=68, name="accounts"):
    return table3d(g, x, y, ["id", "name", "balance"], ACC, [90, 170, 190], rh=rh, a=a, fs=fs, col=CYAN, name=name, hl=hl,
                   lift=lift, dim=dim, ccol=neg(ACC, 2))


def nb(g, x, y, a=1.0, hl=(), lift=None, dim=(), fs=32, rh=64, name="result"):
    return table3d(g, x, y, ["name", "balance"], NB, [170, 190], rh=rh, a=a, fs=fs, col=CYAN, name=name, hl=hl,
                   lift=lift, dim=dim, ccol=neg(NB, 1))


def pointer(g, tb, pos, a, col=YEL, label=None):
    """a finger that points at row `pos` (float); pos == len(rows) points just below the last row"""
    if a <= 0: return
    r0 = tb.row(0); rh = tb.row(1)[1] - r0[1]
    yc = (r0[1] + r0[3]) / 2 + pos * rh; x = r0[0] - 22
    g.d.polygon([(x - 44, yc - 24), (x, yc), (x - 44, yc + 24)], fill=mix(col, a))
    g.glow((x - 44, yc - 24, x, yc + 24), col, a * .6, rad=10, spread=14)
    if label: tx(g, x - 56, yc, label, S.SB(26), col, a, "rm")


def console(g, r, lines, a=1.0, title="Output", col=GREEN):
    x0, y0, x1, y1 = r
    if a <= 0: return
    g.d.rounded_rectangle(r, 18, fill=mix((10, 14, 24), a), outline=mix((70, 80, 110), a), width=3)
    g.d.rounded_rectangle((x0, y0, x1, y0 + 44), 18, fill=mix((30, 36, 54), a))
    for k, c in enumerate((RED, YEL, GREEN)):
        g.d.ellipse((x0 + 20 + k * 26, y0 + 15, x0 + 34 + k * 26, y0 + 29), fill=mix(c, a))
    tx(g, x0 + 110, y0 + 22, title, S.SB(24), SOFT, a, "lm")
    for k, item in enumerate(lines):
        s, al = item[0], item[1]; c = item[2] if len(item) > 2 else col
        tx(g, x0 + 28, y0 + 80 + k * 46, s, S.MB(30), c, a * al, "lm")


def step(g, b, t0, dt, n):
    """how many of n steps are done at beat b, starting t0 s into the beat, one step every dt s"""
    if g.b < b: return 0
    if g.b > b: return n
    return max(0, min(n, int((g.bt - t0) / dt) + 1)) if g.bt >= t0 else 0


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    f = g.until(1)
    sql_exec(g, 110, 250, ["SELECT balance INTO v_balance", "FROM   accounts WHERE id = 1;"], a=g.on(0) * f, fs=32, w=900, done=[1])
    pill(g, 1300, 300, "exactly one row: fine", GREEN, g.on(0, 1.2) * f, 32, fill=True)
    if 1 <= g.b <= 1:
        sql_exec(g, 110, 430, ["SELECT balance INTO v_balance", "FROM   accounts;"], a=g.on(1, .1) * f, fs=32, w=900)
        box(g, (110, 580, 1810, 690), RED, g.on(1, 1.2) * f, "ORA-01422: exact fetch returns more than requested number of rows",
            "three rows, one variable", 32, 28, fill=(40, 16, 26))
    if g.b >= 2:
        tb = acc(g, 700, 300, a=g.on(2, .2))
        pos = min(2.0, max(0.0, (g.bt - 1.0) * 1.2)) if g.b == 2 else 2.0
        pointer(g, tb, pos, g.on(2, .8), label="cursor")
        box(g, (110, 660, 1810, 800), YEL, g.on(2, 1.6), "a cursor walks the rows", "one row at a time", 44, 30)


# ------------------------------------------------------------------ 2 what a cursor is
def c_what(g):
    sql_exec(g, 110, 300, ["SELECT name, balance", "FROM   accounts;"], a=g.on(0), fs=32, w=620)
    if g.b >= 0:
        arrow(g, (750, 360), (930, 360), CYAN, g.on(0, .8), w=5, head=18)
        g.d.rounded_rectangle((960, 240, 1500, 620), 24, outline=mix(PURP, g.on(0, 1.0)), width=3)
        tx(g, 1230, 270, "private work area (memory)", S.SB(26), PURP, g.on(0, 1.0), "mm")
        pos = min(2.0, max(0.0, (g.bt - .5) * .9)) if g.b == 1 else (2.0 if g.b > 1 else 0.0)
        tb = nb(g, 1060, 340, a=g.on(0, 1.2), name=None, lift=lambda i: 1.0 if (g.b >= 1 and i == int(pos + .5)) else 0.0)
        if g.b >= 1:
            pointer(g, tb, pos, g.on(1, .2))
            r0 = tb.row(0); rh = tb.row(1)[1] - r0[1]
            tx(g, 1530, (r0[1] + r0[3]) / 2 + pos * rh, "current row", S.SB(30), YEL, g.on(1, .6), "lm")
    if g.b >= 2:
        box(g, (110, 690, 1810, 830), GREEN, g.on(2, .2), "cursor = a name for the result + a pointer to the current row",
            "like your finger moving down a shopping list", 38, 28)


# ------------------------------------------------------------------ 3 implicit cursors
def c_impl(g):
    hot = (1, 2) if g.b >= 0 and g.at(0, 2.5, 2.6) >= 1 or g.b >= 1 else ()
    acc(g, 1260, 300, a=g.on(0), hl=hot, fs=30, rh=62)
    sql_exec(g, 110, 250, ["BEGIN", "  UPDATE accounts", "  SET    balance = balance + 10", "  WHERE  balance < 100;",
                           "  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' rows updated');", "END;"], a=g.on(0, .1), fs=29, w=1060,
             typed=g.at(0, .3, 2.4) if g.b == 0 else 1, done=[5] if g.b >= 1 else ())
    if g.b >= 1:
        console(g, (1210, 560, 1810, 680), [("2 rows updated", 1)], a=g.on(1, .5))
    if g.b >= 2:
        box(g, (110, 600, 1150, 740), PURP, g.on(2, .2), "implicit cursor", "Oracle opens one for every statement; its name is SQL", 40, 26)
    if g.b >= 3:
        pill(g, 960, 820, "read SQL%ROWCOUNT right away: the next statement overwrites it", YEL, g.on(3, .2), 30, fill=True)


# ------------------------------------------------------------------ 4 explicit cursor: four steps
STEPS = [("DECLARE", "give the query a name", PURP, 1), ("OPEN", "run it; pointer waits before row 1", CYAN, 1),
         ("FETCH", "take the next row into variables", GREEN, 2), ("CLOSE", "free the memory", RED, 3)]


def c_steps(g):
    tx(g, 960, 260, "explicit cursor: you walk the rows yourself", S.SB(40), WHITE, g.on(0, .2), "mm")
    for k, (kw, d, c, bk) in enumerate(STEPS):
        al = (g.on(bk, .2 + (k % 2) * 1.4 if bk == 1 else .2)) if g.b >= bk else 0.0
        if al <= 0: continue
        x0 = 110 + k * 435
        g.d.rounded_rectangle((x0, 360, x0 + 400, 640), 22, fill=mix(CARD, al), outline=mix(c, al), width=4)
        badge(g, x0 + 200, 410, k + 1, c, al, 30)
        tx(g, x0 + 200, 490, kw, S.MB(46), c, al, "mm")
        tx(g, x0 + 200, 570, d, S.fit(d, S.SN, 26, 370), WHITE, al, "mm")
        if k < 3:
            arrow(g, (x0 + 404, 500), (x0 + 431, 500), SOFT, al, w=3, head=10)
    if g.b >= 2:
        tx(g, 1182, 690, "repeat FETCH as often as you need", S.SB(30), GREEN, g.on(2, 1.0), "mm")


# ------------------------------------------------------------------ 5 the full loop
LOOPCODE = ["DECLARE", "  CURSOR c_acc IS", "    SELECT name, balance FROM accounts;", "  r  c_acc%ROWTYPE;", "BEGIN", "  OPEN c_acc;", "  LOOP",
            "    FETCH c_acc INTO r;", "    EXIT WHEN c_acc%NOTFOUND;", "    DBMS_OUTPUT.PUT_LINE(r.name || ' ' || r.balance);", "  END LOOP;",
            "  CLOSE c_acc;", "END;"]


def c_loop(g):
    # beat 1/2: 4 fetches, 2.0 s apart starting at 1.6 s into beat 1
    nf = step(g, 1, 1.6, 2.0, 4)
    run = None
    if g.b == 0:
        run = 1 + 2 * g.at(0, 1.0, 1.1) + .0 if g.bt < 3.5 else 3
    elif g.b == 1:
        if g.bt < 1.6: run = 5
        else:
            ph = ((g.bt - 1.6) % 2.0) / 2.0
            run = 7 if ph < .35 else (8 if ph < .6 or nf >= 4 else 9)
    elif g.b == 2:
        run = 8
    elif g.b == 3:
        run = 11
    sql_exec(g, 110, 230, LOOPCODE, a=g.on(0), fs=27, w=1000, run=run)
    opened = g.b >= 2 or (g.b == 1 and g.bt >= .6)
    tb = nb(g, 1300, 300, a=g.on(0, .6) * (1.0 if opened else .35), name="c_acc", lift=lambda i: 1.0 if (nf - 1 == i and g.b <= 2) else 0.0)
    if g.b >= 1 and g.b <= 2:
        pos = -1 + nf if nf > 0 else -.6
        pointer(g, tb, min(3, pos), g.on(1, .5))
        if nf >= 4:
            tx(g, 1480, 640, "%NOTFOUND = TRUE", S.MB(32), RED, 1.0 if g.b == 2 else pr(g.bt, 7.7, 8.0), "mm")
    lines = [(f"{n} {b}", 1.0 if nf > k else 0.0) for k, (n, b) in enumerate(NB)]
    console(g, (1160, 690, 1810, 880), lines, a=g.on(1, .4) if g.b >= 1 else 0.0)
    if g.b >= 3:
        pill(g, 1485, 640, "closed: memory freed", GREEN, g.on(3, .4), 30, fill=True)


# ------------------------------------------------------------------ 6 the classic bug
def c_bug(g):
    cd = sql_exec(g, 110, 250, ["LOOP", "  FETCH c_acc INTO r;", "  DBMS_OUTPUT.PUT_LINE(r.name);", "  EXIT WHEN c_acc%NOTFOUND;", "END LOOP;"],
                  a=g.on(0) * (.35 if g.b >= 2 else 1), fs=32, w=900)
    g.glow((118, 250 + 22 + 2 * cd.lh - 4, 1002, 250 + 22 + 4 * cd.lh - 4), RED, g.only(0, 0, .8) * .5)
    if g.b >= 1:
        n = step(g, 1, .2, .7, 4)
        console(g, (1110, 250, 1810, 520), [("Ali", 1.0 if n > 0 else 0), ("Sara", 1.0 if n > 1 else 0), ("Rauf", 1.0 if n > 2 else 0),
                                            ("Rauf  <- again!", 1.0 if n > 3 else 0, RED)], a=g.on(1, .1))
        tx(g, 1460, 580, "the last FETCH found nothing,", S.SB(30), SOFT, g.on(1, 3.2), "mm")
        tx(g, 1460, 624, "but r still holds Rauf", S.SB(30), SOFT, g.on(1, 3.4), "mm")
    if g.b >= 2:
        sql_exec(g, 110, 560, ["LOOP", "  FETCH c_acc INTO r;", "  EXIT WHEN c_acc%NOTFOUND;", "  DBMS_OUTPUT.PUT_LINE(r.name);", "END LOOP;"],
                 a=g.on(2, .1), fs=30, w=900, col=GREEN)
        pill(g, 1460, 760, "EXIT WHEN right after every FETCH", GREEN, g.on(2, .8), 32, fill=True)


# ------------------------------------------------------------------ 7 attributes
ATTR = [("%FOUND", "the last fetch got a row", GREEN, 0), ("%NOTFOUND", "the last fetch got nothing", RED, 0),
        ("%ROWCOUNT", "rows fetched so far", CYAN, 1), ("%ISOPEN", "is the cursor open?", YEL, 1)]


def c_attr(g):
    for k, (kw, d, c, bk) in enumerate(ATTR):
        al = g.on(bk, .3 + (k % 2) * 1.6) if g.b >= bk else 0.0
        if al <= 0: continue
        x0 = 110 + (k % 2) * 870; y = 260 + (k // 2) * 220
        g.d.rounded_rectangle((x0, y, x0 + 830, y + 180), 22, fill=mix(CARD, al), outline=mix(c, al), width=4)
        tx(g, x0 + 40, y + 62, "c_acc" + kw, S.MB(44), c, al, "lm")
        tx(g, x0 + 40, y + 130, d, S.SN(32), WHITE, al, "lm")
    if g.b >= 2:
        tx(g, 960, 760, "after 2 fetches:  %ROWCOUNT = 2,  %FOUND = TRUE", S.MB(32), SOFT, g.on(2, .2), "mm")


# ------------------------------------------------------------------ 8 open / close errors
ERRS = [("OPEN twice", "ORA-06511: PL/SQL: cursor already open"), ("FETCH after CLOSE", "ORA-01001: invalid cursor"),
        ("package cursor never closed", "ORA-01000: maximum open cursors exceeded")]


def c_errs(g):
    for k, (what, err) in enumerate(ERRS):
        al = g.on(k, .2) if g.b >= k else 0.0
        if al <= 0: continue
        y = 240 + k * 150
        g.d.rounded_rectangle((110, y, 1810, y + 124), 18, fill=mix((40, 16, 26), al), outline=mix(RED, al), width=3)
        tx(g, 150, y + 40, what, S.SB(32), ORANGE, al, "lm")
        tx(g, 150, y + 88, err, S.MB(32), RED, al, "lm")
    if g.b >= 3:
        sql_exec(g, 110, 700, ["EXCEPTION WHEN OTHERS THEN", "  IF c_acc%ISOPEN THEN CLOSE c_acc; END IF;", "  RAISE;"], a=g.on(3, .1), fs=28, w=1000)
        tx(g, 1480, 760, "close it, then re-raise:", S.SB(30), GREEN, g.on(3, .8), "mm")
        tx(g, 1480, 804, "the error is not hidden", S.SB(30), GREEN, g.on(3, 1.0), "mm")


# ------------------------------------------------------------------ 9 cursor FOR loop
def c_for(g):
    sql_exec(g, 110, 260, ["OPEN c_acc;", "LOOP", "  FETCH c_acc INTO r;", "  EXIT WHEN c_acc%NOTFOUND;", "  DBMS_OUTPUT.PUT_LINE(r.name);",
                           "END LOOP;", "CLOSE c_acc;"], a=g.on(0) * (.4 if g.b >= 1 else 1), fs=28, w=780)
    tx(g, 500, 640, "7 lines + a record to declare", S.SB(30), SOFT, g.on(0, .3) * (.6 if g.b >= 1 else 1), "mm")
    sql_exec(g, 1000, 260, ["FOR r IN c_acc LOOP", "  DBMS_OUTPUT.PUT_LINE(r.name);", "END LOOP;"], a=g.on(0, 1.2), fs=30, w=820, col=GREEN)
    tx(g, 1410, 470, "3 lines", S.SB(34), GREEN, g.on(0, 1.8), "mm")
    if g.b >= 1:
        for k, (s, c) in enumerate((("opens", CYAN), ("fetches", GREEN), ("exits", YEL), ("closes, even on error", PURP))):
            al = g.on(1, .3 + k * .7)
            pill(g, 1410, 540 + k * 70, s, c, al, 30, fill=True)
    if g.b >= 2:
        pill(g, 500, 790, "use it by default", GREEN, g.on(2, .3), 36, fill=True)


# ------------------------------------------------------------------ 10 parameters
def c_param(g):
    cd = sql_exec(g, 110, 250, ["CURSOR c_low (p_limit NUMBER) IS", "  SELECT name, balance FROM accounts", "  WHERE  balance < p_limit;"],
                  a=g.on(0), fs=30, w=1000)
    g.glow((118, 250 + 22 - 4, 1102, 250 + 22 + cd.lh - 4), YEL, g.only(0, 0, 1.2) * .5)
    hl = (1, 2) if g.b == 1 else ((1,) if g.b >= 2 else ())
    dm = (0,) if g.b == 1 else ((0, 2) if g.b >= 2 else ())
    nb(g, 1300, 300, a=g.on(0, .6), name="accounts", hl=hl, dim=dm)
    if g.b >= 1:
        sql_exec(g, 110, 480, ["FOR r IN c_low(100) LOOP"], a=g.on(1, .1) * (.4 if g.b >= 2 else 1), fs=30, w=1000, col=CYAN)
        tx(g, 1600, 620, "Sara, Rauf", S.MB(34), CYAN, g.on(1, 1.0) * (.4 if g.b >= 2 else 1), "mm")
    if g.b >= 2:
        sql_exec(g, 110, 600, ["FOR r IN c_low(0) LOOP"], a=g.on(2, .1), fs=30, w=1000, col=YEL)
        tx(g, 1600, 680, "Sara", S.MB(34), YEL, g.on(2, 1.0), "mm")
        pill(g, 960, 820, "one cursor, reused with different values", GREEN, g.on(2, 1.6), 32, fill=True)


# ------------------------------------------------------------------ 11 row by row is slow
def c_slow(g):
    box(g, (110, 260, 520, 440), PURP, g.on(0, .1), "PL/SQL engine", None, 36)
    box(g, (1400, 260, 1810, 440), CYAN, g.on(0, .3), "SQL engine", None, 36)
    if g.b == 0:
        for k in range(6):
            ph = (g.bt * 1.4 + k / 6) % 1
            x = 540 + ph * 840; al = g.on(0, .6) * (1 - abs(ph - .5) * 1.2)
            g.d.ellipse((x - 9, 341, x + 9, 359), fill=mix(ORANGE, al))
        tx(g, 960, 520, "1 FETCH = 1 trip  →  1,000,000 rows = 1,000,000 trips", S.SB(34), ORANGE, g.on(0, 1.4), "mm")
    if g.b >= 1:
        for k in range(3):
            ph = (g.bt * .5 + k / 3) % 1
            x = 540 + ph * 840; al = g.on(1, .2) * (1 - abs(ph - .5) * 1.2)
            g.d.rounded_rectangle((x - 40, 330, x + 40, 370), 10, fill=mix(GREEN, al))
        sql_exec(g, 110, 500, ["FETCH c_acc BULK COLLECT INTO t_rows LIMIT 1000;"], a=g.on(1, .2), fs=30, w=1100, col=GREEN)
        tx(g, 1500, 545, "batches of 1,000", S.SB(32), GREEN, g.on(1, .9), "mm")
        tx(g, 960, 650, "a cursor FOR loop already fetches 100 rows at a time (default settings)", S.SN(28), SOFT, g.on(1, 2.6), "mm")
    if g.b >= 2:
        box(g, (110, 710, 1810, 840), YEL, g.on(2, .2), "best loop: often no loop", "if one SQL statement can do the job, use it", 40, 28)


# ------------------------------------------------------------------ 12 recap
WORDS = [("implicit cursor", "SQL%ROWCOUNT after a statement"), ("explicit cursor", "a query with a name"), ("DECLARE OPEN FETCH CLOSE", "the four steps"),
         ("%ROWTYPE", "one variable, one whole row"), ("EXIT WHEN", "right after every FETCH"), ("%NOTFOUND", "the last fetch got nothing"),
         ("cursor FOR loop", "opens, fetches, closes for you"), ("parameters", "one cursor, many values")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, .8), (0, 3.6), (1, .3), (1, 1.6), (1, 2.9), (2, .3), (2, 2.0), (2, 4.0)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [PURP, CYAN, GREEN, YEL, RED, RED, GREEN, ORANGE][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.fit(kw, S.MB, 34, 690), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "Exceptions from zero", S.XB(64), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "Explicit cursor or FOR loop: which one do you use?", S.SN(36), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("One row is not enough", WHITE, c_hook, [
        "Last time, select into read exactly one row from the accounts table.",
        "But what if you need *every* row? One variable cannot hold three rows, and Oracle stops with {*ORA-01422*|O R A zero one four two two}.",
        "The answer is a *cursor*: a pointer that walks through the result, one row at a time."],
     [(0, .2, "whoosh", dict(amp=.25)), (0, 1.2, "success", dict(amp=.25)), (1, 1.2, "error", dict(amp=.35)), (2, .8, "click", dict(tone=1.0)),
      (2, 1.6, "click", dict(tone=1.1)), (2, 2.4, "click", dict(tone=1.2))]),
    ("What a cursor is", PURP, c_what, [
        "When you run a query, Oracle puts the result in a private work area in memory.",
        "A cursor is a name for that result, plus a pointer to the *current* row. Fetch, and the pointer moves down.",
        "Think of your finger moving down a shopping list, one line at a time."],
     [(0, .8, "whoosh", dict(amp=.25)), (0, 1.2, "data", dict(dur=1.0, amp=.12)), (1, .5, "click", dict(tone=1.0)), (1, 1.6, "click", dict(tone=1.1)),
      (1, 2.7, "click", dict(tone=1.2)), (2, .2, "success", dict(amp=.3))]),
    ("Implicit cursors", CYAN, c_impl, [
        "You already use cursors without knowing it. Here we add ten to every balance below one hundred.",
        "Then we print {SQL%ROWCOUNT|sequel percent row count}. The output: two rows updated.",
        "Oracle opened a cursor for that update by itself. It is called an *implicit* cursor, and its name is simply {SQL|sequel}.",
        "Read it right after the statement, because the next statement overwrites it."],
     [(0, .3, "data", dict(dur=2.0, amp=.12)), (0, 2.5, "sub_hit", dict(amp=.25)), (1, .5, "success", dict(amp=.3)), (2, .2, "sub_hit", dict(amp=.3)),
      (3, .2, "click", dict(tone=1.1))]),
    ("Explicit cursors", GREEN, c_steps, [
        "When you want to walk the rows yourself, you write an *explicit* cursor. It has four steps.",
        "Declare: give the query a name. Open: Oracle runs the query, and the pointer waits before the first row.",
        "Fetch: take the next row into your variables. Repeat as often as you need.",
        "Close: free the memory when you are done."],
     [(0, .2, "whoosh", dict(amp=.25)), (1, .2, "sub_hit", dict(amp=.25)), (1, 1.6, "sub_hit", dict(amp=.25)), (2, .2, "sub_hit", dict(amp=.25)),
      (3, .2, "sub_hit", dict(amp=.25))]),
    ("The full loop", YEL, c_loop, [
        "Here it is in full. Declare the cursor, and a record r with {%ROWTYPE|percent row type}: one variable that holds a whole row.",
        "Open the cursor. Then loop: fetch the next row into r, and exit when there are no more rows. Each fetch moves the pointer one row down.",
        "Ali, Sara, Rauf. The fourth fetch finds nothing, {%NOTFOUND|percent not found} becomes true, and the loop stops.",
        "Finally, close the cursor."],
     [(0, .3, "data", dict(dur=1.8, amp=.12)), (1, .6, "click", dict(tone=.9)), (1, 1.7, "click", dict(tone=1.0)), (1, 3.7, "click", dict(tone=1.1)),
      (1, 5.7, "click", dict(tone=1.2)), (1, 7.7, "error", dict(amp=.2)), (2, .2, "success", dict(amp=.3)), (3, .4, "success", dict(amp=.3))]),
    ("The classic bug", RED, c_bug, [
        "A classic bug: the exit is placed *after* the print.",
        "The output: Ali, Sara, Rauf, and Rauf again. The last fetch found nothing, but r still holds the old row, so it gets printed once more.",
        "The rule: exit when, right after every fetch."],
     [(0, .8, "error", dict(amp=.2)), (1, .2, "click", dict(tone=1.0)), (1, .9, "click", dict(tone=1.1)), (1, 1.6, "click", dict(tone=1.2)),
      (1, 2.3, "error", dict(amp=.35)), (2, .2, "success", dict(amp=.35))]),
    ("Cursor attributes", CYAN, c_attr, [
        "Every cursor has four attributes. {%FOUND|percent found} is true when the last fetch returned a row. {%NOTFOUND|percent not found} is the opposite.",
        "{%ROWCOUNT|percent row count} tells you how many rows you have fetched so far. And {%ISOPEN|percent is open} tells you whether the cursor is open.",
        "So after two fetches, row count is two, and found is true."],
     [(0, .3, "sub_hit", dict(amp=.25)), (0, 1.9, "sub_hit", dict(amp=.25)), (1, .3, "sub_hit", dict(amp=.25)), (1, 1.9, "sub_hit", dict(amp=.25)),
      (2, .2, "click", dict(tone=1.1))]),
    ("Open and close mistakes", ORANGE, c_errs, [
        "Three mistakes with open and close. Open a cursor that is already open, and you get {*ORA-06511*|O R A zero six five one one}: cursor already open.",
        "Fetch after close, and you get {*ORA-01001*|O R A zero one zero zero one}: invalid cursor.",
        "A cursor declared in a package stays open for the whole session until you close it. Leak enough of them, and you hit {*ORA-01000*|O R A zero one zero zero zero}: maximum open cursors exceeded.",
        "So careful code closes the cursor in the exception part too, if it is still open, and then raises the error again."],
     [(0, .2, "error", dict(amp=.3)), (1, .2, "error", dict(amp=.3)), (2, .2, "error", dict(amp=.3)), (3, .2, "success", dict(amp=.3))]),
    ("The cursor FOR loop", GREEN, c_for, [
        "Now the shortcut you saw last time: the cursor for loop. For r in our cursor, loop.",
        "It opens the cursor, fetches every row, exits at the end, and closes it. Even if an error happens inside.",
        "No record to declare, no exit, no close. Fewer lines, fewer bugs. Use it by default."],
     [(0, 1.2, "whoosh", dict(amp=.25)), (1, .3, "click", dict(tone=1.0)), (1, 1.0, "click", dict(tone=1.1)), (1, 1.7, "click", dict(tone=1.2)),
      (1, 2.4, "click", dict(tone=1.3)), (2, .3, "success", dict(amp=.35))]),
    ("Cursor parameters", PURP, c_param, [
        "Cursors can take parameters, like functions. Here, {c_low|see low} takes a limit.",
        "Open it with one hundred, and you get Sara and Rauf.",
        "Open it with zero, and only Sara. One cursor, reused with different values."],
     [(0, 1.2, "sub_hit", dict(amp=.25)), (1, .2, "data", dict(dur=.8, amp=.12)), (1, 1.0, "success", dict(amp=.3)), (2, .2, "data", dict(dur=.8, amp=.12)),
      (2, 1.0, "success", dict(amp=.3))]),
    ("Row by row is slow", ORANGE, c_slow, [
        "One warning. Each fetch is a trip between the {PL/SQL|P L sequel} engine and the {SQL|sequel} engine. On a million rows, that is a million small trips.",
        "For big jobs, fetch in batches with bulk collect and a limit. With default settings, a cursor for loop already does this quietly, one hundred rows at a time.",
        "And the best loop is often no loop at all. If one {SQL|sequel} statement can do the job, use it. I made a whole video about that."],
     [(0, .4, "whoosh", dict(amp=.2)), (0, 1.4, "error", dict(amp=.2)), (1, .2, "data", dict(dur=1.4, amp=.12)), (1, .9, "success", dict(amp=.3)),
      (2, .2, "impact", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. Every statement gets an implicit cursor, and {SQL%ROWCOUNT|sequel percent row count} tells you how many rows it touched. An explicit cursor is a query with a name.",
        "Declare, open, fetch, close. {%ROWTYPE|Percent row type} holds a whole row. And exit when goes right after every fetch.",
        "{%NOTFOUND|Percent not found} means the last fetch got nothing. The cursor for loop does all of this for you. And parameters let you reuse one cursor.",
        "Next video: *exceptions*, from zero. If this helped, subscribe, and tell me: explicit cursor or for loop, which one do you use?"],
     [(0, .8, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .3, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL11"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long11_cursors.mp4", mode, seed=11)
