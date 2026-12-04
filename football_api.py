

import os
import json
import requests

from pathlib import Path
from datetime import date, timedelta, datetime, timezone
from dotenv import load_dotenv

load_dotenv()

# -------------------------
# Settings
# -------------------------

API_KEY = os.getenv("API_KEY")
LEAGUE_ID = os.getenv("LEAGUE_ID", "195")
SEASON = os.getenv("SEASON", "2026/2027")

START_DATE = os.getenv("START_DATE", "2026-07-01")

END_DATE = (
    date.today() + timedelta(days=180)
).isoformat()

API_URL = "https://apiv3.apifootball.com"

JSON_FILE = Path(__file__).parent / "football_data.json"


if not API_KEY:
    raise ValueError("API_KEY تنظیم نشده است")


# -------------------------
# API Client
# -------------------------

class FootballAPI:

    def request(self, action, **params):

        params.update({
            "action": action,
            "APIkey": API_KEY,
            "timezone": "Asia/Tehran"
        })

        response = requests.get(
            API_URL,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        if isinstance(data, dict) and "error" in data:
            raise RuntimeError(
                f"API Error: {data}"
            )

        if not isinstance(data, list):
            raise ValueError(
                f"Unexpected API response: {data}"
            )

        return data


# -------------------------
# League Manager
# -------------------------

class LeagueData:

    def __init__(self):

        self.api = FootballAPI()

    # Matches and fixtures

    def get_matches(self):

        return self.api.request(
            "get_events",
            league_id=LEAGUE_ID,
            **{
                "from": START_DATE,
                "to": END_DATE
            }
        )

    # Finished matches

    def get_results(self, matches):

        finished_statuses = {
            "finished",
            "after et",
            "after pen."
        }

        return [
            match for match in matches
            if match.get(
                "match_status", ""
            ).strip().lower() in finished_statuses
        ]

    # Teams

    def get_teams(self):

        return self.api.request(
            "get_teams",
            league_id=LEAGUE_ID
        )

    # Standings

    def get_standings(self):

        return self.api.request(
            "get_standings",
            league_id=LEAGUE_ID
        )

    # Collect all information

    def collect(self):

        print("Getting matches...")

        matches = self.get_matches()

        print("Getting teams...")

        teams = self.get_teams()

        print("Getting standings...")

        standings = self.get_standings()

        results = self.get_results(matches)

        return {

            "metadata": {
                "country": "Iran",
                "league": "Persian Gulf Pro League",
                "league_id": LEAGUE_ID,
                "season": SEASON,

                "last_update": datetime.now(
                    timezone.utc
                ).isoformat(),

                "total_matches": len(matches),
                "total_results": len(results),
                "total_teams": len(teams)
            },

            "matches": matches,
            "results": results,
            "teams": teams,
            "standings": standings
        }

    # Save JSON safely

    def save(self, data):

        if not any([
            data["matches"],
            data["teams"],
            data["standings"]
        ]):
            raise RuntimeError(
                "API returned no usable data. "
                "Previous JSON was preserved."
            )

        temp_file = JSON_FILE.with_suffix(".tmp")

        with open(
            temp_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )

        temp_file.replace(JSON_FILE)

        print("JSON successfully updated!")

    # Update

    def update(self):

        data = self.collect()

        self.save(data)

        return data


# -------------------------
# Read JSON
# -------------------------

def read_data():

    if not JSON_FILE.exists():
        return None

    with open(
        JSON_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# -------------------------
# Run
# -------------------------

if __name__ == "__main__":

    league = LeagueData()

    try:

        data = league.update()

        print("\nUpdate completed!")

        print("Matches:", len(data["matches"]))
        print("Results:", len(data["results"]))
        print("Teams:", len(data["teams"]))
        print("Standings:", len(data["standings"]))

    except Exception as error:

        print("\nUpdate failed:", error)
