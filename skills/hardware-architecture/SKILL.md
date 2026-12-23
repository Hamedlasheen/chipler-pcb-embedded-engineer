---
name: hardware-architecture
description: Plan an electronic product before the schematic. Block diagram, main chip and part selection, power budget, voltage domains, clocks, boot and recovery path, pin map without conflicts. Use at the start of a board, or when a chip, a rail or an interface changes.
---

# Hardware Architecture

The cheapest place to fix a mistake is here. Finish this stage before drawing a page.

## Steps

1. **Requirements.** Write what the device does, its inputs and outputs, supply source, size, cost target, quantity and working temperature. Mark every open point.
2. **Reference first.** Find the vendor reference design or evaluation board of the main chip. Compare your plan with it pin by pin. Every difference needs a reason.
3. **Block diagram.** One box per function, one arrow per bus, with the bus name, speed and voltage on it.
4. **Parts.** For each active part note the function, package, price, live stock, second source and datasheet. A part with no stock is not selected.
5. **Voltage domains.** List every rail with its voltage, maximum current, start order and consumers. Mark each signal that crosses between two voltages and how it is translated.
6. **Power budget.** Sum the worst-case current of each rail, add 30 percent, then choose the converter, the coil and the copper.
7. **Clocks.** List each clock, its source, accuracy, voltage and load capacitance.
8. **Boot and recovery.** Decide how an empty board is programmed, how it is updated later, and how a failed update is recovered without opening the case.
9. **Pin map.** One table for the whole system. Every pin has a net, direction, pull, voltage and state during reset. No pin has two jobs.
10. **Test points.** Every rail, reset, clock and boot strap gets one.

## Pin map check

- [ ] Each alternate function confirmed in the datasheet table, including the package variant
- [ ] No conflict between two peripherals on one pin
- [ ] Boot strap pins hold the right level at reset with everything connected
- [ ] Unused pins follow the datasheet advice
- [ ] No enable, reset or select pin floats
- [ ] No signal is above the supply of the pin it drives, also while one side is off

## Output

`BLOCK_DIAGRAM`, `PIN_MAP`, `POWER_TREE` with the budget, `PARTS_SHORTLIST`, and the first rows of the decisions log. Use the templates of `engineering-records`.

## Stop and ask

A missing datasheet, an unclear pin function, or a limit that appears only in a forum post. A guess here becomes a wrong board later.
