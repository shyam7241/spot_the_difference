"""
pipeline/browser_auto.py  —  Add end screen & card to a YouTube video via
Playwright browser automation.

Requires:
    pip install playwright
    playwright install chromium

The function open_youtube_studio() will open a real Chromium window so you
can log in once; the session cookie is then saved to youtube_session.json and
reused on subsequent calls without needing to log in again.
"""
import os, time, json
from pathlib import Path

SESSION_FILE = Path(__file__).parent.parent / "youtube_session.json"
STUDIO_BASE  = "https://studio.youtube.com"


def _get_browser(playwright):
    """Launch persistent Chromium so cookies survive between runs."""
    user_data = str(Path(__file__).parent.parent / "chrome_profile")
    return playwright.chromium.launch_persistent_context(
        user_data_dir=user_data,
        headless=False,          # visible so user can log in the first time
        args=["--no-sandbox"],
    )


def add_end_screen_and_card(video_id: str, total_seconds: float):
    """
    Navigate to YouTube Studio and add:
      • End screen: Subscribe button + Best-for-viewer video (last 20 s)
      • Info card: at the 50 % mark of the video
    """
    from playwright.sync_api import sync_playwright

    end_screen_url = (
        f"{STUDIO_BASE}/video/{video_id}/edit/endscreen"
    )
    card_url = (
        f"{STUDIO_BASE}/video/{video_id}/edit/cards"
    )
    card_cue = int(total_seconds * 0.50)   # 50 % mark

    with sync_playwright() as pw:
        ctx = _get_browser(pw)
        page = ctx.new_page()

        # ── End Screen ────────────────────────────────────────────────────────
        print("  opening end screen editor …")
        page.goto(end_screen_url, wait_until="networkidle", timeout=60_000)
        time.sleep(3)

        # Click "Add element" if end screen is empty
        try:
            page.click('text="Add element"', timeout=10_000)
            time.sleep(1)
        except Exception:
            pass

        # Try to add Subscribe element
        try:
            page.click('text="Subscribe"', timeout=10_000)
            time.sleep(1)
            page.click('button:has-text("Save")', timeout=8_000)
            time.sleep(2)
            print("  subscribe end-screen element added")
        except Exception as e:
            print(f"  [warn] subscribe end-screen: {e}")

        # Try to add Best-for-viewer video element
        try:
            page.click('text="Add element"', timeout=10_000)
            time.sleep(1)
            page.click('text="Best for viewer"', timeout=10_000)
            time.sleep(1)
            page.click('button:has-text("Save")', timeout=8_000)
            time.sleep(2)
            print("  best-for-viewer end-screen element added")
        except Exception as e:
            print(f"  [warn] best-for-viewer: {e}")

        # ── Cards ─────────────────────────────────────────────────────────────
        print(f"  opening cards editor (cue={card_cue}s) …")
        page.goto(card_url, wait_until="networkidle", timeout=60_000)
        time.sleep(3)

        try:
            page.click('text="Add card"', timeout=10_000)
            time.sleep(1)
            page.click('text="Video"', timeout=8_000)
            time.sleep(1)
            # Type the cue time (MM:SS)
            mm, ss = divmod(card_cue, 60)
            cue_str = f"{mm:02d}:{ss:02d}"
            cue_input = page.locator('input[aria-label*="Teaser start time"], input[placeholder*="time"]')
            if cue_input.count():
                cue_input.first.triple_click()
                cue_input.first.type(cue_str)
            page.click('button:has-text("Save")', timeout=8_000)
            time.sleep(2)
            print(f"  card added at {cue_str}")
        except Exception as e:
            print(f"  [warn] card: {e}")

        ctx.close()


def login_youtube():
    """Open YouTube Studio in a browser window so the user can log in once.
    Call this manually before the first pipeline run."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        ctx = _get_browser(pw)
        page = ctx.new_page()
        page.goto("https://studio.youtube.com", wait_until="networkidle", timeout=60_000)
        print("Log in to YouTube Studio in the browser window, then press Enter here…")
        input()
        ctx.close()
        print("Session saved — you won't need to log in again.")


if __name__ == "__main__":
    login_youtube()
