"""
EagleEyePuzzles — YouTube channel profile picture generator.
Output: eagleeyepuzzles_pfp.png  (1000×1000 px, transparent-safe)
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1000
S = 2          # 2× supersampling → render at 2000×2000, downsample
RW = W * S
RH = H * S

img  = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

def sc(v):   return int(v * S)
def col(hex_str, a=255):
    h = hex_str.lstrip("#")
    r,g,b = int(h[0:2],16), int(h[2:4],16), int(h[4:6],16)
    return (r, g, b, a)
def lerp_col(c1, c2, t):
    return tuple(int(c1[i] + (c2[i]-c1[i])*t) for i in range(4))

CX, CY = sc(500), sc(500)
R      = sc(470)      # outer circle radius

# ── 1. Background circle ─────────────────────────────────────────────────────
# Deep navy radial gradient via concentric ellipses
bg_outer = col("#0A0E2A")
bg_inner = col("#0F2255")
steps = 80
for i in range(steps, -1, -1):
    t   = i / steps
    r_i = int(R * t)
    c_i = lerp_col(bg_inner, bg_outer, t)
    draw.ellipse((CX-r_i, CY-r_i, CX+r_i, CY+r_i), fill=c_i)

# ── 2. Eagle iris ─────────────────────────────────────────────────────────────
# Concentric rings: outer amber → mid gold/rust → inner dark amber
iris_r = sc(310)
iris_layers = [
    (sc(310), "#7B3F00"),
    (sc(290), "#A0520A"),
    (sc(265), "#C4680F"),
    (sc(240), "#D97E18"),
    (sc(218), "#E8A020"),
    (sc(195), "#F0B830"),
    (sc(175), "#D4820E"),
    (sc(155), "#B8640A"),
    (sc(135), "#8B4000"),
]
for r_i, hex_c in iris_layers:
    draw.ellipse((CX-r_i, CY-r_i, CX+r_i, CY+r_i), fill=col(hex_c))

# Iris radial streaks (texture)
prng = random.Random(42)
for i in range(180):
    ang  = prng.uniform(0, 2*math.pi)
    r0   = sc(prng.randint(80, 140))
    r1   = sc(prng.randint(145, 300))
    brt  = prng.uniform(0.0, 0.25)
    lw   = sc(prng.randint(1, 3))
    streak_col = (255, 200, 80, int(brt * 180))
    x0   = int(CX + r0 * math.cos(ang)); y0 = int(CY + r0 * math.sin(ang))
    x1   = int(CX + r1 * math.cos(ang)); y1 = int(CY + r1 * math.sin(ang))
    draw.line([(x0,y0),(x1,y1)], fill=streak_col, width=max(1,lw))

# Dark inner ring around pupil
draw.ellipse((CX-sc(135), CY-sc(135), CX+sc(135), CY+sc(135)), fill=col("#3B1800"))
draw.ellipse((CX-sc(118), CY-sc(118), CX+sc(118), CY+sc(118)), fill=col("#100800"))

# ── 3. Pupil — eagle silhouette ───────────────────────────────────────────────
# Draw eagle body, wings, talons as simple polygons scaled to pupil area
PR = sc(112)   # pupil radius for clipping

def eagle(scale=1.0, ox=0, oy=0):
    """Very simplified eagle silhouette, top-wings-spread pose."""
    s = scale * S
    pts_body = [
        (CX+ox+int(0*s),    CY+oy+int(-10*s)),   # top of head
        (CX+ox+int(14*s),   CY+oy+int(-2*s)),
        (CX+ox+int(16*s),   CY+oy+int(10*s)),
        (CX+ox+int(8*s),    CY+oy+int(32*s)),
        (CX+ox+int(0*s),    CY+oy+int(36*s)),
        (CX+ox+int(-8*s),   CY+oy+int(32*s)),
        (CX+ox+int(-16*s),  CY+oy+int(10*s)),
        (CX+ox+int(-14*s),  CY+oy+int(-2*s)),
    ]
    draw.polygon(pts_body, fill=col("#FFFFFF", 220))

    # Left wing
    pts_lw = [
        (CX+ox+int(-16*s),  CY+oy+int(10*s)),
        (CX+ox+int(-90*s),  CY+oy+int(-28*s)),
        (CX+ox+int(-85*s),  CY+oy+int(-10*s)),
        (CX+ox+int(-40*s),  CY+oy+int(18*s)),
        (CX+ox+int(-20*s),  CY+oy+int(26*s)),
    ]
    draw.polygon(pts_lw, fill=col("#FFFFFF", 220))

    # Right wing
    pts_rw = [
        (CX+ox+int(16*s),   CY+oy+int(10*s)),
        (CX+ox+int(90*s),   CY+oy+int(-28*s)),
        (CX+ox+int(85*s),   CY+oy+int(-10*s)),
        (CX+ox+int(40*s),   CY+oy+int(18*s)),
        (CX+ox+int(20*s),   CY+oy+int(26*s)),
    ]
    draw.polygon(pts_rw, fill=col("#FFFFFF", 220))

    # Tail
    pts_tail = [
        (CX+ox+int(-8*s),  CY+oy+int(32*s)),
        (CX+ox+int(8*s),   CY+oy+int(32*s)),
        (CX+ox+int(14*s),  CY+oy+int(56*s)),
        (CX+ox+int(0*s),   CY+oy+int(52*s)),
        (CX+ox+int(-14*s), CY+oy+int(56*s)),
    ]
    draw.polygon(pts_tail, fill=col("#FFFFFF", 200))

    # Head + beak
    draw.ellipse((
        CX+ox+int(-10*s), CY+oy+int(-28*s),
        CX+ox+int(10*s),  CY+oy+int(-8*s)
    ), fill=col("#FFFFFF", 240))
    pts_beak = [
        (CX+ox+int(8*s),   CY+oy+int(-20*s)),
        (CX+ox+int(20*s),  CY+oy+int(-16*s)),
        (CX+ox+int(8*s),   CY+oy+int(-12*s)),
    ]
    draw.polygon(pts_beak, fill=col("#F0C040", 240))

eagle(scale=0.9, ox=0, oy=sc(10))

# ── 4. Iris highlight (specular glint) ────────────────────────────────────────
for step, (rr, aa) in enumerate([(sc(60),80),(sc(40),120),(sc(22),160),(sc(10),100)]):
    gx = CX - sc(80); gy = CY - sc(80)
    draw.ellipse((gx-rr, gy-rr, gx+rr, gy+rr), fill=(255,255,255,aa))

# ── 5. Outer limbal ring (dark edge of iris) ──────────────────────────────────
for t, aa in [(sc(315),200),(sc(320),130),(sc(325),60),(sc(330),20)]:
    draw.ellipse((CX-t, CY-t, CX+t, CY+t), outline=(10,5,0,aa), width=sc(4))

# ── 6. Puzzle piece border notches ───────────────────────────────────────────
# Four notches at N/E/S/W positions on the outer ring
notch_r   = sc(38)
notch_pos = [
    (CX,         CY - R),   # top
    (CX + R,     CY),       # right
    (CX,         CY + R),   # bottom
    (CX - R,     CY),       # left
]
for nx, ny in notch_pos:
    # filled bump protruding outward (tab shape)
    draw.ellipse((nx-notch_r, ny-notch_r, nx+notch_r, ny+notch_r),
                 fill=col("#1A2E6E"), outline=col("#F0B830"), width=sc(3))
    # inner puzzle indent mark
    draw.ellipse((nx-sc(14), ny-sc(14), nx+sc(14), ny+sc(14)),
                 fill=col("#0A0E2A"), outline=col("#F0B830"), width=sc(2))

# ── 7. Circular border ring ───────────────────────────────────────────────────
for width, c_hex, aa in [
    (sc(10), "#F0B830", 255),
    (sc(5),  "#FFFFFF", 90),
]:
    draw.ellipse((CX-R, CY-R, CX+R, CY+R),
                 outline=col(c_hex, aa), width=width)

# ── 8. Text: "EAGLE EYE" curved on top, "PUZZLES" curved on bottom ───────────
# We'll place text on a separate layer and rotate each character
try:
    font_lg = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(54))
    font_sm = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(44))
except:
    try:
        font_lg = ImageFont.truetype("/System/Library/Fonts/Arial Bold.ttf", sc(54))
        font_sm = ImageFont.truetype("/System/Library/Fonts/Arial Bold.ttf", sc(44))
    except:
        font_lg = ImageFont.load_default()
        font_sm = font_lg

def draw_arc_text(text, font, r_text, start_ang_deg, color, spacing_deg=0, shadow=True, bottom=False):
    chars = list(text)
    n     = len(chars)
    widths = []
    for ch in chars:
        bb = font.getbbox(ch)
        widths.append(bb[2]-bb[0])
    total_w   = sum(widths) + spacing_deg * S * (n-1)
    arc_total = math.degrees(total_w / r_text)
    # bottom arc: start from LEFT side (larger angle) and decrease (move right)
    # top arc: start from LEFT side (smaller angle) and increase (move right)
    direction = -1 if bottom else 1
    ang = start_ang_deg + (arc_total / 2.0 if bottom else -arc_total / 2.0)

    for i, ch in enumerate(chars):
        w_i   = widths[i]
        a_i   = math.degrees(w_i / r_text) / 2.0
        ang  += direction * a_i
        rad   = math.radians(ang)
        cx_c  = CX + int(r_text * math.cos(rad))
        cy_c  = CY + int(r_text * math.sin(rad))
        ch_img = Image.new("RGBA", (sc(80), sc(80)), (0,0,0,0))
        ch_d   = ImageDraw.Draw(ch_img)
        if shadow:
            ch_d.text((sc(42), sc(40)), ch, font=font, fill=(0,0,0,180), anchor="mm")
        ch_d.text((sc(40), sc(40)), ch, font=font, fill=color, anchor="mm")
        rot_ang = math.degrees(rad) + (90 if not bottom else -90)
        ch_rot  = ch_img.rotate(-rot_ang, resample=Image.BICUBIC, expand=False)
        paste_x = cx_c - sc(40); paste_y = cy_c - sc(40)
        img.alpha_composite(ch_rot, (paste_x, paste_y))
        ang  += direction * (a_i + spacing_deg * S / r_text * 180 / math.pi)

# "EAGLE EYE" on top arc (270° = 12 o'clock)
draw_arc_text("EAGLE EYE", font_lg, r_text=sc(400), start_ang_deg=270,
              color=(255, 215, 60, 255), spacing_deg=1)

# "PUZZLES" on bottom arc (90° = 6 o'clock)
draw_arc_text("PUZZLES", font_sm, r_text=sc(400), start_ang_deg=90,
              color=(255, 255, 255, 240), spacing_deg=1, bottom=True)

# ── 9. Subtle glow behind text band ───────────────────────────────────────────
glow = Image.new("RGBA", (RW, RH), (0,0,0,0))
gd   = ImageDraw.Draw(glow)
gr   = sc(430)
gd.ellipse((CX-gr, CY-gr, CX+gr, CY+gr), outline=(240,180,20,30), width=sc(22))
glow_b = glow.filter(ImageFilter.GaussianBlur(sc(10)))
img.alpha_composite(glow_b)

# ── 10. Clip entire image to circle ──────────────────────────────────────────
mask = Image.new("L", (RW, RH), 0)
ImageDraw.Draw(mask).ellipse((CX-R, CY-R, CX+R, CY+R), fill=255)
img.putalpha(mask)

# ── 11. Downsample 2× → 1000×1000 ────────────────────────────────────────────
out = img.resize((W, H), Image.LANCZOS)
out.save("/Users/shyam/Documents/spot_the_difference/eagleeyepuzzles_pfp.png")
print("saved eagleeyepuzzles_pfp.png")
