"""
render_batch.py  —  Render multiple episodes in parallel using N CPU workers.

Usage:
    # Render episodes 2-50 using 2 parallel workers:
    python render_batch.py --start 2 --workers 2

    # Render episodes 3-10 with 3 workers:
    python render_batch.py --start 3 --end 10 --workers 3

Each worker renders one episode at a time. Logs go to pipeline_logs/ep*_render.log.
Run upload separately via:
    python run_all.py --upload-only --start 2
"""
import os, sys, subprocess, argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

OUT_DIR = os.path.expanduser("~/Documents/spot_the_difference")
PYTHON  = "/Users/shyam/app/venv/bin/python"
LOG_DIR = os.path.join(OUT_DIR, "pipeline_logs")
os.makedirs(LOG_DIR, exist_ok=True)


def render_one(ep: int) -> tuple[int, bool, str]:
    out = os.path.join(OUT_DIR, f"spot_the_difference_ep{ep:02d}.mp4")
    if Path(out).exists():
        return ep, True, f"already exists ({Path(out).stat().st_size/1e6:.0f} MB)"
    logfile = os.path.join(LOG_DIR, f"ep{ep:02d}_render.log")
    with open(logfile, "w") as lf:
        result = subprocess.run(
            [PYTHON, os.path.join(OUT_DIR, "make_episode.py"), "--episode", str(ep)],
            stdout=lf, stderr=subprocess.STDOUT,
        )
    if result.returncode == 0:
        size_mb = Path(out).stat().st_size / 1e6
        return ep, True, f"done ({size_mb:.0f} MB)"
    return ep, False, f"FAILED — see {logfile}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start",   type=int, default=2,  help="First episode (default 2)")
    ap.add_argument("--end",     type=int, default=50, help="Last episode (default 50)")
    ap.add_argument("--workers", type=int, default=2,  help="Parallel renders (default 2)")
    args = ap.parse_args()

    episodes = list(range(args.start, args.end + 1))
    # skip already-rendered
    todo = [ep for ep in episodes
            if not Path(os.path.join(OUT_DIR, f"spot_the_difference_ep{ep:02d}.mp4")).exists()]
    done_already = len(episodes) - len(todo)
    print(f"Episodes {args.start}–{args.end}: {done_already} already rendered, {len(todo)} to render")
    print(f"Workers: {args.workers}  (each episode ≈ 10 min)")
    if not todo:
        print("Nothing to do.")
        return

    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futures = {ex.submit(render_one, ep): ep for ep in todo}
        for f in as_completed(futures):
            ep, ok, msg = f.result()
            status = "✓" if ok else "✗"
            print(f"  {status} ep{ep:02d}: {msg}", flush=True)

    # summary
    rendered = [ep for ep in todo
                if Path(os.path.join(OUT_DIR, f"spot_the_difference_ep{ep:02d}.mp4")).exists()]
    failed = [ep for ep in todo if ep not in rendered]
    print(f"\nDone: {len(rendered)} rendered, {len(failed)} failed")
    if failed:
        print(f"Failed: {failed}")
        print("Re-run with same command to retry failed episodes.")


if __name__ == "__main__":
    main()
