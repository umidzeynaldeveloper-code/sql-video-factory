"""AZ reels 15-21 (9:16, Azerbaijani, text-led, no narration). One trap + one fix per video, formats rotate:
error hook, A/B quiz, story, countdown "find the bug", question hook.
python3 v21/az_set3.py <az15..az21> preview|full [preset]
Note: no narration line may start with an UPPERCASE SQL word (the QA static check would read it as SQL),
and a literal asterisk is emphasis markup, so never write COUNT(*) in narration.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from az_set2 import *         # noqa: F401,F403  (engine, ReadingProvider, code, outro, big, SF, DT, countdown, CD, errbox)
import engine as E

NUL = lambda rows: (lambda i, c: PURP if rows[i][c] == "NULL" else None)

# =================================================================== AZ15: ORA-00979 not a GROUP BY expression (error hook)
Q15 = ["SELECT department, name,", "       SUM(salary)", "FROM   employees", "GROUP  BY department;"]
E15 = [("IT", "Aysel", "1200"), ("IT", "Murad", "900"), ("HR", "Nigar", "1000")]


def a15_hook(g):
    code(g, 300, Q15, fs=42)
    errbox(g, 660, "ORA-00979", "not a GROUP BY expression", g.on(0, 1.6), h=200)
    if g.b >= 1:
        r = chip(g, 540, 1000, 560, 110, "name ?", ORANGE, g.on(1, .2), 56)
        g.glow(r, ORANGE, g.on(1, .3) * .4)


def a15_why(g):
    table3d(g, 100, 330, ["department", "name", "salary"], E15, [330, 300, 250], rh=82, a=g.on(0, .1), fs=42, name="employees",
            hl=(0, 1), hlcol=ORANGE)
    tx(g, 540, 760, "IT  =  1 sətir", S.XB(64), CYAN, g.on(0, 1.0), "mm")
    if g.b >= 0:
        chip(g, 330, 900, 360, 110, "Aysel?", ORANGE, g.on(0, 1.5), 52)
        chip(g, 750, 900, 360, 110, "Murad?", ORANGE, g.on(0, 1.8), 52)
    if g.b >= 1:
        box(g, (70, 1020, 1010, 1190), RED, g.on(1, .1), "Oracle seçə bilmir", "ona görə xəta verir", 56, 42)


def a15_fix(g):
    code(g, 300, ["SELECT department,", "       SUM(salary)", "FROM   employees", "GROUP  BY department;"], fs=42, t=1.4)
    table3d(g, 190, 700, ["department", "SUM"], [("IT", "2100"), ("HR", "1000")], [380, 320], rh=82, a=g.on(0, 1.6), fs=44, name="nəticə")
    if g.b >= 1: outro(g, 960, "SELECT-dəki hər sütun:", "ya GROUP BY-da, ya SUM-un içində", 1)


AZ15 = [
    ("Bu xəta tanışdır?", RED, a15_hook, ["Hər şöbənin maaş cəmini çıxarırsan. Oracle: *ORA-00979*.", "Səbəb SELECT-dəki *name* sütunudur."],
     SF((0, .1, "data", DT), (0, 1.6, "error", dict(amp=.5)), (1, .2, "sub_hit", dict(amp=.4)))),
    ("Səbəb", ORANGE, a15_why, ["IT şöbəsində *iki nəfər* var, nəticədə isə IT bir sətirdir. Hansı adı göstərsin?", "Oracle seçə bilmir, ona görə xəta verir."],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, 1.5, "click", dict(amp=.4)), (0, 1.8, "click", dict(amp=.4)), (1, .1, "error", dict(amp=.4)))),
    ("Həll", GREEN, a15_fix, ["Ad sütununu çıxart: qalır şöbə və cəm.", "Qayda: SELECT-dəki hər sütun ya *GROUP BY*-da olmalıdır, ya da SUM, COUNT kimi funksiyanın içində."],
     SF((0, .1, "data", DT), (0, 1.6, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ16: AVG ignores NULL (A/B quiz)
B16 = [("Aysel", "100"), ("Murad", "NULL"), ("Nigar", "200")]


def a16_quiz(g):
    tb = table3d(g, 160, 330, ["ad", "bonus"], B16, [400, 360], rh=86, a=g.on(0), fs=44, name="bonuses", ccol=NUL(B16))
    code(g, tb.bottom + 60, ["SELECT AVG(bonus)", "FROM   bonuses;"], k=0, d=.8, fs=44)
    if g.b >= 1:
        chip(g, 300, 1240, 400, 130, "A) 100", CYAN, g.on(1, .2), 60, mono=False)
        chip(g, 780, 1240, 400, 130, "B) 150", CYAN, g.on(1, .6), 60, mono=False)


def a16_why(g):
    big(g, 430, "150", "(100 + 200) / 2", GREEN, g.on(0, .1))
    if g.b >= 0:
        r = box(g, (70, 680, 1010, 850), PURP, g.on(0, 1.2), "AVG NULL-u atır", "yalnız 2 nəfərə böldü", 56, 42)
    if g.b >= 1:
        tx(g, 540, 960, "Murad heç sayılmadı", S.SB(52), ORANGE, g.on(1, .2), "mm")
        tx(g, 540, 1080, "Cavab: B) 150", S.XB(64), GREEN, g.on(1, .9), "mm")


def a16_fix(g):
    code(g, 300, ["SELECT AVG(NVL(bonus, 0))", "FROM   bonuses;"], fs=44, t=1.2)
    big(g, 620, "100", "(100 + 0 + 200) / 3", CYAN, g.on(0, 1.5))
    if g.b >= 1: outro(g, 880, "NULL orta hesabı dəyişir.", "Hansını istədiyini bil.", 1)


AZ16 = [
    ("Müsahibə sualı", YEL, a16_quiz, ["Üç işçinin bonusu: *100*, *NULL*, *200*. Orta bonus neçədir?", "Cavabını şərhdə yaz: *A*, yoxsa *B*?"],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, .8, "data", DT), (1, .2, "click", dict(amp=.4)), (1, .6, "click", dict(amp=.4)))),
    ("Cavab: B", GREEN, a16_why, ["Çünki AVG boş dəyərləri *atır*: 100 üstəgəl 200, bölünsün *ikiyə*.", "Murad heç sayılmadı. Cavab: *150*."],
     SF((0, .1, "sub_hit", dict(amp=.4)), (0, 1.2, "click", dict(amp=.4)), (1, .2, "click", dict(amp=.4)), (1, .9, "success", dict(amp=.45)))),
    ("Hamını saymaq üçün", CYAN, a16_fix, ["Muradı sıfır kimi saymaq istəyirsənsə, NVL yaz: orta *100* olur.", "Hansı düzdür? Bunu biznes sualı həll edir, SQL yox."],
     SF((0, .1, "data", DT), (0, 1.5, "success", dict(amp=.4)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ17: TRUNCATE + ROLLBACK (story)
def a17_hook(g):
    code(g, 300, ["TRUNCATE TABLE orders;"], fs=48, t=1.0)
    tx(g, 540, 470, "səhv cədvəl!", S.XB(64), RED, g.on(0, 1.4), "mm")
    if g.b >= 1:
        code(g, 600, ["ROLLBACK;"], k=1, d=.1, fs=48, t=.6)
        r = errbox(g, 780, "0 sətir", "məlumat geri gəlmədi", g.on(1, 1.4), h=200)


def a17_why(g):
    for k, (head, lines, c) in enumerate((("DELETE", ["DML", "ROLLBACK olur", "yavaş"], GREEN),
                                          ("TRUNCATE", ["DDL", "özü COMMIT edir", "ROLLBACK olmur", "çox sürətli"], RED))):
        x0 = 70 + k * 480; al = g.on(0, .2 + k * .8)
        g.d.rounded_rectangle((x0, 330, x0 + 460, 900), 26, fill=mix(CARD, al), outline=mix(c, al), width=5)
        tx(g, x0 + 230, 410, head, S.MB(50), c, al, "mm")
        for j, s_ in enumerate(lines):
            tx(g, x0 + 230, 530 + j * 95, s_, S.fit(s_, S.SB, 42, 420), WHITE if j else c, g.on(0, .6 + k * .8 + j * .3), "mm")
    if g.b >= 1:
        box(g, (70, 980, 1010, 1150), RED, g.on(1, .1), "ROLLBACK-a heç nə qalmır", "COMMIT artıq olub", 54, 42)


def a17_fix(g):
    code(g, 300, ["DELETE FROM orders_test;", "-- yoxla, sonra:", "COMMIT;"], fs=44, t=1.4)
    if g.b >= 1: outro(g, 700, "TRUNCATE geri qayıtmır.", "Əvvəl adı iki dəfə oxu.", 1)


AZ17 = [
    ("Bir saniyəlik səhv", RED, a17_hook, ["Test cədvəlini təmizləmək istədin, amma *səhv cədvələ* TRUNCATE yazdın.", "Narahat deyilsən: ROLLBACK edərsən. Amma *heç nə* geri gəlmir."],
     SF((0, .1, "data", DT), (0, 1.4, "error", dict(amp=.45)), (1, .1, "click", dict(amp=.4)), (1, 1.4, "error", dict(amp=.5)))),
    ("Səbəb", ORANGE, a17_why, ["Çünki TRUNCATE adi DELETE deyil, *DDL* əmridir və özü avtomatik *COMMIT* edir.", "Deməli ROLLBACK-un geri qaytaracağı heç nə qalmır."],
     SF((0, .2, "sub_hit", dict(amp=.4)), (0, 1.0, "sub_hit", dict(amp=.4)), (1, .1, "error", dict(amp=.4)))),
    ("Qayda", GREEN, a17_fix, ["Geri qaytarmaq ehtimalı varsa, *DELETE* yaz, yoxla, sonra COMMIT et.", "Və TRUNCATE-dən əvvəl cədvəlin adını *iki dəfə* oxu."],
     SF((0, .1, "data", DT), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ18: WHERE SUM() → ORA-00934 → HAVING (countdown)
Q18 = ["SELECT customer_id, SUM(amount)", "FROM   orders", "WHERE  SUM(amount) > 500", "GROUP  BY customer_id;"]


def a18_quiz(g):
    tx(g, 540, 330, "cəmi 500-dən çox olan müştərilər", S.SB(46), WHITE, g.on(0), "mm")
    code(g, 420, Q18, k=0, d=.4, fs=40)
    if g.b >= 1:
        tx(g, 540, 820, "Səhv hansı sətirdədir?", S.XB(60), YEL, g.on(1, .1), "mm")


def a18_count(g):
    code(g, 300, Q18, fs=40)
    countdown(g, 680)


def a18_why(g):
    cd = code(g, 300, Q18, fs=40)
    g.glow((58, 300 + 22 + 2 * cd.lh - 4, 1022, 300 + 22 + 3 * cd.lh - 4), RED, g.on(0, .1) * (.5 + .2 * g.pulse()))
    errbox(g, 640, "ORA-00934", "group function is not allowed here", g.on(0, .4), h=200)
    if g.b >= 0:
        tx(g, 540, 940, "WHERE qruplamadan ƏVVƏL işləyir", S.SB(46), ORANGE, g.on(0, 1.4), "mm")
        tx(g, 540, 1020, "o anda SUM hələ yoxdur", S.SB(46), WHITE, g.on(0, 1.8), "mm")
    if g.b >= 1:
        pill(g, 540, 1160, "qruplardan sonra: HAVING", GREEN, g.on(1, .2), 50, fill=True)


def a18_fix(g):
    code(g, 300, ["SELECT customer_id, SUM(amount)", "FROM   orders", "GROUP  BY customer_id", "HAVING SUM(amount) > 500;"], fs=40, t=1.2)
    outro(g, 720, "WHERE — sətirləri süzür,", "HAVING — qrupları.", 0, d=1.4)


AZ18 = [
    ("Xətanı tap", YEL, a18_quiz, ["Cəmi *500*-dən çox sifariş verən müştəriləri axtarırsan. Sorğuda bir səhv var.", "Hansı sətirdədir?"],
     SF((0, .4, "data", DT), (1, .1, "sub_hit", dict(amp=.4)))),
    ("5 saniyən var", ORANGE, a18_count, ["İpucu: WHERE nə vaxt işləyir? Cavabını şərhdə yaz."], CD()),
    ("Cavab: WHERE", RED, a18_why, ["Oracle: *ORA-00934*. WHERE sətirləri qruplamadan *əvvəl* süzür, o anda SUM hələ yoxdur.", "Qruplardan sonra süzmək üçün *HAVING* var."],
     SF((0, .1, "error", dict(amp=.45)), (0, 1.4, "whoosh", dict(amp=.3)), (1, .2, "success", dict(amp=.4)))),
    ("Həll: HAVING", GREEN, a18_fix, ["Şərti HAVING-ə köçür. WHERE sətirləri, HAVING isə *qrupları* süzür."],
     SF((0, .1, "data", DT), (0, 1.4, "impact", dict(amp=.4)))),
]

# =================================================================== AZ19: sequence gaps (question hook)
def a19_hook(g):
    for i, v in enumerate(("4", "5", "7", "8")):
        chip(g, 150 + i * 260, 480, 220, 140, v, CYAN, g.on(0, .2 + i * .25), 70)
    r = chip(g, 540, 720, 300, 140, "6 ?", RED, g.on(0, 1.4), 70); g.glow(r, RED, g.on(0, 1.5) * (.4 + .2 * g.pulse()))
    tx(g, 540, 360, "faktura nömrələri", S.SB(48), SOFT, g.on(0), "mm")
    if g.b >= 1:
        tx(g, 540, 920, "Kimsə silib?  Yox.", S.XB(60), WHITE, g.on(1, .2), "mm")


def a19_why(g):
    code(g, 300, ["SELECT invoice_seq.NEXTVAL", "FROM   dual;   -- 6"], fs=42, t=1.0)
    tx(g, 540, 520, "sonra: ROLLBACK", S.MB(50), RED, g.on(0, 1.4), "mm")
    box(g, (70, 600, 1010, 770), ORANGE, g.on(0, 2.0), "6 geri qayıtmır", "sequence nömrəni geri almır", 56, 42)
    if g.b >= 1:
        box(g, (70, 830, 1010, 1000), PURP, g.on(1, .1), "server restart", "yaddaşdakı (cache) nömrələr də itir", 56, 40)


def a19_fix(g):
    box(g, (70, 330, 1010, 510), GREEN, g.on(0, .1), "sequence = unikal nömrə", "boşluqsuz ardıcıllıq vermir", 56, 42)
    if g.b >= 1: outro(g, 620, "Boşluqlar normaldır.", "Boşluqsuz lazımdırsa, sequence yox.", 1)


AZ19 = [
    ("6 hara getdi?", WHITE, a19_hook, ["Faktura nömrələri: 4, 5, *7*, 8. Nömrə *6* hara getdi?", "Kimsə silib? Yox."],
     SF((0, .2, "click", dict(amp=.35)), (0, .45, "click", dict(amp=.35)), (0, .7, "click", dict(amp=.35)), (0, .95, "click", dict(amp=.35)),
        (0, 1.4, "error", dict(amp=.4)), (1, .2, "sub_hit", dict(amp=.4)))),
    ("Səbəb", ORANGE, a19_why, ["Bir əməliyyat sequence-dən *6* götürdü, sonra ROLLBACK oldu. Sequence nömrəni *geri almır*.",
                                 "Server yenidən başlayanda yaddaşdakı nömrələr də itə bilər."],
     SF((0, .1, "data", DT), (0, 1.4, "error", dict(amp=.35)), (0, 2.0, "sub_hit", dict(amp=.4)), (1, .1, "whoosh", dict(amp=.3)))),
    ("Qayda", GREEN, a19_fix, ["Boşluqlar *normaldır*: sequence unikal nömrə verir, ardıcıllıq yox.", "Boşluqsuz nömrə şərtdirsə, sequence bunun üçün deyil."],
     SF((0, .1, "success", dict(amp=.4)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ20: DESC puts NULL first (trap/fix)
R20 = [("Murad", "NULL"), ("Elvin", "NULL"), ("Aysel", "1200")]
F20 = [("Aysel", "1200"), ("Nigar", "1000"), ("Rauf", "900")]


def a20_hook(g):
    code(g, 300, ["SELECT name, salary FROM employees", "ORDER  BY salary DESC", "FETCH  FIRST 3 ROWS ONLY;"], fs=38)
    table3d(g, 160, 640, ["name", "salary"], R20, [400, 360], rh=86, a=g.on(0, 1.4), fs=44, name="top 3", ccol=NUL(R20), hl=(0, 1), hlcol=RED)
    if g.b >= 1:
        tx(g, 540, 1080, "Ən yüksək maaş NULL?", S.XB(62), RED, g.on(1, .2), "mm")


def a20_why(g):
    for k, (head, vals) in enumerate((("ASC", ["900", "1000", "1200", "NULL"]), ("DESC", ["NULL", "1200", "1000", "900"]))):
        x = 300 + k * 480; al = g.on(0, .2 + k * .9)
        tx(g, x, 360, head, S.MB(54), CYAN, al, "mm")
        for j, v in enumerate(vals):
            chip(g, x, 470 + j * 120, 320, 100, v, PURP if v == "NULL" else CYAN, g.on(0, .4 + k * .9 + j * .12), 50, tcol=PURP if v == "NULL" else WHITE)
    if g.b >= 1:
        box(g, (70, 1000, 1010, 1170), PURP, g.on(1, .1), "NULL = ən böyük dəyər", "azalan sırada ən başa çıxır", 56, 42)


def a20_fix(g):
    code(g, 300, ["ORDER BY salary DESC NULLS LAST"], fs=42, t=1.0)
    table3d(g, 160, 480, ["name", "salary"], F20, [400, 360], rh=86, a=g.on(0, 1.3), fs=44, name="top 3")
    if g.b >= 1: outro(g, 900, "Azalan sıralamada", "NULL-ları yoxla.", 1)


AZ20 = [
    ("Top 3 maaş", YEL, a20_hook, ["Ən yüksək 3 maaşı çıxarırsan. İlk iki yerdə isə... *boş* maaşlar.", "Niyə?"],
     SF((0, .1, "data", DT), (0, 1.4, "error", dict(amp=.4)), (1, .2, "sub_hit", dict(amp=.4)))),
    ("Səbəb", ORANGE, a20_why, ["Oracle sıralamada NULL-u *ən böyük* dəyər sayır.", "Artan sırada axırda, *azalan* sırada isə ən başda olur."],
     SF((0, .2, "click", dict(amp=.35)), (0, 1.1, "click", dict(amp=.35)), (1, .1, "sub_hit", dict(amp=.4)))),
    ("Həll: NULLS LAST", GREEN, a20_fix, ["Sona *NULLS LAST* əlavə et. İndi top 3 düzgündür.", "Azalan sıralamada həmişə NULL-ları yoxla."],
     SF((0, .1, "data", DT), (0, 1.3, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

# =================================================================== AZ21: salary + NULL bonus (A/B quiz)
N21 = [("Nigar", "1000", "NULL")]


def a21_quiz(g):
    tb = table3d(g, 90, 330, ["name", "salary", "bonus"], N21, [330, 300, 270], rh=90, a=g.on(0), fs=46, name="employees", ccol=NUL(N21))
    code(g, tb.bottom + 70, ["SELECT salary + bonus", "FROM   employees", "WHERE  name = 'Nigar';"], k=0, d=.8, fs=42)
    if g.b >= 1:
        chip(g, 300, 1200, 400, 130, "A) 1000", CYAN, g.on(1, .2), 60, mono=False)
        chip(g, 780, 1200, 400, 130, "B) NULL", CYAN, g.on(1, .6), 60, mono=False)


def a21_why(g):
    big(g, 430, "NULL", "1000 + NULL = NULL", PURP, g.on(0, .1))
    if g.b >= 1:
        box(g, (70, 700, 1010, 870), RED, g.on(1, .1), "hesabatda cəm boş görünür", "Nigarın maaşı 'itir'", 56, 42)
        tx(g, 540, 990, "Cavab: B) NULL", S.XB(64), GREEN, g.on(1, .9), "mm")


def a21_fix(g):
    code(g, 300, ["SELECT salary + NVL(bonus, 0)", "FROM   employees;"], fs=42, t=1.2)
    big(g, 600, "1000", "indi düzgündür", GREEN, g.on(0, 1.5))
    if g.b >= 1: outro(g, 860, "+  -  *  /   NULL ilə", "nəticə həmişə NULL.", 1)


AZ21 = [
    ("Müsahibə sualı", YEL, a21_quiz, ["Nigarın maaşı *1000*, bonusu yoxdur, yəni *NULL*. Bu sorğu nə qaytarır?", "Cavabını şərhdə yaz: *A*, yoxsa *B*?"],
     SF((0, .1, "whoosh", dict(amp=.3)), (0, .8, "data", DT), (1, .2, "click", dict(amp=.4)), (1, .6, "click", dict(amp=.4)))),
    ("Cavab: B", PURP, a21_why, ["NULL ilə hər hesab *NULL* olur: 1000 üstəgəl NULL bərabərdir NULL.", "Hesabatda Nigarın cəmi *boş* görünəcək."],
     SF((0, .1, "sub_hit", dict(amp=.4)), (1, .1, "error", dict(amp=.4)), (1, .9, "success", dict(amp=.45)))),
    ("Həll: NVL", GREEN, a21_fix, ["Bonusu NVL ilə *sıfıra* çevir. İndi cəm 1000-dir.", "Diqqət: toplama, çıxma, vurma, bölmə — NULL hamısında nəticəni NULL edir."],
     SF((0, .1, "data", DT), (0, 1.5, "success", dict(amp=.45)), (1, .1, "impact", dict(amp=.4)))),
]

SETS3 = {"az15": (AZ15, "group_by_xetasi"), "az16": (AZ16, "avg_null"), "az17": (AZ17, "truncate_rollback"), "az18": (AZ18, "having"),
         "az19": (AZ19, "sequence_bosluq"), "az20": (AZ20, "desc_nulls_last"), "az21": (AZ21, "null_hesab")}

if __name__ == "__main__":
    k = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else "preview"
    preset = sys.argv[3] if len(sys.argv) > 3 else ("preview" if mode == "preview" else "final")
    cfg = dict(E.PRESETS[preset], music=.55, atmos=.12, sfx=.8); sc, slug = SETS3[k]
    out = f"/home/claude/v21out/out{k.upper()}"; os.makedirs(out, exist_ok=True)
    run21(sc, Stage21(1080, 1920, 30, cfg=cfg), out, f"/home/claude/en/{k}_{slug}.mp4", mode, seed=70 + int(k[2:]), max_dur=50)
