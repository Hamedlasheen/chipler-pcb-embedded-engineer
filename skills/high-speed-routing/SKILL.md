---
name: high-speed-routing
description: Route fast signals. Impedance and widths from the factory stack, differential pairs, length and delay matching, reference planes, layer changes, meanders, series resistors, protection parts and cables. Use for USB, Ethernet, PCIe, HDMI, MIPI, memory cards, and any clock or edge fast enough to need a controlled line.
---

# High-Speed Routing

## When a line is fast

Compare the line delay with the rise time. When the line is longer than about one sixth of the distance the edge travels in its rise time, treat it as a transmission line. The clock frequency alone does not decide it.

A signal travels about 150 to 170 mm per nanosecond on normal FR-4, faster on outer layers than on inner ones.

## Usual targets

| Interface | Target |
|---|---|
| USB 2.0, USB 3 | 90 ohm pair |
| PCIe | 85 ohm pair |
| Ethernet, HDMI, MIPI, LVDS | 100 ohm pair |
| Memory cards, single clocks | 50 ohm single |
| RAM | The value in the processor design guide |

The guide of the chip wins over this table.

## Widths

1. Choose the factory stack by its name.
2. Calculate each target in the factory calculator, for outer and inner layers.
3. Put the result in net classes and in the DRC rules file.
4. Order the board with that stack selected and impedance control on. A calculated width on another stack is a wrong width.

## Pairs

- Same layer, same length, constant gap. Match inside the pair close to where the difference arises.
- The pair stays together at vias, with a ground via on each side.
- Keep other lines at least three times the dielectric height away.
- A protection part sits in the line: the track passes through its pads and has no side branch.
- KiCad pairs nets that end in `_P` and `_N` or `+` and `-`. Other names need their own rules.

## Matching

- Match in time, not only in millimetres. Add the package length of both chips, the vias, and the layer speed.
- Count pin to pin through every series part and switch.
- Find the longest line first. Bring the others to it.
- A meander is regular and rounded, with a gap of at least three line widths between its legs. Place it near the mismatch, never as a tight comb.
- Write the final numbers down with the limit and its source.

## Reference plane

The return current runs under the line. A gap in the plane sends it around the gap and creates noise. Check every fast line against the plane on the layer next to it. When the reference changes from ground to a supply, place a capacitor beside the crossing.

## Series resistors and cables

- A series resistor sits at the driver.
- When a cable of unknown length follows, keep the option to fit 0 ohm or another value.
- Put ground wires between fast wires in a cable.

## Check

- [ ] Each fast net has a class with the calculated width and gap
- [ ] Skew, length and via count limits written as DRC rules
- [ ] No track of a fast net without a solid reference
- [ ] Table of measured lengths and delays saved with the board
