"""
run_all.py  —  Master pipeline for EagleEyePuzzles episodes.

Runs for each episode (default 1-50):
  1. Render video with make_episode.py
  2. Generate thumbnail
  3. Upload to YouTube (PRIVATE, optionally scheduled)
  4. Add end screen & card via Playwright
  5. Send email notification

Usage:
    # Render + upload episodes 1-50:
    python run_all.py

    # Only render (skip upload/browser):
    python run_all.py --render-only

    # Start from episode 5:
    python run_all.py --start 5

    # Only episode 7:
    python run_all.py --start 7 --end 7

    # Skip render (upload only, video already exists):
    python run_all.py --upload-only --start 2

    # Schedule 1 video per day starting tomorrow 09:00 UTC:
    python run_all.py --schedule-from 2026-12-14

Before first run:
    1. Set GMAIL_APP_PASSWORD env var (Gmail App Password for l.shyam79@gmail.com)
    2. Run:  python pipeline/browser_auto.py   (log in to YouTube Studio once)
    3. Then run this script.
"""
import os, sys, time, traceback, subprocess, argparse
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

OUT_DIR = os.path.expanduser("~/Documents/spot_the_difference")
PYTHON  = "/Users/shyam/app/venv/bin/python"
LOG_DIR = os.path.join(OUT_DIR, "pipeline_logs")
os.makedirs(LOG_DIR, exist_ok=True)

sys.path.insert(0, OUT_DIR)
sys.path.insert(0, os.path.join(OUT_DIR, "pipeline"))


def log(ep: int, msg: str):
    ts = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] ep{ep:02d}: {msg}"
    print(line, flush=True)
    with open(os.path.join(LOG_DIR, f"ep{ep:02d}.log"), "a") as f:
        f.write(line + "\n")


def video_path(ep: int) -> str:
    return os.path.join(OUT_DIR, f"spot_the_difference_ep{ep:02d}.mp4")


def thumb_path(ep: int) -> str:
    return os.path.join(OUT_DIR, f"eagleeyepuzzles_thumb_ep{ep:02d}.png")


def step_render(ep: int) -> bool:
    vp = video_path(ep)
    if Path(vp).exists():
        log(ep, f"video already exists ({Path(vp).stat().st_size/1e6:.0f} MB) — skipping render")
        return True
    log(ep, "rendering video …")
    logfile = os.path.join(LOG_DIR, f"ep{ep:02d}_render.log")
    with open(logfile, "w") as lf:
        result = subprocess.run(
            [PYTHON, os.path.join(OUT_DIR, "make_episode.py"), "--episode", str(ep)],
            stdout=lf, stderr=subprocess.STDOUT,
        )
    if result.returncode != 0:
        log(ep, f"render FAILED (see {logfile})")
        return False
    size_mb = Path(vp).stat().st_size / 1e6
    log(ep, f"render done — {size_mb:.0f} MB")
    return True


def step_thumbnail(ep: int) -> bool:
    tp = thumb_path(ep)
    if Path(tp).exists():
        log(ep, "thumbnail already exists — skipping")
        return True
    log(ep, "generating thumbnail …")
    try:
        from pipeline.thumbnail import make_thumbnail
        make_thumbnail(ep)
        log(ep, "thumbnail done")
        return True
    except Exception as e:
        log(ep, f"thumbnail FAILED: {e}")
        traceback.print_exc()
        return False


def step_upload(ep: int, schedule_date: Optional[str] = None) -> Optional[str]:
    vp = video_path(ep)
    tp = thumb_path(ep)
    state_file = os.path.join(LOG_DIR, f"ep{ep:02d}_video_id.txt")
    if Path(state_file).exists():
        vid = Path(state_file).read_text().strip()
        log(ep, f"already uploaded → {vid}")
        return vid
    log(ep, "uploading to YouTube …")
    try:
        from pipeline.uploader import upload_video, upload_thumbnail, schedule_publish
        vid = upload_video(ep, vp)
        Path(state_file).write_text(vid)   # save before thumbnail so ID is never lost
        log(ep, f"upload done → {vid}")
        if Path(tp).exists():
            upload_thumbnail(vid, tp)
        if schedule_date:
            # schedule_date is 'YYYY-MM-DD'; publish at 09:00 UTC
            publish_at = f"{schedule_date}T09:00:00Z"
            schedule_publish(vid, publish_at)
            log(ep, f"scheduled → {publish_at}")
        return vid
    except Exception as e:
        log(ep, f"upload FAILED: {e}")
        traceback.print_exc()
        return None


def step_browser(ep: int, video_id: str, total_seconds: float):
    done_file = os.path.join(LOG_DIR, f"ep{ep:02d}_browser_done.txt")
    if Path(done_file).exists():
        log(ep, "end screen / card already done")
        return
    log(ep, "adding end screen & card via Playwright …")
    try:
        from pipeline.browser_auto import add_end_screen_and_card
        add_end_screen_and_card(video_id, total_seconds)
        Path(done_file).write_text("done")
        log(ep, "end screen & card done")
    except Exception as e:
        log(ep, f"browser automation FAILED (non-fatal): {e}")
        traceback.print_exc()


def step_email(ep: int, video_id: Optional[str], success: bool, error: str = ""):
    try:
        if success and video_id:
            vp = video_path(ep)
            size_mb = Path(vp).stat().st_size / 1e6 if Path(vp).exists() else 0
            # get video duration from make_long's TOTAL (approximate)
            total_s = 647.0  # ~10:47 for 15 levels
            from pipeline.email_notify import send_success
            send_success(ep, video_id, total_s, size_mb)
        else:
            from pipeline.email_notify import send_failure
            send_failure(ep, error)
    except Exception as e:
        log(ep, f"email FAILED (non-fatal): {e}")


def run_episode(ep: int, render_only: bool = False, upload_only: bool = False,
                schedule_date: Optional[str] = None):
    log(ep, "=== START ===")
    start_t = time.time()

    if not upload_only:
        ok = step_render(ep)
        if not ok:
            step_email(ep, None, False, "Render failed — check pipeline_logs/")
            return False

        ok = step_thumbnail(ep)
        if not ok:
            log(ep, "thumbnail failed but continuing …")

    if render_only:
        log(ep, "render-only mode — stopping here")
        return True

    video_id = step_upload(ep, schedule_date=schedule_date)
    if not video_id:
        step_email(ep, None, False, "Upload failed — check pipeline_logs/")
        return False

    step_browser(ep, video_id, 647.0)
    step_email(ep, video_id, True)

    elapsed = time.time() - start_t
    log(ep, f"=== DONE in {elapsed/60:.1f} min ===")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start",         type=int,    default=1,    help="First episode (default 1)")
    ap.add_argument("--end",           type=int,    default=50,   help="Last episode (default 50)")
    ap.add_argument("--render-only",   action="store_true",       help="Only render, skip upload")
    ap.add_argument("--upload-only",   action="store_true",       help="Skip render, only upload")
    ap.add_argument("--schedule-from", type=str,    default=None,
                    help="Schedule 1 video/day from this date (YYYY-MM-DD), 09:00 UTC")
    args = ap.parse_args()

    episodes = list(range(args.start, args.end + 1))
    print(f"Pipeline: episodes {args.start}–{args.end}  ({len(episodes)} total)")
    if args.render_only:  print("Mode: render-only")
    if args.upload_only:  print("Mode: upload-only")
    if args.schedule_from:
        print(f"Scheduling from {args.schedule_from}, 1 per day at 09:00 UTC")

    for i, ep in enumerate(episodes):
        # Compute publish date for this episode (episode index within this run)
        schedule_date = None
        if args.schedule_from and not args.render_only:
            base = datetime.strptime(args.schedule_from, "%Y-%m-%d").replace(tzinfo=timezone.utc)
            publish_dt = base + timedelta(days=i)
            schedule_date = publish_dt.strftime("%Y-%m-%d")

        try:
            run_episode(ep, render_only=args.render_only, upload_only=args.upload_only,
                        schedule_date=schedule_date)
        except KeyboardInterrupt:
            print(f"\nStopped at episode {ep}.")
            break
        except Exception as e:
            log(ep, f"unexpected error: {e}")
            traceback.print_exc()
            step_email(ep, None, False, traceback.format_exc())


if __name__ == "__main__":
    main()
