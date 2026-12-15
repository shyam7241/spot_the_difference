"""
make_episode.py  —  Render one "Spot the Difference" episode.
Usage:
    python make_episode.py --episode 2
Outputs: spot_the_difference_ep02.mp4  (4K H.264)
"""
import sys, os, argparse, random, math

OUT_DIR = os.path.expanduser("~/Documents/spot_the_difference")
sys.path.insert(0, OUT_DIR)
sys.path.insert(0, os.path.join(OUT_DIR, "pipeline"))

# ── Import make_long (triggers its module-level setup with original LEVELS) ──
import make_long

# ── Import all 36 extra scenes ────────────────────────────────────────────────
from scenes_extra import (
    # Beginner
    scene_jungle, scene_arctic, scene_zoo, scene_bakery, scene_fishing,
    scene_camping, scene_treehouse, scene_sunset, scene_flower_shop, scene_toy_room,
    scene_aquarium, scene_fire_station, scene_ice_cream_shop,
    # Intermediate
    scene_underwater, scene_pirate, scene_castle, scene_construction, scene_savanna,
    scene_carnival, scene_night_city, scene_hot_air_balloon, scene_garden, scene_village,
    scene_airport, scene_space_station, scene_music_hall,
    # Expert
    scene_dinosaur, scene_halloween, scene_christmas, scene_robot_factory,
    scene_volcano_island, scene_cave, scene_waterfall_sc,
    scene_ancient_ruins, scene_deep_sea, scene_thunderstorm,
)

# ── Scene pools: (fn, tip) ────────────────────────────────────────────────────
POOL_BEG = [
    (make_long.scene_country,    "look for missing objects and color changes"),
    (make_long.scene_beach,      "check the sky, props, and colors carefully"),
    (make_long.scene_playground, "compare equipment and tree colors"),
    (make_long.scene_farm,       "look at the sun, clouds, and hay bales"),
    (make_long.scene_kitchen,    "spot missing items and color changes"),
    (scene_jungle,        "find the parrot, monkey, and waterfall changes"),
    (scene_arctic,        "spot the igloo door, aurora, and penguin"),
    (scene_zoo,           "compare elephant, giraffe, and the sign"),
    (scene_bakery,        "check the bread, cake, and sign colors"),
    (scene_fishing,       "look at clouds, boat color, and the fish"),
    (scene_camping,       "find tent color, stars, and campfire"),
    (scene_treehouse,     "spot windows, rope ladder, and bird color"),
    (scene_sunset,        "count the birds and find color changes"),
    (scene_flower_shop,   "check sign color, vase, and butterfly"),
    (scene_toy_room,      "spot the rocket, teddy bear, and ball"),
    (scene_aquarium,      "find the fish color, coral, and jellyfish"),
    (scene_fire_station,  "spot the truck color, hose reel, and sign"),
    (scene_ice_cream_shop,"find the cone color, sign, and the cat"),
]

POOL_INT = [
    (make_long.scene_sea,     "compare fish colors, directions and groups"),
    (make_long.scene_forest,  "look at mushrooms, wildlife, and the river"),
    (make_long.scene_park,    "check bench, fountain height, lamp, ducks"),
    (make_long.scene_market,  "compare signs, colors, and decorations"),
    (make_long.scene_library, "check books, lamp, plant, and the cat"),
    (scene_underwater,   "find coral, submarine, fish, and bubbles"),
    (scene_pirate,       "spot flag, cannon, chest, and seagull"),
    (scene_castle,       "find flag, drawbridge, guard, and tower"),
    (scene_construction, "spot crane, blueprint, hats, and machinery"),
    (scene_savanna,      "find giraffe color, zebra, sun, and birds"),
    (scene_carnival,     "spot ferris wheel, tent, balloons, lights"),
    (scene_night_city,   "find moon, car, antenna, and reflections"),
    (scene_hot_air_balloon, "spot balloon, basket, cloud, and bird"),
    (scene_garden,       "find fountain, flowers, bench, butterfly"),
    (scene_village,      "spot bell, roof, flower boxes, and cloud"),
    (scene_airport,      "find plane, luggage, truck, and lights"),
    (scene_space_station,"spot solar panels, astronaut, antenna, meteor"),
    (scene_music_hall,   "find curtains, spotlight, musician, stars"),
]

POOL_EXP = [
    (make_long.scene_city,    "scan windows, stars, antenna, and cars"),
    (make_long.scene_space,   "compare stars, planet, rocket, satellite"),
    (make_long.scene_mountain,"snow, window, river, clouds, eagle"),
    (make_long.scene_desert,  "cactus, sun rays, camel, oasis, rocks"),
    (make_long.scene_harbor,  "lighthouse, sails, buoy, crane, seagull"),
    (scene_dinosaur,     "find lava, smoke, dino, fern, and eggs"),
    (scene_halloween,    "spot moon, bats, ghost, candle, and house"),
    (scene_christmas,    "find star, ornaments, hat, gift, and lights"),
    (scene_robot_factory,"spot conveyor, robot, smoke, gears, sparks"),
    (scene_volcano_island,"find cloud, lava, palms, bird, and rocks"),
    (scene_cave,         "spot crystals, reflection, bats, light, stalactite"),
    (scene_waterfall_sc, "find waterfall width, rocks, rainbow, birds, deer"),
    (scene_ancient_ruins,"spot column, hieroglyphs, vines, urn, eagle"),
    (scene_deep_sea,     "find clam, anglerfish, orbs, tentacle, diver"),
    (scene_thunderstorm, "spot lightning, rain, puddles, window, 2nd bolt"),
]

# ── Build episode LEVELS ──────────────────────────────────────────────────────

def build_levels(episode: int):
    rng = random.Random(episode * 1337 + 42)
    beg = rng.sample(POOL_BEG, 5)
    mid = rng.sample(POOL_INT, 5)
    exp = rng.sample(POOL_EXP, 5)
    levels = []
    for fn, tip in beg:
        levels.append(dict(name="BEGINNER",     color="#2ED573", fn=fn, tier=0, tip=f"TIP: {tip}"))
    for fn, tip in mid:
        levels.append(dict(name="INTERMEDIATE", color="#FFA502", fn=fn, tier=1, tip=f"TIP: {tip}"))
    for fn, tip in exp:
        levels.append(dict(name="EXPERT",       color="#FF4757", fn=fn, tier=2, tip=f"TIP: {tip}"))
    return levels


def patch_make_long(levels, out_dir):
    """Replace make_long's global state with this episode's data."""
    make_long.LEVELS = levels
    for L in make_long.LEVELS:
        L["A"], L["diffs"] = L["fn"](False)
        L["B"], _ = L["fn"](True)
        L["n"] = len(L["diffs"])
    for L in make_long.LEVELS:
        L["PA"], L["PB"] = make_long.make_panel(L["A"]), make_long.make_panel(L["B"])

    make_long.segs = []
    _t = 0.0
    def _add(k, dur, lv=None):
        nonlocal _t
        make_long.segs.append((k, _t, dur, lv))
        _t += dur
    _add("intro", 5)
    for i, L in enumerate(make_long.LEVELS):
        _add("card", 3, i)
        _add("play", 30, i)
        _add("reveal", 1.4 + 1.5 * L["n"] + 1.6, i)
    _add("outro", 12)
    make_long.TOTAL = _t
    make_long.N = int((make_long.TOTAL + 1.0) * make_long.SR)
    make_long.OUT = out_dir
    make_long._AUDIO_FILENAME = "audio_long.wav"   # overridden per-episode below


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", type=int, required=True, help="Episode number (1-50)")
    args = ap.parse_args()
    ep = args.episode

    levels = build_levels(ep)
    patch_make_long(levels, OUT_DIR)
    # Use episode-specific audio filename so parallel renders don't collide
    make_long._AUDIO_FILENAME = f"audio_ep{ep:02d}.wav"

    print(f"Episode {ep}: {make_long.TOTAL:.1f}s = {make_long.TOTAL/60:.1f} min")
    wav = make_long.build_audio()
    print("audio ok")

    out = os.path.join(OUT_DIR, f"spot_the_difference_ep{ep:02d}.mp4")
    import subprocess
    p = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{make_long.W}x{make_long.H}", "-r", str(make_long.FPS), "-i", "-",
        "-i", wav,
        "-vf", "scale=3840:2160:flags=lanczos",
        "-c:v", "libx264", "-preset", "slow", "-tune", "animation",
        "-b:v", "20M", "-maxrate", "25M", "-bufsize", "50M",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k",
        "-t", f"{make_long.TOTAL}", "-movflags", "+faststart",
        out,
    ], stdin=subprocess.PIPE)

    nf = int(make_long.TOTAL * make_long.FPS)
    for i in range(nf):
        p.stdin.write(make_long.render(i / make_long.FPS).tobytes())
        if i % 600 == 0:
            print(f"{i}/{nf} ({i/make_long.FPS:.0f}s / {make_long.TOTAL:.0f}s)", flush=True)
    p.stdin.close()
    p.wait()
    # Clean up per-episode audio temp file
    if os.path.exists(wav) and f"audio_ep{ep:02d}" in wav:
        os.remove(wav)
    print(f"done {out}")
