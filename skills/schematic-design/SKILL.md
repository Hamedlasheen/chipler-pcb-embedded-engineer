---
name: schematic-design
description: Draw or redraw schematics the way a senior engineer does, readable for design, review and repair. Page structure, signal flow, pin grouping, naming, decoupling, title block, measuring notes, and proof that a redraw did not change the circuit. Use for any schematic work in KiCad or another tool.
---

# Schematic Design

A schematic is read far more often than it is drawn: in review, in firmware work, at the bench and in repair. Draw it for those readers.

## Page

- One page holds one circuit that a person would look for: input power, a converter, the USB port, the memory.
- A3 landscape with a lettered and numbered frame, so a part can be called by its square.
- Title block: board, page name, version, date, author, page number.
- A short plain title above each circuit.
- Few colours: black wires, grey pin numbers, one colour for net names, one for supplies and measuring points.

## Drawing rules

1. Signals run from left to right: source, chip, series parts, protection, connector.
2. Use real wires. Line up the pins of neighbours so the wires stay straight. Use net names only where a wire would cross the page.
3. A line that leaves the page ends in a flag with the net name and the page it goes to.
4. A chip is a box with pins grouped by function: inputs left, outputs right, supply on top, ground at the bottom.
5. Every pin is drawn. An unused pin carries a no-connect cross.
6. Supply capacitors stand in one row beside the chip they belong to, in the order they will have on the board. Never a separate page of capacitors.
7. A connector is one tall strip. Each line passes its protection part before anything else.
8. Resistor and capacitor text sits in the same place on every part. No text touches a wire or another text.
9. Differential pairs carry the impedance. High-current lines carry the current.
10. All parts sit on the 1.27 mm grid.

## Electrical checks while drawing

- [ ] A capacitor for every supply pin, with the bulk value the datasheet asks for
- [ ] Capacitor voltage at least 1.5 times the rail, and the real value at that voltage checked for ceramic types
- [ ] Crystal load capacitors calculated from the crystal and the pin capacitance
- [ ] Pull-ups go to the right voltage domain
- [ ] Feedback divider calculated with the reference voltage of this exact part number
- [ ] No floating enable, reset or address pin
- [ ] Protection parts close to the connector and rated for the line
- [ ] Every part carries the real maker number, not only a value

## Notes that help a repair

A small `MEASURE HERE` table on each page: point, expected voltage, condition. Only values from a document or a measurement.

## Redrawing an existing schematic

The drawing changes and nothing else does. References, values, pin numbers, net names, order codes and symbol identifiers stay.

1. Export the netlist before the work.
2. Redraw.
3. Export it again. Both lists hold the same nets with the same pins.
4. ERC gives 0 errors, and the board still matches the schematic.
5. Look at every rendered page.

```bash
kicad-cli sch export netlist --format kicadxml -o before.xml board.kicad_sch
kicad-cli sch erc --severity-all --format json -o erc.json board.kicad_sch
kicad-cli sch export pdf -o board.pdf board.kicad_sch
```
