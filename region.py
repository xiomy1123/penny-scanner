"""Public reporting area; nearby means city representative point within 30 straight-line miles.
No state-only or national report is treated as a local store result.
"""
import json
from pathlib import Path
_GEO = json.loads((Path(__file__).parent / "region-cities.json").read_text(encoding="utf-8"))
REGION = {
    "label": "Springfield / Northern Virginia",
    "short": "Springfield",
    "state": "VA",
    "state_name": "Virginia",
    "zip": _GEO["zip"],
    "radius_miles": _GEO["radius_miles"],
    "distance_basis": _GEO["basis"],
    "near_cities": list(_GEO["cities"]),
    "near_city_miles": _GEO["cities"],
    "home_store": {"name": "Annandale #4640 (6555 Little River Tpke)", "state": "VA"},
}
HOME_STATE = REGION["state"]
