from common import *
from PIL import Image, ImageDraw
WW, HH = 1920, 1080
im = rain.crop((0, 0, W, HH)).resize((WW, HH))
im = Image.blend(im, Image.new("RGB", (WW, HH), BG), .6); d = ImageDraw.Draw(im)
for r in range(800, 0, -25):
    d.ellipse((960 - r * 1.3, 470 - r * .6, 960 + r * 1.3, 470 + r * .6), fill=mix(CYAN, .07 * (1 - r / 800)))
d.rounded_rectangle((80, 70, 760, 160), 45, fill=YEL)
ct(d, 88, "ORACLE · FROM ZERO", SB(50), BG, 1, cx=420)
ct(d, 215, "FORGOT THE WHERE?", SB(130), WHITE, 1, cx=960)
ct(d, 410, "EVERY ROW CHANGED", SB(120), RED, 1, cx=960)
cols = [GREEN, YEL, RED]; names = ["INSERT", "UPDATE", "DELETE"]
for k in range(3):
    x = 260 + k * 480
    d.rounded_rectangle((x, 660, x + 420, 800), 30, fill=CARD, outline=cols[k], width=7)
    ct(d, 700, names[k], SB(46), cols[k], 1, cx=x + 210)
ct(d, 870, "INSERT, UPDATE, DELETE from zero", SB(50), WHITE, 1, cx=960)
d.rounded_rectangle((1400, 960, 1890, 1050), 40, fill=CARD, outline=YEL, width=4)
ct(d, 981, "@sql_developer_no1", SB(40), GREEN, 1, cx=1645)
im.resize((1280, 720), Image.LANCZOS).save("/home/claude/sql-developer-videos/thumbs/long8.jpg", quality=92)
print("ok")
