"""
pipeline/thumbnail.py  —  Generate a 1280×720 thumbnail for an episode.
Shows the first Beginner scene's A/B panels side-by-side with episode branding.
"""
import os, sys, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = os.path.expanduser("~/Documents/spot_the_difference")
sys.path.insert(0, OUT_DIR)
sys.path.insert(0, os.path.join(OUT_DIR, "pipeline"))

W, H = 1280, 720

FP = "/System/Library/Fonts/Avenir Next.ttc"
def _idx(*names):
    for want in names:
        for i in range(24):
            try: f = ImageFont.truetype(FP, 20, index=i)
            except Exception: break
            if want == f.getname()[1]: return i
    return 0
FIDX = {"heavy": _idx("Heavy", "Bold"), "bold": _idx("Demi Bold", "Bold"), "reg": _idx("Medium", "Regular")}

def F(kind, size): return ImageFont.truetype(FP, int(size), index=FIDX[kind])


def _make_thumb(episode: int, scene_fn, out_path: str):
    img_a, diffs = scene_fn(False)
    img_b, _     = scene_fn(True)

    PAD  = 16
    PW   = 390   # panel width
    PH   = 400   # panel height
    GAP  = 20
    PTOP = 175

    bg = Image.new("RGB", (W, H), (11, 19, 48))
    draw = ImageDraw.Draw(bg, "RGBA")

    # gradient bg
    for y in range(H):
        t = y / H
        r = int(11 + (37 - 11) * t)
        g = int(19 + (57 - 19) * t)
        b = int(48 + (127 - 48) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    def paste_panel(panel_img, x, y):
        panel = panel_img.resize((PW, PH), Image.LANCZOS).convert("RGBA")
        m = Image.new("L", (PW * 3, PH * 3), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, PW * 3 - 1, PH * 3 - 1), radius=60, fill=255)
        m = m.resize((PW, PH), Image.LANCZOS)
        panel.putalpha(m)
        sh = Image.new("RGBA", (PW + 80, PH + 80), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((40, 40, 40 + PW, 40 + PH), radius=20, fill=(0, 0, 0, 160))
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        bg.paste(sh.convert("RGB"), (x - 40, y - 40), sh.split()[3])
        bg.paste(panel.convert("RGB"), (x, y), panel.split()[3])

    paste_panel(img_a, PAD, PTOP)
    paste_panel(img_b, PAD + PW + GAP, PTOP)

    # "?" red circles on first 2 diffs, yellow "?" for 3rd
    for i, (cx, cy, r) in enumerate(diffs[:3]):
        # scale coords from 900×600 to PW×PH
        sx = int(cx * PW / 900); sy = int(cy * PH / 600)
        col = "#FF4757"
        for panel_x in (PAD, PAD + PW + GAP):
            if i < 2:
                draw.ellipse((panel_x + sx - r // 3, PTOP + sy - r // 3,
                               panel_x + sx + r // 3, PTOP + sy + r // 3),
                              outline=col, width=4)
            else:
                draw.ellipse((panel_x + sx - r // 3, PTOP + sy - r // 3,
                               panel_x + sx + r // 3, PTOP + sy + r // 3),
                              outline="#FFD93D", width=4)
                draw.text((panel_x + sx, PTOP + sy), "?",
                          font=F("heavy", 28), fill="#FFD93D", anchor="mm")

    # Title text column (right side)
    TX = PAD + PW + PW + GAP + 230
    TY_base = 60

    # Episode label
    draw.text((TX, TY_base), f"EPISODE", font=F("bold", 28), fill=(180, 200, 255, 255), anchor="mm")
    draw.text((TX, TY_base + 44), f"{episode}", font=F("heavy", 110), fill=(255, 255, 255, 255), anchor="mm")

    # Brand name
    draw.text((TX, TY_base + 160), "EagleEye", font=F("heavy", 36), fill=(240, 185, 40, 255), anchor="mm")
    draw.text((TX, TY_base + 198), "PUZZLES", font=F("bold", 26), fill=(180, 200, 255, 220), anchor="mm")

    # Tier pills
    tier_data = [
        ("BEGINNER",     "#2ED573", "3 DIFFS"),
        ("INTERMEDIATE", "#FFA502", "4 DIFFS"),
        ("EXPERT",       "#FF4757", "5 DIFFS"),
    ]
    pill_w, pill_h = 220, 44
    for i, (name, col, dtext) in enumerate(tier_data):
        py = 350 + i * 56
        draw.rounded_rectangle(
            (TX - pill_w // 2, py, TX + pill_w // 2, py + pill_h),
            radius=pill_h // 2, fill=col,
        )
        draw.text((TX, py + pill_h // 2 + 1), f"{name}  ·  {dtext}",
                  font=F("bold", 20), fill="#0B1330", anchor="mm")

    # "SPOT THE DIFFERENCE" header
    draw.text((PAD + PW + GAP // 2, 60), "SPOT THE", font=F("heavy", 52), fill=(255, 255, 255, 255), anchor="mm")
    draw.text((PAD + PW + GAP // 2, 118), "DIFFERENCE", font=F("heavy", 52), fill=(255, 211, 63, 255), anchor="mm")
    draw.text((PAD + PW + GAP // 2, 162), "15 LEVELS", font=F("bold", 32), fill=(180, 200, 255, 220), anchor="mm")

    # A / B labels
    for lbl, x in [("A", PAD + PW // 2), ("B", PAD + PW + GAP + PW // 2)]:
        draw.text((x, PTOP - 30), lbl, font=F("heavy", 36), fill=(255, 255, 255, 220), anchor="mm")

    bg.save(out_path)
    print(f"  thumbnail → {out_path}")
    return out_path


def make_thumbnail(episode: int, scene_fn=None) -> str:
    if scene_fn is None:
        from make_episode import POOL_BEG, build_levels
        import random
        rng = random.Random(episode * 1337 + 42)
        beg = rng.sample(POOL_BEG, 5)
        scene_fn = beg[episode % 5][0]   # vary scene by episode to avoid repeats
    out = os.path.join(OUT_DIR, f"eagleeyepuzzles_thumb_ep{episode:02d}.png")
    return _make_thumb(episode, scene_fn, out)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", type=int, required=True)
    args = ap.parse_args()
    make_thumbnail(args.episode)
