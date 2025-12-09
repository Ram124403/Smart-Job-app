# jobs/services.py
import requests
from django.conf import settings

def search_jobs_from_adzuna(query="", location="", page=1, results_per_page=20):
    base_url = "https://api.adzuna.com/v1/api/jobs"
    country = getattr(settings, "ADZUNA_COUNTRY", "in")
    url = f"{base_url}/{country}/search/{page}"
    print("DEBUG APP_ID:", settings.ADZUNA_APP_ID)
    print("DEBUG APP_KEY:", settings.ADZUNA_APP_KEY[:6] + "****")  # first 6 chars only

    params = {
        "app_id": settings.ADZUNA_APP_ID,
        "app_key": settings.ADZUNA_APP_KEY,
        "results_per_page": results_per_page,
        "content-type": "application/json",
    }

    if query:
        params["what"] = query
    if location:
        params["where"] = location

    print("DEBUG Adzuna URL:", url)
    print("DEBUG params:", params)

    response = requests.get(url, params=params, timeout=10)
    print("DEBUG status:", response.status_code)
    response.raise_for_status()

    data = response.json()
    return data.get("results", [])

