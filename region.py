"""Home region for the Penny Scanner. Change this file to move the app to another area.

update_list.py writes this into penny-list.json ("home_area"), and app.js reads it from there,
so this is the only place the location lives.
"""

REGION = {
    "label": "Annandale",
    "short": "Annandale",
    "state": "VA",
    "state_name": "Springfield",
    "zip": "22151",
    # Store locations within roughly 45 minutes of Springfield, written "City, ST" (the format the Lowe's
    # penny list uses; matching is "starts with", case-insensitive). The Lowe's list names the Stockbridge
    # store "GA-Stockbridge, GA", so both spellings are here. Towns without a store are harmless.
    "near_cities": [
        "Springfield, VA", "Annandale, VA", "Alexandria, VA", "Hybla Valley, VA", "Woodbridge, VA",
        "Dale City, VA", "Merrifield, VA", "Falls Church, VA",
    ],
    "home_store": {"name": "Annandale #4640 (6555 Little River Tpke)", "state": "VA"},
}

HOME_STATE = REGION["state"]
