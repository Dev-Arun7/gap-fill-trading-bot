
import os
import webbrowser
import requests
from dotenv import load_dotenv
from pathlib import Path

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

load_dotenv(ENV_PATH)

CLIENT_ID = os.getenv("DHAN_CLIENT_ID")
API_KEY = os.getenv("DHAN_API_KEY")
API_SECRET = os.getenv("DHAN_API_SECRET")

url = "https://auth.dhan.co/app/generate-consent"

headers = {
    "app_id": API_KEY,
    "app_secret": API_SECRET,
}

params = {
    "client_id": CLIENT_ID,
}

response = requests.post(
    url,
    headers=headers,
    params=params,
    timeout=15,
)

response.raise_for_status()

data = response.json()

consent_app_id = data["consentAppId"]

login_url = (
    "https://auth.dhan.co/login/consentApp-login"
    f"?consentAppId={consent_app_id}"
)

print("Opening Dhan login...")
webbrowser.open(login_url)
