from __future__ import annotations

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

# Explicitly load the .env file from the project root
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

BASE_URL = "https://xeno-canto.org/api/3/recordings"

API_KEY = os.getenv("XENO_CANTO_API_KEY")

print("API KEY FOUND:", API_KEY is not None)


def search_recordings(query: str, page: int = 1) -> dict:
    """
    Search recordings from the Xeno-Canto API.
    """

    if not API_KEY:
        raise ValueError(
            "XENO_CANTO_API_KEY not found. Create a .env file and add your API key."
        )

    response = requests.get(
        BASE_URL,
        params={
            "query": query,
            "page": page,
            "key": API_KEY,
        },
        timeout=30,
    )

    print("\nRequest URL:")
    print(response.url)

    print("\nStatus Code:")
    print(response.status_code)

    response.raise_for_status()

    return response.json()