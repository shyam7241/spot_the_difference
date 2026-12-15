"""
pipeline/uploader.py  —  Upload an episode to YouTube as PRIVATE.
Returns the YouTube video ID on success.
"""
import os, pickle, time
from pathlib import Path

import google.oauth2.credentials
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
import googleapiclient.http

SCOPES       = ["https://www.googleapis.com/auth/youtube.upload",
                "https://www.googleapis.com/auth/youtube"]
CLIENT_SECRET = Path(__file__).parent.parent / "client_secret.json"
TOKEN_CACHE   = Path(__file__).parent.parent / "youtube_token.pickle"
API_SERVICE   = "youtube"
API_VERSION   = "v3"

DESCRIPTION_TMPL = """\
🔍 Can you spot ALL the differences? {n_levels} levels — Beginner → Intermediate → Expert!

Each level gives you 30 seconds to find the hidden changes between the two images. \
How many can you find?

━━━━━━━━━━━━━━━━━━━━━━━━━
📌 BEGINNER: 3 differences
📌 INTERMEDIATE: 4 differences
📌 EXPERT: 5 differences
━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Like · Share · Subscribe for a new puzzle every day!
💬 Drop your score in the comments!

#SpotTheDifference #PuzzleGame #BrainTeaser #EagleEyePuzzles #FindTheDifference
"""

TAGS = [
    "spot the difference", "find the difference", "puzzle", "brain teaser",
    "eagle eye", "EagleEyePuzzles", "differences game", "picture puzzle",
    "spot difference challenge", "find differences", "puzzle game",
]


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
    flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
        str(CLIENT_SECRET), SCOPES
    )
    creds = flow.run_local_server(port=0)
    with open(TOKEN_CACHE, "wb") as f:
        pickle.dump(creds, f)
    return creds


def _build_client():
    return googleapiclient.discovery.build(
        API_SERVICE, API_VERSION, credentials=_get_credentials()
    )


def upload_video(episode: int, video_path: str) -> str:
    """Upload video file, return video_id."""
    youtube = _build_client()
    title = f"Spot the Difference — Episode {episode}"
    body = {
        "snippet": {
            "title": title,
            "description": DESCRIPTION_TMPL.format(n_levels=15),
            "tags": TAGS,
            "categoryId": "20",   # Gaming
            "defaultLanguage": "en",
        },
        "status": {
            "privacyStatus": "private",
            "selfDeclaredMadeForKids": False,
        },
    }
    media = googleapiclient.http.MediaFileUpload(
        video_path, chunksize=-1, resumable=True, mimetype="video/mp4"
    )
    request = youtube.videos().insert(
        part=",".join(body.keys()), body=body, media_body=media
    )
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"  upload {int(status.progress() * 100)}%", flush=True)
    video_id = response["id"]
    print(f"  uploaded → https://youtu.be/{video_id}")
    return video_id


def upload_thumbnail(video_id: str, thumb_path: str):
    youtube = _build_client()
    youtube.thumbnails().set(
        videoId=video_id,
        media_body=googleapiclient.http.MediaFileUpload(thumb_path, mimetype="image/png"),
    ).execute()
    print(f"  thumbnail set for {video_id}")


def schedule_publish(video_id: str, publish_at: str):
    """Set a scheduled publish time (ISO 8601, e.g. '2026-01-02T09:00:00Z')."""
    youtube = _build_client()
    youtube.videos().update(
        part="status",
        body={
            "id": video_id,
            "status": {
                "privacyStatus": "private",
                "publishAt": publish_at,
            },
        },
    ).execute()
    print(f"  scheduled publish: {publish_at}")
