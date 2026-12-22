import unittest
from etl import clean

class CleanTest(unittest.TestCase):
    def test_duplicates_and_invalid_rows(self):
        rows = [{"flight_id": "1", "delay_minutes": "45"},
                {"flight_id": "1", "delay_minutes": "45"},
                {"flight_id": "2", "delay_minutes": "-5"},
                {"flight_id": "3", "delay_minutes": ""}]
        good, bad = clean(rows)
        self.assertEqual(len(good), 1)
        self.assertEqual(len(bad), 2)
        self.assertEqual(good[0]["is_delayed"], 1)

if __name__ == "__main__":
    unittest.main()
