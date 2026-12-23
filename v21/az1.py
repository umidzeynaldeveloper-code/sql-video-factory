"""AZ reel 1 (9:16, Azerbaijani, no narration): a function on an indexed column.
Text-led: every beat is shown as a caption, timed for reading; music + sound design only.
python3 v21/az1.py preview|full [preset]
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *          # noqa: F401,F403
import engine as E


class ReadingProvider:
    """silent 'voice': the length of each beat is the time needed to read it"""
    name = "reading"
    def key(s): return dict(p="reading", v=1)
    def synth(s, text, wav):
        import soundfile as sf
        dur = max(1.9, .7 + len(text.split()) / 2.7)
        sf.write(wav, np.zeros(int(dur * 24000), np.float32), 24000)
        return dur, 24000


E.V.get_provider = lambda cfg=None, log=print: ReadingProvider()

BAD = ["SELECT *", "FROM   orders", "WHERE  TRUNC(created_at)", "       = DATE '2026-12-01';"]
GOOD = ["SELECT *", "FROM   orders", "WHERE  created_at >= DATE '2026-12-01'", "AND    created_at <  DATE '2026-12-02';"]
DAYS = ["28.11", "29.11", "30.11", "01.12", "02.12", "03.12"]


def shelf(g, y, a, hit=None, blur=0.0, scan=None):
    """the index as a row of sorted day cards; blur = the order can no longer be used"""
    w = 145
    for i, s in enumerate(DAYS):
        x = 70 + i * 159; on = hit == i; up = 18 if on else 0
        dy = math.sin(g.t * 5 + i * 1.7) * 9 * blur
        c = GREEN if on else mix(RED, blur, CYAN) if blur else CYAN
        r = (x, y - up + dy, x + w, y + 170 - up + dy)
        g.d.rounded_rectangle(r, 16, fill=mix(mix(c, .2, CARD), a), outline=mix(c, a), width=4)
        tx(g, x + w / 2, y + 85 - up + dy, "?" if blur > .5 else s, S.MB(60 if blur > .5 else 38), WHITE, a, "mm")
        if on: g.glow(r, GREEN, a * .8)
    if scan is not None:
        x = 70 + scan * 940
        g.d.rounded_rectangle((x - 5, y - 30, x + 5, y + 200), 5, fill=mix(RED, a)); g.glow((x - 6, y - 30, x + 6, y + 200), RED, a, rad=10)


def s_hook(g):
    cd = sql_exec(g, 60, 330, BAD, a=1, fs=48, w=960, typed=g.at(0, 0, .9) if g.b == 0 else 1)
    if g.b == 0:
        n = int(10_000_000 * g.at(0, .9, 2.6))
        tx(g, 540, 850, f"{n:,}".replace(",", " "), S.XB(120), RED, g.on(0, .8), "mm")
        tx(g, 540, 950, "sətir oxunur", S.SB(50), WHITE, g.on(0, .9), "mm")
    if g.b >= 1:
        box(g, (110, 760, 970, 900), GREEN, g.on(1, .1), "created_at sütununda indeks var ✓", None, 44)
        r = box(g, (110, 960, 970, 1130), RED, g.on(1, 1.0), "Oracle onu işlətmir", "TABLE ACCESS FULL", 56, 40)
        g.glow(r, RED, g.on(1, 1.0) * (.4 + .2 * g.pulse()))


def s_why(g):
    tx(g, 540, 350, "İndeks = tarixə görə düzülmüş siyahı", S.SB(44), CYAN, g.on(0), "mm")
    shelf(g, 480, g.on(0, .1), hit=3 if g.b == 0 and g.bt > 1.2 else None, blur=g.on(1, .5), scan=g.at(1, 1.2, 3.6) if g.b == 1 else None)
    if g.b == 0:
        pill(g, 540, 760, "01.12 dərhal tapılır", GREEN, g.on(0, 1.4), 46)
    if g.b >= 1:
        r = box(g, (150, 780, 930, 930), YEL, g.on(1, .1), "TRUNC( created_at )", None, 60)
        g.glow(r, YEL, g.on(1, .2) * .5)
        tx(g, 540, 1040, "indeksdə created_at var,", S.SB(46), WHITE, g.on(1, .9), "mm")
        tx(g, 540, 1105, "TRUNC(created_at) yoxdur", S.SB(46), RED, g.on(1, 1.3), "mm")


def s_fix(g):
    a0 = g.on(0)
    sql_exec(g, 60, 320, ["WHERE  TRUNC(created_at)", "       = DATE '2026-12-01'"], a=a0 * (1 if g.b == 0 else .45), fs=44, w=960)
    p = g.at(0, .5, .9)
    if p > 0: g.d.line((218, 368, 218 + 510 * p, 368), fill=mix(RED, a0), width=9)
    arrow(g, (540, 520), (540, 610), GREEN, g.on(0, .8), g.at(0, .8, 1.2), 10, 34)
    cd = sql_exec(g, 40, 640, GOOD, a=g.on(0, 1.0), fs=39, w=1000, typed=g.at(0, 1.0, 2.6) if g.b == 0 else 1)
    if g.b == 0:
        for i in (2, 3): g.glow(cd.line(i), GREEN, g.on(0, 2.5) * .5)
    if g.b >= 1:
        shelf(g, 1010, g.on(1, .1), hit=3 if g.bt > .6 else None)
        pill(g, 540, 1270, "INDEX RANGE SCAN", GREEN, g.on(1, .9), 52, fill=True)


def s_end(g):
    for y, lab, val, w, c, d in ((370, "TRUNC ilə", "10 000 000 sətir", 940, RED, .1), (590, "Aralıqla", "4 000 sətir", 26, GREEN, .8)):
        a = g.on(0, d)
        tx(g, 70, y, lab, S.SB(44), c, a, "ls"); tx(g, 1010, y, val, S.XB(50), WHITE, a, "rs")
        g.d.rounded_rectangle((70, y + 26, 1010, y + 110), 18, fill=mix(CARD, a))
        g.d.rounded_rectangle((70, y + 26, 70 + max(26, w * g.at(0, d, d + .8)), y + 110), 13, fill=mix(c, a))
    tx(g, 540, 745, "nümunə rəqəmlər", S.SN(32), DIM, g.on(0, .8), "mm")
    if g.b >= 1:
        r = box(g, (70, 800, 1010, 1040), YEL, g.on(1, .1), None)
        tx(g, 540, 880, "Sütunu funksiyaya salma.", S.XB(58), YEL, g.on(1, .1), "mm")
        tx(g, 540, 965, "Şərti dəyər tərəfdə qur.", S.XB(58), WHITE, g.on(1, .6), "mm")
        g.glow(r, YEL, g.on(1, .2) * .4)
        pill(g, 540, 1180, "Yadda saxla, lazım olacaq", GREEN, g.on(1, 1.6), 46, fill=True)
        tx(g, 540, 1290, "Azərbaycanca SQL: izlə", S.SB(42), SOFT, g.on(1, 2.0), "mm")


SCENES = [
    ("Bu sorğu niyə yavaşdır?", WHITE, s_hook, [
        "Bir günün sifarişləri lazımdır. Oracle isə *bütün cədvəli* oxuyur.",
        "Sütunda indeks var, amma *işləmir*. Niyə?"],
     [(0, .1, "data", dict(dur=.9, amp=.25)), (0, .8, "impact", dict(amp=.5)), (1, .1, "success", dict(amp=.25)), (1, 1.0, "error", dict(amp=.4))]),
    ("Səbəb: TRUNC", ORANGE, s_why, [
        "İndeksdə tarixlər sıra ilə düzülüb. Lazım olan gün *dərhal* tapılır.",
        "TRUNC yazanda Oracle hər sətirdə funksiyanı hesablamalı olur. Adi indeks adətən *kömək etmir*."],
     [(0, .1, "whoosh", dict(amp=.35)), (0, 1.2, "click", dict(tone=1.2, amp=.4)), (1, .1, "sub_hit", dict(amp=.5)), (1, 1.2, "data", dict(dur=2.2, amp=.2))]),
    ("Həll: tarix aralığı", GREEN, s_fix, [
        "Funksiyanı sil. Yerinə *aralıq* yaz: günün əvvəlindən növbəti günə qədər.",
        "Nəticə eynidir, amma indi Oracle indeksdən *birbaşa* həmin günü götürə bilir."],
     [(0, .5, "whoosh", dict(amp=.35)), (0, 1.0, "data", dict(dur=1.5, amp=.2)), (1, .6, "click", dict(tone=1.2, amp=.4)), (1, .9, "success", dict(amp=.45))]),
    ("Fərqə bax", YEL, s_end, [
        "Eyni nəticə, qat-qat *az iş*.",
        "Qayda sadədir: WHERE-də indeksli sütunu *təmiz* saxla."],
     [(0, .1, "impact", dict(amp=.4)), (0, .8, "click", dict(tone=1.3, amp=.4)), (1, .1, "impact", dict(amp=.45)), (1, 1.6, "success", dict(amp=.35))]),
]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    preset = sys.argv[2] if len(sys.argv) > 2 else ("preview" if mode == "preview" else "final")
    cfg = dict(E.PRESETS[preset], music=.55, atmos=.12, sfx=.8)
    out = "/home/claude/v21out/outAZ1"; os.makedirs(out, exist_ok=True)
    run21(SCENES, Stage21(1080, 1920, 30, cfg=cfg), out, "/home/claude/en/az1_funksiya_ve_indeks.mp4", mode, seed=71, max_dur=45)
