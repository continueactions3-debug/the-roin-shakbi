# C-29 Stock Reconciliation for Google Sheets

This design is ready for a live sheet connection, but contains no invented stock values.

## Ledger columns
Use `c29_stock_movement_template.csv` as the minimum schema. Add extra original columns in a separate source map rather than renaming them silently.

## Required formula
For row 2 onward, if the row is completed:

```text
=IF(A2="","",IF(OR(I2="",J2="",G2=""),"",G2+I2-J2))
```

Where:
- `G` = opening quantity
- `I` = in quantity
- `J` = out quantity
- `K` = closing quantity

For a live balance:

```text
=IF(K2="", "MISSING CLOSING", IF(K2=(G2+I2-J2), "OK", "BALANCE MISMATCH"))
```

## Drop/loss checks
1. Duplicate movement IDs: `=COUNTIF($A:$A,A2)>1`
2. Missing supplier for stock-in: `=AND(I2>0,C2="")`
3. Missing customer/other destination for stock-out: `=AND(J2>0,F2="")`
4. Negative opening, in, or out: `=OR(G2<0,I2<0,J2<0)`
5. Stock movement without source: `=OR(L2="",M2="",N2="")`
6. Stock cannot be negative: `=IF(K2<0,"NEGATIVE STOCK","")`

## No fake-data rule
Formula cells may be installed while source columns are empty. They must not be populated with estimates or copied from another warehouse/date.
