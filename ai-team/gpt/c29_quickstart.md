# C-29 Quick Start

## First approval target
Approve only the coconut stock ledger/reconciliation design first. It provides a visible stock check with no live data and does not change any master sheet.

## Files
- `c29_artifact_inventory.csv`: account of repository and missing live sources.
- `c29_template_integration_matrix.md`: proposed mapping to `HUB_PALU_LIVE_TEMPLATE_V2`.
- `c29_stock_movement_template.csv`: structure for stock movements.
- `c29_sheets_reconciliation.md`: formulas and drop checks.
- `scripts/check_c29_stock.py`: offline reconciliation checker.
- `scripts/test_check_c29_stock.py`: focused mismatch regression test.

## Before a live connection
1. Confirm that Google Sheets access is authorized for the source and destination.
2. Export or copy a read-only source range.
3. Map original headers to the C-29 schema.
4. Use movement ID, date, warehouse, unit, supplier/customer, and source provenance.
5. Run the offline checker and reconcile every mismatch.
6. Merge only after sron approves the exact sheet/range.

## Status words
- `CONNECTED`
- `STRUCTURE ONLY`
- `NEEDS SOURCE CHECK`
- `NEXT STEP - NOT CONNECTED`
