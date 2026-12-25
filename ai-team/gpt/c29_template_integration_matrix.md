# Repo to HUB_PALU_LIVE_TEMPLATE_V2 Integration Matrix

This is a proposal only. The template was not written or overwritten.

| Area | Repo/design source | Template destination | Duplicate/conflict check | Integration proposal |
|---|---|---|---|---|
| Ports | `data/ports.geojson` | Port & Corridor | Potential duplicate port names and approximate coordinates | Import as read-only reference; verify berth coordinates before any operational use |
| Stock | `c29_stock_movement_template.csv` | Coconut Stock / Supplier Movement | Unknown source columns and formulas in the live sheet | Copy the ledger schema and reconciliation formulas; keep movement IDs unique |
| Suppliers | No live supplier file | Supplier Movement | CV Sukses Agro may already exist under another sheet name | Map exact header names first; do not merge values until sources are reconciled |
| Vessels | No live registry | Vessel & Container | IMO and container records may be duplicated | Create a registry keyed by IMO; container is a child/relationship, not a replacement key |
| Competitors | No live file | Competitor Market | 2026 data may overlap repeated research exports | Preserve source file and timestamp; append versioned snapshots |
| Diary | No live file | Daily Diary | Daily totals may differ from stock ledger | Link by date, warehouse, and movement IDs; never calculate opening/closing independently |
| Weekly summary | No live file | Per Week Summary | Plan and actual units may differ | Add explicit unit and source-column mapping before formula generation |

## Merge rules
1. Preserve originals and add a repository copy/hash only where permitted.
2. Do not delete a conflicting row. Mark it `DUPLICATE`, `CONFLICT`, or `UNKNOWN`.
3. Merge only after source, timestamp, unit, warehouse, and movement identity are confirmed.
4. The first live connection is to one sheet/range plus a read-only preview.
