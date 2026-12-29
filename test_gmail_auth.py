import os

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send"
]

credentials = Credentials(
    token=None,
    refresh_token=os.environ["GMAIL_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["GMAIL_CLIENT_ID"],
    client_secret=os.environ["GMAIL_CLIENT_SECRET"],
    scopes=SCOPES
)

credentials.refresh(Request())

if credentials.valid:
    print("SUCCESS: Gmail OAuth token refreshed automatically.")
else:
    raise RuntimeError("Gmail OAuth authentication failed.")
