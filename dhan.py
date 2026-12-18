
import os
import requests
from dotenv import load_dotenv


load_dotenv()

CLIENT_ID = os.getenv("DHAN_CLIENT_ID")
ACCESS_TOKEN = os.getenv("DHAN_ACCESS_TOKEN")

BASE_URL = "https://api.dhan.co/v2"


def get_fund_limits():
    """Fetch account fund details from Dhan."""

    if not CLIENT_ID or not ACCESS_TOKEN:
        raise ValueError(
            "DHAN_CLIENT_ID or DHAN_ACCESS_TOKEN is missing in .env"
        )

    url = f"{BASE_URL}/fundlimit"

    headers = {
        "access-token": ACCESS_TOKEN,
        "client-id": CLIENT_ID,
        "Accept": "application/json",
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    if response.status_code != 200:
        raise Exception(
            f"Dhan API error: {response.status_code} - {response.text}"
        )

    return response.json()



def get_historical_data(security_id, from_date, to_date):
    """Fetch daily historical data from Dhan."""

    if not ACCESS_TOKEN:
        raise ValueError("DHAN_ACCESS_TOKEN is missing in .env")

    url = f"{BASE_URL}/charts/historical"

    headers = {
        "access-token": ACCESS_TOKEN,
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    payload = {
        "securityId": str(security_id),
        "exchangeSegment": "NSE_EQ",
        "instrument": "EQUITY",
        "expiryCode": 0,
        "oi": False,
        "fromDate": from_date,
        "toDate": to_date,
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=15,
    )

    if response.status_code != 200:
        raise Exception(
            f"Dhan API error: {response.status_code} - {response.text}"
        )

    return response.json()



if __name__ == "__main__":
    try:
        data = get_fund_limits()

        if data.get("dhanClientId") != CLIENT_ID:
            print("Warning: Returned client ID does not match.")

        else:
            print("Successfully connected to Dhan!")
            print("Authentication successful.")

    except Exception as e:
        print(f"Connection failed: {e}")
