"""AZ reels 2-7 (9:16, Azerbaijani, text-led, no narration). One trap + one fix per video.
python3 v21/az_set.py <az2..az7> preview|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from az1 import *             # noqa: F401,F403  (engine + ReadingProvider)
import engine as E


def code(g, y, lines, k=0, d=0.0, fs=42, t=1.4, a=1.0, x=50, w=980):
    """SQL block that types itself at beat k, delay d"""
    return sql_exec(g, x, y, lines, a=g.on(k, d) * a, fs=fs, w=w, typed=g.at(k, d, d + t) if g.b == k else 1)


def outro(g, y, l1, l2, k, d=.1, ask="Yadda saxla, lazım olacaq"):
    a = g.on(k, d); r = box(g, (60, y, 1020, y + 230), YEL, a, None)
    tx(g, 540, y + 78, l1, S.fit(l1, S.XB, 54, 900), YEL, a, "mm")
    tx(g, 540, y + 155, l2, S.fit(l2, S.XB, 54, 900), WHITE, g.on(k, d + .5), "mm")
    g.glow(r, YEL, a * .35)
    pill(g, 540, y + 330, ask, GREEN, g.on(k, d + 1.3), 44, fill=True)
    tx(g, 540, y + 425, "Azərbaycanca SQL: izlə", S.SB(40), SOFT, g.on(k, d + 1.7), "mm")


def big(g, y, val, lab, col, a):
    tx(g, 540, y, val, S.XB(120), col, a, "mm"); tx(g, 540, y + 100, lab, S.SB(44), WHITE, a, "mm")


SF = lambda *e: list(e)
DT = dict(dur=1.2, amp=.2)

# =================================================================== AZ2: join fan-out (quiz)
Q2 = ["SELECT SUM(o.amount)", "FROM   orders o", "JOIN   order_items i", "ON     i.order_id = o.id;"]
F2 = ["SELECT SUM(o.amount)", "FROM   orders o", "WHERE  EXISTS (", "  SELECT 1 FROM order_items i", "  WHERE  i.order_id = o.id);"]


def a2_quiz(g):
    code(g, 300, Q2, fs=46)
    tb = table3d(g, 90, 700, ["orders.id", "amount"], [("1", "100"), ("2", "50")], [440, 440], rh=80, a=g.on(0, .8), fs=42, name="orders")
    pill(g, 540, tb.bottom + 80, "gözlənən cəm: 150", GREEN, g.on(0, 1.8), 44)
    if g.b >= 1:
        big(g, tb.bottom + 230, "250", "Oracle-un cavabı", RED, g.on(1, .1))


def a2_count(g):
    code(g, 300, Q2, fs=46)
    n = max(1, 5 - int(g.bt)); f = g.bt % 1; a = g.on(0, .1, .2)
    g.d.ellipse((340, 720, 740, 1120), fill=mix(CARD, a), outline=mix(OFFB, a), width=16)
    g.d.arc((340, 720, 740, 1120), -90, -90 + 360 * (1 - clamp(g.bt / 5)), fill=mix(YEL, a), width=20)
    tx(g, 540, 920, str(n), S.XB(int(210 - 40 * f)), YEL, a, "mm")
    tx(g, 540, 1210, "Cavabı şərhdə yaz", S.SB(50), WHITE, a, "mm")


def a2_why(g):
    tb = table3d(g, 60, 380, ["order_id", "məhsul", "amount"], [("1", "klaviatura", "100"), ("1", "siçan", "100"), ("2", "kabel", "50")],
                 [270, 390, 290], rh=92, a=g.on(0), fs=42, name="JOIN-dən sonra", hl=(0, 1) if g.bt > 1.4 or g.b else (), hlcol=RED)
    for i in (0, 1): g.glow(tb.cell(i, 2), RED, g.on(0, 1.5) * (.4 + .3 * g.pulse()))
    box(g, (90, 830, 990, 980), RED, g.on(0, 1.8), "100 + 100 + 50 = 250", None, 60)
    tx(g, 540, 1070, "1-ci sifariş iki dəfə toplandı", S.SB(48), WHITE, g.on(0, 2.3), "mm")


def a2_fix(g):
    cd = code(g, 290, F2, fs=44, t=1.8)
    big(g, 740, "150", "hər sifariş bir dəfə", GREEN, g.on(0, 1.9))
    if g.b >= 1: outro(g, 900, "JOIN sətirləri çoxalda bilər.", "SUM-dan əvvəl sətirləri say.", 1)


AZ2 = [
    ("Xətanı tap", YEL, a2_quiz, ["İki sifariş var: 100 və 50 manat. Cəm *150* olmalıdır.", "Sorğu isə *250* göstərir. Niyə?"],
     SF((0, .1, "data", DT), (0, 1.8, "click", dict(amp=.4)), (1, .1, "error", dict(amp=.45)))),
    ("5 saniyən var", ORANGE, a2_count, ["Səhv hansı sətirdədir? Videonu dayandır, bir də oxu, *cavabını yaz*."],
     SF(*[(0, float(i), "click", dict(tone=.9 + .1 * i, amp=.45)) for i in range(5)], (0, 5.0, "impact", dict(amp=.4)))),
    ("Cavab: JOIN", RED, a2_why, ["Birinci sifarişdə *iki məhsul* var. JOIN həmin sifarişi iki sətir edir, məbləğ də iki dəfə toplanır."],
     SF((0, .1, "whoosh", dict(amp=.35)), (0, 1.5, "error", dict(amp=.4)))),
    ("Həll: EXISTS", GREEN, a2_fix, ["Məhsulu olan sifariş lazımdırsa, *EXISTS* kifayətdir. O, sətirləri çoxaltmır.", "Cəm şübhəli görünürsə, əvvəl JOIN-dən sonrakı *sətir sayına* bax."],
     SF((0, .1, "data", DT), (0, 1.9, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ3: NOT IN + NULL
Q3 = ["SELECT name", "FROM   customers", "WHERE  id NOT IN (", "  SELECT customer_id", "  FROM   blacklist);"]
F3 = ["SELECT c.name", "FROM   customers c", "WHERE  NOT EXISTS (", "  SELECT 1 FROM blacklist b", "  WHERE  b.customer_id = c.id);"]


def a3_hook(g):
    code(g, 300, Q3, fs=46)
    big(g, 850, "0 sətir", "nə nəticə, nə xəta", RED, g.on(0, 1.5))
    if g.b >= 1:
        for i, s in enumerate(("1  Aysel", "2  Murad", "3  Nigar")):
            chip(g, 200 + i * 340, 1100, 310, 100, s, CYAN, g.on(1, .1 + i * .2), 40)
        pill(g, 540, 1240, "Aysel və Nigar çıxmalı idi", YEL, g.on(1, 1.1), 44)


def a3_why(g):
    tx(g, 540, 350, "blacklist.customer_id", S.MB(44), CYAN, g.on(0), "mm")
    chip(g, 340, 470, 300, 130, "2", CYAN, g.on(0, .2), 64)
    r = chip(g, 740, 470, 300, 130, "NULL", PURP, g.on(0, .7), 64, tcol=PURP); g.glow(r, PURP, g.on(0, .8) * (.4 + .3 * g.pulse()))
    if g.b >= 1:
        rows = [("1 <> 2", "TRUE", GREEN), ("1 <> NULL", "naməlum", PURP), ("TRUE AND naməlum", "naməlum", PURP)]
        for i, (l, r_, c) in enumerate(rows):
            y = 680 + i * 135; al = g.on(1, .1 + i * .8)
            chip(g, 330, y, 540, 108, l, OFFB, al, 44); arrow(g, (612, y), (680, y), WHITE, al, 1, 7, 20); chip(g, 845, y, 310, 108, r_, c, al, 44, tcol=c)
        box(g, (70, 1080, 1010, 1210), RED, g.on(1, 2.8), "WHERE yalnız TRUE olanı buraxır", None, 46)


def a3_fix(g):
    code(g, 290, F3, fs=44, t=1.8)
    for i, s in enumerate(("Aysel", "Nigar")):
        r = chip(g, 330 + i * 420, 740, 370, 110, s + " ✓", GREEN, g.on(0, 2.0 + i * .3), 50, mono=False, tcol=GREEN)
        g.glow(r, GREEN, g.on(0, 2.1) * .4)
    if g.b >= 1: outro(g, 860, "Alt sorğuda NULL ola bilərsə,", "NOT IN yox, NOT EXISTS yaz.", 1)


AZ3 = [
    ("0 sətir. Xəta da yoxdur.", WHITE, a3_hook, ["Qara siyahıda olmayan müştəriləri axtarırsan. Nəticə *boşdur*.", "Halbuki üç müştəridən yalnız *biri* qara siyahıdadır."],
     SF((0, .1, "data", DT), (0, 1.5, "error", dict(amp=.45)), (1, .1, "click", dict(amp=.4)), (1, 1.1, "sub_hit", dict(amp=.4)))),
    ("Səbəb: bir dənə NULL", PURP, a3_why, ["Qara siyahıda bir sətrin müştəri nömrəsi *boşdur*.", "NULL ilə müqayisə nə doğrudur, nə yanlış: *naməlumdur*. Ona görə heç bir müştəri keçmir."],
     SF((0, .1, "whoosh", dict(amp=.35)), (0, .7, "sub_hit", dict(amp=.45)), (1, .1, "click", dict(amp=.4)), (1, .9, "click", dict(amp=.4)), (1, 1.7, "click", dict(amp=.4)), (1, 2.8, "error", dict(amp=.4)))),
    ("Həll: NOT EXISTS", GREEN, a3_fix, ["*NOT EXISTS* yalnız uyğun sətir axtarır, NULL ona mane olmur.", "Bu səhv xəta vermir, ona görə *aylarla* gizli qala bilər."],
     SF((0, .1, "data", DT), (0, 2.0, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ4: DELETE without WHERE -> flashback query
F4 = ["INSERT INTO orders", "SELECT * FROM orders", "AS OF TIMESTAMP", "  SYSTIMESTAMP", "  - INTERVAL '10' MINUTE;"]


def a4_hook(g):
    cd = code(g, 300, ["DELETE FROM orders;", "COMMIT;"], fs=56, t=1.0)
    gone = g.at(0, 1.3, 2.4)
    for i in range(20):
        p = clamp(gone * 2.2 - i * .06); x = 90 + (i % 5) * 184; y = 560 + (i // 5) * 100 + 160 * p * p
        al = g.on(0) * (1 - p)
        if al > .02: g.d.rounded_rectangle((x, y, x + 164, y + 78), 14, fill=mix(mix(CYAN, .25, CARD), al), outline=mix(CYAN, al), width=3)
    if gone > .8: big(g, 720, "0", "orders cədvəlində qalan sətir", RED, g.on(0, 2.2))
    if g.b >= 1: box(g, (90, 960, 990, 1130), RED, g.on(1, .1), "WHERE unudulub", "ROLLBACK artıq kömək etmir", 60, 44)


def a4_undo(g):
    a = g.on(0); g.d.line((100, 640, 980, 640), fill=mix(OFFB, a), width=10)
    for x, t, s, c in ((160, "14:00", "10 000 sətir", GREEN), (540, "14:05", "DELETE", RED), (920, "14:10", "indi", YEL)):
        g.d.ellipse((x - 20, 620, x + 20, 660), fill=mix(c, a)); tx(g, x, 580, t, S.MB(46), c, a, "mm"); tx(g, x, 710, s, S.SB(38), WHITE, a, "mm")
    p = g.at(0, 1.2, 2.4)
    if p > 0:
        x = lerp(920, 160, p); r = (x - 44, 400, x + 44, 488)
        tx(g, 540, 380, "vaxtı geri çəkirik", S.SB(46), CYAN, g.on(0, 1.2), "mm")
        g.d.polygon([(x - 34, 480), (x + 20, 440), (x + 20, 520)], fill=mix(CYAN, a)); g.glow((x - 34, 440, x + 20, 520), CYAN, a * .8)
    cyl25(g, 540, 960, 420, 230, PURP, g.on(0, 1.6), "UNDO", "köhnə məlumat burada", 56, fill=.6)
    tx(g, 540, 1200, "silinən sətirlər bir müddət qalır", S.SB(44), WHITE, g.on(0, 2.2), "mm")


def a4_fix(g):
    code(g, 290, F4, fs=48, t=1.8)
    pill(g, 540, 775, "10 000 sətir geri qayıtdı", GREEN, g.on(0, 2.2), 48, fill=True)
    if g.b >= 1:
        box(g, (60, 850, 1020, 990), ORANGE, g.on(1, .1), "Tez ol: UNDO silinə bilər", "TRUNCATE-dən sonra bu üsul işləmir", 48, 38)
    if g.b >= 2: 
        r = box(g, (60, 1030, 1020, 1180), YEL, g.on(2, .1), "Əvvəl SELECT, sonra DELETE", None, 56); g.glow(r, YEL, g.on(2, .1) * .35)
        pill(g, 540, 1260, "Bunu yadda saxla. Bir gün lazım olacaq", GREEN, g.on(2, .9), 38, fill=True)


AZ4 = [
    ("WHERE yazmağı unutdum", RED, a4_hook, ["Bir sətir silmək istəyirdin. *Hamısı* silindi.", "Üstəlik COMMIT də etmisən. Panika *vaxtı deyil*."],
     SF((0, .1, "data", dict(dur=.9, amp=.2)), (0, 1.3, "whoosh", dict(amp=.45)), (0, 2.2, "impact", dict(amp=.5)), (1, .1, "error", dict(amp=.4)))),
    ("Oracle keçmişi xatırlayır", PURP, a4_undo, ["Oracle dəyişən məlumatın köhnə halını *UNDO-da* saxlayır. Cədvələ 10 dəqiqə əvvəlki vaxtla baxmaq olar."],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, 1.2, "sweep", dict(amp=.4)), (0, 1.6, "sub_hit", dict(amp=.45)))),
    ("Həll: AS OF TIMESTAMP", GREEN, a4_fix, ["Cədvəlin keçmiş halını oxu və silinənləri *geri yaz*.", "UNDO-nun yeri bitəndə köhnə məlumat itir. *Gecikmə*.", "Ən yaxşı müdafiə: əvvəl eyni WHERE ilə *SELECT* et."],
     SF((0, .1, "data", dict(dur=1.7, amp=.2)), (0, 2.2, "success", dict(amp=.45)), (1, .1, "error", dict(amp=.3)), (2, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ5: BETWEEN loses the last day
Q5 = ["SELECT SUM(amount)", "FROM   payments", "WHERE  paid_at BETWEEN", "       DATE '2026-11-01'", "   AND DATE '2026-11-30';"]
F5 = ["WHERE  paid_at >= DATE '2026-11-01'", "AND    paid_at <  DATE '2026-12-01';"]


def cal(g, y, a, bad=0.0, ok=0.0):
    for i in range(30):
        x = 80 + (i % 7) * 134; yy = y + (i // 7) * 100; al = a * pr(g.bt if g.b == 0 else 9, .3 + i * .03, .6 + i * .03); last = i == 29
        c = mix(GREEN, ok, mix(RED, bad, CYAN)) if last else CYAN
        r = (x, yy, x + 118, yy + 84); g.d.rounded_rectangle(r, 14, fill=mix(mix(c, .25, CARD), al), outline=mix(c, al), width=4)
        tx(g, x + 59, yy + 42, str(i + 1), S.MB(38), WHITE, al, "mm")
        if last and (bad or ok): g.glow(r, c, al * .8)


def a5_hook(g):
    code(g, 290, Q5, fs=44)
    if g.b == 0: tx(g, 540, 700, "Noyabrın hesabatı", S.SB(46), CYAN, g.on(0, .3), "mm")
    else: tx(g, 540, 700, "30 noyabr haradadır?", S.SB(50), RED, g.on(1, .1), "mm")
    cal(g, 760, 1, bad=g.at(1, .1, .6))


def a5_why(g):
    box(g, (90, 330, 990, 480), YEL, g.on(0), "DATE '2026-11-30'", "= 30 noyabr, saat 00:00:00", 52, 44)
    a = g.on(0, .8); y = 760
    tx(g, 540, 620, "30 noyabr", S.SB(48), WHITE, a, "mm")
    g.d.rounded_rectangle((90, y - 40, 990, y + 40), 20, fill=mix(mix(RED, .35, CARD), a)); g.d.rectangle((90, y - 60, 102, y + 60), fill=mix(GREEN, a))
    for x, s in ((96, "00:00"), (540, "12:00"), (984, "23:59")): tx(g, clamp(x, 160, 920), y + 90, s, S.MB(38), DIM, a, "mm")
    if g.b >= 1:
        for i, (x, s) in enumerate(((330, "09:15"), (560, "13:40"), (800, "18:05"))):
            al = g.on(1, .2 + i * .4); g.d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=mix(WHITE, al)); chip(g, x, 990, 200, 90, s, RED, al, 42)
            g.d.line((x, y + 125, x, 940), fill=mix(RED, al), width=4)
        tx(g, 540, 1130, "bu ödənişlər hesabata düşmür", S.SB(48), RED, g.on(1, 1.6), "mm")


def a5_fix(g):
    code(g, 300, F5, fs=42, t=1.5)
    if g.b == 0: cal(g, 560, g.on(0, .4), ok=g.at(0, 1.6, 2.0)); 
    if g.b == 0: pill(g, 540, 1160, "30 noyabr tam daxildir", GREEN, g.on(0, 2.0), 46, fill=True)
    if g.b >= 1: outro(g, 620, "Başlanğıc: böyük və ya bərabər.", "Son: növbəti ayın 1-dən kiçik.", 1)


AZ5 = [
    ("Ayın son günü hara itdi?", WHITE, a5_hook, ["Noyabr üçün hesabat. Sorğu *düzgün* görünür.", "Amma ayın *son günü* demək olar ki, tam itib."],
     SF((0, .1, "data", DT), (1, .1, "error", dict(amp=.45)))),
    ("Səbəb: saat 00:00", ORANGE, a5_why, ["Tarixdə saat yazmayanda Oracle onu *gecə yarısı* kimi götürür.", "Yəni 30 noyabrda gecə yarısından *sonra* olan hər şey kənarda qalır."],
     SF((0, .1, "whoosh", dict(amp=.35)), (0, .8, "sub_hit", dict(amp=.4)), (1, .2, "click", dict(amp=.4)), (1, .6, "click", dict(amp=.4)), (1, 1.0, "click", dict(amp=.4)), (1, 1.6, "error", dict(amp=.4)))),
    ("Həll: növbəti ayın 1-i", GREEN, a5_fix, ["BETWEEN yerinə növbəti ayın *birindən kiçik* yaz.", "Ayın 28, 30 və ya 31 gün olması artıq *fərq etmir*."],
     SF((0, .1, "data", DT), (0, 1.6, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ6: LEFT JOIN + WHERE
Q6 = ["SELECT c.name, o.amount", "FROM   customers c", "LEFT JOIN orders o", "  ON   o.customer_id = c.id", "WHERE  o.status = 'PAID';"]
F6 = ["SELECT c.name, o.amount", "FROM   customers c", "LEFT JOIN orders o", "  ON   o.customer_id = c.id", "  AND  o.status = 'PAID';"]


def a6_tb(g, y, a, rows, **k):
    return table3d(g, 90, y, ["name", "amount"], rows, [440, 440], rh=84, a=a, fs=42, **k)


def a6_hook(g):
    code(g, 290, Q6, fs=44)
    if g.b == 0:
        tx(g, 540, 720, "gözləyirik: 3 müştəri", S.SB(50), CYAN, g.on(0, 1.4), "mm")
        for i, s in enumerate(("Aysel", "Murad", "Nigar")): chip(g, 200 + i * 340, 840, 310, 110, s, CYAN, g.on(0, 1.5 + i * .2), 46, mono=False)
    else:
        a6_tb(g, 740, g.on(1, .1), [("Aysel", "100")], name="nəticə")
        r = box(g, (90, 990, 990, 1140), RED, g.on(1, .8), "Murad və Nigar yoxdur", None, 56); g.glow(r, RED, g.on(1, .8) * .4)


def a6_why(g):
    rows = [("Aysel", "PAID"), ("Murad", "NEW"), ("Nigar", "NULL")]
    k = g.at(1, .5, 1.3) if g.b >= 1 else 0
    tb = table3d(g, 90, 390, ["name", "status"], rows, [440, 440], rh=96, a=g.on(0), fs=46, name="LEFT JOIN-dən sonra",
                 ra=lambda i: 1 if i == 0 else 1 - .75 * k, ccol=lambda i, c: PURP if rows[i][c] == "NULL" else None)
    if g.b == 0: pill(g, 540, tb.bottom + 90, "hələ hamısı buradadır", GREEN, g.on(0, 1.2), 46)
    if g.b >= 1:
        box(g, (90, 860, 990, 1000), YEL, g.on(1, .1), "WHERE o.status = 'PAID'", None, 54)
        for i in (1, 2): S.check(g, 940, (tb.cell(i, 1)[1] + tb.cell(i, 1)[3]) / 2, False, g.on(1, .8 + i * .2), 28)
        tx(g, 540, 1110, "LEFT JOIN oldu INNER JOIN", S.XB(54), RED, g.on(1, 1.8), "mm")


def a6_fix(g):
    cd = code(g, 290, F6, fs=44, t=1.8); g.glow(cd.line(4), GREEN, g.on(0, 1.8) * .6)
    if g.b == 0: a6_tb(g, 740, g.on(0, 2.0), [("Aysel", "100"), ("Murad", "NULL"), ("Nigar", "NULL")], name="nəticə", col=GREEN, ccol=lambda i, c: PURP if i and c else None)
    else: outro(g, 730, "Sağ cədvəlin şərti ON-da qalsın.", "WHERE LEFT JOIN-i ləğv edə bilər.", 1)


AZ6 = [
    ("LEFT JOIN niyə işləmədi?", WHITE, a6_hook, ["Bütün müştərilər lazımdır, ödənişi *olmayanlar* da.", "LEFT JOIN yazmısan, amma siyahıda *bir nəfər* qalıb."],
     SF((0, .1, "data", DT), (0, 1.5, "click", dict(amp=.4)), (1, .1, "whoosh", dict(amp=.3)), (1, .8, "error", dict(amp=.45)))),
    ("Səbəb: WHERE", ORANGE, a6_why, ["LEFT JOIN öz işini görüb, *üçü də* yerindədir.", "Sonra WHERE gəlir. Statusu fərqli və ya *boş* olanları silir."],
     SF((0, .1, "whoosh", dict(amp=.35)), (0, 1.2, "click", dict(amp=.4)), (1, .1, "sub_hit", dict(amp=.45)), (1, 1.0, "error", dict(amp=.35)), (1, 1.8, "impact", dict(amp=.4)))),
    ("Həll: şərti ON-a keçir", GREEN, a6_fix, ["Şərti WHERE-dən *ON-a* keçir. Müştərilərin hamısı qayıdır.", "Bir şərt yerini dəyişdi, *nəticə* də dəyişdi."],
     SF((0, .1, "data", dict(dur=1.7, amp=.2)), (0, 2.0, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ7: ROWNUM before ORDER BY (interview question)
Q7 = ["SELECT name, price", "FROM   products", "WHERE  ROWNUM <= 3", "ORDER  BY price DESC;"]
F7 = ["SELECT name, price", "FROM   products", "ORDER  BY price DESC", "FETCH  FIRST 3 ROWS ONLY;"]
PR = [("Siçan", 20), ("Kabel", 5), ("Klaviatura", 45), ("Monitor", 300), ("Noutbuk", 1500), ("Telefon", 900)]


def bars(g, y, a, order, lit=(), col=CYAN, cut=None):
    for j, i in enumerate(order):
        n, p = PR[i]; yy = y + j * 88; c = col if i in lit else OFFB; al = a * (1 if i in lit or not lit else .5)
        g.d.rounded_rectangle((70, yy, 1010, yy + 74), 14, fill=mix(mix(c, .25, CARD), al), outline=mix(c, al), width=4)
        tx(g, 100, yy + 37, n, S.SB(40), WHITE, al, "lm"); tx(g, 980, yy + 37, f"{p} AZN", S.MB(40), YEL, al, "rm")


def a7_hook(g):
    code(g, 300, Q7, fs=48)
    tx(g, 540, 720, "Ən bahalı 3 məhsulu verirmi?", S.SB(52), YEL, g.on(0, 1.5), "mm")
    if g.b >= 1:
        for i, (s, c) in enumerate((("A)  Bəli", CYAN), ("B)  Xeyr", CYAN))):
            chip(g, 300 + i * 480, 880, 430, 140, s, c, g.on(1, .1 + i * .2), 56, mono=False)
        w = 900 * (1 - clamp(g.bt / max(.1, g.bl))); g.d.rounded_rectangle((90, 1040, 990, 1064), 12, fill=mix(CARD, 1))
        if w > 24: g.d.rounded_rectangle((90, 1040, 90 + w, 1064), 12, fill=YEL)


def a7_why(g):
    if g.b == 0:
        badge(g, 110, 350, 1, YEL, g.on(0), 34); tx(g, 170, 350, "ROWNUM <= 3: ilk 3 sətir", S.SB(46), WHITE, g.on(0), "lm")
        bars(g, 430, g.on(0, .2), range(6), lit=(0, 1, 2) if g.bt > 1.0 else (), col=YEL)
        pill(g, 540, 1060, "bazadan ilk çıxan üçü", YEL, g.on(0, 1.3), 46)
    else:
        badge(g, 110, 350, 2, ORANGE, g.on(1), 34); tx(g, 170, 350, "ORDER BY: həmin üçünü düzür", S.SB(46), WHITE, g.on(1), "lm")
        bars(g, 430, g.on(1, .2), (2, 0, 1), lit=(0, 1, 2), col=ORANGE)
        r = box(g, (70, 780, 1010, 960), RED, g.on(1, 1.0), "Noutbuk siyahıda yoxdur", "1500 AZN, ən bahalısı odur", 56, 44); g.glow(r, RED, g.on(1, 1.0) * .4)
        tx(g, 540, 1060, "Cavab: B) Xeyr", S.XB(60), GREEN, g.on(1, 1.8), "mm")


def a7_fix(g):
    code(g, 290, F7, fs=48, t=1.6)
    if g.b == 0:
        bars(g, 680, g.on(0, 1.8), (4, 5, 3), lit=(3, 4, 5), col=GREEN); pill(g, 540, 1020, "Oracle 12c və sonrası", CYAN, g.on(0, 2.4), 44)
    else: outro(g, 690, "Əvvəl sırala, sonra kəs.", "Müsahibədə bunu soruşa bilərlər.", 1, ask="Müsahibəyə gedən dostuna göndər")


AZ7 = [
    ("Müsahibə sualı", YEL, a7_hook, ["Bu sorğu ən bahalı *üç məhsulu* qaytarır?", "Düşün və cavabını şərhdə yaz: *A*, yoxsa *B*?"],
     SF((0, .1, "data", DT), (0, 1.5, "sub_hit", dict(amp=.4)), (1, .1, "click", dict(amp=.4)), (1, 1.0, "click", dict(amp=.4)), (1, 2.0, "click", dict(amp=.4)), (1, 3.0, "click", dict(amp=.4)))),
    ("Cavab: xeyr", RED, a7_why, ["Oracle əvvəlcə ROWNUM şərtini yoxlayır və *ilk üç* sətri götürür.", "Yalnız *sonra* sıralayır. Ona görə ən bahalı məhsul kənarda qala bilər."],
     SF((0, .1, "whoosh", dict(amp=.35)), (0, 1.0, "click", dict(amp=.4)), (1, .1, "whoosh", dict(amp=.3)), (1, 1.0, "error", dict(amp=.45)))),
    ("Həll: FETCH FIRST", GREEN, a7_fix, ["*FETCH FIRST* sıralamadan sonra işləyir. İndi ən bahalı üçü düz çıxır.", "Köhnə versiyada ORDER BY-ı *alt sorğuya* sal, ROWNUM-u çöldə yaz."],
     SF((0, .1, "data", dict(dur=1.5, amp=.2)), (0, 1.8, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

SETS = {"az2": (AZ2, "join_ve_sum"), "az3": (AZ3, "not_in_null"), "az4": (AZ4, "delete_geri_qaytar"), "az5": (AZ5, "between_son_gun"),
        "az6": (AZ6, "left_join_where"), "az7": (AZ7, "rownum_order_by")}

if __name__ == "__main__":
    k = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else "preview"
    preset = sys.argv[3] if len(sys.argv) > 3 else ("preview" if mode == "preview" else "final")
    cfg = dict(E.PRESETS[preset], music=.55, atmos=.12, sfx=.8); sc, slug = SETS[k]
    out = f"/home/claude/v21out/out{k.upper()}"; os.makedirs(out, exist_ok=True)
    run21(sc, Stage21(1080, 1920, 30, cfg=cfg), out, f"/home/claude/en/{k}_{slug}.mp4", mode, seed=70 + int(k[2:]), max_dur=50)
