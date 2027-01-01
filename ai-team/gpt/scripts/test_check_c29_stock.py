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
            "customer": "MARKET CUSTOMER",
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
        errors = check_stock_csv(path)
        self.assertTrue(any("balance mismatch" in error for error in errors))

    def test_missing_movement_id_is_not_silently_skipped(self) -> None:
        path = self.write_csv({
            "movement_id": "",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "CV SUKSES AGRO",
            "customer": "",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "100",
            "in_qty": "20",
            "out_qty": "10",
            "closing_qty": "110",
            "source_name": "test",
            "source_timestamp": "2026-12-25T16:11:56Z",
            "source_status": "test data",
        })
        errors = check_stock_csv(path)
        self.assertIn("line 2: missing movement_id", errors)

    def test_decimal_balance_is_reconciled_exactly(self) -> None:
        path = self.write_csv({
            "movement_id": "MV-002",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "CV SUKSES AGRO",
            "customer": "MARKET CUSTOMER",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "100.10",
            "in_qty": "0.20",
            "out_qty": "0.10",
            "closing_qty": "100.20",
            "source_name": "test",
            "source_timestamp": "2026-12-25T16:11:56Z",
            "source_status": "test data",
        })
        self.assertEqual(check_stock_csv(path), [])

    def test_stock_in_requires_supplier_and_stock_out_requires_customer(self) -> None:
        path = self.write_csv({
            "movement_id": "MV-003",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "",
            "customer": "",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "100",
            "in_qty": "20",
            "out_qty": "10",
            "closing_qty": "110",
            "source_name": "test",
            "source_timestamp": "2026-12-25T16:11:56Z",
            "source_status": "test data",
        })
        errors = check_stock_csv(path)
        self.assertTrue(any("stock-in missing supplier" in error for error in errors))
        self.assertTrue(any("stock-out missing customer" in error for error in errors))

    def test_negative_quantity_is_rejected(self) -> None:
        path = self.write_csv({
            "movement_id": "MV-004",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "CV SUKSES AGRO",
            "customer": "",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "-1",
            "in_qty": "20",
            "out_qty": "10",
            "closing_qty": "9",
            "source_name": "test",
            "source_timestamp": "2026-12-25T16:11:56Z",
            "source_status": "test data",
        })
        errors = check_stock_csv(path)
        self.assertTrue(any("negative quantity" in error for error in errors))

    def test_duplicate_movement_id_is_rejected(self) -> None:
        row = {
            "movement_id": "MV-005",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "CV SUKSES AGRO",
            "customer": "",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "100",
            "in_qty": "0",
            "out_qty": "0",
            "closing_qty": "100",
            "source_name": "test",
            "source_timestamp": "2026-12-25T16:11:56Z",
            "source_status": "test data",
        }
        temp = tempfile.NamedTemporaryFile(mode="w", newline="", delete=False)
        with temp:
            writer = csv.DictWriter(temp, fieldnames=sorted(REQUIRED_COLUMNS))
            writer.writeheader()
            writer.writerow(row)
            writer.writerow(row)
        errors = check_stock_csv(Path(temp.name))
        self.assertTrue(any("duplicate movement_id MV-005" in error for error in errors))

    def test_missing_source_provenance_is_rejected(self) -> None:
        path = self.write_csv({
            "movement_id": "MV-006",
            "date": "2026-12-25",
            "warehouse": "WH PALU",
            "supplier": "CV SUKSES AGRO",
            "customer": "",
            "item": "coconut semi husked",
            "unit": "piece",
            "opening_qty": "100",
            "in_qty": "0",
            "out_qty": "0",
            "closing_qty": "100",
            "source_name": "",
            "source_timestamp": "",
            "source_status": "",
        })
        errors = check_stock_csv(path)
        self.assertTrue(any("missing source provenance" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
