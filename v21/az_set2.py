"""AZ reels 8-14 (9:16, Azerbaijani, text-led, no narration). One trap + one fix per video, formats rotate:
quiz (A/B), countdown "find the bug", error hook, plain trap/fix.
python3 v21/az_set2.py <az8..az14> preview|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from az_set import *          # noqa: F401,F403  (engine, ReadingProvider, code, outro, big, SF, DT)
import engine as E


def countdown(g, y=720, k=0, label="Cavabı şərhdə yaz"):
    n = max(1, 5 - int(g.bt)); f = g.bt % 1; a = g.on(k, .1, .2)
    g.d.ellipse((340, y, 740, y + 400), fill=mix(CARD, a), outline=mix(OFFB, a), width=16)
    g.d.arc((340, y, 740, y + 400), -90, -90 + 360 * (1 - clamp(g.bt / 5)), fill=mix(YEL, a), width=20)
    tx(g, 540, y + 200, str(n), S.XB(int(210 - 40 * f)), YEL, a, "mm")
    tx(g, 540, y + 490, label, S.SB(50), WHITE, a, "mm")


CD = lambda: SF(*[(0, float(i), "click", dict(tone=.9 + .1 * i, amp=.45)) for i in range(5)], (0, 5.0, "impact", dict(amp=.4)))


def errbox(g, y, code_, msg, a, h=200):
    r = box(g, (60, y, 1020, y + h), RED, a, code_, msg, 60, 38, fill=(40, 16, 26))
    g.glow(r, RED, a * (.35 + .2 * g.pulse()))
    return r


# =================================================================== AZ8: COUNT(*) vs COUNT(col)  (A/B quiz)
C8 = [("1", "Aysel", "050…"), ("2", "Murad", "NULL"), ("3", "Nigar", "055…"), ("4", "Elvin", "NULL"), ("5", "Ləman", "070…")]


def a8_quiz(g):
    tb = table3d(g, 90, 330, ["id", "ad", "telefon"], C8, [180, 330, 390], rh=82, a=g.on(0), fs=42, name="customers",
                 ccol=lambda i, c: PURP if C8[i][c] == "NULL" else None)
    code(g, tb.bottom + 50, ["SELECT COUNT(*), COUNT(telefon)", "FROM   customers;"], k=0, d=.8, fs=42)
    if g.b >= 1:
        chip(g, 300, 1260, 400, 120, "A) 5 və 5", CYAN, g.on(1, .2), 52, mono=False)
        chip(g, 780, 1260, 400, 120, "B) 5 və 3", CYAN, g.on(1, .6), 52, mono=False)


def a8_why(g):
    big(g, 430, "5", "COUNT(*) — bütün sətirlər", GREEN, g.on(0, .1))
    big(g, 760, "3", "COUNT(telefon) — boş olmayanlar", ORANGE, g.on(0, .9))
    if g.b >= 1:
        r = box(g, (70, 1010, 1010, 1180), PURP, g.on(1, .1), "NULL sayılmır", "Murad və Elvinin telefonu yoxdur", 56, 42)
        tx(g, 540, 1290, "Cavab: B) 5 və 3", S.XB(60), GREEN, g.on(1, .9), "mm")


def a8_fix(g):
    box(g, (70, 330, 1010, 520), GREEN, g.on(0, .1), "COUNT(*)", "neçə sətir var?", 60, 42)
    box(g, (70, 570, 1010, 760), ORANGE, g.on(0, .7), "COUNT(sütun)", "neçə sətirdə dəyər var?", 60, 42)
    if g.b >= 1: outro(g, 840, "Hesabatda say fərqlidirsə,", "NULL-lara bax.", 1)


AZ8 = [
    ("Müsahibə sualı", YEL, a8_quiz, ["Cədvəldə *5 müştəri* var. Bu sorğu nə qaytarır?", "Cavabını şərhdə yaz: *A*, yoxsa *B*?"],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, .8, "data", DT), (1, .2, "click", dict(amp=.4)), (1, .6, "click", dict(amp=.4)))),
    ("Cavab: B", GREEN, a8_why, ["Ulduzlu COUNT bütün sətirləri sayır: *5*. COUNT(telefon) yalnız telefonu olanları: *3*.", "Boş, yəni *NULL* dəyərlər sayılmır."],
     SF((0, .1, "sub_hit", dict(amp=.4)), (0, .9, "sub_hit", dict(amp=.4)), (1, .1, "click", dict(amp=.4)), (1, .9, "success", dict(amp=.45)))),
    ("Fərqi yadda saxla", CYAN, a8_fix, ["Ulduzlu COUNT *sətirləri* sayır, sütunlu COUNT isə *dəyərləri*.", "İki hesabatda say tutmursa, əvvəl NULL-ları yoxla."],
     SF((0, .1, "click", dict(amp=.4)), (0, .7, "click", dict(amp=.4)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ9: '' is NULL in Oracle (trap/fix)
C9 = [("Aysel", "Kamil"), ("Murad", "NULL"), ("Nigar", "Rauf")]


def a9_hook(g):
    code(g, 300, ["SELECT ad FROM customers", "WHERE  ata_adi = '';"], fs=46)
    big(g, 720, "0 sətir", "Murad niyə çıxmadı?", RED, g.on(0, 1.4))
    if g.b >= 1:
        table3d(g, 140, 960, ["ad", "ata_adi"], C9, [380, 420], rh=78, a=g.on(1, .1), fs=40, name="customers", hl=(1,),
                ccol=lambda i, c: PURP if C9[i][c] == "NULL" else None)


def a9_why(g):
    chip(g, 300, 440, 340, 150, "''", CYAN, g.on(0, .1), 80)
    arrow(g, (490, 440), (590, 440), WHITE, g.on(0, .6), 1, 7, 22)
    r = chip(g, 790, 440, 340, 150, "NULL", PURP, g.on(0, .8), 70, tcol=PURP); g.glow(r, PURP, g.on(0, .9) * .5)
    tx(g, 540, 600, "Oracle-da boş mətn = NULL", S.SB(50), WHITE, g.on(0, 1.2), "mm")
    if g.b >= 1:
        box(g, (70, 720, 1010, 900), RED, g.on(1, .1), "= NULL heç vaxt doğru deyil", "nəticə həmişə naməlumdur", 54, 40)


def a9_fix(g):
    code(g, 300, ["SELECT ad FROM customers", "WHERE  ata_adi IS NULL;"], fs=46, t=1.2)
    r = chip(g, 540, 640, 420, 120, "Murad ✓", GREEN, g.on(0, 1.5), 56, mono=False, tcol=GREEN); g.glow(r, GREEN, g.on(0, 1.6) * .4)
    if g.b >= 1: outro(g, 790, "Oracle-da boş mətni axtaranda", "= '' yox, IS NULL yaz.", 1)


AZ9 = [
    ("Boş mətn tapılmır", WHITE, a9_hook, ["Ata adı boş olan müştəriləri axtarırsan. Nəticə: *0 sətir*.", "Halbuki Muradın ata adı *boşdur*."],
     SF((0, .1, "data", DT), (0, 1.4, "error", dict(amp=.45)), (1, .1, "whoosh", dict(amp=.3)))),
    ("Səbəb: '' = NULL", PURP, a9_why, ["Oracle-da boş mətn ayrıca dəyər deyil, o *NULL* sayılır.", "NULL ilə bərabərlik isə heç vaxt *doğru* olmur."],
     SF((0, .1, "click", dict(amp=.4)), (0, .8, "sub_hit", dict(amp=.45)), (1, .1, "error", dict(amp=.4)))),
    ("Həll: IS NULL", GREEN, a9_fix, ["Bərabərlik yerinə *IS NULL* yaz.", "Başqa bazalardan gələnlər bu fərqə çox düşür."],
     SF((0, .1, "data", DT), (0, 1.5, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ10: divide by zero (error hook)
Q10 = ["SELECT product,", "       amount / qty AS qiymət", "FROM   sales;"]
F10 = ["SELECT product,", "       amount / NULLIF(qty, 0)", "         AS qiymət", "FROM   sales;"]
S10 = [("çay", "20", "4"), ("qəhvə", "30", "0"), ("su", "6", "3")]


def a10_hook(g):
    code(g, 300, Q10, fs=46)
    errbox(g, 560, "ORA-01476", "divisor is equal to zero", g.on(0, 1.4))
    if g.b >= 1:
        tb = table3d(g, 120, 860, ["product", "amount", "qty"], S10, [300, 260, 260], rh=80, a=g.on(1, .1), fs=42, name="sales", hl=(1,),
                     hlcol=RED)
        tx(g, 540, tb.bottom + 70, "bir sətirdə qty = 0", S.SB(48), RED, g.on(1, .9), "mm")


def a10_fix(g):
    code(g, 300, F10, fs=46, t=1.4)
    tb = table3d(g, 120, 720, ["product", "qiymət"], [("çay", "5"), ("qəhvə", "NULL"), ("su", "2")], [400, 420], rh=80, a=g.on(0, 1.6), fs=42,
                 name="nəticə", ccol=lambda i, c: PURP if i == 1 and c == 1 else None)
    tx(g, 540, tb.bottom + 70, "NULLIF(qty, 0): qty 0-dırsa, NULL olur", S.SB(42), CYAN, g.on(0, 2.2), "mm")


def a10_end(g):
    outro(g, 420, "Bölmədən əvvəl düşün:", "məxrəc 0 ola bilərmi?", 0)


AZ10 = [
    ("Hesabat çökdü", RED, a10_hook, ["Hər məhsulun qiymətini hesablayırsan. Sorğu *xəta* verir.", "Səbəb: bir məhsulun satış sayı *sıfırdır*. Sıfıra bölmək olmaz."],
     SF((0, .1, "data", DT), (0, 1.4, "error", dict(amp=.5)), (1, .1, "whoosh", dict(amp=.3)), (1, .9, "sub_hit", dict(amp=.4)))),
    ("Həll: NULLIF", GREEN, a10_fix, ["*NULLIF(qty, 0)* sıfırı NULL-a çevirir. NULL-a bölmə xəta vermir, nəticə sadəcə *boş* olur."],
     SF((0, .1, "data", DT), (0, 1.6, "success", dict(amp=.45)), (0, 2.2, "click", dict(amp=.4)))),
    ("Qayda", YEL, a10_end, ["Hər bölmədə özündən soruş: məxrəc *sıfır* ola bilərmi?"],
     SF((0, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ11: text sort '10' < '9' (countdown)
def a11_quiz(g):
    code(g, 300, ["SELECT code FROM products", "ORDER  BY code;"], fs=46)
    vals = ["1", "10", "11", "2", "3", "9"]
    for i, v in enumerate(vals):
        chip(g, 150 + (i % 3) * 390, 620 + (i // 3) * 150, 300, 110, v, RED if v in ("10", "11") else CYAN, g.on(0, .9 + i * .15), 56)
    tx(g, 540, 960, "10 niyə 2-dən əvvəldir?", S.SB(50), WHITE, g.on(0, 2.0), "mm")


def a11_count(g):
    code(g, 300, ["code  VARCHAR2(10)"], fs=48)
    countdown(g, 560)


def a11_why(g):
    box(g, (70, 330, 1010, 520), ORANGE, g.on(0, .1), "code mətndir, rəqəm deyil", "mətn hərf-hərf müqayisə olunur", 54, 40)
    for i, s_ in enumerate(("'10'  və  '2'", "ilk hərf: '1' < '2'", "deməli '10' < '2'")):
        tx(g, 540, 620 + i * 95, s_, S.MB(52), YEL if i < 2 else RED, g.on(0, .9 + i * .5), "mm")
    if g.b >= 1:
        code(g, 900, ["ORDER BY TO_NUMBER(code);"], k=1, d=.1, fs=46)
        tx(g, 540, 1070, "1, 2, 3, 9, 10, 11", S.MB(56), GREEN, g.on(1, 1.2), "mm")


def a11_end(g):
    outro(g, 420, "Rəqəmi rəqəm kimi saxla.", "Mətn sütununda sıra başqa olur.", 0)


AZ11 = [
    ("Xətanı tap", YEL, a11_quiz, ["Kodları sıraladın. Nəticə: 1, *10, 11*, 2, 3, 9.", "Niyə 10 ikidən əvvəl gəlir?"],
     SF((0, .1, "data", DT), (0, .9, "click", dict(amp=.35)), (0, 1.2, "click", dict(amp=.35)), (1, .1, "sub_hit", dict(amp=.4)))),
    ("5 saniyən var", ORANGE, a11_count, ["İpucu: sütunun *tipinə* bax. Cavabını şərhdə yaz."], CD()),
    ("Cavab: mətn", ORANGE, a11_why, ["Sütun *mətndir*. Mətn hərf-hərf müqayisə olunur: '1' həmişə '2'-dən əvvəldir.", "*TO_NUMBER* ilə sırala, rəqəmlər düzgün düzülür."],
     SF((0, .1, "whoosh", dict(amp=.35)), (0, .9, "click", dict(amp=.4)), (1, .1, "data", DT), (1, 1.2, "success", dict(amp=.45)))),
    ("Qayda", GREEN, a11_end, ["Ən yaxşısı: rəqəmi əvvəldən *NUMBER* sütununda saxla."],
     SF((0, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ12: UNION vs UNION ALL (trap/fix)
U12 = ["SELECT amount FROM sales_nov", "UNION", "SELECT amount FROM sales_dec;"]


def a12_hook(g):
    for i, (n, v) in enumerate((("noyabr", ["100", "50"]), ("dekabr", ["100", "70"]))):
        x = 90 + i * 480
        tx(g, x + 200, 330, n, S.SB(44), CYAN, g.on(0, .1 + i * .3), "mm")
        for j, s in enumerate(v):
            chip(g, x + 200, 430 + j * 120, 340, 100, s, CYAN, g.on(0, .2 + i * .3 + j * .1), 52)
    tx(g, 540, 720, "cəm 320 olmalıdır", S.SB(48), GREEN, g.on(0, 1.2), "mm")
    if g.b >= 1:
        code(g, 800, U12, k=1, d=.1, fs=42)
        big(g, 1130, "220", "hesabat göstərir", RED, g.on(1, 1.3))


def a12_why(g):
    for j, s in enumerate(("100", "50", "100", "70")):
        gone = j == 2 and (g.bt > 1.0 or g.b)
        c = RED if gone else CYAN
        r = chip(g, 540, 400 + j * 130, 380, 104, s + ("  ✗" if gone else ""), c, g.on(0, .1 + j * .15) * (.45 if gone else 1), 52)
    box(g, (70, 960, 1010, 1130), RED, g.on(0, 1.4), "UNION təkrarları silir", "ikinci 100 itdi", 56, 42)


def a12_fix(g):
    code(g, 300, ["SELECT amount FROM sales_nov", "UNION ALL", "SELECT amount FROM sales_dec;"], fs=42, t=1.2)
    big(g, 680, "320", "hamısı yerindədir", GREEN, g.on(0, 1.5))
    if g.b >= 1: outro(g, 880, "Təkrarı silmək lazım deyilsə,", "UNION ALL yaz. Həm də sürətlidir.", 1)


AZ12 = [
    ("100 manat hara getdi?", WHITE, a12_hook, ["Noyabr və dekabr satışlarını birləşdirirsən. Cəm *320* olmalıdır.", "Hesabat isə *220* göstərir."],
     SF((0, .1, "click", dict(amp=.35)), (0, 1.2, "sub_hit", dict(amp=.4)), (1, .1, "data", DT), (1, 1.3, "error", dict(amp=.45)))),
    ("Səbəb: UNION", RED, a12_why, ["*UNION* eyni olan sətirləri bir dəfə saxlayır. İki dənə 100 var idi, biri *silindi*."],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, 1.0, "error", dict(amp=.4)), (0, 1.4, "sub_hit", dict(amp=.4)))),
    ("Həll: UNION ALL", GREEN, a12_fix, ["*UNION ALL* heç nə silmir. İndi cəm düzdür: 320.", "Təkrarları axtarmadığı üçün həm də *daha sürətlidir*."],
     SF((0, .1, "data", DT), (0, 1.5, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ13: implicit conversion kills the index (trap/fix)
def a13_hook(g):
    code(g, 300, ["SELECT * FROM accounts", "WHERE  account_no = 100200300;"], fs=44)
    box(g, (90, 560, 990, 690), GREEN, g.on(0, 1.0), "account_no sütununda indeks var ✓", None, 44)
    if g.b >= 1:
        r = box(g, (90, 750, 990, 920), RED, g.on(1, .1), "Oracle onu işlətmir", "TABLE ACCESS FULL", 56, 40)
        g.glow(r, RED, g.on(1, .1) * (.4 + .2 * g.pulse()))
        tx(g, 540, 1030, "account_no  VARCHAR2(20)", S.MB(46), CYAN, g.on(1, 1.0), "mm")


def a13_why(g):
    tx(g, 540, 340, "Mətn = rəqəm?", S.XB(64), WHITE, g.on(0), "mm")
    code(g, 450, ["WHERE TO_NUMBER(account_no)", "      = 100200300"], fs=44)
    tx(g, 540, 690, "Oracle sütunu gizlicə rəqəmə çevirir", S.SB(44), ORANGE, g.on(0, 1.2), "mm")
    if g.b >= 1:
        box(g, (70, 790, 1010, 970), RED, g.on(1, .1), "sütunda funksiya = indeks işləmir", "üstəlik hərfli kod varsa: ORA-01722", 50, 38)


def a13_fix(g):
    code(g, 300, ["SELECT * FROM accounts", "WHERE  account_no = '100200300';"], fs=44, t=1.2)
    r = box(g, (90, 560, 990, 700), GREEN, g.on(0, 1.4), "INDEX RANGE SCAN ✓", None, 54); g.glow(r, GREEN, g.on(0, 1.5) * .4)
    if g.b >= 1: outro(g, 790, "Mətn sütununu", "dırnaqla müqayisə et.", 1)


AZ13 = [
    ("İndeks var, işləmir", WHITE, a13_hook, ["Hesab nömrəsi ilə axtarırsan. Sütunda indeks var.", "Oracle yenə *bütün cədvəli* oxuyur. Səbəb bir cüt *dırnaqdır*."],
     SF((0, .1, "data", DT), (0, 1.0, "success", dict(amp=.25)), (1, .1, "error", dict(amp=.45)), (1, 1.0, "click", dict(amp=.35)))),
    ("Gizli çevirmə", ORANGE, a13_why, ["Sütun mətndir, sən isə *rəqəm* yazmısan. Oracle hər sətirdə sütunu rəqəmə çevirir.", "Sütuna funksiya düşəndə adi indeks *işləmir*."],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, 1.2, "sub_hit", dict(amp=.4)), (1, .1, "error", dict(amp=.4)))),
    ("Həll: dırnaq", GREEN, a13_fix, ["Dəyəri *dırnaqla* yaz. Tiplər eynidir, indeks yenə işləyir.", "Qayda: mətn sütununu *mətnlə*, rəqəm sütununu *rəqəmlə* müqayisə et."],
     SF((0, .1, "data", DT), (0, 1.4, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ14: ORA-01427 (error hook + fix)
Q14 = ["SELECT c.name,", "  (SELECT o.amount FROM orders o", "   WHERE  o.customer_id = c.id)", "FROM customers c;"]
F14 = ["SELECT c.name,", "  (SELECT SUM(o.amount) FROM orders o", "   WHERE  o.customer_id = c.id)", "FROM customers c;"]


def a14_hook(g):
    code(g, 300, Q14, fs=40)
    errbox(g, 620, "ORA-01427", "single-row subquery returns more than one row", g.on(0, 1.6), h=210)
    if g.b >= 1:
        tb = table3d(g, 140, 920, ["customer_id", "amount"], [("1", "100"), ("1", "40"), ("2", "70")], [420, 380], rh=78, a=g.on(1, .1), fs=40,
                     name="orders", hl=(0, 1), hlcol=RED)
        tx(g, 540, tb.bottom + 60, "Ayselin iki sifarişi var", S.SB(46), RED, g.on(1, .9), "mm")


def a14_fix(g):
    code(g, 300, F14, fs=40, t=1.4)
    table3d(g, 140, 640, ["name", "cəm"], [("Aysel", "140"), ("Murad", "70")], [420, 380], rh=80, a=g.on(0, 1.6), fs=42, name="nəticə")
    if g.b >= 1: outro(g, 880, "SELECT-in içində alt sorğu", "bir dəyər qaytarmalıdır.", 1)


AZ14 = [
    ("Bu xətanı tanıyırsan?", RED, a14_hook, ["Hər müştərinin sifariş məbləğini çıxarırsan. Oracle: *ORA-01427*.", "Alt sorğu bir dəyər gözləyir, amma Ayselin *iki sifarişi* var."],
     SF((0, .1, "data", DT), (0, 1.6, "error", dict(amp=.5)), (1, .1, "whoosh", dict(amp=.3)), (1, .9, "sub_hit", dict(amp=.4)))),
    ("Həll: SUM", GREEN, a14_fix, ["Alt sorğunu *bir dəyərə* yığ: SUM, MAX və ya COUNT. İndi hər müştəriyə bir cəm düşür.", "Qayda: belə alt sorğu həmişə *tək dəyər* qaytarmalıdır."],
     SF((0, .1, "data", DT), (0, 1.6, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

SETS2 = {"az8": (AZ8, "count_null"), "az9": (AZ9, "bos_metn_null"), "az10": (AZ10, "sifira_bolme"), "az11": (AZ11, "metn_siralama"),
         "az12": (AZ12, "union_all"), "az13": (AZ13, "gizli_cevirme"), "az14": (AZ14, "ora_01427")}

if __name__ == "__main__":
    k = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else "preview"
    preset = sys.argv[3] if len(sys.argv) > 3 else ("preview" if mode == "preview" else "final")
    cfg = dict(E.PRESETS[preset], music=.55, atmos=.12, sfx=.8); sc, slug = SETS2[k]
    out = f"/home/claude/v21out/out{k.upper()}"; os.makedirs(out, exist_ok=True)
    run21(sc, Stage21(1080, 1920, 30, cfg=cfg), out, f"/home/claude/en/{k}_{slug}.mp4", mode, seed=70 + int(k[2:]), max_dur=50)
