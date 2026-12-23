---
name: order-guides
description: Write ordering guides that leave nothing to chance. For each board, which option to choose in every field of the order page, for the stencil its thickness, size and polishing with an opening check, and for parts how to upload the list, what to buy first and what must not be replaced. Use when files are ready to be ordered.
---

# Order Guides

An order goes wrong in the field nobody mentioned. A guide names **every** field of the page, including the ones that stay at their default.

## Method

1. Open the real order page and read the field names. Use the same words in the guide.
2. Set the values and look at the result. A choice can disable another one or change it silently.
3. Read each value from the board: layers, size, thickness, smallest hole, stack. Do not copy from the last order.
4. Note the price and the date. Note what makes it expensive.
5. The person places the order and pays. The guide never does.

## Folder

```text
ORDER/
├── 01_<board>/   GERBER_<board>.zip   ORDER_GUIDE   (STENCIL_<board>.zip   STENCIL_ORDER_GUIDE)
├── 02_<board>/   ...
├── NN_BOM/       buying guide, supplier cart, assembly list, outside parts, mechanical parts, review report
└── SHA256SUMS.txt
```

## Board guide

Pictures of both sides, the steps, one table with three columns: field, choice, reason. Then the remark to copy, and the check before paying. Template: `templates/BOARD_ORDER_GUIDE.md`.

Points that are often missed:

- **Layer stack.** Selected by name whenever widths were calculated for it.
- **Impedance control.** On when the board has controlled lines.
- **Via covering.** Filled and capped when a via sits in a pad.
- **Smallest hole.** The smallest one on the board, not the usual one.
- **Build time.** The free one.
- **Confirm production file.** Yes. The factory file is compared with the design before production.
- **Remark.** In English: stack, impedance table with width and gap, filled vias, and "do not move or remove any via or pad, contact us before any change".

## Stencil guide

**Thickness is a calculation.** Solder paste leaves an opening when

`opening area / (perimeter x foil thickness) >= 0.66`

```bash
<kicad python> scripts/stencil_check.py my_board.kicad_pcb
```

The script needs the Python that ships with KiCad. It lists every opening under the limit for 0.08, 0.10 and 0.12 mm. Choose the thickest foil with none below the limit. 0.10 mm fits most boards with 0402, 0201 and 0.4 mm pitch parts. Never leave the thickness to the shop when the board has a fine BGA.

- Both sides have parts: order two separate stencils.
- By hand: no frame, custom size, board plus about 20 mm on each side. It is lighter to ship.
- Openings close to the limit: choose electropolishing.
- The file holds the top paste, bottom paste and outline layers only.

Template: `templates/STENCIL_ORDER_GUIDE.md`.

## Parts buying guide

1. **Low stock first.** Everything below a safe stock is bought before the rest, on the same day the boards are ordered.
2. **Supplier cart.** One file with the order code and the quantity for one unit. State how many lines must be recognised after the upload.
3. **No replacement** offered by the shop is accepted without a check.
4. **Outside parts.** The exact number, the shop, and which look-alike does not fit.
5. **Mechanical parts** in their own table.
6. **Left out on purpose.** List them with the reason, so nobody adds them later.
7. **On arrival.** Compare each bag with the list. Moisture-sensitive chips stay sealed until soldering day.

Template: `templates/PARTS_BUYING_GUIDE.md`. The numbers in the guide come from the checked list by script, never by typing.
