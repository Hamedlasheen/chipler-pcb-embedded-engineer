# Lessons

Each row cost real time. They come from finished design work.

| What was tried | What happened | What works |
|---|---|---|
| Six layers for a processor with external RAM | Months of squeezed routing, lines that never fit | Count the escape lines first. Eight layers closed the same circuit |
| Routing everything at once | Early lines blocked the late ones | One circuit at a time, corridors reserved, about four lines per batch |
| Asking the factory after the routing | Hole spacing was rejected and vias had to move | Send a picture of the densest area before routing |
| A rule exception for holes that are too close | Refused by the factory | Move the via |
| Choosing a part by function only | No stock on order day, new footprint needed | Stock, package drawing and second source before the part enters the design |
| Trusting the value text of a part | The order code belonged to a weaker part | Compare value, rating and package with the supplier page, line by line |
| Sharp corners and tight combs for length | Reflections, hard to review | Rounded, regular meanders with wide gaps |
| Matching length on the board only | The chip package added its own difference | Compare delay from chip to chip |
| Crystals placed where space was left | Long lines beside switching parts | Crystals first, near their pins, with ground around them |
| Signals on the power layer | Rails cut into thin necks | The power layer carries power only |
| Buttons for update and recovery on the board | The user would have to open the case | Recovery through the normal cable, test pads for the laboratory |
| Flex pads on one face with a stiffener | Hard to heat, joint not visible | Open copper on both faces, joined by plated holes |
| Small holes on every board | A tiny two-layer board cost ten times more | The smallest hole only where the density needs it |
| Stencil thickness left to the shop | The fine BGA openings would not release paste | Calculate the opening ratio, write the thickness in the order |
| A check that passed after a crashed script | The old file had been checked | Confirm the change in the file, then run the check |
| Two versions of the same rule text | People followed different ones | One complete text, copied everywhere from one source |
| Capacitors on their own schematic page | Nobody could see which pin they serve | Beside the chip, in board order |
