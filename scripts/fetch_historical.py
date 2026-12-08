import os
import requests
import pandas as pd

from io import StringIO
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("XKDR_API_KEY")
BASE_URL = "https://airquality.xkdr.org/v1/measurements"

if not API_KEY:
    raise ValueError("XKDR API Key is missing from .env")

def fetch_historical_data():
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    params = {
        "city": "Delhi",
        "parameter": "PM2.5",
        "start": "2024-01-01",
        "end": "2024-12-31",
        "agg": "daily",
        "format": "csv"
    }

    print("THE FORCE IS CALLING IN THE DATA.........")

    response = requests.get(
        BASE_URL,
        headers=headers,
        params=params,
        timeout=90
    )

    response.raise_for_status()

    print("HTTP Status: ", response.status_code)
    print("Rows reportted: ", response.headers.get("X-Row-Count"))
    print("Truncated:", response.headers.get("X-Truncated"))

    df = pd.read_csv(StringIO(response.text))

    if df.empty:
        print("No data found")
        return

    os.makedirs("data/raw",exist_ok=True)

    output_file = (
        "data/raw/delhi_pm25_daily_2024.csv"
    )

    df.to_csv(output_file, index = False)

    print("\nTotal Record:", len(df))
    print("\nColumns:")
    print(df.columns.tolist())

    print("First 10 record:")
    print(df.head(10))

    print("\nStatistical summary:")
    print(df.describe(include="all"))

    print("\nSaved to:", output_file)


if __name__ == "__main__":
    fetch_historical_data()
