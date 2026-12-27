import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


REQUIRED_COLUMNS = {
    "movement_id",
    "date",
    "warehouse",
    "supplier",
    "customer",
    "item",
    "unit",
    "opening_qty",
    "in_qty",
    "out_qty",
    "closing_qty",
    "source_name",
    "source_timestamp",
    "source_status",
}


def check_stock_csv(path: Path) -> list[str]:
    errors: list[str] = []
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            return [f"missing columns: {', '.join(sorted(missing))}"]

        seen_ids: set[str] = set()
        for line, row in enumerate(reader, start=2):
            if not any(str(value).strip() for value in row.values() if value is not None):
                continue

            movement_id = (row["movement_id"] or "").strip()
            if not movement_id:
                errors.append(f"line {line}: missing movement_id")
            elif movement_id in seen_ids:
                errors.append(f"line {line}: duplicate movement_id {movement_id}")
            if movement_id:
                seen_ids.add(movement_id)

            try:
                opening = Decimal(row["opening_qty"].strip())
                stock_in = Decimal(row["in_qty"].strip())
                stock_out = Decimal(row["out_qty"].strip())
                closing = Decimal(row["closing_qty"].strip())
            except (AttributeError, InvalidOperation, ValueError):
                errors.append(f"line {line}: quantities must be numeric")
                continue
            if not all(quantity.is_finite() for quantity in (
                opening,
                stock_in,
                stock_out,
                closing,
            )):
                errors.append(f"line {line}: quantities must be finite")
                continue

            if min(opening, stock_in, stock_out, closing) < 0:
                errors.append(f"line {line}: negative quantity")
            if closing != opening + stock_in - stock_out:
                errors.append(
                    f"line {line}: balance mismatch "
                    f"(opening+in-out={opening + stock_in - stock_out}, closing={closing})"
                )
            if stock_in > 0 and not (row["supplier"] or "").strip():
                errors.append(f"line {line}: stock-in missing supplier")
            if stock_out > 0 and not (row["customer"] or "").strip():
                errors.append(f"line {line}: stock-out missing customer")
            if not all((row["source_name"], row["source_timestamp"], row["source_status"])):
                errors.append(f"line {line}: missing source provenance")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    errors = check_stock_csv(args.csv)
    if errors:
        for error in errors:
            print(error)
        return 1
    print("stock reconciliation: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
