---
name: enclosure-fit
description: Make a PCB and its case fit on the first try. Coordinates from the board, connector openings, heights, screw posts, tolerances, heat path, print and CNC choices, and a mechanical record for every change. Use when a board needs a case or when a board change can touch the case.
---

# Enclosure Fit

## One source of coordinates

The case follows a file exported from the board: outline, corner radius, holes, connector positions, part heights. Never measure on a picture.

```bash
kicad-cli pcb export step --subst-models -o board.step my_board.kicad_pcb
```

State the origin and the direction of the axes. The board editor counts Y downwards and most 3D programs upwards.

## Openings

| Feature | Allowance to start with |
|---|---|
| Opening around a connector body | 0.3 to 0.5 mm on each side |
| Space for the plug housing | Largest real cable you accept, not the one on the desk |
| Board edge to inner wall | 0.5 mm or more |
| Post hole for a heat-set insert | Value from the insert maker |
| Moving or sliding parts | 0.2 to 0.4 mm |

Check the height of the connector opening from the **real** seating plane of the part. Mid-mount and top-mount connectors differ.

## Heights

- List the tallest parts on both sides, with the tolerance of the part.
- Solder pins below the board need free space too.
- Keep the area of a plug-in board free: draw its outline on the main board with the maximum height below it.

## Heat

Chip, thermal pad, metal. The pad thickness equals the real gap plus the compression from its datasheet. Calculate the gap with the worst tolerance.

## Making it

- First parts: resin or nylon print. Check wall thickness and the smallest detail in the maker's guide.
- Print a thin slice with the openings first. It costs little and finds most errors.
- Heat plates: CNC aluminium.

## Record

Every change of outline, hole, connector position, height or keep-out goes to the mechanical log at once, with old value, new value, date and reason. The case is updated from the log.

## Check

- [ ] 3D model of board and case put together, no collision
- [ ] Each connector tested with its real plug
- [ ] Screws reach the thread and do not touch a part
- [ ] Buttons, lights and labels in the right place
- [ ] The board can be taken out again
