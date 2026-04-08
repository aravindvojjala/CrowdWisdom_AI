import requests
import os

# Prefer environment variable (best for deployment)
APIFY_TOKEN = os.getenv("APIFY_API_KEY")


def fetch_event_data(query):
    try:
        # ✅ Correct and stable actor
        url = "https://api.apify.com/v2/acts/apify~google-search-scraper/run-sync-get-dataset-items"

        # ✅ Pass token securely
        params = {
            "token": APIFY_TOKEN
        }

        # ✅ Correct payload format
        payload = {
            "queries": [query],   # MUST be list
            "maxPagesPerQuery": 1
        }

        response = requests.post(url, params=params, json=payload)

        # ✅ Handle API errors properly
        if response.status_code != 200:
            return {"error": response.text}

        data = response.json()

        # ✅ Limit results (avoid overload)
        return data[:5]

    except Exception as e:
        return {"error": str(e)}