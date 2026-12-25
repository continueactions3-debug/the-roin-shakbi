import csv
import tempfile
import unittest
from pathlib import Path

from check_c29_stock import REQUIRED_COLUMNS, check_stock_csv


class CheckC29StockTest(unittest.TestCase):
    def write_csv(self, row: dict[str, str]) -> Path:
        temp = tempfile.NamedTemporaryFile(mode="w", newline="", delete=False)
        with temp:
            writer = csv.DictWriter(temp, fieldnames=sorted(REQUIRED_COLUMNS))
            writer.writeheader()
            writer.writerow(row)
        return Path(temp.name)

    def test_balance_mismatch_is_reported(self) -> None:
        path = self.write_csv({
            "movement_id": "MV-001",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "CV SUKSES AGRO",
            "customer": "",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "100",
            "in_qty": "20",
            "out_qty": "10",
            "closing_qty": "999",
            "source_name": "test",
            "source_timestamp": "2026-12-25T16:11:56Z",
            "source_status": "test data",
        })
        self.assertTrue(check_stock_csv(path))


if __name__ == "__main__":
    unittest.main()
