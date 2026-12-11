"""Long video 8 (16:9): INSERT, UPDATE, DELETE from zero — the three verbs, column lists, NULL/DEFAULT for missing columns,
INSERT ... SELECT, ORA-00001 / ORA-01400, UPDATE with WHERE, the forgotten WHERE, SELECT-first habit, DELETE vs TRUNCATE,
COMMIT / ROLLBACK and what other sessions see, row locks, the WHERE col = NULL trap.
python3 v21/long8.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

BASE = [["1", "Ali", "London"], ["2", "Sara", "Paris"], ["3", "Rauf", "London"]]
CW = [110, 190, 220]


def cust(g, x, y, rows=None, a=1.0, ra=None, hl=(), dim=(), ccol=None, name="customers", fs=36, rh=72, lift=None, cw=None):
    rows = rows if rows is not None else [list(r) for r in BASE]
    def cc(i, c):
        if ccol:
            v = ccol(i, c)
            if v: return v
        return PURP if rows[i][c] == "NULL" else None
    return table3d(g, x, y, ["id", "name", "city"], rows, cw or CW, rh=rh, a=a, fs=fs, col=CYAN, ra=ra, hl=hl, dim=dim,
                   name=name, ccol=cc, lift=lift)


def msg(g, x, y, s, col, a, fs=34):
    """SQL*Plus-style feedback line"""
    tx(g, x, y, s, S.MB(fs), col, a, "lm")


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    rows = [list(r) for r in BASE]
    if g.b >= 1 and g.b < 3:
        for r in rows: r[2] = "Rome"
    tb = cust(g, 110, 290, rows, a=g.on(0), hl=(0, 1, 2) if g.b in (1, 2) else (), ra=lambda i: g.on(0, .2 + i * .15))
    sql_exec(g, 760, 270, ["UPDATE customers", "SET    city = 'Rome';"], a=g.on(0, .4), fs=38, w=760,
             typed=g.at(0, .6, 2.4) if g.b == 0 else 1)
    if g.b >= 1:
        msg(g, 790, 450, "3 rows updated.", RED if g.b < 3 else DIM, g.on(1, .1), 38)
        pill(g, 410, tb.bottom + 80, "no WHERE → every row", RED, g.on(1, .8), 34)
    if g.b == 2:
        tx(g, 1140, 560, "with 5 000 000 customers?", S.SB(40), ORANGE, g.on(2, .3), "mm")
    if g.b >= 3:
        sql_exec(g, 760, 560, ["ROLLBACK;"], a=g.on(3, .1), fs=38, w=420, done=[0])
        msg(g, 790, 700, "Rollback complete.", GREEN, g.on(3, .8), 38)


# ------------------------------------------------------------------ 2 three verbs
VERBS = [("INSERT", "adds new rows", GREEN), ("UPDATE", "changes values in rows", YEL), ("DELETE", "removes rows", RED)]


def c_verbs(g):
    tx(g, 960, 250, "SELECT only reads.  These three change data:", S.SB(38), SOFT, g.on(0), "mm")
    for k, (v, d, c) in enumerate(VERBS):
        a = g.on(k, .2) if g.b >= k else 0.0
        x0 = 140 + k * 560; r = (x0, 360, x0 + 520, 620)
        box(g, r, c, a, v, d, 60, 32)
    if g.b >= 3:
        pill(g, 960, 740, "DML — Data Manipulation Language", CYAN, g.on(3, .3), 36, fill=True)


# ------------------------------------------------------------------ 3 INSERT
def c_insert(g):
    rows = [list(r) for r in BASE] + [["4", "Nigar", "Paris"]]
    tb = cust(g, 110, 290, rows, a=g.on(0), ra=lambda i: 1.0 if i < 3 else g.on(1, .6), hl=(3,) if g.b == 1 else (),
              lift=lambda i: (1 - g.at(1, .6, 1.6)) if (i == 3 and g.b == 1) else 0)
    sql_exec(g, 760, 270, ["INSERT INTO customers (id, name, city)", "VALUES (4, 'Nigar', 'Paris');"], a=g.on(0, .2), fs=34, w=1050,
             typed=g.at(0, .4, 2.6) if g.b == 0 else 1, done=[1] if g.b >= 1 else ())
    if g.b >= 1:
        msg(g, 790, 440, "1 row created.", GREEN, g.on(1, 1.2), 36)
    if g.b >= 2:
        box(g, (760, 530, 1810, 680), CYAN, g.on(2, .2), "always name the columns", "the order of VALUES follows YOUR list, not the table", 40, 28)
        for k in range(3):
            arrow(g, (900 + k * 230, 330), (900 + k * 230, 370), CYAN, g.on(2, .6 + k * .2), w=4, head=14)


# ------------------------------------------------------------------ 4 missing columns + INSERT SELECT
def c_insert2(g):
    if g.b == 0:
        rows = [list(r) for r in BASE] + [["5", "Leyla", "NULL"]]
        cust(g, 110, 290, rows, a=g.on(0), ra=lambda i: 1.0 if i < 3 else g.on(0, 1.6), hl=(3,))
        sql_exec(g, 760, 270, ["INSERT INTO customers (id, name)", "VALUES (5, 'Leyla');"], a=g.on(0, .2), fs=34, w=900, done=[1])
        box(g, (760, 470, 1810, 620), PURP, g.on(0, 2.0), "city was not listed", "→ NULL, or its DEFAULT value if the column has one", 40, 28)
    else:
        sql_exec(g, 110, 260, ["INSERT INTO vip_customers (id, name)", "SELECT id, name", "FROM   customers", "WHERE  city = 'London';"],
                 a=g.on(1, .1), fs=34, w=900, done=[3] if g.at(1, 1.6, 1.7) >= 1 else ())
        table3d(g, 1110, 300, ["id", "name"], [["1", "Ali"], ["3", "Rauf"]], [110, 200], rh=72, a=g.on(1, 1.4), fs=36, col=GREEN,
                name="vip_customers", ra=lambda i: g.on(1, 1.6 + i * .3))
        msg(g, 140, 580, "2 rows created.", GREEN, g.on(1, 2.4), 36)
        if g.b >= 2:
            pill(g, 960, 720, "no VALUES — the SELECT supplies the rows", YEL, g.on(2, .2), 34, fill=True)


# ------------------------------------------------------------------ 5 constraint errors
def c_errors(g):
    sql_exec(g, 110, 260, ["INSERT INTO customers (id, name, city)", "VALUES (1, 'Kamal', 'Rome');"], a=g.on(0), fs=34, w=1000)
    r1 = box(g, (110, 420, 1810, 530), RED, g.on(0, 1.4), "ORA-00001: unique constraint violated", "id 1 already exists — the primary key must be unique", 36, 28,
             fill=(40, 16, 26))
    if g.b >= 1:
        sql_exec(g, 110, 600, ["INSERT INTO customers (id, city)", "VALUES (6, 'Rome');"], a=g.on(1, .1), fs=34, w=1000)
        box(g, (110, 760, 1810, 870), RED, g.on(1, 1.4), "ORA-01400: cannot insert NULL into (\"APP\".\"CUSTOMERS\".\"NAME\")", "name is NOT NULL — it must get a value", 34, 28,
            fill=(40, 16, 26))
    if g.b >= 2:
        pill(g, 1500, 300, "the database protects itself", GREEN, g.on(2, .3), 32, fill=True)


# ------------------------------------------------------------------ 6 UPDATE
def c_update(g):
    rows = [list(r) for r in BASE]
    if g.b >= 1 or g.at(0, 2.2, 2.3) >= 1: rows[1][2] = "Rome"
    cust(g, 110, 290, rows, a=g.on(0), hl=(1,), ccol=lambda i, c: YEL if (i == 1 and c == 2 and rows[1][2] == "Rome") else None)
    sql_exec(g, 760, 270, ["UPDATE customers", "SET    city = 'Rome'", "WHERE  id = 2;"], a=g.on(0, .1), fs=36, w=800,
             typed=g.at(0, .2, 1.8) if g.b == 0 else 1, done=[2] if g.at(0, 2.2, 2.3) >= 1 or g.b else ())
    msg(g, 790, 510, "1 row updated.", GREEN, g.on(0, 2.6) if g.b == 0 else 1, 36)
    if g.b >= 1:
        box(g, (760, 590, 1810, 730), YEL, g.on(1, .2), "SET  = the new value", "WHERE = which rows. No WHERE → all rows", 40, 30)
    if g.b >= 2:
        sql_exec(g, 110, 650, ["UPDATE products", "SET    price = price * 1.1;"], a=g.on(2, .1), fs=34, w=600)
        tx(g, 410, 820, "new value from the old one: +10 %", S.SN(30), SOFT, g.on(2, .8), "mm")


# ------------------------------------------------------------------ 7 SELECT first habit
def c_habit(g):
    sql_exec(g, 110, 260, ["SELECT COUNT(*) FROM customers", "WHERE  city = 'London';"], a=g.on(0), fs=36, w=860, done=[1])
    msg(g, 140, 420, "COUNT(*) = 2", CYAN, g.on(0, 1.2), 38)
    tx(g, 1360, 330, "1. test the WHERE with SELECT", S.SB(36), CYAN, g.on(0, .6), "mm")
    if g.b >= 1:
        sql_exec(g, 110, 500, ["UPDATE customers SET city = 'Rome'", "WHERE  city = 'London';"], a=g.on(1, .1), fs=36, w=860, done=[1])
        msg(g, 140, 660, "2 rows updated.", GREEN, g.on(1, 1.0), 38)
        tx(g, 1360, 570, "2. run the change, same WHERE", S.SB(36), GREEN, g.on(1, .5), "mm")
    if g.b >= 2:
        tx(g, 1360, 680, "3. counts match?  →  COMMIT", S.SB(36), YEL, g.on(2, .2), "mm")
        tx(g, 1360, 740, "counts differ?  →  ROLLBACK", S.SB(36), RED, g.on(2, .9), "mm")


# ------------------------------------------------------------------ 8 DELETE vs TRUNCATE
def c_delete(g):
    if g.b <= 1:
        cust(g, 110, 290, None, a=g.on(0), dim=(2,) if g.at(0, 2.0, 2.1) >= 1 or g.b else (),
             hl=(2,) if g.b == 0 and g.at(0, 1.2, 1.3) >= 1 and g.at(0, 2.0, 2.1) < 1 else ())
        sql_exec(g, 760, 270, ["DELETE FROM customers", "WHERE  id = 3;"], a=g.on(0, .1), fs=36, w=760, done=[1] if g.at(0, 2.0, 2.1) >= 1 or g.b else ())
        msg(g, 790, 440, "1 row deleted.", GREEN, g.on(0, 2.4) if g.b == 0 else 1, 36)
        if g.b == 1:
            sql_exec(g, 760, 520, ["DELETE FROM customers;"], a=g.on(1, .1), fs=36, w=760)
            pill(g, 1140, 680, "no WHERE → every row is gone", RED, g.on(1, .9), 34)
    else:
        box(g, (110, 260, 900, 700), YEL, g.on(2, .1), None, None)
        tx(g, 505, 310, "DELETE FROM t;", S.MB(40), YEL, g.on(2, .2), "mm")
        for k, s in enumerate(("DML — row by row", "can use WHERE", "can ROLLBACK", "slower on big tables")):
            tx(g, 160, 400 + k * 70, "• " + s, S.SB(34), WHITE, g.on(2, .5 + k * .3), "lm")
        box(g, (1010, 260, 1810, 700), RED, g.on(3, .1), None, None)
        tx(g, 1410, 310, "TRUNCATE TABLE t;", S.MB(40), RED, g.on(3, .2), "mm")
        for k, s in enumerate(("DDL — empties the table at once", "no WHERE", "commits — no ROLLBACK", "very fast")):
            tx(g, 1060, 400 + k * 70, "• " + s, S.SB(34), WHITE, g.on(3, .5 + k * .3), "lm")


# ------------------------------------------------------------------ 9 COMMIT / ROLLBACK, two sessions
def c_commit(g):
    a0 = g.on(0)
    tx(g, 500, 240, "your session", S.SB(36), GREEN, a0, "mm")
    tx(g, 1420, 240, "a colleague's session", S.SB(36), CYAN, a0, "mm")
    g.d.line((960, 230, 960, 860), fill=mix((60, 70, 100), a0), width=3)
    mine = [list(r) for r in BASE]; mine[1][2] = "Rome"
    theirs = [list(r) for r in BASE]
    if g.b >= 2: theirs[1][2] = "Rome"
    cust(g, 150, 330, mine, a=a0, hl=(1,), ccol=lambda i, c: YEL if (i == 1 and c == 2) else None, name=None, fs=32, rh=64, cw=[90, 170, 200])
    cust(g, 1070, 330, theirs, a=a0, hl=(1,) if g.b >= 2 else (), ccol=lambda i, c: YEL if (i == 1 and c == 2 and theirs[1][2] == "Rome") else None,
         name=None, fs=32, rh=64, cw=[90, 170, 200])
    tx(g, 500, 640, "you see Rome", S.SB(32), YEL, g.on(0, .8), "mm")
    if g.b <= 1:
        tx(g, 1420, 640, "still sees Paris", S.SB(32), SOFT, g.on(0, 1.4), "mm")
        if g.b == 1:
            pill(g, 1420, 720, "not committed = invisible to others", ORANGE, g.on(1, .2), 30)
    if g.b >= 2:
        sql_exec(g, 300, 700, ["COMMIT;"], a=g.on(2, .1), fs=36, w=400, done=[0])
        tx(g, 1420, 640, "now sees Rome too", S.SB(32), GREEN, g.on(2, .9), "mm")
        g.glow((1070, 330 + 2 * 72, 1530, 330 + 3 * 72), GREEN, g.only(2, .9, 1.8) * .5)
    if g.b >= 3:
        pill(g, 960, 830, "ROLLBACK = throw away everything since the last COMMIT", PURP, g.on(3, .2), 30, fill=True)


# ------------------------------------------------------------------ 10 locks
def c_lock(g):
    a0 = g.on(0)
    sql_exec(g, 110, 260, ["UPDATE customers SET city = 'Rome'", "WHERE  id = 2;"], a=a0, fs=32, w=800, done=[1])
    tx(g, 510, 410, "you — not committed yet", S.SB(30), GREEN, a0, "mm")
    if g.b >= 1:
        sql_exec(g, 1010, 260, ["UPDATE customers SET city = 'Oslo'", "WHERE  id = 2;"], a=g.on(1, .1), fs=32, w=800,
                 run=1 if g.b == 1 else None)
        tx(g, 1410, 410, "colleague — same row", S.SB(30), CYAN, g.on(1, .1), "mm")
        if g.b == 1:
            dots = "." * (1 + int(g.t * 2) % 3)
            box(g, (1010, 470, 1810, 600), ORANGE, g.on(1, .9), "waiting" + dots, "the row is locked by you", 44, 28)
    if g.b >= 2:
        sql_exec(g, 110, 470, ["COMMIT;"], a=g.on(2, .1), fs=34, w=400, done=[0])
        box(g, (1010, 470, 1810, 600), GREEN, g.on(2, .7), "1 row updated.", "it continues after your COMMIT", 44, 28)
        pill(g, 960, 740, "other rows are not blocked — only the rows you changed", YEL, g.on(2, 1.4), 32, fill=True)


# ------------------------------------------------------------------ 11 = NULL trap
def c_null(g):
    rows = [list(r) for r in BASE] + [["5", "Leyla", "NULL"]]
    cust(g, 110, 290, rows, a=g.on(0), hl=(3,) if g.b >= 1 else ())
    sql_exec(g, 760, 270, ["UPDATE customers SET city = 'Paris'", "WHERE  city = NULL;"], a=g.on(0, .2), fs=34, w=900)
    msg(g, 790, 450, "0 rows updated.", RED, g.on(0, 1.4), 38)
    if g.b >= 1:
        sql_exec(g, 760, 540, ["WHERE  city IS NULL;"], a=g.on(1, .1), fs=34, w=900, done=[0])
        msg(g, 790, 660, "1 row updated.", GREEN, g.on(1, .9), 38)
        tx(g, 1210, 760, "= NULL is never TRUE — use IS NULL", S.SB(32), PURP, g.on(1, 1.4), "mm")


# ------------------------------------------------------------------ 12 recap
WORDS = [("INSERT", "name the columns"), ("missing column", "NULL or DEFAULT"), ("INSERT … SELECT", "copy many rows"),
         ("UPDATE / DELETE", "WHERE picks the rows"), ("no WHERE", "every row"), ("SELECT first", "check the count"),
         ("COMMIT", "makes it visible + permanent"), ("TRUNCATE", "DDL — no ROLLBACK")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, .8), (0, 2.0), (0, 3.2), (1, .3), (1, 1.8), (1, 3.2), (2, .3), (2, 2.2)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [GREEN, PURP, GREEN, YEL, RED, CYAN, GREEN, RED][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "Views from zero", S.XB(64), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "Ever forgotten a WHERE? Tell me in the comments.", S.SN(36), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("One missing line", WHITE, c_hook, [
        "Three customers. You want to move *one* of them to Rome. You type: update customers, set city equals Rome.",
        "Three rows updated. *Every* customer is now in Rome. You forgot the WHERE.",
        "Now imagine five million customers.",
        "The good news: nothing is final until you commit. *ROLLBACK*, and everything is back. Let's learn insert, update and delete from zero."],
     [(0, .6, "data", dict(dur=1.8, amp=.12)), (1, .1, "error", dict(amp=.35)), (2, .3, "riser", dict(dur=1.5, amp=.2)),
      (3, .1, "click", dict(tone=1.0)), (3, .8, "success", dict(amp=.35))]),
    ("Three verbs", CYAN, c_verbs, [
        "SELECT only *reads* data. Three commands *change* it. *INSERT* adds new rows.",
        "*UPDATE* changes values in rows that already exist.",
        "And *DELETE* removes rows.",
        "Together they are called {*DML*|D M L}: data manipulation language."],
     [(0, .2, "sub_hit", dict(amp=.3)), (1, .2, "sub_hit", dict(amp=.3)), (2, .2, "sub_hit", dict(amp=.3)), (3, .3, "impact", dict(amp=.3))]),
    ("INSERT", GREEN, c_insert, [
        "Insert into customers. Then, in brackets, the columns: id, name, city. Then the values: four, Nigar, Paris.",
        "One row created. The new row is now in the table.",
        "Always *name the columns*. The values follow *your* list, so the statement keeps working even if someone adds a column to the table later."],
     [(0, .4, "data", dict(dur=2.2, amp=.12)), (1, .6, "whoosh", dict(amp=.3)), (1, 1.2, "success", dict(amp=.3)), (2, .2, "click", dict(tone=1.1))]),
    ("Missing columns, many rows", PURP, c_insert2, [
        "If you leave a column out, like city here, it gets *NULL*. Or its *default* value, if the column has one.",
        "You can also insert many rows at once: insert into, then a *SELECT* instead of values. Every row the select returns is inserted.",
        "Here, the two London customers are copied into the VIP table."],
     [(0, 1.6, "whoosh", dict(amp=.25)), (0, 2.0, "sub_hit", dict(amp=.25)), (1, .1, "data", dict(dur=1.2, amp=.15)), (1, 1.6, "whoosh", dict(amp=.3)),
      (1, 2.4, "success", dict(amp=.3)), (2, .2, "click", dict(tone=1.0))]),
    ("When INSERT fails", RED, c_errors, [
        "Insert id one again, and Oracle says {*ORA-00001*|O R A zero zero zero zero one}: unique constraint violated. Id one already exists.",
        "Leave out a NOT NULL column, like name, and you get {*ORA-01400*|O R A zero one four zero zero}: cannot insert NULL.",
        "These errors are good news. The database protects your data from bad rows."],
     [(0, 1.4, "error", dict(amp=.35)), (1, 1.4, "error", dict(amp=.35)), (2, .3, "success", dict(amp=.3))]),
    ("UPDATE", YEL, c_update, [
        "Update customers, set city equals Rome, where id equals two. One row updated: Sara moves to Rome.",
        "SET gives the *new value*. WHERE decides *which rows*. And *without* a WHERE, it's *all rows*.",
        "The new value can come from the old one. Price equals price times one point one: every price goes up ten percent."],
     [(0, .2, "data", dict(dur=1.6, amp=.12)), (0, 2.2, "sub_hit", dict(amp=.3)), (0, 2.6, "success", dict(amp=.3)), (1, .2, "click", dict(tone=1.0)),
      (2, .1, "data", dict(dur=1.0, amp=.12))]),
    ("SELECT first", CYAN, c_habit, [
        "A habit that saves careers: before you change rows, *test the WHERE* with a SELECT. Count star: two rows.",
        "Then run the update with *exactly the same* WHERE. Two rows updated.",
        "The counts match? Commit. They don't match? Rollback, and look again."],
     [(0, 1.2, "sub_hit", dict(amp=.3)), (1, 1.0, "success", dict(amp=.3)), (2, .2, "click", dict(tone=1.1)), (2, .9, "click", dict(tone=.9))]),
    ("DELETE", RED, c_delete, [
        "Delete from customers, where id equals three. One row deleted: Rauf is gone.",
        "And again: delete *without* WHERE deletes *every* row.",
        "To empty a whole table, you'll also see *TRUNCATE*. DELETE works row by row. It can use WHERE, and you can roll it back.",
        "TRUNCATE is {*DDL*|D D L}. It empties the table at once, it's very fast, but it *commits*. There is no rollback."],
     [(0, 1.2, "click", dict(tone=1.0)), (0, 2.0, "whoosh", dict(amp=.3)), (0, 2.4, "success", dict(amp=.25)), (1, .9, "error", dict(amp=.3)),
      (2, .2, "sub_hit", dict(amp=.25)), (3, .2, "impact", dict(amp=.3))]),
    ("COMMIT and ROLLBACK", GREEN, c_commit, [
        "Here's what happens after your update. In *your* session, Sara is in Rome.",
        "But your colleague still sees Paris. Until you commit, your change is *invisible* to everyone else.",
        "*COMMIT*. Now the change is permanent, and everybody sees Rome.",
        "And ROLLBACK throws away everything you changed since the last commit."],
     [(0, .8, "sub_hit", dict(amp=.25)), (1, .2, "click", dict(tone=.9)), (2, .1, "click", dict(tone=1.1)), (2, .9, "success", dict(amp=.35)),
      (3, .2, "impact", dict(amp=.3))]),
    ("The row is locked", ORANGE, c_lock, [
        "One more thing. You updated Sara's row, and you haven't committed yet.",
        "Your colleague tries to update the *same row*. Their session just waits. The row is *locked* by you.",
        "The moment you commit, their update continues. Other rows were never blocked: only the rows you changed. So don't leave changes uncommitted and go to lunch."],
     [(0, .2, "click", dict(tone=1.0)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, .9, "riser", dict(dur=2.5, amp=.18)), (2, .1, "click", dict(tone=1.1)),
      (2, .7, "success", dict(amp=.35))]),
    ("WHERE city = NULL", PURP, c_null, [
        "Last trap. Leyla has no city. Update, where city equals NULL? Zero rows updated.",
        "Equals NULL is *never* true. Write {*IS NULL*|is null}, and Leyla gets her city."],
     [(0, 1.4, "error", dict(amp=.3)), (1, .1, "data", dict(dur=.8, amp=.12)), (1, .9, "success", dict(amp=.35))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. Insert, and name the columns. A missing column gets NULL or its default. And insert with a select copies many rows.",
        "Update and delete use WHERE to pick the rows. Without a WHERE, it's every row. So run a select first, and check the count.",
        "Commit makes your change visible and permanent. And truncate commits, so there's no going back.",
        "Next video: *views*, from zero. If this helped, subscribe, and tell me: have you ever forgotten a WHERE?"],
     [(0, .8, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .3, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL8"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long8_dml.mp4", mode, seed=8)
