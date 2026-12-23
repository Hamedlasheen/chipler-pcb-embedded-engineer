---
name: power-layout
description: Lay out converters and power distribution. Hot loops, switch node, feedback, copper width and vias for current, current sensing, thermal vias, power layer islands, capacitors at real voltage, connector supply capacitors. Use for buck, boost, LDO, PMIC, power input and load switching.
---

# Power Layout

## Converter

The input capacitor, the switches and their ground form the hot loop. Its area decides most of the noise.

1. Place the input capacitor first, against the supply and ground pins, on the same side as the chip.
2. Keep the switch node short and only as wide as the current needs. It is an antenna.
3. Coil next to the switch pin. No signal below it on the next layer.
4. The output capacitor returns to the same ground area as the input capacitor.
5. The feedback line starts at the last output capacitor and stays away from coil and switch node. The divider sits at the feedback pin.
6. The quiet ground of the chip joins the power ground at one place, as the datasheet drawing shows.
7. Follow the layout drawing of the datasheet. Copy its proportions before improving them.

## Capacitors

A ceramic capacitor loses value with DC voltage. A 22 uF part in a small case can keep less than half at its rated voltage. Read the curve of the exact part and count with that value. Use at least 1.5 times the rail voltage as rating.

## Current and copper

Calculate the width from current, copper weight, layer and allowed temperature rise with the IPC-2152 method or the calculator in KiCad. Inner layers cool less. Give each via a current budget and use several in parallel. Look for the narrowest place of the path: a pad neck, a row of via holes, a connector pin.

## Power layer

- One island per rail, wide at the source and at the load.
- No signals on this layer.
- No fast signal on the next layer crosses a gap between islands.
- Check the resistance of the path when a rail has a tight tolerance.

## Current sensing

Two separate thin lines from the inner edges of the shunt to the amplifier, side by side, with nothing else connected. The power path never shares them.

## Heat

- Thermal vias inside the exposed pad: 0.2 to 0.3 mm holes, filled when they are in a soldered pad.
- Connect them to the ground layers with full copper.
- Calculate the junction temperature with the real loss, then confirm with a measurement.

## Protection and supply of a connector

- Order on the input: connector, transient suppressor, fuse or limiter, bulk capacitor.
- A connector that powers an outside device has its own small and bulk capacitor on each supply pin.
- Check the hot-plug surge. A long cable and a ceramic capacitor can double the input voltage for a moment.

## Check

- [ ] Hot loop closed on one layer
- [ ] Feedback point after the last capacitor
- [ ] Real capacitance at voltage noted
- [ ] Narrowest copper and via count calculated for the maximum current
- [ ] Start order and discharge measured on the first board
