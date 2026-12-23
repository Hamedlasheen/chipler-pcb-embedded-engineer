---
name: jlcpcb-manufacturing
description: Design to JLCPCB limits and prepare the factory files. Tables for 1 to 2, 4, 6, 8 and more layers, 2 oz copper, holes, via in pad, silkscreen, mask, panels, surface finish, KiCad rule templates, Gerber and drill export, file check. Use when a board will be made at JLCPCB.
---

# JLCPCB Manufacturing

Limits read from the official [capabilities page](https://jlcpcb.com/capabilities/pcb-capabilities) on 2026-12-23. Factories change their limits. Read the page again before an order and keep a margin wherever the space allows.

## Copper

| Copper weight | 1 and 2 layers, track / gap | 4 and more layers, track / gap |
|---|---|---|
| 1 oz | 0.10 / 0.10 mm | 0.09 / 0.09 mm |
| 2 oz | 0.16 / 0.16 mm | 0.15 / 0.15 mm |
| 2.5 oz | 0.20 mm | |
| 3.5 oz | 0.25 mm | |
| 4.5 oz | 0.30 mm | |

Inner layers: 0.5, 1 or 2 oz. A comfortable value for a normal board is 0.15 / 0.15 mm.

## Holes and vias

| Item | Limit |
|---|---|
| Smallest via, hole / pad | 0.15 / 0.25 mm |
| Via without a surcharge | 0.30 mm hole, 0.40 to 0.45 mm pad |
| Via hole to via hole | 0.20 mm |
| Pad hole to pad hole | 0.45 mm |
| Via hole to track | 0.20 mm |
| Plated hole to track | 0.28 mm |
| Inner layer: via hole to copper | 0.20 mm |
| Inner layer: plated hole to copper | 0.30 mm |
| Ring of a plated part hole, 2 layers | 0.25 mm advised, 0.18 mm minimum |
| Ring of a plated part hole, 4 and more | 0.20 mm advised, 0.15 mm minimum |
| Unplated hole | 0.50 mm or more |
| Plated slot | 0.50 mm on 2 layers, 0.35 mm on 4 and more |
| Unplated slot | 1.0 mm |
| Half holes at the edge | 0.50 mm or more |
| Hole tolerance | +0.13 / -0.08 mm, press fit ±0.05 mm |

## Pads, mask and text

| Item | Limit |
|---|---|
| BGA pad | 0.25 mm. From 0.20 to 0.25 mm the board needs ENIG |
| BGA pad to track | 0.10 mm, 0.09 mm on 4 and more layers |
| Pad to pad of parts | 0.15 mm |
| Mask bridge | 0.10 mm, 0.13 mm for black and white, 0.20 mm for 2 oz |
| Mask opening to track | 0.09 mm |
| Text height / line | 1.0 / 0.15 mm |
| Pad to text | 0.15 mm |

## Board

| Item | Limit |
|---|---|
| Copper to milled edge | 0.20 mm |
| Copper to V-cut | 0.40 mm |
| Outline tolerance | ±0.2 mm, ±0.1 mm as an option |
| Thickness tolerance | ±10 percent from 1.0 mm, ±0.1 mm below |
| Panel spacing | 2 mm |
| Panel rail | 3 mm, 5 mm for machine assembly |
| V-cut panel | 70 x 70 to 475 x 475 mm |

## Finish and vias

- **HASL** is cheap and robust. Not offered for 6 and more layers or for boards of 0.4 mm and thinner.
- **ENIG** is flat, keeps long, and suits fine BGA and gold contacts.
- **OSP** is flat and cheap. It does not like fingerprints or long storage, so solder soon after delivery. Not offered for flex.
- **Via in pad** needs `Epoxy Filled & Capped`. It is included for 6 and more layers and costs extra below that. Without it the solder flows into the hole.

## What drives the price

Read on the order page on 2026-12-23. The amounts change, the pattern stays.

- A hole below 0.30 mm adds a hole charge and an extra electrical test. On one very small 2-layer board the same order fell from about 55 to about 6 USD when 0.20 mm holes became 0.30 mm.
- `Tented` is offered with 0.30 mm vias on 2 layers. With smaller holes or 4 layers the page moves to `Plugged` or filled vias.
- The page may preselect a faster build time with a charge. Choose the one that shows `$0.00`.

## KiCad rule files

`templates/jlc_2_layer.kicad_dru`, `jlc_4_layer`, `jlc_6_layer`, `jlc_8_layer`, `jlc_2oz_multilayer` and `jlc_flex_2_layer`. Copy one beside the board under the board's own name (`my_board.kicad_dru`) and restart the board editor. They hold the limits. Set your normal, larger values in the net classes.

## Factory files

```bash
python ../kicad-automation/scripts/export_factory.py my_board.kicad_pcb --out factory/
```

It exports all copper layers, both masks, both paste layers, both text layers, the outline and separate plated and unplated drill files, then writes one ZIP. Check before the upload:

- [ ] Number of copper files equals the number of layers
- [ ] Outline is one closed line
- [ ] Drill sizes agree with the smallest hole selected on the order page
- [ ] Every layer looked at in a Gerber viewer
- [ ] Zones were refilled before the export

Then follow `order-guides`.
