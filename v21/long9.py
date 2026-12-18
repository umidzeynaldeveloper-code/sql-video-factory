"""Long video 9 (16:9): views from zero — a saved SELECT with a name, no data stored, querying a view (merged into your query,
always fresh), hiding joins, hiding columns/rows + GRANT, DML through a simple view, ORA-01732 on GROUP BY views,
WITH CHECK OPTION / ORA-01402, WITH READ ONLY / ORA-42399, the SELECT * trap, views don't make queries faster.
python3 v21/long9.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

CUST = [["1", "Ali", "London"], ["2", "Sara", "Paris"], ["3", "Rauf", "London"]]
EMP = [["1", "Ali", "3200"], ["2", "Sara", "4100"], ["3", "Rauf", "2900"]]


def tbl(g, x, y, cols, rows, cw, a=1.0, col=CYAN, name=None, hl=(), dim=(), ccol=None, fs=34, rh=68, ra=None):
    return table3d(g, x, y, cols, rows, cw, rh=rh, a=a, fs=fs, col=col, name=name, hl=hl, dim=dim, ccol=ccol, ra=ra)


def msg(g, x, y, s, col, a, fs=34):
    tx(g, x, y, s, S.MB(fs), col, a, "lm")


def vbox(g, r, a, title="customer_orders", sub="a VIEW — a saved SELECT"):
    """dashed 'window' box that represents a view"""
    x0, y0, x1, y1 = r
    col = mix(PURP, a)
    for x in range(int(x0), int(x1), 28):
        g.d.line((x, y0, min(x + 16, x1), y0), fill=col, width=3); g.d.line((x, y1, min(x + 16, x1), y1), fill=col, width=3)
    for y in range(int(y0), int(y1), 28):
        g.d.line((x0, y, x0, min(y + 16, y1)), fill=col, width=3); g.d.line((x1, y, x1, min(y + 16, y1)), fill=col, width=3)
    tx(g, (x0 + x1) / 2, y0 - 26, title, S.MB(32), PURP, a, "mm")
    if sub: tx(g, (x0 + x1) / 2, y1 + 30, sub, S.SN(26), SOFT, a, "mm")


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    sql_exec(g, 110, 250, ["SELECT c.name, o.amount, p.title", "FROM   customers c", "JOIN   orders o   ON o.cust_id = c.id",
                           "JOIN   products p ON p.id = o.prod_id", "WHERE  o.status = 'PAID'"], a=g.on(0), fs=30, w=820)
    if g.b >= 1:
        for k in range(12):
            x = 1010 + (k % 4) * 200; y = 250 + (k // 4) * 150
            al = g.on(1, .2 + k * .12)
            g.d.rounded_rectangle((x, y, x + 180, y + 120), 14, fill=mix(CARD, al), outline=mix((70, 80, 110), al), width=2)
            tx(g, x + 90, y + 40, f"report {k + 1}", S.SB(24), SOFT, al, "mm")
            for j in range(3):
                g.d.line((x + 20, y + 70 + j * 14, x + 160 - j * 30, y + 70 + j * 14), fill=mix(DIM, al), width=3)
        tx(g, 1400, 720, "the same 5 lines, copied 12 times", S.SB(32), ORANGE, g.on(1, 1.8), "mm")
    if g.b >= 2:
        pill(g, 520, 650, "rule changes → edit 12 places", RED, g.on(2, .2), 32)
    if g.b >= 3:
        pill(g, 960, 830, "write it once, give it a name: a VIEW", GREEN, g.on(3, .2), 36, fill=True)


# ------------------------------------------------------------------ 2 what is a view
def c_what(g):
    tbl(g, 110, 300, ["id", "name", "city"], CUST, [90, 170, 200], a=g.on(0), name="customers (table)")
    tx(g, 340, 610, "stores the rows", S.SB(32), CYAN, g.on(0, .4), "mm")
    if g.b >= 1:
        vbox(g, (800, 300, 1260, 572), g.on(1, .2), "london_customers", None)
        tx(g, 1030, 410, "SELECT …", S.MB(34), PURP, g.on(1, .4), "mm")
        tx(g, 1030, 470, "WHERE city = 'London'", S.MB(26), PURP, g.on(1, .6), "mm")
        tx(g, 1030, 610, "stores only the query", S.SB(32), PURP, g.on(1, .8), "mm")
        arrow(g, (580, 430), (790, 430), PURP, g.on(1, 1.0), w=4, head=16)
    if g.b >= 2:
        box(g, (1360, 300, 1810, 572), GREEN, g.on(2, .2), "0 rows stored", "it's a window onto the table", 44, 28)
    if g.b >= 3:
        pill(g, 960, 760, "a view = a saved SELECT with a name", YEL, g.on(3, .2), 36, fill=True)


# ------------------------------------------------------------------ 3 create + use
def c_create(g):
    cd = sql_exec(g, 110, 250, ["CREATE OR REPLACE VIEW london_customers AS", "SELECT id, name, city", "FROM   customers", "WHERE  city = 'London';"],
                  a=g.on(0), fs=32, w=900, typed=g.at(0, .3, 2.6) if g.b == 0 else 1, done=[3] if g.b >= 1 or g.at(0, 2.8, 2.9) >= 1 else ())
    msg(g, 140, cd.bottom + 40, "View created.", GREEN, g.on(0, 3.0) if g.b == 0 else 1, 34)
    if g.b >= 1:
        sql_exec(g, 110, cd.bottom + 100, ["SELECT * FROM london_customers;"], a=g.on(1, .1), fs=32, w=900, done=[0])
        tbl(g, 1110, 300, ["id", "name", "city"], [CUST[0], CUST[2]], [90, 170, 200], a=g.on(1, .8), col=PURP, name="result",
            ra=lambda i: g.on(1, .9 + i * .25))
    if g.b >= 2:
        box(g, (110, 700, 1810, 840), CYAN, g.on(2, .2), "Oracle puts the view's SELECT into your query", "it reads the table every time — the data is always fresh", 36, 28)


# ------------------------------------------------------------------ 4 hide the join
def c_join(g):
    for k, (n, c) in enumerate((("customers", CYAN), ("orders", CYAN), ("products", CYAN))):
        al = g.on(0, .1 + k * .2); y = 280 + k * 130
        g.d.rounded_rectangle((110, y, 470, y + 100), 16, fill=mix(CARD, al), outline=mix(c, al), width=3)
        tx(g, 290, y + 50, n, S.MB(34), WHITE, al, "mm")
        arrow(g, (480, y + 50), (690, 430), PURP, g.on(0, .8), w=3, head=12)
    vbox(g, (700, 330, 1150, 530), g.on(0, .8), "paid_orders", "3 tables, 2 joins, 1 filter — inside")
    for j, ln in enumerate(("SELECT …", "JOIN … JOIN …", "WHERE status = 'PAID'")):
        tx(g, 925, 385 + j * 48, ln, S.MB(24), PURP, g.on(0, 1.0 + j * .15), "mm")
    if g.b >= 1:
        sql_exec(g, 1230, 330, ["SELECT name, amount", "FROM   paid_orders", "WHERE  name = 'Ali';"], a=g.on(1, .1), fs=30, w=580, done=[2])
        tx(g, 1520, 560, "everyone writes this", S.SB(30), GREEN, g.on(1, .9), "mm")
    if g.b >= 2:
        pill(g, 960, 720, "the rule changes?  edit the view once — every report follows", YEL, g.on(2, .2), 32, fill=True)


# ------------------------------------------------------------------ 5 security
def c_secure(g):
    tbl(g, 110, 300, ["id", "name", "salary"], EMP, [90, 170, 190], a=g.on(0), name="employees (table)",
        ccol=lambda i, c: RED if c == 2 else None)
    if g.b >= 1:
        sql_exec(g, 760, 250, ["CREATE VIEW staff_public AS", "SELECT id, name FROM employees;"], a=g.on(1, .1), fs=30, w=760, done=[1])
        tbl(g, 1560, 300, ["id", "name"], [r[:2] for r in EMP], [80, 170], a=g.on(1, .8), col=PURP, name="staff_public", fs=30, rh=62)
    if g.b >= 2:
        sql_exec(g, 760, 430, ["GRANT SELECT ON staff_public", "      TO reporting;"], a=g.on(2, .1), fs=30, w=760, done=[1])
        box(g, (760, 580, 1810, 720), GREEN, g.on(2, .8), "reporting sees names — never salaries", "no rights on the table itself", 38, 28)
    if g.b >= 3:
        tx(g, 960, 800, "a view can hide columns (salary) and rows (WHERE region = 'North')", S.SB(32), YEL, g.on(3, .2), "mm")


# ------------------------------------------------------------------ 6 DML through a simple view
def c_dml(g):
    rows = [list(r) for r in CUST]
    upd = g.b >= 1 or g.at(0, 2.0, 2.1) >= 1
    if upd: rows[0][1] = "Alex"
    tbl(g, 110, 300, ["id", "name", "city"], rows, [90, 170, 200], a=g.on(0), name="customers (table)",
        hl=(0,) if upd else (), ccol=lambda i, c: YEL if (upd and i == 0 and c == 1) else None)
    sql_exec(g, 760, 260, ["UPDATE london_customers", "SET    name = 'Alex'", "WHERE  id = 1;"], a=g.on(0, .2), fs=32, w=800,
             done=[2] if upd else ())
    msg(g, 790, 450, "1 row updated.", GREEN, g.on(0, 2.2) if g.b == 0 else 1, 34)
    if g.b >= 1:
        arrow(g, (760, 420), (600, 360), YEL, g.on(1, .1), w=4, head=16)
        box(g, (760, 540, 1810, 680), YEL, g.on(1, .4), "the change goes to the TABLE", "a view has no rows of its own", 40, 28)
    if g.b >= 2:
        tx(g, 1285, 770, "works when each view row = one table row", S.SB(32), SOFT, g.on(2, .2), "mm")


# ------------------------------------------------------------------ 7 GROUP BY view: ORA-01732
def c_agg(g):
    sql_exec(g, 110, 250, ["CREATE VIEW city_counts AS", "SELECT city, COUNT(*) AS cnt", "FROM   customers GROUP BY city;"], a=g.on(0), fs=32, w=820, done=[2])
    tbl(g, 1110, 280, ["city", "cnt"], [["London", "2"], ["Paris", "1"]], [220, 120], a=g.on(0, 1.0), col=PURP, name="city_counts")
    if g.b >= 1:
        sql_exec(g, 110, 470, ["UPDATE city_counts SET cnt = 5", "WHERE  city = 'Paris';"], a=g.on(1, .1), fs=32, w=820)
        box(g, (110, 620, 1810, 740), RED, g.on(1, 1.2), "ORA-01732: data manipulation operation not legal on this view", None, 34, fill=(40, 16, 26))
    if g.b >= 2:
        tx(g, 960, 820, "GROUP BY, DISTINCT, SUM / COUNT … — which table row would change?", S.SB(32), YEL, g.on(2, .2), "mm")


# ------------------------------------------------------------------ 8 WITH CHECK OPTION
def c_check(g):
    if g.b <= 1:
        rows = [list(r) for r in CUST]
        moved = g.b == 1 or g.at(0, 2.2, 2.3) >= 1
        if moved: rows[0][2] = "Paris"
        vis = [r for r in rows if r[2] == "London"]
        tbl(g, 110, 300, ["id", "name", "city"], vis, [90, 170, 200], a=g.on(0), col=PURP, name="london_customers (view)")
        sql_exec(g, 760, 260, ["UPDATE london_customers", "SET    city = 'Paris'", "WHERE  id = 1;"], a=g.on(0, .2), fs=32, w=800, done=[2] if moved else ())
        msg(g, 790, 450, "1 row updated.", GREEN, g.on(0, 2.4) if g.b == 0 else 1, 34)
        if g.b == 1:
            box(g, (760, 540, 1810, 680), ORANGE, g.on(1, .2), "Ali left the view", "you changed a row you can no longer see", 40, 28)
    else:
        sql_exec(g, 110, 250, ["CREATE OR REPLACE VIEW london_customers AS", "SELECT id, name, city FROM customers", "WHERE  city = 'London'",
                               "WITH CHECK OPTION;"], a=g.on(2, .1), fs=32, w=900, done=[3])
        g.glow((110, 250 + 3 * 46, 1010, 250 + 4 * 46 + 14), GREEN, g.only(2, .6, 1.6) * .5)
        if g.b >= 3:
            sql_exec(g, 110, 520, ["UPDATE london_customers SET city = 'Paris'", "WHERE  id = 1;"], a=g.on(3, .1), fs=32, w=900)
            box(g, (110, 680, 1810, 800), RED, g.on(3, 1.0), "ORA-01402: view WITH CHECK OPTION where-clause violation", "rows must stay inside the view's WHERE", 34, 28,
                fill=(40, 16, 26))


# ------------------------------------------------------------------ 9 WITH READ ONLY
def c_ro(g):
    sql_exec(g, 110, 250, ["CREATE OR REPLACE VIEW staff_public AS", "SELECT id, name FROM employees", "WITH READ ONLY;"], a=g.on(0), fs=32, w=860, done=[2])
    if g.b >= 1:
        sql_exec(g, 110, 470, ["DELETE FROM staff_public WHERE id = 2;"], a=g.on(1, .1), fs=32, w=860)
        box(g, (110, 590, 1810, 710), RED, g.on(1, 1.0), "ORA-42399: cannot perform a DML operation on a read-only view", None, 34, fill=(40, 16, 26))
    if g.b >= 2:
        pill(g, 960, 800, "for reports: read, never change", GREEN, g.on(2, .2), 34, fill=True)


# ------------------------------------------------------------------ 10 SELECT * trap
def c_star(g):
    sql_exec(g, 110, 250, ["CREATE VIEW all_customers AS", "SELECT * FROM customers;"], a=g.on(0), fs=32, w=760, done=[1])
    tx(g, 1350, 300, "Oracle saves:  SELECT id, name, city", S.MB(30), PURP, g.on(0, 1.0), "mm")
    if g.b >= 1:
        sql_exec(g, 110, 420, ["ALTER TABLE customers", "  ADD email VARCHAR2(100);"], a=g.on(1, .1), fs=32, w=760, done=[1])
        tbl(g, 1100, 400, ["id", "name", "city"], CUST[:2], [80, 150, 170], a=g.on(1, .9), col=PURP, name="all_customers", fs=30, rh=60)
        tx(g, 1680, 470, "no email!", S.SB(34), RED, g.on(1, 1.5), "mm")
    if g.b >= 2:
        sql_exec(g, 110, 640, ["CREATE OR REPLACE VIEW all_customers AS", "SELECT * FROM customers;"], a=g.on(2, .1), fs=32, w=900, done=[1])
        tx(g, 1350, 790, "the * is expanded when the view is created", S.SB(32), YEL, g.on(2, .9), "mm")


# ------------------------------------------------------------------ 11 performance
def c_perf(g):
    box(g, (110, 260, 900, 440), ORANGE, g.on(0, .1), "a view is NOT faster", "it runs its SELECT every time you use it", 44, 30)
    if g.b >= 1:
        for k in range(3):
            al = g.on(1, .2 + k * .4); x = 1000 + k * 60; y = 260 + k * 92
            g.d.rounded_rectangle((x, y, x + 560, y + 76), 16, fill=mix(CARD, al), outline=mix(PURP, al), width=3)
            tx(g, x + 280, y + 38, ["view A", "view B on A", "view C on B"][k], S.MB(32), PURP, al, "mm")
        tx(g, 1400, 580, "views on views on views → hidden heavy joins", S.SB(30), RED, g.on(1, 1.6), "mm")
    if g.b >= 2:
        box(g, (110, 660, 1810, 800), GREEN, g.on(2, .2), "need the result stored?  a MATERIALIZED view", "it keeps the rows and refreshes them — a different tool", 38, 28)


# ------------------------------------------------------------------ 12 recap
WORDS = [("VIEW", "a saved SELECT with a name"), ("no rows", "it reads the table every time"), ("hide joins", "write the logic once"),
         ("hide columns", "GRANT the view, not the table"), ("simple view", "DML goes to the table"), ("GROUP BY view", "ORA-01732 on DML"),
         ("CHECK OPTION", "rows must stay in the WHERE"), ("SELECT *", "expanded at creation")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, .8), (0, 2.0), (0, 3.2), (1, .3), (1, 1.8), (1, 3.2), (2, .3), (2, 2.2)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [PURP, CYAN, GREEN, GREEN, YEL, RED, ORANGE, YEL][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "PL/SQL from zero: your first block", S.XB(60), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "What do you use views for? Tell me in the comments.", S.SN(36), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("Copied 12 times", WHITE, c_hook, [
        "Paid orders, with customer names and product titles. Three tables, two joins, one filter.",
        "Now this query is copied into *twelve* different reports.",
        "Then the rule changes: refunded orders must be left out. Now you have to find and edit *twelve* places.",
        "Or you write it *once*, and give it a name. That's a *view*."],
     [(0, .1, "data", dict(dur=1.4, amp=.12)), (1, .2, "whoosh", dict(amp=.25)), (1, 1.8, "click", dict(tone=.9)), (2, .2, "error", dict(amp=.3)),
      (3, .2, "success", dict(amp=.35))]),
    ("What is a view?", CYAN, c_what, [
        "A table *stores* rows.",
        "The view stores only a *query*. Here: customers, where city equals London.",
        "The view holds *zero* rows of its own. It's a window onto the table.",
        "So a view is simply a saved SELECT, with a name."],
     [(0, .4, "sub_hit", dict(amp=.25)), (1, .2, "whoosh", dict(amp=.25)), (2, .2, "sub_hit", dict(amp=.3)), (3, .2, "impact", dict(amp=.3))]),
    ("CREATE VIEW", PURP, c_create, [
        "Create or replace view london customers, as select {id|I D}, name, city, from customers, where city equals London. View created.",
        "Now you query it like a table. Select star from london customers. Ali and Rauf.",
        "Behind the scenes, Oracle puts the view's select into *your* query. It reads the table every time, so the data is always fresh."],
     [(0, .3, "data", dict(dur=2.3, amp=.12)), (0, 3.0, "success", dict(amp=.3)), (1, .1, "click", dict(tone=1.0)), (1, .9, "whoosh", dict(amp=.25)),
      (2, .2, "click", dict(tone=1.1))]),
    ("Hide the joins", GREEN, c_join, [
        "Back to our twelve reports. Put the three tables, the two joins and the filter *inside* a view, called paid orders.",
        "Now every report writes one simple line: select name and amount, from paid orders, where name equals Ali.",
        "When the rule changes, you edit the view *once*, and every report follows."],
     [(0, .1, "click", dict(tone=1.0)), (0, .3, "click", dict(tone=1.1)), (0, .5, "click", dict(tone=1.2)), (0, .8, "whoosh", dict(amp=.3)),
      (1, .9, "success", dict(amp=.3)), (2, .2, "impact", dict(amp=.3))]),
    ("Hide what they shouldn't see", RED, c_secure, [
        "Views are also about *security*. The employees table has a salary column.",
        "Create a view with only {id|I D} and name. No salary.",
        "Then grant select on the *view* to the reporting team. They see names, never salaries, and they have no rights on the table itself.",
        "So views can hide columns, like salary, and rows, with a WHERE."],
     [(0, .3, "sub_hit", dict(amp=.25)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, .8, "whoosh", dict(amp=.25)), (2, .1, "click", dict(tone=1.0)),
      (2, .8, "success", dict(amp=.35)), (3, .2, "click", dict(tone=1.1))]),
    ("Changing data through a view", YEL, c_dml, [
        "Can you update through a view? Update london customers, set name equals Alex, where {id|I D} equals one. One row updated.",
        "The change goes straight to the *table*. The view has no rows of its own.",
        "This works when every row of the view is exactly one row of the table."],
     [(0, .2, "data", dict(dur=1.4, amp=.12)), (0, 2.0, "sub_hit", dict(amp=.3)), (0, 2.2, "success", dict(amp=.3)), (1, .1, "whoosh", dict(amp=.25)),
      (2, .2, "click", dict(tone=1.0))]),
    ("When a view can't change", RED, c_agg, [
        "Now a view with GROUP BY: the number of customers per city. London two, Paris one.",
        "Update city counts, set count to five, where city equals Paris. Error: {*ORA-01732*|O R A zero one seven three two}. Data manipulation operation not legal on this view.",
        "With GROUP BY, DISTINCT or sums, Oracle can't know which table row to change."],
     [(0, 1.0, "whoosh", dict(amp=.25)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, 1.2, "error", dict(amp=.35)), (2, .2, "click", dict(tone=1.0))]),
    ("WITH CHECK OPTION", ORANGE, c_check, [
        "A strange one. Through london customers, move Ali to Paris. One row updated.",
        "And Ali disappears from the view. You changed a row you can no longer see.",
        "To stop that, add *with check option* to the view.",
        "Now the same update fails with {*ORA-01402*|O R A zero one four zero two}. Every row you insert or update must still fit the view's WHERE."],
     [(0, .2, "data", dict(dur=1.4, amp=.12)), (0, 2.2, "whoosh", dict(amp=.3)), (1, .2, "sub_hit", dict(amp=.3)), (2, .1, "data", dict(dur=1.0, amp=.12)),
      (2, .6, "success", dict(amp=.3)), (3, 1.0, "error", dict(amp=.35))]),
    ("WITH READ ONLY", GREEN, c_ro, [
        "Want a view that can *never* change data? Add *with read only*.",
        "Delete from staff public, and Oracle says {*ORA-42399*|O R A four two three nine nine}: cannot perform a DML operation on a read only view.",
        "Perfect for report views: read, never change."],
     [(0, .3, "click", dict(tone=1.0)), (1, .1, "data", dict(dur=.8, amp=.12)), (1, 1.0, "error", dict(amp=.35)), (2, .2, "success", dict(amp=.3))]),
    ("The SELECT star trap", PURP, c_star, [
        "Now, a view with select star from customers. When you create it, Oracle saves the *real* column list: {id|I D}, name, city.",
        "Later someone adds an email column to the table. The view still shows {id|I D}, name and city. No email.",
        "You have to create or replace the view again. The star is expanded when the view is *created*, not when it's used."],
     [(0, 1.0, "sub_hit", dict(amp=.25)), (1, .1, "data", dict(dur=1.0, amp=.12)), (1, 1.5, "error", dict(amp=.3)), (2, .1, "data", dict(dur=1.0, amp=.12)),
      (2, .9, "click", dict(tone=1.1))]),
    ("Is a view faster?", ORANGE, c_perf, [
        "One last myth: a view does *not* make a query faster. It runs its select every time you use it.",
        "And watch out for views built on views built on views. A simple-looking query can hide very heavy joins.",
        "If you need the result *stored*, that's a different tool: a *materialized* view. It keeps the rows, and refreshes them."],
     [(0, .1, "sub_hit", dict(amp=.3)), (1, .2, "click", dict(tone=1.0)), (1, .6, "click", dict(tone=1.1)), (1, 1.0, "click", dict(tone=1.2)),
      (1, 1.6, "error", dict(amp=.25)), (2, .2, "success", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. A view is a saved select with a name. It has no rows of its own, and reads the table every time. It hides joins, so you write the logic once.",
        "It hides columns and rows, so you grant the view, not the table. Through a simple view, changes go to the table. But a group by view gives {ORA-01732|O R A zero one seven three two}.",
        "With check option keeps rows inside the view's WHERE. And select star is expanded when the view is created.",
        "Next video: *PL/SQL from zero*, your first block. If this helped, subscribe, and tell me what you use views for."],
     [(0, .8, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .3, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL9"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long9_views.mp4", mode, seed=9)
