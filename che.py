import requests
from dotenv import load_dotenv
import os

load_dotenv()

URL = "https://apiv3.apifootball.com"

API_KEY = os.getenv("API_KEY")

def api(params):
    params["APIkey"] = API_KEY

    r = requests.get(URL, params=params, timeout=30)
    r.raise_for_status()

    print("HTTP:", r.status_code)

    data = r.json()

    if not isinstance(data, list):
        print("API RESPONSE:", data)
        return []

    return data


# پیدا کردن کشور ایران
countries = api({
    "action": "get_countries"
})

iran = [
    c for c in countries
    if "iran" in c.get("country_name", "").lower()
]

print("\nIRAN:", iran)

if iran:

    country_id = iran[0]["country_id"]

    leagues = api({
        "action": "get_leagues",
        "country_id": country_id
    })

    print("\nIRAN LEAGUES:")

    for league in leagues:
        print(
            league.get("league_name"),
            "| ID:",
            league.get("league_id"),
            "| Season:",
            league.get("league_season"))
      