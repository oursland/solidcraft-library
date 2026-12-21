#!/usr/bin/env python3
"""Check the committed MIL-HDBK-5J pack without the PDF: python3 tools/mil-hdbk-5j/test_pack.py"""
import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_cards import LIBRARY, MAX_PROPERTIES, check_card, dump  # noqa: E402

FOLDER = HERE.parents[1] / "packs/mil-hdbk-5j" / LIBRARY


class Pack(unittest.TestCase):
    def setUp(self):
        self.files = sorted((FOLDER / "materials").glob("*.json"))
        self.cards = {f: json.loads(f.read_text()) for f in self.files}

    def test_every_card_keeps_the_handbooks_rules(self):
        self.assertTrue(self.cards)
        for file, entry in self.cards.items():
            with self.subTest(file.name):
                self.assertEqual(check_card(entry), [])
                self.assertEqual(file.name, entry["id"] + ".json")
                self.assertLessEqual(len(entry["card"]["properties"]), MAX_PROPERTIES)
                self.assertEqual(file.read_text(), dump(entry), "written by make_cards.py, not by hand")

    def test_the_library_fits_solidcrafts_limits(self):
        self.assertLessEqual(len(self.files), 1024)
        self.assertLess(sum(f.stat().st_size for f in FOLDER.rglob("*") if f.is_file()), 4 * 2**20)

    def test_printed_values_read_by_eye(self):
        """Numbers read from the page images, not from the text the reader uses."""
        def printed(card, start):
            states = [p["conditions"]["state"] for p in self.cards[FOLDER / f"materials/{card}.json"]["card"]["properties"]]
            return [s.split("printed ")[1] for s in states if start in s]
        self.assertEqual(printed("mil-hdbk-5j-7050-t7451-plate-0.250-1.500", " Ftu (L) row"), ["74 ksi", "76 ksi"])
        self.assertEqual(printed("mil-hdbk-5j-7050-t7451-plate-1.501-2.000", "e/D = 2.0, B"), ["146 ksi", "107 ksi"])
        self.assertEqual(printed("mil-hdbk-5j-2024-t42-plate-0.500-1.000", " Ftu (L) row"), ["61 ksi"])
        self.assertEqual(printed("mil-hdbk-5j-5083-h343-sheet-0.126-0.249", " Fty (L) row"), ["39 ksi"])
        self.assertEqual(printed("mil-hdbk-5j-clad-7475-t761-sheet-0.188-0.249", " Ftu (LT) row"), ["70 ksi", "72 ksi"])


if __name__ == "__main__":
    unittest.main()
