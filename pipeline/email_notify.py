"""
pipeline/email_notify.py  —  Send upload-status email via Gmail API (OAuth2).

One-time setup:
    python pipeline/setup_gmail_auth.py
This opens a browser, you approve access, and gmail_token.pickle is saved.
Subsequent sends are fully automatic.
"""
import os, pickle, base64, traceback
from pathlib import Path
from datetime import datetime
from email.mime.text import MIMEText

import google.oauth2.credentials
import google_auth_oauthlib.flow
import googleapiclient.discovery

GMAIL_SCOPES  = ["https://www.googleapis.com/auth/gmail.send"]
CLIENT_SECRET = Path(__file__).parent.parent / "client_secret.json"
TOKEN_CACHE   = Path(__file__).parent.parent / "gmail_token.pickle"
SENDER_EMAIL  = "l.shyam79@gmail.com"
RECIPIENT     = "l.shyam79@gmail.com"


def _get_credentials():
    creds = None
    if TOKEN_CACHE.exists():
        with open(TOKEN_CACHE, "rb") as f:
            creds = pickle.load(f)
    if creds and creds.valid:
        return creds
    if creds and creds.expired and creds.refresh_token:
        from google.auth.transport.requests import Request
        creds.refresh(Request())
        with open(TOKEN_CACHE, "wb") as f:
            pickle.dump(creds, f)
        return creds
    return None  # needs setup_gmail_auth.py


def _send(subject: str, body: str):
    creds = _get_credentials()
    if creds is None:
        print("  [email] gmail_token.pickle not found — run: python pipeline/setup_gmail_auth.py")
        return
    try:
        service = googleapiclient.discovery.build("gmail", "v1", credentials=creds)
        msg = MIMEText(body, "plain")
        msg["Subject"] = subject
        msg["From"]    = SENDER_EMAIL
        msg["To"]      = RECIPIENT
        raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
        service.users().messages().send(userId="me", body={"raw": raw}).execute()
        print(f"  email sent: {subject}")
    except Exception as e:
        print(f"  [email] failed: {e}")


def send_success(episode: int, video_id: str, duration_s: float, file_size_mb: float):
    subject = f"✅ EagleEyePuzzles — Episode {episode} uploaded successfully"
    body = f"""\
Hello Shyam,

Episode {episode} of "Spot the Difference" has been rendered and uploaded to YouTube.

━━━━━━━━━━━━━━━━━━━━━
📺 Title  : Spot the Difference — Episode {episode}
🔗 URL    : https://studio.youtube.com/video/{video_id}/edit
🕐 Duration: {int(duration_s // 60)}m {int(duration_s % 60)}s
📦 File   : {file_size_mb:.0f} MB
🔒 Status : PRIVATE
📅 Time   : {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}
━━━━━━━━━━━━━━━━━━━━━

The video is currently private. Review it in YouTube Studio and
schedule for public release when ready.

— EagleEyePuzzles automation
"""
    _send(subject, body)


def send_failure(episode: int, error: str):
    subject = f"❌ EagleEyePuzzles — Episode {episode} FAILED"
    body = f"""\
Hello Shyam,

Episode {episode} pipeline encountered an error.

Error details:
{error}

Time: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}

Please check the logs and retry.

— EagleEyePuzzles automation
"""
    _send(subject, body)
