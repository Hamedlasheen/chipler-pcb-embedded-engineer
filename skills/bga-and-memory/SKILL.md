---
name: bga-and-memory
description: Fan out BGA chips and route external RAM. Via size by ball pitch, via in pad, how many layers the escape needs, decoupling under the chip, byte groups, delay matching including the package, checks before the order. Use for processors, FPGA, RAM and flash in BGA packages.
---

# BGA and Memory

## Fan-out by ball pitch

| Pitch | Usual method |
|---|---|
| 1.0 and 0.8 mm | Via between four pads, 0.2 to 0.3 mm hole |
| 0.65 mm | Small via between pads, or via in pad |
| 0.6 to 0.5 mm | Via in pad, filled and capped, 0.15 to 0.2 mm hole, 0.09 mm lines |
| 0.4 mm | Via in pad with a dense stack, often HDI |

Confirm the hole size, the spacing between holes and the filling with the factory **before** routing. Send a picture of the densest area. The first answer is often only the general rule, so ask about that exact place.

## Plan the escape

1. Draw the ball map with colours: ground, supplies, groups, unused.
2. The first two rows leave on the top layer. Each deeper row needs a via and an inner layer.
3. Count the lines per layer in the narrowest channel. This gives the number of layers.
4. Decide which group uses which layer. Keep a byte with its strobe on one layer.
5. Swap bits inside a byte only where the processor guide allows it, and record it in the pin map.

## Capacitors under the chip

- Small sizes on the bottom side, straight below the supply balls.
- Each capacitor has its own supply via. Two neighbours may share a ground via.
- The bulk capacitors stand around the chip.
- Copy count and values from the reference design, then compare rail by rail.

## RAM

- Impedance, group limits and order from the processor guide. The RAM datasheet gives the pins, not the layout limits.
- Match data to its strobe, and command and address to the clock. Compare delay in picoseconds, including the package delay of the processor when the vendor publishes it.
- Clock and strobe are pairs with a very small difference inside the pair.
- Every line has a full reference plane from ball to ball.
- Calibration resistor: exact value and tolerance, close to its ball.
- Write a table: line, layer, length, delay, limit, result.

## Check

- [ ] Every ball compared with the official ball map of the exact part number
- [ ] No via touches the neighbour pad, and hole spacing is within the factory limit
- [ ] Solder mask between pads is at least the factory minimum
- [ ] All supply balls connected with short copper
- [ ] Order note asks for filled and capped vias and forbids moving them
