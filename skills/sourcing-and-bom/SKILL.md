---
name: sourcing-and-bom
description: Build a parts list that can be ordered. Live stock, price, minimum order, rating and package checks, equivalent parts, one clean sheet per order, comparison of the list with the board, separate mechanical and outside parts. Use for a BOM, part selection, replacement of an unavailable part, or cost.
---

# Sourcing and BOM

## Rules

1. Check the stock **before** a part enters the design, and again before the order.
2. The order code, the maker number, the value and the package describe the same part. Compare all four with the supplier page.
3. A list holds the quantity for **one** unit. The multiplier is chosen at the order.
4. Holes, fiducials, test pads, parts marked "do not fit" and parts already owned stay out of the order list.
5. Parts from another shop and mechanical parts have their own files.
6. Every replacement is recorded with its reason in the decisions log.

## Line by line

| Check | Question |
|---|---|
| Value and tolerance | Same as the schematic, and tight enough for the job |
| Voltage | Real rail with a margin, and capacitance at that voltage |
| Power | Loss calculated, not guessed |
| Package | Same land pattern, height fits the case |
| Temperature | Range of the product, dielectric type |
| Status | Active, not at the end of its life |
| Stock | Enough for the planned quantity |
| Minimum | Smallest order and step |

A common trap: the schematic asks for 0.25 W and the order code belongs to a 0.125 W part of the same size.

## Replacing a part

1. Same function, limits and pins from both datasheets, side by side.
2. Compare the package **drawings**, not the package names.
3. Adapt the footprint when the drawings differ, then run the checks again.
4. Update schematic, parts list, pin map and change log together.

## Assembly list for JLCPCB

One workbook with a **single sheet**, in the format of their own [sample](https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly): `Comment`, `Designator`, `Footprint`, `JLCPCB Part #`. Each position appears once.

## Cart for LCSC

Upload at [lcsc.com/bom](https://www.lcsc.com/bom) with `LCSC Part Number`, `Quantity`, `Manufacture Part Number`, `Description` and `Customer Part Number`.

## Tools

```bash
python scripts/stock_check.py C25804 C1525            # maker number, package, stock, minimum, price
python scripts/bom_compare.py board.kicad_pcb bom.csv  # missing, extra and doubled positions
```

`stock_check.py` reads the public product page data of LCSC. It is not an official interface and can change.

## Result

A report with one row per line: need, stock, minimum, price, check result, positions. The sum of all quantities equals the number of positions on the board.
