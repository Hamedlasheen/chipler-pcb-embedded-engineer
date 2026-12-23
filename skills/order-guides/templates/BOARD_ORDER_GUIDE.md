# Order guide: <board name>

Pictures: top and bottom of the board.
Prices and fields read on <date>.

1. Open the order page and upload `GERBER_<board>.zip`. Do not unpack it.
2. Wait for the preview. It must look like the pictures above.
3. Choose exactly what the table says.

| Field | Choose | Reason |
|---|---|---|
| Base Material | FR-4 / Flex | |
| Layers | | Count in the design |
| Dimensions | | Filled in by the page. Compare |
| PCB Qty | | |
| Product Type | Industrial/Consumer electronics | |
| Different Design | 1 | One board in the file |
| Delivery Format | Single PCB | |
| PCB Thickness | | Connector and stack need this value |
| PCB Color | | Mask limits differ for black and white |
| Silkscreen | | |
| Material Type | | |
| Surface Finish | | |
| Outer Copper Weight | | |
| Inner Copper Weight | | |
| Specify Stackup | Yes, <stack name> | Widths were calculated for it |
| Impedance control | | On with controlled lines |
| Via Covering | | Filled and capped with a via in a pad |
| Min via hole size/diameter | | Smallest one on the board |
| Board Outline Tolerance | | |
| Confirm Production file | Yes | You see the factory file before production |
| Mark on PCB | | Position of the order number |
| Electrical Test | | |
| Gold Fingers | No | |
| Castellated Holes | No | |
| Edge Plating | No | |
| PCB Build Time | The one with $0.00 | A faster one may be preselected |
| PCB Assembly | Off | On only when the factory places the parts |

## Remark to copy

```text
Stackup: <name>. Impedance: <ohm> <single or pair>, layer <n>, width <mm>, gap <mm>, reference <layers>.
Vias in pads must be epoxy filled and capped.
Do not move, resize or remove any via or pad. Contact us before any change.
```

## Before you pay

- [ ] Layers, size and thickness agree with the table
- [ ] No option turned on that is not in the table
- [ ] Price is close to <price> on <date>. A large difference means that a field is wrong

## When the production file arrives

- [ ] Number of layers, hole count and outline are unchanged
- [ ] No via or pad was moved
