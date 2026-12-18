
import os
import requests
from getpass import getpass
from pathlib import Path
from dotenv import load_dotenv, set_key


# Find the .env file in the main project folder
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

load_dotenv(ENV_PATH)


CLIENT_ID = os.getenv("DHAN_CLIENT_ID")
API_KEY = os.getenv("DHAN_API_KEY")
API_SECRET = os.getenv("DHAN_API_SECRET")


if not all([CLIENT_ID, API_KEY, API_SECRET]):
    raise ValueError("Missing Dhan credentials in .env")


# Enter the fresh tokenId without displaying it
token_id = getpass("Enter your new Dhan tokenId: ")


url = "https://auth.dhan.co/app/consumeApp-consent"

headers = {
    "app_id": API_KEY,
    "app_secret": API_SECRET,
}

params = {
    "tokenId": token_id,
}


response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=15,
)

response.raise_for_status()

data = response.json()

access_token = data.get("accessToken")

if not access_token:
    raise Exception("Access token not found in Dhan response.")


# Save the access token in the main project's .env
set_key(ENV_PATH, "DHAN_ACCESS_TOKEN", access_token)


print("Access token generated successfully!")
print("Expiry:", data.get("expiryTime"))
print("Access token saved in .env")
