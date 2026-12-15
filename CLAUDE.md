# EagleEyePuzzles — Spot the Difference Pipeline

Automated pipeline that generates, renders, and uploads 50 "Spot the Difference" YouTube videos
for the EagleEyePuzzles channel. Each episode is ~10:48, 4K H.264, ~360 MB.

---

## Machines

| Machine | Role | Python path |
|---------|------|-------------|
| iMac (macOS) | Render + Upload | `/Users/shyam/app/venv/bin/python` |
| Windows PC | Render only (extra CPU) | `C:\Users\shyam\app\venv\Scripts\python.exe` |

Upload always happens from the **iMac** (OAuth tokens and credentials live there).
Windows renders a batch, then MP4s are rsynced/copied to the iMac for upload.

---

## Environment

- **Google Cloud project**: `eagleeyepuzzles`
- **YouTube channel ID**: `UCBXhzjHhX-6mrNhXDEG6AJQ`
- **Gmail / notification address**: l.shyam79@gmail.com
- **Python**: 3.9 on iMac — use `Optional[str]` not `str | None` in type hints
- **Repo**: https://github.com/shyam7241/spot_the_difference

---

## Key files

| File | Purpose |
|------|---------|
| `make_episode.py` | Render one episode → `spot_the_difference_epNN.mp4` |
| `make_long.py` | Core renderer: scenes, audio, ffmpeg pipe. **Do not break.** |
| `render_batch.py` | Parallel batch renderer |
| `run_all.py` | Master pipeline per episode: render → thumbnail → upload → email |
| `pipeline_run.sh` | Full run: render ep4–50 (4 workers) then upload all (macOS) |
| `pipeline/scenes_extra.py` | 36 extra scene functions (beyond 15 originals in make_long.py) |
| `pipeline/uploader.py` | YouTube Data API v3: upload, thumbnail, schedule |
| `pipeline/thumbnail.py` | 1280×720 PNG thumbnail from episode's Beginner scene |
| `pipeline/email_notify.py` | Gmail API email notification (OAuth2, not SMTP) |
| `pipeline/setup_gmail_auth.py` | One-time Gmail OAuth browser flow → `gmail_token.pickle` |
| `pipeline/browser_auto.py` | Playwright: add end-screens and cards in YouTube Studio |
| `client_secret.json` | Google OAuth client secrets (**not in git** — copy manually) |
| `youtube_token.pickle` | Cached YouTube OAuth token (**not in git** — iMac only) |
| `gmail_token.pickle` | Cached Gmail OAuth token (**not in git** — iMac only) |
| `pipeline_logs/` | Render logs, `epNN_video_id.txt` upload state (**not in git**) |
| `eagleeyepuzzles_thumb_epNN.png` | Pre-generated thumbnails for all 50 episodes (in git) |

---

## Episode architecture

Each episode has **15 levels**: 5 Beginner (3 diffs) + 5 Intermediate (4 diffs) + 5 Expert (5 diffs).

Scene selection is **deterministic per episode**:
```python
rng = random.Random(episode * 1337 + 42)
beg = rng.sample(POOL_BEG, 5)   # 18 scenes
mid = rng.sample(POOL_INT, 5)   # 18 scenes
exp = rng.sample(POOL_EXP, 5)   # 15 scenes
```

Scene pools (in `make_episode.py`):
- `POOL_BEG`: 18 Beginner scenes (5 from `make_long.py` + 13 from `scenes_extra.py`)
- `POOL_INT`: 18 Intermediate scenes (5 from `make_long.py` + 13 from `scenes_extra.py`)
- `POOL_EXP`: 15 Expert scenes (5 from `make_long.py` + 10 from `scenes_extra.py`)

Each scene function signature: `def scene_xxx(b: bool) -> tuple[Image, list[tuple]]`
- `b=False` → original image A, `b=True` → modified image B
- Returns `(canvas.out(), [(cx, cy, r), ...])` — image + diff circle coords

### Cv (canvas) class — key rules
- Draws at **900×600** (PW×PH) with S=2 supersampling internally
- `rect(s, x0, y0, x1, y1, fill, r=0)` — exactly 6 explicit args, NO outline/width params
- `ell(s, cx, cy, rx, ry, fill, outline=None, w=0)` — supports outline
- `y0` must be < `y1` in rect calls (top < bottom)

### make_long.py patching
`make_long.py` runs module-level code on import. `make_episode.py` monkey-patches its globals:
```python
make_long.LEVELS = levels
make_long.segs = [...]
make_long.TOTAL = _t
make_long.N = int((_t + 1.0) * make_long.SR)
make_long.OUT = out_dir
make_long._AUDIO_FILENAME = f"audio_ep{ep:02d}.wav"  # prevents parallel collision
```
The `_AUDIO_FILENAME` global in `make_long.py`'s `build_audio()` reads:
```python
_fname = globals().get("_AUDIO_FILENAME", "audio_long.wav")
path = f"{OUT}/{_fname}"
```

---

## macOS commands

```bash
cd ~/Documents/spot_the_difference
PYTHON=/Users/shyam/app/venv/bin/python

# Render one episode (~20 min)
$PYTHON make_episode.py --episode 4

# Render a batch (max 4 workers on iMac — 8 physical cores)
$PYTHON render_batch.py --start 1 --end 25 --workers 4

# Upload completed episodes (skips already-uploaded via pipeline_logs/epNN_video_id.txt)
$PYTHON run_all.py --upload-only --start 8 --end 50

# Full pipeline: render then upload
bash pipeline_run.sh

# Regenerate a thumbnail
$PYTHON pipeline/thumbnail.py --episode 6

# Gmail OAuth setup (one-time, opens browser)
$PYTHON pipeline/setup_gmail_auth.py
```

---

## Windows setup (first time)

### 1. Install prerequisites

- **Python 3.10+**: https://python.org/downloads — check "Add to PATH" during install
- **ffmpeg**: https://ffmpeg.org/download.html → Windows builds → extract, add `bin\` folder to PATH
- **Git**: https://git-scm.com

### 2. Clone the repo

```powershell
cd C:\Users\shyam\Documents
git clone https://github.com/shyam7241/spot_the_difference.git
cd spot_the_difference
```

### 3. Create venv and install dependencies

```powershell
python -m venv C:\Users\shyam\app\venv
C:\Users\shyam\app\venv\Scripts\activate
pip install pillow numpy google-api-python-client google-auth-oauthlib playwright
playwright install chromium
```

### 4. Fix Windows-specific paths

`render_batch.py` and `run_all.py` have a Mac Python path hardcoded. On Windows, either:

**Option A — set env var before running:**
```powershell
$env:PYTHON_BIN = "C:\Users\shyam\app\venv\Scripts\python.exe"
```

**Option B — edit the PYTHON line in render_batch.py temporarily:**
```python
PYTHON = r"C:\Users\shyam\app\venv\Scripts\python.exe"
```

### 5. Fix font path for thumbnails (Windows only)

In `pipeline/thumbnail.py`, change:
```python
# macOS original:
FP = "/System/Library/Fonts/Avenir Next.ttc"
# Windows replacement:
FP = "C:/Windows/Fonts/seguibl.ttf"   # Segoe UI Black — closest match
```

### 6. Render on Windows

Assign Windows a different episode range from the iMac to avoid collisions:

```powershell
# Windows renders ep26-50 while iMac renders ep1-25
C:\Users\shyam\app\venv\Scripts\python render_batch.py --start 26 --end 50 --workers 6
# Windows typically has more cores — 6 workers is safe on a 12+ core machine
```

### 7. Transfer completed MP4s to iMac for upload

**Option A — rsync over SSH** (enable OpenSSH server on iMac via System Settings → Sharing):
```powershell
# From Windows PowerShell
rsync -av --progress *.mp4 shyam@<iMac-IP>:Documents/spot_the_difference/
```

**Option B — network share**: Map iMac share as a drive, copy directly.

**Option C — USB drive**: Copy MP4s to USB, plug into iMac.

After transfer, run upload from iMac as normal.

### Keeping Windows in sync with code changes

```powershell
cd C:\Users\shyam\Documents\spot_the_difference
git pull
```

---

## Upload state

Upload status tracked via `pipeline_logs/epNN_video_id.txt`. If file exists, `run_all.py` skips.
To force re-upload, delete the state file first.

**Uploaded as of 2026-12-14:**

| Episode | Video ID | Notes |
|---------|----------|-------|
| ep02 | `fhXcJAXMHLI` | |
| ep03 | `5ICaW2a_0mk` | Re-uploaded (final faststart version) |
| ep04 | `3jsAQFPzkQk` | Thumbnail fixed separately |
| ep05 | `ewweCR6rQFs` | |
| ep06 | `-J3qy3Zz7To` | Thumbnail regenerated |
| ep07 | `FiFcCnyvF1k` | Thumbnail regenerated |
| ep08–50 | — | Pending YouTube channel phone verification |

**Next:** Phone-verify channel at YouTube Studio → Settings → Channel → Feature eligibility,
then `run_all.py --upload-only --start 8 --end 50` from iMac.

---

## Known issues and fixes

**YouTube daily upload limit (`uploadLimitExceeded`)**
Unverified channels cap at ~6 uploads/day. Fix: phone-verify the channel (see above).

**Gmail SMTP rejected (535 Bad Credentials)**
App passwords rejected regardless of value. `email_notify.py` rewritten to use Gmail API.
Run `setup_gmail_auth.py` once after enabling Gmail API in Cloud Console.

**Duplicate thumbnails across episodes**
Fixed in `thumbnail.py`: uses `beg[episode % 5]` instead of always `beg[0]`.

**Partial renders from killed workers**
Files under ~300 MB are corrupt. Delete before restarting:
```bash
# macOS
find ~/Documents/spot_the_difference -name "spot_the_difference_ep*.mp4" -size -300M -delete
# Windows PowerShell
Get-ChildItem *.mp4 | Where-Object { $_.Length -lt 300MB } | Remove-Item
```

**Parallel render audio collision**
Fixed via `_AUDIO_FILENAME` global in `make_long.py` — each episode uses `audio_epNN.wav`.

**Python 3.9 type hint syntax**
`str | None` not supported. Use `Optional[str]` from `typing` (already fixed in `run_all.py`).

**scene_village / scene_fire_station: `rect()` with 7 args**
`rect()` takes exactly 6 explicit args. Fixed by replacing with `c.line()` calls.

**scene_halloween: pumpkin stem y-coord**
y0 > y1 in rect call. Fixed by ensuring y0 < y1.
