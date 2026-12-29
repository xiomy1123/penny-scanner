import datetime as dt
import json
import unittest
from unittest.mock import patch
from region import REGION
import store_fetchers as sf

class RegionAndDollarGeneral(unittest.TestCase):
    def test_region(self):
        self.assertEqual(REGION["zip"], "22151")
        self.assertEqual(REGION["radius_miles"], 30)
        self.assertIn("Springfield, VA", REGION["near_city_miles"])
        self.assertNotIn("Winchester, VA", REGION["near_city_miles"])
        self.assertNotIn("Virginia Beach, VA", REGION["near_city_miles"])
        self.assertTrue(all(d <= 30 for d in REGION["near_city_miles"].values()))

    def test_current_section_not_archive(self):
        date, rows = sf._ppm('<h2>Dollar General Penny List &#8211; December 29, 2026</h2>'
                             '<h2>Harvest Home</h2><ul><li>Item A UPC: 123456789012</li></ul>'
                             '<h2>Harvest Seasonal</h2><ul><li>Item B UPC: 123456789013</li></ul>'
                             '<h3>Dollar General Penny List – December 22, 2026</h3>'
                             '<ul><li>Item C UPC: 123456789014</li></ul>')
        self.assertEqual(date, "2026-12-29")
        self.assertEqual([r["upc"] for r in rows], ["123456789012", "123456789013"])

    def test_weekly_older_and_unverified_are_distinct(self):
        def card(name, upc):
            return f'<article class="item-card" data-name="{name}" data-upc="{upc}" data-type="penny">'
        pages = {
            "dg_pg_lists.html": '<a href="/lists/2026-12-29">new</a><a href="/lists/2026-12-22">old</a>',
            "dg_pg_2026-12-29.html": card("Current A","123456789012")+card("Older B","123456789013")+card("Unknown C","123456789014"),
            "dg_pg_2026-12-22.html": card("Older B","123456789013"),
            "dg_ppm.html": '<h2>Dollar General Penny List – December 29, 2026</h2><ul><li>Current A UPC: 123456789012</li></ul>',
            "dg_gnd.html": "<p>No current list</p>"}
        with patch.object(sf,"fetch",side_effect=lambda url,cache_name=None,offline=False:pages[cache_name]):
            result=sf.fetch_dollar_general(dt.date(2026,12,29))
        statuses={x["upc"]:x["dg_list_status"] for x in result["items"]}
        self.assertEqual(statuses,{"123456789012":"weekly","123456789013":"older","123456789014":"unverified"})
        older=next(x for x in result["items"] if x["dg_list_status"]=="older")
        self.assertEqual(older["first_reported"],"2026-12-22")

if __name__ == "__main__":
    unittest.main()
