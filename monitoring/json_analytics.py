# json_analytics.py
"""
body for storing monitoring data into JSON file
"""


from pathlib import Path
import json


# ── Config ────────────────────────────────────────────────────────────────────────────────────────────────────────────
json_file = Path(__file__).parent / "analytics_data.json"


# ── Helper Functions ──────────────────────────────────────────────────────────────────────────────────────────────────
def init_json_file() -> None:
    """Create an empty file if it does not exist"""
    if not json_file.exists():
        default_data = {
            "users_s": [],
            "view_visits_d": {},
            "users_view_visits_d": {},
            "users_articles_visits_d": {},
            "articles_unique_reads_d": {}
        }
        with open(json_file, "w") as f:
            json.dump(default_data, f, indent=2)
        #print("Monitoring data file created")
    #else:
        #print("Monitoring data file exists")



def load_data_from_json() -> dict:
    """Load monitoring data from json"""
    with open(json_file, "r") as f:
        data = json.load(f)

    data["users_s"] = set(data["users_s"])  # stored list back to set, others - dict

    #print("Monitoring data loaded")
    return data


def save_single_var(key, value):
    """Rewrite only the variable = key."""

    # Load current full data
    with open(json_file, "r") as f:
        data = json.load(f)

    # Convert set to list for json storage
    if key == "users_s":
        data[key] = list(value)
    else:
        data[key] = value

    # Rewrite data
    with open(json_file, "w") as f:
        json.dump(data, f, indent=2)

    #print(f"Data for {key} was rewritten successfully")


# ── Main ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    pass
