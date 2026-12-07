"""Long video 7 (16:9): LIKE from zero — % and _, patterns, case sensitivity, phone-book analogy, why a leading % cannot use
an index (INDEX RANGE SCAN vs TABLE ACCESS FULL), UPPER + function-based index, ESCAPE for a literal _, ORA-01424, NULL.
python3 v21/long7.py preview|check|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E

NAMES = ["Ali", "Alina", "Kamal", "Natali", "Sara"]


def ok(g, cx, cy, good, a, r=24):
    S.check(g, cx, cy, good, a, r)


def name_list(g, x, y, a, marks=None, dly=0.0, bt=0, w=300, fs=36, hl=None):
    """vertical list of customer names with optional ✓ / ✗ marks"""
    for i, n in enumerate(NAMES):
        al = a if a <= 0 else a
        yy = y + i * 92; r = (x, yy, x + w, yy + 76)
        lit = marks is not None and marks[i]
        col = GREEN if lit else (DIM if marks is not None else WHITE)
        g.d.rounded_rectangle(r, 14, fill=mix(CARD, al), outline=mix(GREEN if lit else (60, 70, 100), al), width=3)
        tx(g, x + 24, yy + 38, n, S.MB(fs), col if marks is not None else WHITE, al, "lm")
        if marks is not None:
            am = g.on(bt, dly + i * .25)
            ok(g, x + w - 36, yy + 38, lit, am, 20)


# ------------------------------------------------------------------ 1 hook
def c_hook(g):
    # a search box
    a0 = g.on(0)
    r = (110, 250, 900, 340)
    g.d.rounded_rectangle(r, 45, fill=mix(CARD, a0), outline=mix(CYAN, a0), width=4)
    typed = "ali"[:int(3 * g.at(0, .3, 1.2))] if g.b == 0 else "ali"
    g.d.ellipse((150, 279, 178, 307), outline=mix(CYAN, a0), width=4)
    g.d.line((174, 303, 188, 317), fill=mix(CYAN, a0), width=5)
    tx(g, 210, 295, typed, S.MB(40), WHITE, a0, "lm")
    tx(g, 505, 380, "5 000 000 customers", S.SB(30), SOFT, g.on(0, 1.0), "mm")
    if g.b >= 1:
        sql_exec(g, 110, 440, ["SELECT * FROM customers", "WHERE  name LIKE 'Ali%';"], a=g.on(1, .1), fs=36, w=900, done=[1])
        r1 = box(g, (1080, 450, 1810, 580), GREEN, g.on(1, 1.0), "0.01 s", "starts with Ali", 52, 30)
    if g.b >= 2:
        sql_exec(g, 110, 650, ["SELECT * FROM customers", "WHERE  name LIKE '%ali%';"], a=g.on(2, .1), fs=36, w=900)
        p = g.at(2, .6, 2.4)
        r2 = box(g, (1080, 660, 1810, 790), RED, g.on(2, .6), f"{9 * p:.1f} s" if g.b == 2 else "9.0 s", "contains ali", 52, 30)
    if g.b >= 3:
        pill(g, 960, 860, "one % moved to the front — 900× slower", YEL, g.on(3, .3), 34, fill=True)
        tx(g, 1700, 410, "example timings", S.SN(24), DIM, g.on(3, .3), "mm")


# ------------------------------------------------------------------ 2 what is LIKE
def c_what(g):
    sql_exec(g, 110, 240, ["WHERE name = 'Ali'"], a=g.on(0), fs=38, w=760)
    tx(g, 1260, 280, "= exact match only", S.SB(36), SOFT, g.on(0, .6), "mm")
    if g.b >= 1:
        sql_exec(g, 110, 400, ["WHERE name LIKE 'Ali%'"], a=g.on(1, .1), fs=38, w=760)
        tx(g, 1260, 440, "LIKE = match a pattern", S.SB(36), YEL, g.on(1, .6), "mm")
    if g.b >= 2:
        r = box(g, (110, 560, 900, 760), ORANGE, g.on(2, .2), "%", "any number of characters — even zero", 96, 30)
    if g.b >= 3:
        r = box(g, (1000, 560, 1810, 760), CYAN, g.on(3, .2), "_", "exactly ONE character", 96, 30)


# ------------------------------------------------------------------ 3 patterns
PATS = [("'Ali%'", "starts with Ali", [1, 1, 0, 0, 0]), ("'%li'", "ends with li", [1, 0, 0, 1, 0]),
        ("'%li%'", "contains li", [1, 1, 0, 1, 0]), ("'_li'", "3 letters, ends with li", [1, 0, 0, 0, 0])]


def c_pat(g):
    k = min(g.b, 3); pat, desc, marks = PATS[k]
    chip(g, 560, 290, 640, 100, "name LIKE " + pat, YEL, g.on(k, .1), 44)
    tx(g, 560, 380, desc, S.SB(34), SOFT, g.on(k, .3), "mm")
    name_list(g, 1100, 240, g.on(0), marks, dly=.6, bt=k, w=420)
    if k == 3:
        tx(g, 560, 560, "_ = one character", S.SB(36), CYAN, g.on(3, 1.0), "mm")
        tx(g, 560, 620, "Natali has 4 before 'li' → no", S.SN(30), DIM, g.on(3, 1.6), "mm")
    if k == 2:
        tx(g, 560, 560, "% on both sides = contains", S.SB(36), ORANGE, g.on(2, 1.2), "mm")


# ------------------------------------------------------------------ 4 case sensitive
def c_case(g):
    sql_exec(g, 110, 240, ["WHERE name LIKE 'ali%'"], a=g.on(0), fs=38, w=780)
    box(g, (110, 380, 890, 500), RED, g.on(0, 1.2), "no rows", "'ali' ≠ 'Ali'  — LIKE is case-sensitive", 44, 28)
    name_list(g, 1100, 240, g.on(0, .3), [0, 0, 0, 0, 0], dly=.6, bt=0, w=420)
    if g.b >= 1:
        sql_exec(g, 110, 580, ["WHERE UPPER(name) LIKE 'ALI%'"], a=g.on(1, .1), fs=38, w=780, done=[0])
        tx(g, 500, 740, "Ali ✓   Alina ✓", S.SB(36), GREEN, g.on(1, 1.0), "mm")


# ------------------------------------------------------------------ 5 phone book
def c_book(g):
    # a phone book: sorted pages A..Z
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    a0 = g.on(0)
    for i, L in enumerate(letters):
        x = 110 + i * 66; r = (x, 300, x + 58, 520)
        hot = (g.b == 1 and L == "A")
        scan = g.b == 2 and i <= int(26 * g.at(2, .6, 3.2))
        col = GREEN if hot else (RED if scan else (70, 80, 110))
        g.d.rounded_rectangle(r, 8, fill=mix(mix(col, .25, CARD), a0), outline=mix(col, a0), width=3)
        tx(g, x + 29, 410, L, S.MB(32), WHITE if (hot or scan) else SOFT, a0, "mm")
    tx(g, 960, 250, "a phone book — sorted by name", S.SB(34), SOFT, g.on(0, .4), "mm")
    if g.b >= 1:
        box(g, (110, 600, 900, 760), GREEN, g.on(1, .3), "names starting with 'Ali'", "open at A, read one page — done", 38, 28)
    if g.b >= 2:
        box(g, (1010, 600, 1810, 760), RED, g.on(2, .3), "names ending with 'li'", "read EVERY page, A to Z", 38, 28)


# ------------------------------------------------------------------ 6 index range scan vs full scan
IDX = ["Aleks", "Ali", "Alina", "Amir", "…", "Kamal", "…", "Natali", "…", "Sara"]


def c_index(g):
    a0 = g.on(0)
    tx(g, 330, 235, "index on name (sorted)", S.SB(30), CYAN, a0, "mm")
    for i, n in enumerate(IDX):
        y = 270 + i * 60; r = (130, y, 530, y + 52)
        inr = g.b == 0 and i in (1, 2)
        sc = g.b == 1 and i <= int(10 * g.at(1, .6, 3.0))
        col = GREEN if inr else (RED if sc else (70, 80, 110))
        g.d.rounded_rectangle(r, 10, fill=mix(mix(col, .25, CARD), a0), outline=mix(col, a0), width=2)
        tx(g, 155, y + 26, n, S.MB(28), WHITE, a0, "lm")
    if g.b == 0:
        chip(g, 1000, 300, 560, 90, "LIKE 'Ali%'", GREEN, g.on(0, .3), 40)
        tx(g, 1000, 400, "jump to 'Ali', stop after 'Alina'", S.SB(32), SOFT, g.on(0, .8), "mm")
        box(g, (700, 470, 1810, 590), GREEN, g.on(0, 1.4), "INDEX RANGE SCAN", "like  name >= 'Ali' AND name < 'Alj'", 40, 28)
    if g.b >= 1:
        chip(g, 1000, 300, 560, 90, "LIKE '%li'", RED, g.on(1, .1), 40)
        tx(g, 1000, 400, "the first letter is unknown …", S.SB(32), SOFT, g.on(1, .5), "mm")
        box(g, (700, 470, 1810, 590), RED, g.on(1, 1.4), "TABLE ACCESS FULL", "every row must be checked", 40, 28)
    if g.b >= 2:
        pill(g, 1255, 700, "first character is % or _  →  the index can't help", YEL, g.on(2, .3), 32, fill=True)


# ------------------------------------------------------------------ 7 UPPER + function-based index
def c_fbi(g):
    sql_exec(g, 110, 240, ["WHERE UPPER(name) LIKE 'ALI%'"], a=g.on(0), fs=36, w=800)
    if g.b == 0:
        box(g, (110, 380, 910, 500), RED, g.on(0, .8), "the index is on name, not UPPER(name)", "→ full scan again", 34, 28)
    if g.b >= 1:
        sql_exec(g, 110, 400, ["CREATE INDEX cust_name_up_ix", "ON customers (UPPER(name));"], a=g.on(1, .1), fs=36, w=800, done=[1])
        tx(g, 1360, 450, "function-based index", S.SB(36), GREEN, g.on(1, .8), "mm")
        tx(g, 1360, 500, "stores UPPER(name), sorted", S.SN(30), SOFT, g.on(1, 1.2), "mm")
    if g.b >= 2:
        box(g, (110, 640, 1810, 780), GREEN, g.on(2, .3), "UPPER(name) LIKE 'ALI%'  →  INDEX RANGE SCAN again", "the expression in WHERE must match the indexed expression", 36, 28)


# ------------------------------------------------------------------ 8 literal underscore + ESCAPE
CODES = ["A_1", "AB1", "AX1", "B_2"]


def c_escape(g):
    def codes(marks, bt, dly):
        for i, c in enumerate(CODES):
            y = 260 + i * 100; r = (1300, y, 1700, y + 82); lit = marks[i]
            g.d.rounded_rectangle(r, 14, fill=mix(CARD, g.on(0)), outline=mix(GREEN if lit else (60, 70, 100), g.on(0)), width=3)
            tx(g, 1330, y + 41, c, S.MB(38), GREEN if lit else DIM, g.on(0), "lm")
            ok(g, 1660, y + 41, lit, g.on(bt, dly + i * .25), 20)
    tx(g, 1500, 230, "product codes", S.SB(28), SOFT, g.on(0), "mm")
    if g.b <= 1:
        sql_exec(g, 110, 250, ["WHERE code LIKE 'A_1'"], a=g.on(0, .1), fs=38, w=800)
        tx(g, 500, 390, "you want exactly 'A_1' …", S.SB(34), SOFT, g.on(0, .8), "mm")
        codes([1, 1, 1, 0], 0 if g.b == 0 else 1, 1.4)
        if g.b == 1:
            box(g, (110, 470, 1100, 600), RED, g.on(1, .3), "_ is a wildcard → AB1 and AX1 match too", None, 36)
    if g.b >= 2:
        sql_exec(g, 110, 250, ["WHERE code LIKE 'A\\_1' ESCAPE '\\'"], a=g.on(2, .1), fs=38, w=900, done=[0])
        tx(g, 560, 390, "\\_  = a real underscore", S.SB(36), GREEN, g.on(2, .9), "mm")
        codes([1, 0, 0, 0], 2, 1.2)


# ------------------------------------------------------------------ 9 ORA-01424
def c_ora(g):
    cd = sql_exec(g, 110, 250, ["WHERE code LIKE 'A\\B%' ESCAPE '\\'"], a=g.on(0), fs=38, w=900, run=2 * g.at(0, 1.6, 2.2) if g.b == 0 else None)
    if g.b >= 0:
        r = box(g, (110, 420, 1810, 540), RED, g.on(0, 2.4), "ORA-01424: missing or illegal character following the escape character", None, 34, fill=(40, 16, 26))
        g.glow(r, RED, g.only(0, 0, 2.6) * .5)
    if g.b >= 1:
        for k, (t1, c1) in enumerate((("\\%  → a real %", GREEN), ("\\_  → a real _", GREEN), ("\\\\  → a real \\", GREEN), ("\\B  → error", RED))):
            chip(g, 330 + k * 420, 660, 380, 90, t1, c1, g.on(1, .3 + k * .5), 36)


# ------------------------------------------------------------------ 10 NULL
EMPN = [("Ali", "a@mail.az"), ("Sara", "NULL"), ("Kamal", "k@mail.az")]


def c_null(g):
    rows = [list(r) for r in EMPN]
    tb = table3d(g, 110, 260, ["name", "email"], rows, [220, 340], rh=80, a=g.on(0), fs=38, col=CYAN, name="customers",
                 ccol=lambda i, c: PURP if rows[i][c] == "NULL" else None)
    sql_exec(g, 830, 260, ["WHERE email LIKE '%'"], a=g.on(0, .4), fs=38, w=800)
    if g.b >= 0:
        box(g, (830, 420, 1630, 540), ORANGE, g.on(0, 1.4), "2 rows — Sara is missing", "NULL LIKE '%' = UNKNOWN", 38, 28)
    if g.b >= 1:
        sql_exec(g, 830, 600, ["WHERE email NOT LIKE '%@mail.az'"], a=g.on(1, .2), fs=34, w=900)
        tx(g, 1280, 760, "also skips NULL — add  OR email IS NULL", S.SB(32), PURP, g.on(1, 1.2), "mm")


# ------------------------------------------------------------------ 11 contains search
def c_text(g):
    if g.b == 0:
        box(g, (110, 250, 900, 400), GREEN, g.on(0, .2), "search box?", "prefer  'starts with'  →  LIKE 'Ali%'", 40, 30)
        box(g, (1020, 250, 1810, 400), ORANGE, g.on(0, 1.4), "small table?", "a full scan of 1 000 rows is fine", 40, 30)
    if g.b >= 1:
        tx(g, 960, 240, "real word search in big text: Oracle Text", S.SB(36), CYAN, g.on(1, .1), "mm")
        sql_exec(g, 110, 300, ["CREATE INDEX notes_txt_ix ON notes (body)", "INDEXTYPE IS CTXSYS.CONTEXT;"], a=g.on(1, .4), fs=34, w=1100, done=[1])
    if g.b >= 2:
        sql_exec(g, 110, 520, ["SELECT * FROM notes", "WHERE  CONTAINS(body, 'refund') > 0;"], a=g.on(2, .1), fs=34, w=1100, done=[1])
        box(g, (1280, 520, 1810, 700), GREEN, g.on(2, 1.0), "word index", "finds words fast", 40, 28)
        tx(g, 960, 820, "a different tool: it indexes words, not every substring", S.SN(30), SOFT, g.on(2, 1.8), "mm")


# ------------------------------------------------------------------ 12 recap
WORDS = [("%", "any number of characters"), ("_", "exactly one character"), ("case", "LIKE is case-sensitive"),
         ("'Ali%'", "INDEX RANGE SCAN — fast"), ("'%li'", "leading % → full scan"), ("UPPER(name)", "needs a function-based index"),
         ("ESCAPE", "\\_ for a real underscore"), ("NULL", "never matches LIKE '%'")]


def c_recap(g):
    if g.b <= 2:
        KB = [(0, .8), (0, 2.0), (0, 3.4), (1, .3), (1, 2.0), (1, 3.6), (2, .3), (2, 2.4)]
        for k, (kw, plain) in enumerate(WORDS):
            bk, dk = KB[k]; lit = 1.0 if g.b > bk else (pr(g.bt, dk, dk + .3) if g.b == bk else 0.0)
            col = [ORANGE, CYAN, YEL, GREEN, RED, GREEN, CYAN, PURP][k]
            x0 = 110 + (k // 4) * 870; y = 230 + (k % 4) * 150
            g.d.rounded_rectangle((x0, y, x0 + 830, y + 124), 22, fill=mix(CARD, 1), outline=mix(col, .25 + .75 * lit), width=3)
            badge(g, x0 + 60, y + 62, k + 1, col, .3 + .7 * lit, 30)
            tx(g, x0 + 115, y + 44, kw, S.MB(34), col, .3 + .7 * lit, "lm")
            tx(g, x0 + 115, y + 90, plain, S.SN(28), WHITE, lit, "lm")
    else:
        tx(g, 960, 250, "Next video", S.SB(48), DIM, g.on(3, .2), "mm")
        tx(g, 960, 350, "INSERT, UPDATE, DELETE from zero", S.XB(64), YEL, g.on(3, .5), "mm")
        p = 1 + .04 * math.sin(g.t * 7); bw, bh = 640 * p, 120 * p; ab = g.on(3, 1.0)
        g.d.rounded_rectangle((960 - bw / 2, 540 - bh / 2, 960 + bw / 2, 540 + bh / 2), 60, fill=mix(GREEN, ab))
        tx(g, 960, 540, "SUBSCRIBE", S.XB(56), INK, ab, "mm")
        tx(g, 960, 690, "Where does LIKE slow you down? Tell me in the comments.", S.SN(36), WHITE, g.on(3, 1.6), "mm")


SCENES = [
    ("Same LIKE, 900× slower", WHITE, c_hook, [
        "A search box. Someone types: ali. Your table has five million customers.",
        "Search for names that *start* with Ali: one hundredth of a second.",
        "Now search for names that *contain* ali, anywhere: nine seconds.",
        "One percent sign moved to the front, and the query is nine hundred times slower. Let's see why, from zero."],
     [(0, .3, "click", dict(tone=1.0)), (0, .6, "click", dict(tone=1.1)), (0, .9, "click", dict(tone=1.2)), (1, .1, "data", dict(dur=1.0, amp=.15)),
      (1, 1.0, "success", dict(amp=.3)), (2, .6, "riser", dict(dur=1.8, amp=.2)), (2, 2.4, "error", dict(amp=.3)), (3, .3, "impact", dict(amp=.35))]),
    ("What is LIKE?", CYAN, c_what, [
        "With equals, the name must be *exactly* Ali.",
        "*LIKE* compares the name with a *pattern*.",
        "The pattern has two special characters. The *percent sign* means: any number of characters. Even zero.",
        "And the *underscore* means: exactly *one* character."],
     [(0, .1, "click", dict(tone=1.0)), (1, .1, "click", dict(tone=1.1)), (2, .2, "sub_hit", dict(amp=.3)), (3, .2, "sub_hit", dict(amp=.3))]),
    ("Four patterns", YEL, c_pat, [
        "Ali, percent: names that *start* with Ali. Ali and Alina.",
        "Percent, li: names that *end* with li. Ali and Natali.",
        "Percent on *both* sides means *contains*. Ali, Alina, and Natali.",
        "Underscore, li: exactly one character, then li. Only Ali. Natali has four letters before li."],
     [(0, .6, "click", dict(tone=1.0)), (1, .6, "click", dict(tone=1.1)), (2, .6, "click", dict(tone=1.2)), (3, .6, "click", dict(tone=1.3))]),
    ("Case matters", ORANGE, c_case, [
        "Careful: in Oracle, LIKE is *case sensitive*. The lowercase pattern, A, L, I, percent, finds *nothing*, because the names start with a capital A.",
        "The usual fix: compare in capitals. Wrap the name in UPPER, and search for capital A, L, I, percent."],
     [(0, 1.2, "error", dict(amp=.3)), (1, .1, "data", dict(dur=1.0, amp=.15)), (1, 1.0, "success", dict(amp=.3))]),
    ("A phone book", ORANGE, c_book, [
        "Now, why is a leading percent so slow? Think of a *phone book*. It's sorted by name.",
        "Names that *start* with Ali? Open the book at A, read one page, done.",
        "Names that *end* with li? The book is sorted by the *first* letter, not the last. You have to read *every page*, from A to Z."],
     [(0, .2, "whoosh", dict(amp=.3)), (1, .3, "success", dict(amp=.3)), (2, .6, "riser", dict(dur=2.6, amp=.2)), (2, 3.2, "error", dict(amp=.25))]),
    ("Why the index can't help", GREEN, c_index, [
        "An index is exactly that phone book: names, *sorted*. With Ali percent, Oracle jumps straight to Ali, and stops after Alina. That's an *index range scan*.",
        "With percent li, the *first* letter is unknown. There's no place to jump to. So Oracle checks every row: a *full table scan*.",
        "Oracle's own rule: if the pattern starts with percent or underscore, the index can't improve performance."],
     [(0, .3, "click", dict(tone=1.1)), (0, 1.4, "success", dict(amp=.3)), (1, .1, "click", dict(tone=.9)), (1, .6, "riser", dict(dur=2.4, amp=.2)),
      (1, 1.4, "error", dict(amp=.25)), (2, .3, "impact", dict(amp=.3))]),
    ("UPPER and the index", CYAN, c_fbi, [
        "Remember the UPPER fix for case? It has a catch: the index is on *name*, not on upper of name. So Oracle can't use it.",
        "The fix: a *function based index*. It stores upper of name, already sorted.",
        "Now upper of name like A L I percent is an index range scan again. The expression in WHERE must match the indexed expression."],
     [(0, .8, "error", dict(amp=.25)), (1, .1, "data", dict(dur=1.2, amp=.15, rate=20)), (1, .8, "success", dict(amp=.3)), (2, .3, "impact", dict(amp=.3))]),
    ("A real underscore", PURP, c_escape, [
        "Next trap. You want the product code A, underscore, one. Exactly that.",
        "But underscore is a *wildcard*. So A B one and A X one match too.",
        "The fix: *ESCAPE*. Put a backslash before the underscore, and say ESCAPE backslash. Now it's a real underscore, and only A underscore one matches."],
     [(0, .1, "click", dict(tone=1.0)), (0, 1.4, "click", dict(tone=1.1)), (1, .3, "error", dict(amp=.3)), (2, .1, "data", dict(dur=1.0, amp=.15)),
      (2, 1.2, "success", dict(amp=.35))]),
    ("ORA-01424", RED, c_ora, [
        "But after the escape character, Oracle accepts only three things. Put a normal letter there, and you get {*ORA-01424*|O R A zero one four two four}: missing or illegal character following the escape character.",
        "Backslash percent is a real percent. Backslash underscore is a real underscore. Two backslashes are a real backslash. Anything else is an error."],
     [(0, 1.6, "click", dict(tone=1.0)), (0, 2.4, "error", dict(amp=.35)), (1, .3, "click", dict(tone=1.0)), (1, .8, "click", dict(tone=1.1)),
      (1, 1.3, "click", dict(tone=1.2)), (1, 1.8, "error", dict(amp=.2))]),
    ("LIKE and NULL", PURP, c_null, [
        "Last one. Email like percent should match *everything*, right? But Sara has no email: NULL. And NULL like anything is *unknown*, so she's gone.",
        "NOT LIKE skips NULL too. If you need those rows, add: or email is null."],
     [(0, 1.4, "sub_hit", dict(amp=.3)), (1, .2, "data", dict(dur=1.0, amp=.15)), (1, 1.2, "click", dict(tone=1.0))]),
    ("Contains search, done right", CYAN, c_text, [
        "So what do you do about contains searches? First, ask if you really need one. For a search box, starts with is often enough. And on a small table, a full scan is perfectly fine.",
        "For real word search inside big text, like notes or descriptions, Oracle has *Oracle Text*. You create a special index type, called a context index.",
        "Then you query it with *CONTAINS*. It finds words from its own word index, without scanning every row. It's a different tool: it indexes words, not every piece of a string."],
     [(0, .2, "click", dict(tone=1.0)), (0, 1.4, "click", dict(tone=1.1)), (1, .4, "data", dict(dur=1.2, amp=.15)), (2, .1, "data", dict(dur=1.0, amp=.15)),
      (2, 1.0, "success", dict(amp=.3))]),
    ("Remember", GREEN, c_recap, [
        "Let's recap. Percent means any number of characters. Underscore means exactly one. And LIKE is case sensitive.",
        "A pattern that starts with letters can use the index. A leading percent means a full scan. And upper of name needs a function based index.",
        "Use ESCAPE to search for a real underscore or percent. And NULL never matches LIKE.",
        "Next video: *INSERT, UPDATE and DELETE*, from zero. If this helped, subscribe, and tell me where LIKE slows you down."],
     [(0, .8, "click", dict(tone=1.0)), (1, .3, "click", dict(tone=1.1)), (2, .3, "click", dict(tone=1.2)),
      (3, .5, "impact", dict(amp=.35)), (3, 1.0, "success", dict(amp=.3))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode in ("preview", "check") else "final")
    cfg = dict(E.PRESETS[preset]); out = "/home/claude/v21out/outL7"
    os.makedirs(out, exist_ok=True); os.makedirs("/home/claude/v2", exist_ok=True)
    st = Stage21(1920, 1080, 30, cfg=cfg)
    run21(SCENES, st, out, "/home/claude/v2/long7_like.mp4", mode, seed=7)
