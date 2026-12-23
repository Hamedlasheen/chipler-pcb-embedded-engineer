---
name: design-review
description: Review a finished or nearly finished board line by line before manufacturing. DRC, ERC, schematic match, pins against datasheets, power, fast lines, mechanical fit, companion boards, factory files, and a package for an independent reviewer. Use before any order and after any large change.
---

# Design Review

A review finds what the tools cannot: a correct drawing of a wrong circuit.

## Order

1. **Automatic checks.** DRC with refilled zones, ERC, comparison of board and schematic. Record errors, warnings, open lines and differences as numbers.
2. **Pins.** Every chip against the pin table of its datasheet, with the exact package. Read the table, do not trust the symbol.
3. **Footprints.** Each unusual part against its official drawing: pitch, pad size, pin 1, height, holes.
4. **Power.** Input range, divider values, limits, start order, capacitor value at voltage, copper width, heat.
5. **Levels.** Each signal between two voltage domains, with one side off as well.
6. **Reset, boot and clocks.** Level of every strap at reset, load capacitors, enable pins.
7. **Fast lines.** Impedance, reference plane, lengths, vias.
8. **Connectors.** Pin order as seen from the outside, with the real cable in mind.
9. **Companion boards.** Compare both sides of each connection pin by pin and size by size.
10. **Mechanics.** Holes, heights, openings, keep-out areas.
11. **Parts.** Value, rating, package and order code of every line against the supplier page.
12. **Factory files.** Open the exported files in a viewer. Count layers, holes and sizes. Look at each layer.

## How to report

One table, most serious first:

| Level | Place | Finding | Evidence | Fix |
|---|---|---|---|---|
| Stops the order | Part or net and position | What is wrong | Datasheet page, measured value | Exact change |

Levels: `stops the order`, `fix now`, `note`. A warning that is accepted gets a written reason. "Looks fine" is not a result: name what was compared.

## Independent reviewer

A second person sees what the author no longer sees. Hand over:

- The project with all libraries, and the board as a picture and as PDF
- Schematic PDF, datasheets, parts list
- Stack, impedance table, rules file, factory limits with date
- Raw DRC and ERC reports
- Known exceptions and open questions
- Checksums, so both sides talk about the same files

## Last question

What would make this board useless even if every check passes? Test that point again.
