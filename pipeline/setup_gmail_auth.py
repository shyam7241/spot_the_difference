"""
One-time Gmail OAuth setup. Run this once to authorize Gmail send access.
    python pipeline/setup_gmail_auth.py
Opens a browser, you approve, and gmail_token.pickle is saved for reuse.
"""
import pickle
from pathlib import Path
import google_auth_oauthlib.flow

SCOPES        = ["https://www.googleapis.com/auth/gmail.send"]
CLIENT_SECRET = Path(__file__).parent.parent / "client_secret.json"
TOKEN_CACHE   = Path(__file__).parent.parent / "gmail_token.pickle"

flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
    str(CLIENT_SECRET), SCOPES
)
creds = flow.run_local_server(port=0)
with open(TOKEN_CACHE, "wb") as f:
    pickle.dump(creds, f)
print(f"Gmail token saved to {TOKEN_CACHE}")
print("Email notifications are now enabled.")
