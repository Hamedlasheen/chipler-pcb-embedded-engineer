---
name: flex-pcb
description: Design flexible PCB cables and tails. Layers, copper, bend area, stiffener, coverlay, hatched ground, soldering pads on both faces, factory limits and order choices. Use for FPC cables, solder-on tails and rigid boards joined by a flex.
---

# Flex PCB

## First decisions

- **How it is joined.** A connector tail needs an exact thickness and a stiffener. A hand-soldered tail needs open copper and no stiffener at the pads.
- **How it bends.** Once during assembly, or many times in use. Repeated bending needs thin copper, one layer in the bend and a large radius.
- **Length.** As short as the case allows. Each extra centimetre costs signal quality.

## Layout

- Lines cross the bend at a right angle. No via, pad or change of width in the bend area.
- Curved lines and rounded inner corners, at least 0.5 mm radius. A sharp inner corner tears.
- On two layers, shift the lines so they do not lie on top of each other in the bend.
- Ground as a hatch instead of full copper. It stays flexible.
- Pads get a teardrop where the line starts.
- Fast pairs keep ground lines on both sides.

## Pads for hand soldering

- Bare copper on **both** faces, joined by plated holes, so heat passes through and the joint can be seen.
- Holes staggered between neighbours to keep the distance.
- Outer ground pads longer than the signal pads. They hold the cable while the first pins are soldered.
- Coverlay opening over the pads on both faces, and no stiffener behind them.
- Clear marks for side A, pin 1 and the end that goes to the device.

## JLCPCB limits used here (read 2026-12-23)

| Item | Value |
|---|---|
| Hole without extra cost | 0.15 mm |
| Ring around a hole | 0.10 mm or more |
| Ring to track | 0.10 mm or more |
| Open pad to track | 0.15 mm or more |
| Surface | ENIG |
| Two-layer thickness | 0.11, 0.12 or 0.20 mm |

The copper weight and the coverlay on the order page change with the thickness. Check them after each choice. Pages: [flex capabilities](https://jlcpcb.com/capabilities/flex-pcb-capabilities), [extra charges](https://jlcpcb.com/help/article/fpc-extra-charges).

## Check

- [ ] Pin order on both ends compared with both boards, pin by pin, with the cable folded as in use
- [ ] Pads of cable and board have the same pitch, and the cable pads fit inside the board pads
- [ ] No rigid part inside the bend
- [ ] Order note repeats: open copper on both faces at the ends, no stiffener there
