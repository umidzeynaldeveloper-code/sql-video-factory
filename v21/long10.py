"""Long video 10 (16:9): PL/SQL from zero — your first block. Why PL/SQL (SQL + logic inside the database), block
structure DECLARE/BEGIN/EXCEPTION/END, hello world + SET SERVEROUTPUT ON + the slash, variables and := vs =, %TYPE,
SELECT INTO (exactly one row), NO_DATA_FOUND / TOO_MANY_ROWS, the EXCEPTION section, IF/ELSIF/ELSE, FOR loops,
a cursor FOR loop over rows.
python3 v21/long10.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

ACC = [["1", "Ali", "250"], ["2", "Sara", "-40"], ["3", "Rauf", "80"]]


def acc(g, x, y, a=1.0, hl=(), ccol=None, fs=34, rh=68):
    return table3d(g, x, y, ["id", "name", "balance"], ACC, [90, 170, 190], rh=rh, a=a, fs=fs, col=CYAN, name="accounts", hl=hl,
                   ccol=ccol or (lambda i, c: RED if (c == 2 and ACC[i][2].startswith("-")) else None))


def console(g, r, lines, a=1.0, title="Output", col=GREEN):
    """a terminal-like output panel"""
    x0, y0, x1, y1 = r
    g.d.rounded_rectangle(r, 18, fill=mix((10, 14, 24), a), outline=mix((70, 80, 110), a), width=3)
    g.d.rounded_rectangle((x0, y0, x1, y0 + 44), 18, fill=mix((30, 36, 54), a))
    for k, c in enumerate((RED, YEL, GREEN)):
        g.d.ellipse((x0 + 20 + k * 26, y0 + 15, x0 + 34 + k * 26, y0 + 29), fill=mix(c, a))
    tx(g, x0 + 110, y0 + 22, title, S.SB(24), SOFT, a, "lm")
    for k, (s, al) in enumerate(lines):
        tx(g, x0 + 28, y0 + 80 + k * 46, s, S.MB(30), col, a * al, "lm")


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    acc(g, 110, 300, a=g.on(0))
    if g.b >= 1:
        for k, s in enumerate(("1. find the account", "2. is the balance below 0?", "3. then warn … else …")):
            al = g.on(1, .3 + k * .5)
            g.d.rounded_rectangle((760, 280 + k * 110, 1500, 370 + k * 110), 16, fill=mix(CARD, al), outline=mix(ORANGE, al), width=3)
            tx(g, 790, 325 + k * 110, s, S.SB(34), WHITE, al, "lm")
        tx(g, 1130, 640, "SQL alone: no IF, no variables, no loops", S.SB(32), RED, g.on(1, 2.0), "mm")
    if g.b >= 2:
        box(g, (110, 700, 1810, 840), GREEN, g.on(2, .2), "PL/SQL = SQL + logic", "variables, IF, loops, error handling — running inside the database", 44, 28)


# ------------------------------------------------------------------ 2 block structure
PARTS = [("DECLARE", "variables (optional)", PURP), ("BEGIN", "the steps (required)", GREEN),
         ("EXCEPTION", "if something goes wrong (optional)", RED), ("END;", "the end of the block", CYAN)]


def c_block(g):
    for k, (kw, d, c) in enumerate(PARTS):
        al = g.on(k, .2) if g.b >= k else 0.0
        y = 250 + k * 150
        g.d.rounded_rectangle((110, y, 900, y + 124), 20, fill=mix(CARD, al), outline=mix(c, al), width=4)
        tx(g, 150, y + 44, kw, S.MB(44), c, al, "lm")
        tx(g, 150, y + 94, d, S.SN(30), WHITE, al, "lm")
    if g.b >= 1:
        for k, (s, c) in enumerate((("ingredients", PURP), ("cooking steps", GREEN), ("plan B", RED))):
            al = g.on(1, .4 + k * .4)
            tx(g, 1300, 312 + k * 150, "recipe:  " + s, S.SB(38), c, al, "mm")
    if g.b >= 3:
        pill(g, 1300, 760, "a block without a name = an anonymous block", YEL, g.on(3, .4), 32, fill=True)


# ------------------------------------------------------------------ 3 hello world
def c_hello(g):
    sql_exec(g, 110, 250, ["BEGIN", "  DBMS_OUTPUT.PUT_LINE('Hello, world!');", "END;", "/"], a=g.on(0), fs=34, w=900,
             typed=g.at(0, .3, 2.2) if g.b == 0 else 1, done=[3] if g.b >= 1 else ())
    if g.b == 1:
        console(g, (1060, 250, 1810, 520), [("PL/SQL procedure successfully", 1), ("completed.", 1)], a=g.on(1, .3), col=SOFT)
        tx(g, 1435, 580, "… but where is Hello?", S.SB(34), ORANGE, g.on(1, 1.2), "mm")
    if g.b >= 2:
        sql_exec(g, 110, 560, ["SET SERVEROUTPUT ON"], a=g.on(2, .1), fs=34, w=900, done=[0])
        console(g, (1060, 250, 1810, 520), [("Hello, world!", 1), ("PL/SQL procedure successfully", .6), ("completed.", .6)], a=g.on(2, .8))
        tx(g, 560, 700, "turns the output on for your session", S.SN(30), SOFT, g.on(2, .9), "mm")
    if g.b >= 3:
        pill(g, 960, 820, "the  /  on its own line runs the block", CYAN, g.on(3, .2), 32, fill=True)


# ------------------------------------------------------------------ 4 variables
def c_vars(g):
    sql_exec(g, 110, 250, ["DECLARE", "  v_name   VARCHAR2(50) := 'Ali';", "  v_total  NUMBER := 0;", "BEGIN", "  v_total := v_total + 250;",
                           "  DBMS_OUTPUT.PUT_LINE(v_name || ': ' || v_total);", "END;", "/"], a=g.on(0), fs=30, w=1000, done=[7] if g.b >= 1 else ())
    if g.b >= 1:
        console(g, (1160, 250, 1810, 420), [("Ali: 250", 1)], a=g.on(1, .4))
    if g.b >= 2:
        box(g, (1160, 480, 1810, 620), YEL, g.on(2, .2), ":=  gives a value", "=  compares two values", 44, 30)
    if g.b >= 3:
        tx(g, 1485, 700, "||  glues text together", S.SB(32), CYAN, g.on(3, .2), "mm")


# ------------------------------------------------------------------ 5 %TYPE
def c_type(g):
    acc(g, 110, 300, a=g.on(0), hl=(), ccol=lambda i, c: YEL if c == 2 else None)
    sql_exec(g, 760, 260, ["DECLARE", "  v_balance accounts.balance%TYPE;"], a=g.on(0, .4), fs=32, w=900)
    if g.b >= 1:
        arrow(g, (760, 380), (590, 420), YEL, g.on(1, .1), w=4, head=16)
        box(g, (760, 440, 1810, 580), GREEN, g.on(1, .4), "same type as the column", "the column changes → your variable follows", 40, 28)
    if g.b >= 2:
        tx(g, 1285, 680, "no guessing NUMBER(10,2) or VARCHAR2(50) by hand", S.SB(32), SOFT, g.on(2, .2), "mm")


# ------------------------------------------------------------------ 6 SELECT INTO
def c_into(g):
    acc(g, 110, 300, a=g.on(0), hl=(0,) if g.at(0, 1.6, 1.7) >= 1 or g.b else ())
    sql_exec(g, 760, 250, ["DECLARE", "  v_balance accounts.balance%TYPE;", "BEGIN", "  SELECT balance INTO v_balance", "  FROM   accounts WHERE id = 1;",
                           "  DBMS_OUTPUT.PUT_LINE(v_balance);", "END;"], a=g.on(0, .1), fs=30, w=1000, done=[6] if g.b >= 1 else ())
    if g.b >= 1:
        console(g, (110, 600, 640, 720), [("250", 1)], a=g.on(1, .3))
        arrow(g, (580, 380), (760, 420), GREEN, g.on(1, .1), w=4, head=16)
    if g.b >= 2:
        pill(g, 1260, 680, "SELECT INTO needs exactly ONE row", YEL, g.on(2, .2), 34, fill=True)


# ------------------------------------------------------------------ 7 the two errors
def c_errs(g):
    sql_exec(g, 110, 250, ["SELECT balance INTO v_balance", "FROM   accounts WHERE id = 99;"], a=g.on(0), fs=32, w=900)
    box(g, (110, 400, 1810, 510), RED, g.on(0, 1.2), "ORA-01403: no data found", "0 rows — nothing to put into the variable", 36, 28, fill=(40, 16, 26))
    if g.b >= 1:
        sql_exec(g, 110, 570, ["SELECT balance INTO v_balance", "FROM   accounts;"], a=g.on(1, .1), fs=32, w=900)
        box(g, (110, 720, 1810, 830), RED, g.on(1, 1.2), "ORA-01422: exact fetch returns more than requested number of rows", "3 rows — one variable can hold only one value", 32, 28,
            fill=(40, 16, 26))


# ------------------------------------------------------------------ 8 EXCEPTION section
def c_exc(g):
    sql_exec(g, 110, 250, ["BEGIN", "  SELECT balance INTO v_balance", "  FROM   accounts WHERE id = 99;", "EXCEPTION", "  WHEN NO_DATA_FOUND THEN",
                           "    DBMS_OUTPUT.PUT_LINE('No such account');", "END;"], a=g.on(0), fs=30, w=1000, done=[6] if g.b >= 1 else ())
    g.glow((110, 250 + 3 * 43, 1110, 250 + 6 * 43 + 12), RED, g.only(0, 1.0, 2.2) * .4)
    if g.b >= 1:
        console(g, (1160, 250, 1810, 420), [("No such account", 1)], a=g.on(1, .4), col=YEL)
        tx(g, 1485, 470, "no crash — the block ends cleanly", S.SB(30), GREEN, g.on(1, 1.0), "mm")
    if g.b >= 2:
        box(g, (110, 640, 1810, 790), ORANGE, g.on(2, .2), "WHEN OTHERS THEN NULL;  hides every error", "catch only what you expect — let real problems surface", 36, 28)


# ------------------------------------------------------------------ 9 IF / ELSIF / ELSE
def c_if(g):
    sql_exec(g, 110, 250, ["IF v_balance < 0 THEN", "  DBMS_OUTPUT.PUT_LINE('Overdrawn');", "ELSIF v_balance < 100 THEN", "  DBMS_OUTPUT.PUT_LINE('Low');",
                           "ELSE", "  DBMS_OUTPUT.PUT_LINE('OK');", "END IF;"], a=g.on(0), fs=30, w=920)
    if g.b >= 1:
        res = [("Ali", "250", "OK", GREEN), ("Sara", "-40", "Overdrawn", RED), ("Rauf", "80", "Low", YEL)]
        for k, (n, b, r, c) in enumerate(res):
            al = g.on(1, .3 + k * .6); y = 270 + k * 130
            g.d.rounded_rectangle((1110, y, 1810, y + 104), 18, fill=mix(CARD, al), outline=mix(c, al), width=3)
            tx(g, 1140, y + 52, f"{n}  ({b})", S.MB(34), WHITE, al, "lm")
            tx(g, 1780, y + 52, r, S.SB(36), c, al, "rm")
    if g.b >= 2:
        tx(g, 960, 800, "ELSIF — with one E, no second E", S.SB(32), ORANGE, g.on(2, .2), "mm")


# ------------------------------------------------------------------ 10 loops
def c_loop(g):
    if g.b <= 1:
        sql_exec(g, 110, 250, ["FOR i IN 1 .. 3 LOOP", "  DBMS_OUTPUT.PUT_LINE('Step ' || i);", "END LOOP;"], a=g.on(0), fs=32, w=900, done=[2])
        n = min(3, int(g.at(0, .8, 2.6) * 3 + .999)) if g.b == 0 else 3
        console(g, (1110, 250, 1810, 470), [(f"Step {k + 1}", 1.0 if k < n else 0.0) for k in range(3)], a=g.on(0, .6))
        if g.b == 1:
            tx(g, 960, 620, "i counts by itself — no DECLARE needed", S.SB(34), CYAN, g.on(1, .2), "mm")
    else:
        sql_exec(g, 110, 250, ["FOR r IN (SELECT name, balance FROM accounts) LOOP", "  DBMS_OUTPUT.PUT_LINE(r.name || ' ' || r.balance);", "END LOOP;"],
                 a=g.on(2, .1), fs=30, w=1000, done=[2])
        console(g, (1160, 250, 1810, 470), [(f"{n} {b}", 1.0 if g.at(2, .8 + k * .4, 1.0 + k * .4) >= 1 or g.b > 2 else 0.0)
                                            for k, (_, n, b) in enumerate(ACC)], a=g.on(2, .6))
        if g.b >= 3:
            box(g, (110, 560, 1810, 700), GREEN, g.on(3, .2), "a cursor FOR loop: one row at a time", "r.name, r.balance — the columns of the current row", 40, 28)


# ------------------------------------------------------------------ 11 where it runs
def c_where(g):
    box(g, (110, 300, 560, 520), CYAN, g.on(0, .1), "your app", None, 44)
    box(g, (1360, 300, 1810, 520), PURP, g.on(0, .3), "the database", "PL/SQL runs here", 44, 28)
    if g.b == 0:
        for k in range(4):
            yy = 340 + k * 45
            arrow(g, (580, yy), (1340, yy), ORANGE, g.on(0, .6 + k * .3), w=3, head=12)
        tx(g, 960, 580, "query by query: many trips", S.SB(34), ORANGE, g.on(0, 1.8), "mm")
    else:
        arrow(g, (580, 410), (1340, 410), GREEN, g.on(1, .2), w=6, head=20)
        tx(g, 960, 580, "one block: one trip, the logic stays next to the data", S.SB(34), GREEN, g.on(1, .6), "mm")
    if g.b >= 2:
        pill(g, 960, 740, "give the block a name → a stored procedure", YEL, g.on(2, .2), 34, fill=True)


# ------------------------------------------------------------------ 12 recap
WORDS = [("DECLARE / BEGIN / END", "the shape of every block"), ("SERVEROUTPUT ON", "to see PUT_LINE"), ("/", "runs the block"),
         (":=", "gives a value"), ("%TYPE", "same type as the column"), ("SELECT INTO", "exactly one row"),
         ("EXCEPTION", "catch what you expect"), ("FOR … LOOP", "numbers or rows")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, .8), (0, 2.0), (0, 3.2), (1, .3), (1, 1.8), (1, 3.2), (2, .3), (2, 2.2)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [GREEN, CYAN, CYAN, YEL, PURP, GREEN, RED, ORANGE][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "Cursors from zero", S.XB(64), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "What was your first PL/SQL block? Tell me in the comments.", S.SN(36), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("SQL needs a brain", WHITE, c_hook, [
        "Every morning you check the accounts table.",
        "Find the account. Is the balance below zero? Then warn someone, otherwise do something else. Plain SQL has no if, no variables, and no loops.",
        "That's what {*PL/SQL*|P L sequel} adds: SQL plus logic, running right inside the database."],
     [(0, .2, "whoosh", dict(amp=.25)), (1, .3, "click", dict(tone=1.0)), (1, .8, "click", dict(tone=1.1)), (1, 1.3, "click", dict(tone=1.2)),
      (1, 2.0, "error", dict(amp=.25)), (2, .2, "success", dict(amp=.35))]),
    ("The shape of a block", GREEN, c_block, [
        "Every piece of PL/SQL is a *block*. First, declare, for your variables. It's optional.",
        "Then begin, with the steps. This part is required. Think of a recipe: ingredients, cooking steps, and a plan B.",
        "Exception is the plan B: what to do if something goes wrong. Also optional.",
        "And end, with a semicolon. A block without a name is called an *anonymous* block."],
     [(0, .2, "sub_hit", dict(amp=.25)), (1, .2, "sub_hit", dict(amp=.25)), (1, .4, "click", dict(tone=1.0)), (1, .8, "click", dict(tone=1.1)),
      (1, 1.2, "click", dict(tone=1.2)), (2, .2, "sub_hit", dict(amp=.25)), (3, .2, "sub_hit", dict(amp=.25)), (3, .4, "impact", dict(amp=.3))]),
    ("Hello, world", CYAN, c_hello, [
        "The smallest block: begin, {DBMS_OUTPUT.PUT_LINE|D B M S output dot put line}, hello world, end.",
        "Run it, and Oracle says: procedure successfully completed. But where is our hello?",
        "The output is switched off by default. Run *set server output on* once, and now you see it.",
        "And the slash on its own line is what actually runs the block in SQL Developer or SQL Plus."],
     [(0, .3, "data", dict(dur=1.9, amp=.12)), (1, .3, "click", dict(tone=1.0)), (1, 1.2, "error", dict(amp=.25)), (2, .1, "click", dict(tone=1.1)),
      (2, .8, "success", dict(amp=.35)), (3, .2, "click", dict(tone=1.2))]),
    ("Variables", PURP, c_vars, [
        "Variables live in the declare part. A name, a type, and a starting value: v name is {VARCHAR2|var char two} fifty, Ali. v total is a number, zero.",
        "In the steps, v total becomes v total plus two hundred fifty. The output: Ali, two fifty.",
        "Notice the two signs. Colon equals *gives* a value. A single equals *compares* two values.",
        "And two pipes glue text together."],
     [(0, .3, "data", dict(dur=1.5, amp=.12)), (1, .4, "success", dict(amp=.3)), (2, .2, "sub_hit", dict(amp=.3)), (3, .2, "click", dict(tone=1.1))]),
    ("%TYPE", YEL, c_type, [
        "A neat trick: v balance, accounts dot balance, {%TYPE|percent type}.",
        "Now the variable has *exactly* the type of the column. If the column changes one day, your variable follows.",
        "No guessing the type by hand."],
     [(0, .4, "click", dict(tone=1.0)), (1, .1, "whoosh", dict(amp=.25)), (1, .4, "success", dict(amp=.3)), (2, .2, "click", dict(tone=1.1))]),
    ("SELECT INTO", GREEN, c_into, [
        "Now let's read from the table. Select balance *into* v balance, from accounts, where {id|I D} equals one.",
        "The value two fifty moves from the table into the variable, and we print it.",
        "One rule: select into needs *exactly one* row."],
     [(0, .1, "data", dict(dur=1.4, amp=.12)), (0, 1.6, "sub_hit", dict(amp=.25)), (1, .1, "whoosh", dict(amp=.3)), (1, .3, "success", dict(amp=.3)),
      (2, .2, "impact", dict(amp=.3))]),
    ("Zero rows, too many rows", RED, c_errs, [
        "Ask for {id|I D} ninety nine. No such row, and you get {*ORA-01403*|O R A zero one four zero three}: no data found.",
        "Forget the WHERE, and three rows come back. That's {*ORA-01422*|O R A zero one four two two}: exact fetch returns more than requested number of rows."],
     [(0, 1.2, "error", dict(amp=.35)), (1, 1.2, "error", dict(amp=.35))]),
    ("The EXCEPTION section", ORANGE, c_exc, [
        "This is where the exception part helps. When no data found, then print: no such account.",
        "Now there is no crash. The block ends cleanly, with a clear message.",
        "But never write when others then null. It hides *every* error. Catch only what you expect, and let real problems surface."],
     [(0, 1.0, "sub_hit", dict(amp=.25)), (1, .4, "success", dict(amp=.35)), (2, .2, "error", dict(amp=.25))]),
    ("IF, ELSIF, ELSE", PURP, c_if, [
        "Now the logic. If the balance is below zero, overdrawn. Else if it's below a hundred, low. Otherwise, OK.",
        "Ali, two fifty: OK. Sara, minus forty: overdrawn. Rauf, eighty: low.",
        "Careful with the spelling: {ELSIF|E L S I F}, with only one E."],
     [(0, .2, "data", dict(dur=1.4, amp=.12)), (1, .3, "click", dict(tone=1.1)), (1, .9, "error", dict(amp=.2)), (1, 1.5, "click", dict(tone=1.0)),
      (2, .2, "sub_hit", dict(amp=.25))]),
    ("Loops", CYAN, c_loop, [
        "Loops repeat steps. For i in one to three, loop: print step, and the number.",
        "You don't even declare i. The loop creates it and counts by itself.",
        "Even better: loop over *rows*. For r in, then a select, loop. Each turn, r is one row of the result.",
        "That's a cursor for loop. r dot name and r dot balance are the columns of the current row."],
     [(0, .8, "click", dict(tone=1.0)), (0, 1.4, "click", dict(tone=1.1)), (0, 2.0, "click", dict(tone=1.2)), (1, .2, "sub_hit", dict(amp=.25)),
      (2, .8, "click", dict(tone=1.0)), (2, 1.2, "click", dict(tone=1.1)), (2, 1.6, "click", dict(tone=1.2)), (3, .2, "success", dict(amp=.3))]),
    ("Where it runs", GREEN, c_where, [
        "Why bother? Without PL/SQL, your app sends query after query to the database. Many trips.",
        "With a block, the whole logic goes in *one* trip, and runs right next to the data.",
        "And when you give a block a name and save it, it becomes a stored procedure."],
     [(0, .6, "whoosh", dict(amp=.2)), (0, 1.2, "whoosh", dict(amp=.2)), (1, .2, "success", dict(amp=.35)), (2, .2, "impact", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. Every block has the shape declare, begin, end. Set server output on to see your messages. And the slash runs the block.",
        "Colon equals gives a value. Percent type copies a column's type. And select into needs exactly one row.",
        "The exception part catches what you expect. And for loops repeat over numbers, or over rows.",
        "Next video: *cursors*, from zero. If this helped, subscribe, and tell me: what was your first PL/SQL block?"],
     [(0, .8, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .3, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL10"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long10_plsql_block.mp4", mode, seed=10)
