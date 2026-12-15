import numpy as np, math, random, wave, subprocess, sys, os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor

W, H, FPS = 1920, 1080, 30
PW, PH = 900, 600
OUT = os.path.expanduser("~/Documents/spot_the_difference")
SR = 44100
RGB = ImageColor.getrgb

# ---------------------------------------------------------------- fonts
FP = "/System/Library/Fonts/Avenir Next.ttc"
def _idx(*names):
    for want in names:
        for i in range(24):
            try: f = ImageFont.truetype(FP, 20, index=i)
            except Exception: break
            if want == f.getname()[1]: return i
    return 0
FIDX = {"heavy": _idx("Heavy", "Bold"), "bold": _idx("Demi Bold", "Bold"), "reg": _idx("Medium", "Regular")}
@lru_cache(None)
def F(kind, size): return ImageFont.truetype(FP, int(size), index=FIDX[kind])
def fit(d, text, kind, size, maxw):
    while d.textlength(text, font=F(kind, size)) > maxw and size > 10: size -= 2
    return F(kind, size)

# ---------------------------------------------------------------- scene canvas
class Cv:
    def __init__(s, S=2):
        s.S = S; s.img = Image.new("RGB", (PW*S, PH*S)); s.d = ImageDraw.Draw(s.img)
    def grad(s, top, bot, y0=0, y1=PH):
        h = int((y1-y0)*s.S); t = np.linspace(0, 1, h)[:, None, None]
        a = np.array(RGB(top))[None, None, :]; b = np.array(RGB(bot))[None, None, :]
        arr = (a + (b-a)*t) * np.ones((1, PW*s.S, 1))
        s.img.paste(Image.fromarray(arr.astype("uint8")), (0, int(y0*s.S)))
    def ell(s, cx, cy, rx, ry, fill, outline=None, w=0):
        S = s.S; s.d.ellipse(((cx-rx)*S, (cy-ry)*S, (cx+rx)*S, (cy+ry)*S), fill=fill, outline=outline, width=int(w*S))
    def rect(s, x0, y0, x1, y1, fill, r=0):
        S = s.S
        if r: s.d.rounded_rectangle((x0*S, y0*S, x1*S, y1*S), radius=r*S, fill=fill)
        else: s.d.rectangle((x0*S, y0*S, x1*S, y1*S), fill=fill)
    def poly(s, pts, fill): s.d.polygon([(x*s.S, y*s.S) for x, y in pts], fill=fill)
    def line(s, pts, fill, w): s.d.line([(x*s.S, y*s.S) for x, y in pts], fill=fill, width=int(w*s.S), joint="curve")
    def out(s): return s.img.resize((PW, PH), Image.LANCZOS)

def cloud(c, cx, cy, k=1.0, col="#FFFFFF"):
    for dx, dy, rx, ry in ((0, 0, 60, 30), (-45, 10, 40, 22), (50, 10, 45, 24), (12, -18, 38, 28)):
        c.ell(cx+dx*k, cy+dy*k, rx*k, ry*k, col)

# ---------------------------------------------------------------- scene 1: countryside (easy, 3 diffs)
def scene_country(b):
    c = Cv(); rnd = random.Random(3)
    c.grad("#4FB0F2", "#E2F6FF", 0, 440)
    for r, a in ((84, "#F3F9FF"), (66, "#FFF3B0")): c.ell(770, 95, r, r, a)
    c.ell(770, 95, 48, 48, "#FFC72C")
    cloud(c, 140, 110, 1.0); cloud(c, 650, 235, 0.7)
    if not b: cloud(c, 500, 170, 1.1)                       # DIFF 1
    c.ell(220, 480, 440, 160, "#8ED081"); c.ell(720, 490, 390, 140, "#79C46E")
    c.rect(0, 440, 900, 600, "#5DB85A")
    c.poly([(415, 440), (455, 440), (540, 600), (330, 600)], "#E8D3A2")
    for x in list(range(0, 300, 40)) + list(range(620, 900, 40)):
        c.rect(x+6, 465, x+20, 530, "#FFFFFF", 4)
    c.rect(0, 485, 300, 495, "#F2F2F2"); c.rect(0, 510, 300, 520, "#F2F2F2")
    c.rect(620, 485, 900, 495, "#F2F2F2"); c.rect(620, 510, 900, 520, "#F2F2F2")
    # house
    c.rect(330, 300, 540, 440, "#F8E6C4"); c.rect(480, 235, 512, 290, "#9C4A3C")
    c.poly([(308, 308), (435, 212), (562, 308)], "#C0392B"); c.poly([(335, 304), (435, 232), (535, 304)], "#D64A39")
    for sx in (355, 470):
        c.rect(sx, 340, sx+46, 386, "#FFFFFF", 4); c.rect(sx+4, 344, sx+42, 382, "#9AD8F5", 3)
        c.rect(sx+22, 344, sx+25, 382, "#FFFFFF"); c.rect(sx+4, 362, sx+42, 365, "#FFFFFF")
    c.rect(415, 368, 455, 440, "#8D5524" if not b else "#2E86DE", 6); c.ell(446, 408, 4, 4, "#FFD54A")
    for i, (sx, sy, r) in enumerate(((498, 215, 14), (510, 185, 19), (528, 150, 24))): c.ell(sx, sy, r, r, "#E9EEF2")
    # trees
    c.rect(95, 335, 122, 445, "#8B5A2B")
    for dx, dy, rx, ry in ((108, 305, 72, 66), (66, 340, 46, 40), (152, 342, 46, 40)): c.ell(dx, dy, rx, ry, "#2E9E4F")
    c.ell(90, 290, 30, 24, "#43B866")
    c.rect(758, 345, 784, 455, "#8B5A2B")
    can = "#2E9E4F" if not b else "#F2994A"
    for dx, dy, rx, ry in ((771, 320, 74, 68), (728, 352, 44, 38), (814, 354, 44, 38)): c.ell(dx, dy, rx, ry, can)  # DIFF 3
    c.ell(752, 298, 30, 24, "#43B866" if not b else "#F7B267")
    for _ in range(40):
        x, y = rnd.randint(10, 890), rnd.randint(535, 592)
        col = rnd.choice(["#FF6B9D", "#FFD93D", "#FFFFFF", "#C77DFF"])
        if 330 < x < 560 and y < 600: continue
        c.ell(x, y, 6, 6, col); c.ell(x, y, 2.5, 2.5, "#FFB703")
    for bx, by in ((290, 70), (335, 52), (250, 95)):
        c.line([(bx-14, by-6), (bx, by), (bx+14, by-6)], "#33415C", 3)
    return c.out(), [(500, 170, 78), (435, 405, 50), (770, 320, 100)]

# ---------------------------------------------------------------- scene 2: underwater (medium, 4 diffs)
def fish(c, cx, cy, s, body, fin, dr):
    c.poly([(cx-dr*30*s, cy), (cx-dr*64*s, cy-24*s), (cx-dr*64*s, cy+24*s)], fin)
    c.poly([(cx-dr*10*s, cy-18*s), (cx+dr*8*s, cy-40*s), (cx+dr*22*s, cy-16*s)], fin)
    c.ell(cx, cy, 42*s, 24*s, body); c.ell(cx+dr*4*s, cy+8*s, 30*s, 10*s, "#FFFFFF33" if False else fin)
    c.ell(cx+dr*24*s, cy-6*s, 7*s, 7*s, "#FFFFFF"); c.ell(cx+dr*26*s, cy-6*s, 3.4*s, 3.4*s, "#10162F")
def scene_sea(b):
    c = Cv(); S = c.S
    c.grad("#22A9E6", "#04243F")
    ov = Image.new("RGBA", c.img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for x, w in ((60, 70), (260, 90), (520, 70), (760, 90)):
        od.polygon([(x*S, 0), ((x+w)*S, 0), ((x+w-150)*S, 560*S), ((x-190)*S, 560*S)], fill=(255, 255, 255, 22))
    c.img.paste(ov, (0, 0), ov)
    c.ell(450, 650, 640, 140, "#E9CF93"); c.ell(120, 610, 300, 70, "#D9BC7C"); c.ell(820, 615, 260, 60, "#D9BC7C")
    c.ell(40, 565, 70, 45, "#5C6B73"); c.ell(95, 575, 45, 28, "#74848C"); c.ell(860, 570, 60, 36, "#5C6B73")
    for x, h, col, ph in ((60, 200, "#1FBF75", 0), (100, 150, "#17A862", 1.5), (820, 220, "#1FBF75", 2.2), (865, 160, "#17A862", 0.7), (440, 130, "#1FBF75", 3)):
        pts = [(x+math.sin(i*0.7+ph)*16, 560-i*h/12) for i in range(13)]; c.line(pts, col, 14)
    for x in (560, 600):
        for ang in (-0.6, 0, 0.6):
            ex, ey = x+math.sin(ang)*60, 560-math.cos(ang)*70
            c.line([(x, 560), (ex, ey)], "#FF6B8B", 9); c.ell(ex, ey, 9, 9, "#FF93AB")
    # jellyfish
    c.ell(450, 250, 40, 34, "#F7A8D8"); c.rect(410, 250, 490, 262, "#F7A8D8")
    for i in range(5): c.line([(418+i*16, 262), (414+i*16+(i%2)*8, 300), (420+i*16, 330)], "#F7A8D8", 5)
    c.ell(437, 244, 5, 5, "#10162F"); c.ell(463, 244, 5, 5, "#10162F")
    # fish
    fish(c, 300, 200, 1.2, "#FF8A3D" if not b else "#9B5DE5", "#FFC15E" if not b else "#C9A7FF", 1)   # DIFF 1
    fish(c, 700, 320, 1.5, "#2EC4A0", "#8FF0D4", -1 if not b else 1)                                  # DIFF 4
    for x, y, s in ((130, 320, 0.7), (180, 360, 0.6), (95, 375, 0.55)): fish(c, x, y, s, "#FFD93D", "#FFF1A0", 1)
    fish(c, 560, 450, 0.8, "#EF476F", "#FF9AB0", -1)
    if not b:
        for bx, by, r in ((600, 170, 16), (630, 135, 11), (585, 120, 8)): c.ell(bx, by, r, r, "#BFE9FF", "#FFFFFF", 3)   # DIFF 3
    for bx, by, r in ((480, 90, 10), (505, 60, 7), (160, 120, 12), (180, 80, 8), (820, 150, 10), (845, 110, 7)):
        c.ell(bx, by, r, r, "#BFE9FF", "#FFFFFF", 3)
    if not b:                                                                                         # DIFF 2 starfish
        pts = []
        for i in range(10):
            r = 38 if i % 2 == 0 else 16; a = -math.pi/2 + i*math.pi/5
            pts.append((200+r*math.cos(a), 538+r*math.sin(a)))
        c.poly(pts, "#FF7043"); c.ell(200, 538, 6, 6, "#FFAB91")
    c.rect(655, 498, 785, 558, "#8D5524", 8); c.rect(655, 475, 785, 515, "#A66A2E", 20)
    c.rect(655, 505, 785, 518, "#FFC72C"); c.rect(710, 495, 730, 530, "#FFC72C", 4); c.ell(720, 515, 4, 4, "#5A3A12")
    return c.out(), [(300, 200, 78), (200, 538, 56), (606, 142, 64), (700, 320, 105)]

# ---------------------------------------------------------------- scene 3: night city (hard, 5 subtle diffs)
def scene_city(b):
    c = Cv(); rnd = random.Random(7)
    c.grad("#0A0E2E", "#55307A", 0, 520)
    for _ in range(80):
        x, y = rnd.randint(8, 892), rnd.randint(8, 280); r = rnd.choice([1, 1.4, 2, 2.4])
        c.ell(x, y, r, r, rnd.choice(["#FFFFFF", "#CFD8FF", "#FFE9C7"]))
    if not b:                                                                                 # DIFF 2 sparkle star
        c.poly([(250, 62), (255, 76), (269, 80), (255, 84), (250, 98), (245, 84), (231, 80), (245, 76)], "#FFFFFF")
    c.ell(730, 110, 52, 52, "#F4F1DE"); c.ell(730, 110, 60, 60, "#F4F1DE55" if False else "#E6DFC8") if False else None
    c.ell(712, 98, 11, 11, "#D8D4BC"); c.ell(738, 84, 6, 6, "#D8D4BC")
    if not b: c.ell(750, 130, 8, 8, "#D8D4BC")                                                # DIFF 4 crater
    blds, x = [], 0
    while x < 900:
        w = rnd.randint(72, 112); h = rnd.randint(170, 350); col = rnd.choice(["#141A44", "#1A2150", "#101638", "#1D2457"])
        wins = []
        for wy in range(520-h+20, 490, 32):
            for wx in range(x+10, x+w-20, 24): wins.append((wx, wy, rnd.random() < 0.5))
        blds.append((x, w, h, col, wins)); x += w+rnd.randint(0, 6)
    target = next(wd for wd in blds[3][4] if wd[2])
    tall = max(blds, key=lambda t: t[2])
    for x, w, h, col, wins in blds:
        c.rect(x, 520-h, x+w, 520, col)
        for wx, wy, lit in wins:
            on = lit and not ((wx, wy) == target[:2] and b)                                   # DIFF 1 window
            c.rect(wx, wy, wx+12, wy+17, "#FFD66B" if on else "#1C2350")
    ax = tall[0] + tall[1]//2
    c.line([(ax, 520-tall[2]), (ax, 520-tall[2]-45)], "#8892B0", 3)
    c.ell(ax, 520-tall[2]-47, 6, 6, "#FF3B3B" if not b else "#3BFF7A")                       # DIFF 3 antenna
    c.rect(0, 520, 900, 600, "#12122A"); c.rect(0, 520, 900, 526, "#2A2A52")
    for x in range(20, 900, 90): c.rect(x, 565, x+45, 570, "#E8E8F0")
    for x in (150, 520, 820):
        c.rect(x, 440, x+5, 520, "#6B7399"); c.ell(x+2, 440, 10, 8, "#FFE9A8")
    cc = "#E63946" if not b else "#2EC4B6"                                                    # DIFF 5 car
    c.rect(300, 540, 380, 572, cc, 10); c.rect(315, 522, 368, 548, cc, 10); c.rect(322, 528, 340, 545, "#BFE9FF", 3); c.rect(344, 528, 362, 545, "#BFE9FF", 3)
    c.ell(322, 574, 11, 11, "#0A0A14"); c.ell(358, 574, 11, 11, "#0A0A14"); c.ell(380, 553, 4, 4, "#FFF3A0")
    c.rect(620, 542, 700, 574, "#FFC72C", 10); c.rect(635, 524, 688, 550, "#FFC72C", 10); c.rect(642, 530, 660, 547, "#BFE9FF", 3); c.rect(664, 530, 682, 547, "#BFE9FF", 3)
    c.ell(642, 576, 11, 11, "#0A0A14"); c.ell(678, 576, 11, 11, "#0A0A14")
    return c.out(), [(target[0]+6, target[1]+8, 36), (250, 80, 38), (ax, 520-tall[2]-47, 36), (750, 130, 32), (340, 552, 58)]

LEVELS = [
    dict(name="BEGINNER", color="#2ED573", fn=scene_country, tip="TIP: look for missing objects and changed colors"),
    dict(name="INTERMEDIATE", color="#FFA502", fn=scene_sea, tip="TIP: compare shapes, direction and small groups"),
    dict(name="EXPERT", color="#FF4757", fn=scene_city, tip="TIP: scan every tiny detail - they hide in plain sight"),
]
for L in LEVELS:
    L["A"], L["diffs"] = L["fn"](False); L["B"], _ = L["fn"](True); L["n"] = len(L["diffs"])

# ---------------------------------------------------------------- static assets
def make_panel(img):
    m = Image.new("L", (PW*3, PH*3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, PW*3-1, PH*3-1), radius=90, fill=255)
    m = m.resize((PW, PH), Image.LANCZOS)
    out = Image.new("RGBA", (PW, PH)); out.paste(img, (0, 0)); out.putalpha(m)
    bd = Image.new("RGBA", (PW*3, PH*3), (0, 0, 0, 0)); ImageDraw.Draw(bd).rounded_rectangle((0, 0, PW*3-1, PH*3-1), radius=90, outline=(255, 255, 255, 235), width=15)
    return Image.alpha_composite(out, bd.resize((PW, PH), Image.LANCZOS))
for L in LEVELS: L["PA"], L["PB"] = make_panel(L["A"]), make_panel(L["B"])
SH = Image.new("RGBA", (PW+120, PH+120), (0, 0, 0, 0)); ImageDraw.Draw(SH).rounded_rectangle((60, 60, 60+PW, 60+PH), radius=30, fill=(0, 0, 0, 175))
SH = SH.filter(ImageFilter.GaussianBlur(18))
yy, xx = np.mgrid[0:H, 0:W]; tt_ = (xx/W*0.55 + yy/H*0.45)[..., None]
BG = Image.fromarray((np.array(RGB("#0B1330"))*(1-tt_) + np.array(RGB("#25397F"))*tt_).astype("uint8"))
vig = np.clip(1-0.38*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2, 0, 1)[..., None]
BG = Image.fromarray((np.array(BG)*vig).astype("uint8"))
BLACK = Image.new("RGB", (W, H), (0, 0, 0))
_r = random.Random(11)
BOKEH = [(_r.uniform(0, W), _r.uniform(0, H), _r.uniform(25, 80), _r.uniform(12, 30), _r.uniform(8, 22), _r.uniform(0, 6)) for _ in range(11)]
LX, RX, PY = 40, 980, 160

@lru_cache(None)
def ring_patch(r, a):
    S = 3; sz = 2*r+40; im = Image.new("RGBA", (sz*S, sz*S), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); c = sz*S//2
    def e(rad, **k): dd.ellipse((c-rad*S, c-rad*S, c+rad*S, c+rad*S), **k)
    e(r+6, fill=(255, 45, 149, int(a*0.04)))
    e(r+7, outline=(255, 255, 255, a), width=15*S); e(r+4, outline=(255, 45, 149, a), width=9*S)
    return im.resize((sz, sz), Image.LANCZOS)
@lru_cache(None)
def timer_patch(q, col):
    S = 4; sz = 270; im = Image.new("RGBA", (sz*S, sz*S), (0, 0, 0, 0)); dd = ImageDraw.Draw(im); c = sz*S//2; R = 112*S
    dd.ellipse((c-R, c-R, c+R, c+R), fill=(10, 18, 52, 235))
    dd.ellipse((c-R, c-R, c+R, c+R), outline=(40, 58, 120, 255), width=18*S)
    if q > 0: dd.arc((c-R, c-R, c+R, c+R), -90, -90+360*q/1000, fill=RGB(col), width=18*S)
    return im.resize((sz, sz), Image.LANCZOS)

# ---------------------------------------------------------------- timeline
segs = []; _t = 0.0
def add(k, dur, lv=None):
    global _t; segs.append((k, _t, dur, lv)); _t += dur
add("intro", 5)
for i, L in enumerate(LEVELS):
    add("card", 3, i); add("play", 30, i); add("reveal", 1.4+1.5*L["n"]+1.6, i)
add("outro", 6)
TOTAL = _t
def seg_at(t):
    for s in segs:
        if s[1] <= t < s[1]+s[2]: return s
    return segs[-1]
def ease(x): x = max(0, min(1, x)); return 1-(1-x)**3
def ap(lt, t0, d=0.5): return ease((lt-t0)/d)

# ---------------------------------------------------------------- drawing
def a_(col, a): r = RGB(col); return (r[0], r[1], r[2], int(255*max(0, min(1, a))))
def pill(d, box, col, text, kind="heavy", size=34, tcol="#0B1330", alpha=1, outline=None):
    d.rounded_rectangle(box, radius=(box[3]-box[1])//2, fill=a_(col, alpha) if col else None, outline=outline, width=3)
    f = fit(d, text, kind, size, box[2]-box[0]-40); d.text(((box[0]+box[2])/2, (box[1]+box[3])/2+1), text, font=f, fill=a_(tcol, alpha), anchor="mm")
def text_a(d, xy, s, kind, size, col, a=1, dy=0, anchor="mm"):
    if a <= 0: return
    d.text((xy[0], xy[1]+dy*(1-a)), s, font=F(kind, size), fill=a_(col, a), anchor=anchor)

def draw_particles(d, cx, cy, age, lv_i, diff_i):
    if age <= 0 or age > 1.1: return
    prng = random.Random(diff_i * 11 + lv_i * 37)
    cols = ["#FF2D95", "#FFD23F", "#2ED573", "#38BDF8", "#FF8A3D", "#FFFFFF", "#C77DFF"]
    for _ in range(22):
        ang = prng.uniform(0, 2*math.pi); spd = prng.uniform(60, 180)
        sz = prng.uniform(3, 9); pc = prng.choice(cols)
        ppx = cx + spd*age*math.cos(ang); ppy = cy + spd*age*math.sin(ang) + 70*age*age
        pa = max(0.0, 1.0 - age/1.0); ps = sz*pa
        if ps < 0.5: continue
        d.ellipse((ppx-ps, ppy-ps, ppx+ps, ppy+ps), fill=a_(pc, pa))

def draw_game(fr, d, lv, lt, phase):
    L = LEVELS[lv]; col = L["color"]
    pill(d, (40, 40, 470, 112), col, f"LEVEL {lv+1}  ·  {L['name']}", size=36)
    d.text((960, 76), "SPOT THE DIFFERENCE", font=F("heavy", 50), fill=(255, 255, 255, 255), anchor="mm")
    pill(d, (1510, 40, 1880, 112), "#FFFFFF", f"{L['n']} DIFFS", "bold", 36, "#FFFFFF", 0.0, outline=(255, 255, 255, 200))
    d.text((1695, 77), f"{L['n']} DIFFS", font=F("bold", 36), fill=(255, 255, 255, 255), anchor="mm")
    for x in (LX, RX): fr.paste(SH, (x-60, PY-60+12), SH)
    fr.paste(L["PA"], (LX, PY), L["PA"]); fr.paste(L["PB"], (RX, PY), L["PB"])
    found = 0
    if phase == "play":
        rem = 30-lt; q = rem/30; num = math.ceil(rem); e = num-rem
        tcol = "#38BDF8" if rem > 10 else ("#FFA502" if rem > 5 else "#FF4757")
        fillw = 1800*q; barc = tcol
    else:
        rev = lt; tcol = "#2ED573"; barc = "#2ED573"
        found = sum(1 for i in range(L["n"]) if rev >= 1.4+1.5*i)
        q = 1.0 if found == L["n"] else 0
        fillw = 1800*found/L["n"]
    d.rounded_rectangle((60, 792, 1860, 808), radius=8, fill=(36, 54, 110, 255))
    if fillw > 4: d.rounded_rectangle((60, 792, 60+fillw, 808), radius=8, fill=a_(barc, 1))
    # ring
    if phase == "play":
        fr.paste(timer_patch(int(q*1000), tcol), (960-135, 935-135), timer_patch(int(q*1000), tcol))
        if lt < 0.9: d.text((960, 937), "GO!", font=F("heavy", 80), fill=a_("#FFFFFF", 1), anchor="mm")
        else:
            sz = 100 + (22*max(0, 1-e*4) if rem <= 10 else 0)
            d.text((960, 937), str(num), font=F("heavy", int(sz)), fill=a_("#FF6B7A" if rem <= 5 else "#FFFFFF", 1), anchor="mm")
        d.text((960, 1060), "SECONDS LEFT", font=F("bold", 22), fill=(170, 190, 240, 255), anchor="mm") if False else None
        d.text((470, 935), L["tip"], font=fit(d, L["tip"], "reg", 28, 620), fill=(200, 214, 250, 255), anchor="mm") if False else None
        d.text((960, 790-26), "", font=F("reg", 10), fill=(0, 0, 0, 0))
        tx = fit(d, L["tip"], "reg", 30, 700)
        d.text((1420, 935), L["tip"], font=tx, fill=(190, 206, 250, 255), anchor="mm")
    else:
        fr.paste(timer_patch(1000 if found == L["n"] else int(1000*found/L["n"]), "#2ED573"), (960-135, 935-135), timer_patch(1000 if found == L["n"] else int(1000*found/L["n"]), "#2ED573"))
        if lt < 1.4:
            d.text((960, 937), "0", font=F("heavy", 100), fill=a_("#FF6B7A", 1), anchor="mm")
        elif lt < 1.4 + L["n"]*1.5:
            d.text((960, 925), f"{found}/{L['n']}", font=F("heavy", 80), fill=a_("#FFFFFF", 1), anchor="mm")
            d.text((960, 982), "FOUND", font=F("bold", 24), fill=(46, 213, 115, 255), anchor="mm")
    # dots
    n = L["n"]; x0 = 480-(n-1)*30
    in_celebration = phase == "reveal" and lt >= 1.4 + L["n"]*1.5
    if not in_celebration:
        d.text((480, 880), "DIFFERENCES", font=F("bold", 22), fill=(170, 190, 240, 255), anchor="mm")
        for i in range(n):
            on = i < found
            d.ellipse((x0+i*60-20, 935-20, x0+i*60+20, 935+20), fill=a_("#2ED573", 1) if on else None, outline=(120, 140, 210, 255) if not on else None, width=4)
            if on: d.text((x0+i*60, 936), str(i+1), font=F("heavy", 24), fill=a_("#0B1330", 1), anchor="mm")
            else: d.text((x0+i*60, 936), "?", font=F("heavy", 24), fill=(120, 140, 210, 255), anchor="mm")
    if phase == "reveal":
        for i, (cx, cy, r) in enumerate(L["diffs"]):
            a = lt-(1.4+1.5*i)
            if a < 0: continue
            p = min(1, a/0.35); e_ = ease(p)
            rr = int(r*(1+(1-e_)*0.9)*(1+(0.04*math.sin(a*6) if p >= 1 else 0)))
            al = int(e_*255)//17*17
            patch = ring_patch(rr, al)
            for px in (LX, RX):
                fr.paste(patch, (px+cx-patch.width//2, PY+cy-patch.height//2), patch)
                bx = min(PW-26, cx+int(r*0.72)); by = max(26, cy-int(r*0.72))
                if p >= 0.6:
                    s = min(1, (p-0.6)/0.4)
                    d.ellipse((px+bx-22*s, PY+by-22*s, px+bx+22*s, PY+by+22*s), fill=(255, 45, 149, 255), outline=(255, 255, 255, 255), width=3)
                    if s > .8: d.text((px+bx, PY+by+1), str(i+1), font=F("heavy", 26), fill=(255, 255, 255, 255), anchor="mm")
                draw_particles(d, px+cx, PY+cy, a, lv, i)
        if lt < 1.4:
            vfade = max(0.0, math.sin(math.pi * min(lt, 0.5) / 0.5)) * 0.72
            if vfade > 0.02:
                for ri in range(5):
                    th = 28 + ri*20; alp = int(vfade * 190 * max(0, 1 - ri*0.17))
                    if alp < 4: break
                    d.rectangle((0, 0, W, th), fill=(210, 30, 50, alp))
                    d.rectangle((0, H-th, W, H), fill=(210, 30, 50, alp))
                    d.rectangle((0, 0, th, H), fill=(210, 30, 50, alp))
                    d.rectangle((W-th, 0, W, H), fill=(210, 30, 50, alp))
            bp = ease(min(1.0, lt/0.35)) if lt < 0.7 else ease(max(0.0, 1.0-(lt-0.7)/0.4))
            bh = int(72 * bp)
            if bh > 0:
                d.rectangle((0, 0, W, bh), fill=(0, 0, 0, 240))
                d.rectangle((0, H-bh, W, H), fill=(0, 0, 0, 240))
            if lt > 0.3:
                ta = min(1.0, (lt-0.3)/0.45)
                tb = max(0.0, 1.0-(lt-0.95)/0.35) if lt > 0.95 else 1.0
                alpha_t = ta * tb
                slide = int(28*(1-ease(min(1.0, (lt-0.3)/0.45))))
                d.text((960, 486+slide), "REVEALING", font=F("heavy", 102),
                       fill=(255, 255, 255, int(255*alpha_t)), anchor="mm")
                d.text((960, 598+slide), "ANSWERS", font=F("heavy", 102),
                       fill=a_(col, int(255*alpha_t)), anchor="mm")
                if lt > 0.55 and alpha_t > 0.1:
                    nd = int((lt-0.55)*6) % 4 + 1
                    d.text((960, 695), "·" * nd, font=F("reg", 60),
                           fill=(200, 220, 255, int(140*alpha_t)), anchor="mm")
        te = 1.4 + L["n"]*1.5
        if lt >= te:
            ct = lt - te
            ca = min(1.0, ct/0.4); cb = max(0.0, 1.0-(ct-1.0)/0.6) if ct > 1.0 else 1.0
            alpha_c = ca * cb
            if alpha_c > 0.01:
                crng = random.Random(77 + lv)
                for _ in range(30):
                    pcol = crng.choice(["#FFD23F","#FF2D95","#2ED573","#38BDF8","#FF8A3D","#FFFFFF"])
                    ang = crng.uniform(0, 2*math.pi); spd = crng.uniform(220, 520)
                    cpx = 960 + spd*ct*math.cos(ang); cpy = 540 + spd*ct*math.sin(ang) + 160*ct*ct
                    ps = crng.uniform(5, 13)*max(0, 1-ct/1.5)
                    if ps > 0.5 and 10 < cpx < W-10 and 10 < cpy < H-10:
                        d.ellipse((cpx-ps, cpy-ps, cpx+ps, cpy+ps), fill=a_(pcol, alpha_c*0.9))
                cel_sz = int(78 - 14*ease(min(1.0, ct/0.4)))
                fcel = fit(d, "ALL DIFFERENCES FOUND!", "heavy", cel_sz, W-240)
                d.text((960, 937), "ALL DIFFERENCES FOUND!", font=fcel,
                       fill=a_("#2ED573", alpha_c), anchor="mm")
                for di in range(5):
                    dcx = 960 + (di-2)*36; dcy = 1012
                    d.ellipse((dcx-10, dcy-10, dcx+10, dcy+10), fill=a_("#FFD23F", alpha_c*0.9))

def draw_card(fr, d, lv, lt):
    L = LEVELS[lv]; col = L["color"]
    a = ap(lt, 0.05, 0.5); b = ap(lt, 0.35, 0.5); c = ap(lt, 0.7, 0.5)
    text_a(d, (960, 330), f"LEVEL {lv+1}", "heavy", 190, "#FFFFFF", a, 40)
    text_a(d, (960, 520), L["name"], "heavy", 130, col, b, 40)
    for i in range(3):
        on = i <= lv
        cx = 960+(i-1)*90
        d.ellipse((cx-28, 650-28, cx+28, 650+28), fill=a_(col, c) if on else None, outline=(120, 140, 210, int(255*c)), width=5)
    text_a(d, (960, 780), f"Find {L['n']} differences in 30 seconds", "bold", 52, "#DCE6FF", c, 20)

def draw_intro(fr, d, lt):
    a = ap(lt, 0.1, 0.7); S = 1
    cx, cy = 960, 285 + (1-a)*-40
    ca = int(255*a)
    d.ellipse((cx-72, cy-72, cx+72, cy+72), outline=(255, 255, 255, ca), width=16)
    d.line([(cx+52, cy+52), (cx+112, cy+112)], fill=(255, 71, 149, ca), width=26)
    d.ellipse((cx+101, cy+101, cx+123, cy+123), fill=(255, 71, 149, ca))
    d.line([(cx-28, cy-14), (cx+28, cy-14)], fill=(255, 255, 255, ca), width=10); d.line([(cx-28, cy+16), (cx+28, cy+16)], fill=(255, 255, 255, ca), width=10)
    d.line([(cx+22, cy-34), (cx-22, cy+36)], fill=(255, 71, 149, ca), width=9)
    text_a(d, (960, 530), "SPOT THE", "heavy", 150, "#FFFFFF", ap(lt, 0.5), 40)
    text_a(d, (960, 680), "DIFFERENCE", "heavy", 150, "#FFD23F", ap(lt, 0.8), 40)
    text_a(d, (960, 800), "Can you find them all?", "reg", 52, "#C9D6FF", ap(lt, 1.5), 20)
    for i, L in enumerate(LEVELS):
        ca_ = ap(lt, 2.2+i*0.45, 0.5); x = 960+(i-1)*420
        if ca_ > 0:
            pill(d, (x-190, 880-ca_*0+0, x+190, 960), L["color"], f"{L['name']}  ·  {L['n']} DIFFS", size=34, alpha=ca_)

def draw_outro(fr, d, lt):
    text_a(d, (960, 380), "HOW MANY DID", "heavy", 130, "#FFFFFF", ap(lt, 0.2), 40)
    text_a(d, (960, 520), "YOU FIND?", "heavy", 150, "#FFD23F", ap(lt, 0.5), 40)
    text_a(d, (960, 680), "Comment your score below", "bold", 54, "#DCE6FF", ap(lt, 1.3), 20)
    text_a(d, (960, 780), "Like  ·  Share  ·  Subscribe for more puzzles", "reg", 44, "#9FB4F0", ap(lt, 2.0), 20)
    for i, L in enumerate(LEVELS):
        a = ap(lt, 2.6+i*0.3, 0.4)
        if a > 0: d.ellipse((960+(i-1)*100-26, 900-26, 960+(i-1)*100+26, 900+26), fill=a_(L["color"], a))

def render(t):
    kind, s, dur, lv = seg_at(t); lt = t-s
    fr = BG.copy(); d = ImageDraw.Draw(fr, "RGBA")
    for x, y, r, al, v, ph in BOKEH:
        xx_ = (x+v*t*3) % (W+200)-100; yy_ = y+math.sin(t*0.4+ph)*30
        d.ellipse((xx_-r, yy_-r, xx_+r, yy_+r), fill=(140, 180, 255, int(al)))
    if kind == "intro": draw_intro(fr, d, lt)
    elif kind == "card": draw_card(fr, d, lv, lt)
    elif kind == "outro": draw_outro(fr, d, lt)
    else: draw_game(fr, d, lv, lt, kind)
    f = 1.0
    if kind in ("intro", "card", "play", "outro"): f = min(f, lt/0.4)
    if kind in ("intro", "card", "reveal", "outro"): f = min(f, (dur-lt)/0.4)
    f = max(0, min(1, f))
    if f < 1: fr = Image.blend(BLACK, fr, f)
    return fr

# ---------------------------------------------------------------- audio
N = int((TOTAL+1.0)*SR)
rng = np.random.default_rng(5)
def mf(m): return 440*2**((m-69)/12)
def put(buf, sig, t0, g=1.0):
    i = int(t0*SR)
    if i >= len(buf): return
    j = min(len(buf), i+len(sig)); buf[i:j] += sig[:j-i]*g
def tarr(d): return np.arange(int(d*SR))/SR
def tick(f, g=1.0):
    t = tarr(0.12); n = rng.standard_normal(len(t))
    return g*(np.sin(2*np.pi*f*t)*np.exp(-t*70) + 0.5*np.sin(2*np.pi*f*0.5*t)*np.exp(-t*50) + 0.35*n*np.exp(-t*220))
def beep(f, d=0.16):
    t = tarr(d); env = np.minimum(1, t/0.005)*np.exp(-t*7)
    return (np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t))*env
def bell(f, d=1.4):
    t = tarr(d); s = 0
    for k, a, dc in ((1, 1, 3.0), (2.76, 0.45, 5), (5.4, 0.2, 8), (0.5, 0.35, 2.5)): s = s + a*np.sin(2*np.pi*f*k*t)*np.exp(-t*dc)
    return s*np.minimum(1, t/0.003)
def buzzer(d=0.9):
    t = tarr(d); s = 0
    for f0 in (196, 207.7):
        for k in range(1, 9): s = s + np.sin(2*np.pi*f0*k*t)/k
    env = np.minimum(1, t/0.01)*np.minimum(1, (d-t)/0.15)
    return s*env*0.5
def whoosh(d=0.8, f0=250, f1=2200):
    t = tarr(d); env = np.sin(np.pi*t/d)**2
    ph = 2*np.pi*np.cumsum(np.linspace(f0, f1, len(t)))/SR
    n = rng.standard_normal(len(t)); n = np.convolve(n, np.ones(10)/10, "same")
    return (np.sin(ph)*0.25+n*0.9)*env
def impact(d=1.8):
    t = tarr(d); return np.sin(2*np.pi*(48+60*np.exp(-t*8))*t)*np.exp(-t*2.5)+0.4*rng.standard_normal(len(t))*np.exp(-t*30)
def pop(): t = tarr(0.25); return np.sin(2*np.pi*(500+900*t*4)*t)*np.exp(-t*20)

def build_audio():
    fx = np.zeros(N); mu = np.zeros(N)
    # music bed
    beat = 60/96; bar = 4*beat
    prog = [(36, [60, 64, 67]), (31, [59, 62, 67]), (33, [60, 64, 69]), (29, [60, 65, 69])]
    for bi in range(int(TOTAL/bar)+2):
        t0 = bi*bar; bass, pad = prog[bi % 4]
        tt = tarr(bar+0.7); env = np.minimum(1, tt/0.4)*np.minimum(1, (bar+0.7-tt)/0.7)
        for p in pad:
            f = mf(p); put(mu, (np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt)+np.sin(2*np.pi*f*1.004*tt))*env*0.035, t0)
        for bt in (0, 2, 2.5):
            tb = tarr(0.9); put(mu, (np.sin(2*np.pi*mf(bass)*tb)+0.25*np.sin(4*np.pi*mf(bass)*tb))*np.exp(-tb*3.5)*np.minimum(1, tb/0.005)*0.2, t0+bt*beat)
        notes = pad+[pad[0]+12]; pat = [0, 1, 2, 3, 2, 1, 3, 2]
        for k in range(8):
            f = mf(notes[pat[k]]+12); ta = tarr(0.6)
            put(mu, (np.sin(2*np.pi*f*ta)+0.3*np.sin(4*np.pi*f*ta)+0.1*np.sin(6*np.pi*f*ta))*np.exp(-ta*8)*np.minimum(1, ta/0.004)*0.07, t0+k*beat/2)
    # music ducking curve
    pts = [(0, 1.0)]
    for kind, s, dur, lv in segs:
        if kind == "play": pts += [(s-0.1, 0.9), (s+0.6, 0.38), (s+dur-0.2, 0.38), (s+dur+0.5, 0.9)]
    pts += [(TOTAL+1, 0.9)]
    gain = np.interp(np.arange(N)/SR, [p[0] for p in pts], [p[1] for p in pts])
    mu *= gain
    # fade music end
    mu *= np.clip((TOTAL+0.6-np.arange(N)/SR)/1.5, 0, 1)
    # fx
    for kind, s, dur, lv in segs:
        if kind == "intro":
            put(fx, impact(), s+0.5, 0.9); put(fx, whoosh(0.7, 200, 1500), s+0.0, 0.5)
            for i in range(3): put(fx, bell(mf(72+i*4), 1.0), s+2.2+i*0.45, 0.25)
        if kind == "card":
            put(fx, whoosh(0.8), s, 0.55)
            for i in range(lv+1): put(fx, bell(mf(76+i*3), 0.8), s+0.8+i*0.15, 0.25)
        if kind == "play":
            put(fx, bell(mf(79), 1.0), s, 0.5); put(fx, bell(mf(84), 1.2), s+0.12, 0.5)
            for k in range(30):
                rem = 30-k; tm = s+k
                if rem > 5:
                    put(fx, tick(2000 if k % 2 == 0 else 1300, 0.85 if rem > 10 else 1.0), tm, 0.8)
                    if 5 < rem <= 10: put(fx, tick(1600, 0.6), tm+0.5, 0.7)
                else:
                    put(fx, beep(1175 if rem > 1 else 1568, 0.18), tm, 0.55)
                    put(fx, tick(2200, 0.5), tm+0.5, 0.6)
            put(fx, buzzer(0.5), s+30, 0.22)
        if kind == "reveal":
            n = LEVELS[lv]["n"]
            put(fx, impact(1.5), s, 0.78); put(fx, whoosh(0.65, 300, 2800), s, 0.42)
            for i in range(n):
                tm = s+1.4+i*1.5
                put(fx, pop(), tm, 0.6); put(fx, bell(mf(79+i*2+(i//2)), 1.5), tm+0.1, 0.55)
            te = s+1.4+n*1.5
            for j, m in enumerate((72, 76, 79, 84, 88, 91)): put(fx, bell(mf(m+12), 1.6), te+j*0.07, 0.45)
            put(fx, impact(0.8), te, 0.38)
        if kind == "outro":
            put(fx, whoosh(0.8, 300, 2500), s, 0.4)
            for j, m in enumerate((72, 76, 79, 84)): put(fx, bell(mf(m), 1.6), s+0.3+j*0.12, 0.35)
    mix = mu*1.0 + fx*0.55
    mix = np.tanh(mix*1.2); mix = mix/np.max(np.abs(mix))*0.89
    stereo = np.stack([mix, np.roll(mix, 12)*0.98], 1)
    pcm = (stereo*32767).astype("<i2")
    path = f"{OUT}/audio.wav"
    with wave.open(path, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return path

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs(f"{OUT}/stills", exist_ok=True)
        times = [3.5, 5+1.5, 8+0.5, 8+3+10, 8+3+28, 8+3+30+8]
        for lv in range(3):
            s0 = [x for x in segs if x[3] == lv]
            times += [s0[0][1]+1.5, s0[1][1]+12, s0[1][1]+27, s0[2][1]+s0[2][2]-1]
        times += [TOTAL-3]
        for i, t in enumerate(times): render(t).save(f"{OUT}/stills/s{i:02d}_{t:.1f}.png")
        print("stills done", TOTAL); sys.exit()
    print("total", TOTAL)
    wav = build_audio(); print("audio ok")
    out = f"{OUT}/spot_the_difference.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-t", f"{TOTAL}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(TOTAL*FPS)
    for i in range(nf):
        p.stdin.write(render(i/FPS).tobytes())
        if i % 300 == 0: print(i, "/", nf, flush=True)
    p.stdin.close(); p.wait(); print("done", out)
