---
name: pcb-layout
description: Plan and route a PCB from 2 to 8 layers. Layer stack, placement, ground, crystals, routing order, small batches, tidy rows, silkscreen. Use for placement and general routing, and to decide how many layers a board needs.
---

# PCB Layout

## How many layers

| Layers | Stack (top to bottom) | Fits |
|---|---|---|
| 2 | Signal, ground | Slow signals, few parts, one supply |
| 4 | Signal, ground, power, signal | Microcontroller, USB, one or two converters |
| 6 | Signal, ground, signal, power, ground, signal | Dense board, small BGA, several rails |
| 8 | Signal, ground, signal, power, ground, signal, ground, signal | Processor with external RAM, many fast lines |

Count the lines that must leave the densest chip and divide by the lines one layer can carry between two rows of pads. If the result does not fit with a margin, add layers before routing. Moving from 6 to 8 layers after months of routing costs more than the layers.

Take the exact stack from the factory list, then calculate the widths for it.

## Placement

1. Connectors, holes and tall parts first. They are fixed by the case.
2. Main chip and its RAM next, with room for the fan-out.
3. Converters near their load or input, with the hot loop closed inside their own area.
4. Crystals within about 5 mm of their pins.
5. Supply capacitors at the pin they serve. Smallest value closest.
6. Protection parts at the connector.
7. Everything else in straight rows, equal spacing, same direction. It saves hours in assembly.

Leave corridors for the buses before the small parts fill the space.

## Ground

- One full ground layer under the outer signals. No slot and no track in it below a fast line.
- Do not split analog and digital ground on a normal mixed board. Separate the parts and the currents instead.
- When a fast line changes its layer, put a ground via next to the signal via.
- Join the ground areas with vias along the edge and around noisy blocks.

## Crystals

- Same side as the chip, short equal lines, no via when it can be avoided.
- Nothing routed below or beside them, on any layer above the ground plane.
- A ground guard with vias around them.
- Two equal load capacitors, returned to the same ground point.

## Routing order

1. Converter loops
2. Crystals and clocks
3. Fast pairs and RAM corridors: reserve them, even when they are routed last
4. Sensitive analog lines
5. The remaining circuits, easiest first, each one closed to zero open lines
6. Processor and RAM

Work in small batches: about four lines, check, save, continue. A small batch shows its mistake at once.

## Habits that pay

- 45 degrees or arcs. No sharp corner, no acute angle at a pad.
- Move a via rather than accept two holes that are too close.
- A power layer carries power only.
- Test points on one side, on a common grid when a fixture is planned.
- One silkscreen text size, beside its part, never on a pad. At least 1.0 mm high with 0.15 mm lines.
- Fiducials on the board and beside fine-pitch chips.

## Done means

DRC with refilled zones: 0 errors, 0 open lines, 0 differences to the schematic. The rendered board was looked at from both sides. Warnings are listed and explained.
