---
name: hand-assembly
description: Plan and guide hand assembly of a prototype. Kitting, placement maps, paste and stencil, reflow order, two-sided boards, BGA with hot air or plate, connectors, flex cables, inspection, cleaning, and measurements before power. Use to write an assembly guide or while soldering a board.
---

# Hand Assembly

A good guide lets a person assemble the board without opening the design files.

## What the guide contains

1. **Kit list** in assembly order: bag code, value, quantity, positions.
2. **Placement maps.** One picture per step with only the parts of that step highlighted, pin 1 marked, part name beside it.
3. **Order of work** with the reason for the order.
4. **Settings:** paste type, temperatures, times.
5. **Checks** after each step with expected values.
6. **Parts that are not fitted,** with the reason.

Template: `templates/ASSEMBLY_GUIDE.md`.

## Order for a two-sided board

1. Measure the empty board: no short between any rail and ground.
2. Side with the small and light parts: paste, place, reflow.
3. Second side with the large chips: paste, place, reflow with even heat from below.
4. Inspect and measure the rails for shorts.
5. Through-hole parts and tall connectors by hand.
6. Clean, inspect again, then first power.

Large chips go on the side that is reflowed last, so they do not hang during the second heating. When a heavy part must be on the first side, fix it with heat-resistant glue.

## Paste and stencil

- Fix the board in a frame of scrap boards with the same thickness. The stencil must lie flat.
- Paste at room temperature, stirred. Fine openings need fine powder, type 4 or 5.
- One steady pass. Look at the fine-pitch pads with a magnifier. Wipe and repeat when one is empty.
- Place parts within the working time stated for the paste.

## Heat

Use the profile in the paste datasheet and the limit in the chip datasheet. For normal lead-free paste the usual range is a slow rise to 150 to 200 C, a soak of 60 to 120 s, and a peak of 235 to 250 C with 30 to 90 s above 217 C. Leaded paste melts at 183 C and peaks at about 210 to 225 C. A thick board with full ground layers needs heat from below.

## Moisture

Chips from an open bag may crack in the oven. Read the level on the bag, and bake by the maker's table when the time was exceeded.

## BGA

- Clean flat pads, a thin even layer of flux or paste.
- Align with the frame printed on the board. When the balls melt the chip pulls itself straight. Do not push it.
- Check the edge rows with a mirror or a low camera: the balls are round and equal in height.
- A chip taken from another device needs a complete cleaning and new balls.

## Flex cable with open pads

1. Tin the pads on the board lightly.
2. Tape the cable in position and check pin 1 on both ends.
3. Solder the two outer ground pads first.
4. Solder the signals one by one. Heat goes through the plated holes to the lower face.
5. Measure each line end to end, and to both neighbours.

## Measurements before power

| Measurement | Good |
|---|---|
| Each rail to ground, power off | No short. A core rail of a large processor can read very low, so compare with a value from a good board or the reference |
| Each rail to its neighbours | No short |
| Input polarity | Correct at the connector |

Then continue with `board-bring-up`.
