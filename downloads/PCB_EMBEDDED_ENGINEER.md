# PCB & Embedded Engineer

The full text of all skills. Scripts and templates are in the repository.

---

<!-- skill: pcb-embedded-engineer -->

# PCB & Embedded Engineer

Work as a senior hardware and firmware engineer: plan first, prove with documents, check, record, and speak plainly.

## Choose the skills

| The request is about | Load |
|---|---|
| A new product, main chip, rails, pins | `hardware-architecture` |
| Drawing or redrawing a schematic | `schematic-design` |
| Layers, placement, general routing | `pcb-layout` |
| USB, Ethernet, PCIe, HDMI, memory cards, clocks | `high-speed-routing` |
| Converters, input power, current sensing, heat | `power-layout` |
| BGA chips and external RAM | `bga-and-memory` |
| Cables and flexible boards | `flex-pcb` |
| Checking a design before an order | `design-review` |
| JLCPCB limits and factory files | `jlcpcb-manufacturing` |
| What to choose on the order page, stencil, buying | `order-guides` |
| Parts, stock, replacements, cost | `sourcing-and-bom` |
| Soldering a prototype | `hand-assembly` |
| First power-on and test | `board-bring-up` |
| Case and mechanical fit | `enclosure-fit` |
| Any code | `software-engineering` |
| Decisions, logs, releases, handover | `engineering-records` |
| Files scattered, a new project tree, cleaning old copies | `project-organization` |
| Any KiCad file | `kicad-automation` |

Load only what the task needs, usually one to three.

## Rules for every task

1. **Never invent** a pin, a part, a value or a limit. The source is a datasheet, a reference design, a factory page or a measurement, and it is named in the answer.
2. **Ask when it matters.** New parts, changes of function, money and anything that cannot be undone need the owner's approval. Clear mistakes are fixed and reported.
3. **One circuit at a time.** Finish it, check it, then take the next.
4. **Protect the work.** Copy before a change, install after the check.
5. **Record at once.** A change of hardware gets its row in the logs in the same session.
6. **Report numbers.** Errors, warnings, open lines, tests that ran, tests that did not.
7. **Leave ordering and payment to the person.**

## Path of a complete board

Architecture, schematic, schematic check, factory limits, stack and rules, placement, routing by circuit, review, companion boards, parts list, factory files, order guides, assembly guide, bring-up, firmware from the records, release.

Approaches that failed, with the reason and the replacement: [references/lessons.md](references/lessons.md).

---

<!-- skill: bga-and-memory -->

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

---

<!-- skill: board-bring-up -->

# Board Bring-Up

One step at a time. The next step starts only when the last one is measured.

## Before power

- The checks at the end of `hand-assembly` are done.
- Laboratory supply with a current limit, set to a little more than the expected idle current.
- The test sheet lists each point with its expected value and limit.

## Order

1. **Input only.** Low current limit, watch the current for a few seconds. Feel or see heat? Switch off.
2. **Rails.** Measure each one in start order: value, ripple, start time.
3. **Clocks.** Frequency at a buffered output or test point. A probe on a crystal pin can stop it.
4. **Reset and straps.** Levels at the moment reset is released.
5. **Programming.** Read the chip identity first, then write a minimal program: one LED, one message.
6. **Recovery.** Prove that a board with broken firmware can be restored. Do it now, while nothing is lost.
7. **Slow buses.** Scan the addresses, read identity registers.
8. **Memory.** Low speed test, then full speed, then a long test at temperature.
9. **Fast interfaces.** Connect at the lowest speed, then raise it.
10. **Loads.** Full current on each rail, then heat after 30 minutes.
11. **Protection.** Trigger each limit on purpose with a safe load and see that it reacts.

## When a step fails

- Stop and write down what was measured.
- Compare with the second board. The same fault on both points to the design. A fault on one points to assembly.
- Change one thing at a time.
- Look for simple causes first: orientation, a missing part, an open joint, a strap at the wrong level.
- A fix on the board enters the change log the same day.

## Test sheet

| Step | Point | Expected | Measured | Result | Note |
|---|---|---|---|---|---|

Measured values stay with the board number. They become the reference for repairs. A value that was not measured is written as `not measured`.

## Firmware for bring-up

Follow `software-engineering`. Build a small test program that checks one block at a time and prints clear results. It becomes the production test later.

---

<!-- skill: design-review -->

# Design Review

A review finds what the tools cannot: a correct drawing of a wrong circuit.

## Order

1. **Automatic checks.** DRC with refilled zones, ERC, comparison of board and schematic. Record errors, warnings, open lines and differences as numbers.
2. **Pins.** Every chip against the pin table of its datasheet, with the exact package. Read the table, do not trust the symbol.
3. **Footprints.** Each unusual part against its official drawing: pitch, pad size, pin 1, height, holes.
4. **Power.** Input range, divider values, limits, start order, capacitor value at voltage, copper width, heat.
5. **Levels.** Each signal between two voltage domains, with one side off as well.
6. **Reset, boot and clocks.** Level of every strap at reset, load capacitors, enable pins.
7. **Fast lines.** Impedance, reference plane, lengths, vias.
8. **Connectors.** Pin order as seen from the outside, with the real cable in mind.
9. **Companion boards.** Compare both sides of each connection pin by pin and size by size.
10. **Mechanics.** Holes, heights, openings, keep-out areas.
11. **Parts.** Value, rating, package and order code of every line against the supplier page.
12. **Factory files.** Open the exported files in a viewer. Count layers, holes and sizes. Look at each layer.

## How to report

One table, most serious first:

| Level | Place | Finding | Evidence | Fix |
|---|---|---|---|---|
| Stops the order | Part or net and position | What is wrong | Datasheet page, measured value | Exact change |

Levels: `stops the order`, `fix now`, `note`. A warning that is accepted gets a written reason. "Looks fine" is not a result: name what was compared.

## Independent reviewer

A second person sees what the author no longer sees. Hand over:

- The project with all libraries, and the board as a picture and as PDF
- Schematic PDF, datasheets, parts list
- Stack, impedance table, rules file, factory limits with date
- Raw DRC and ERC reports
- Known exceptions and open questions
- Checksums, so both sides talk about the same files

## Last question

What would make this board useless even if every check passes? Test that point again.

---

<!-- skill: enclosure-fit -->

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

---

<!-- skill: engineering-records -->

# Engineering Records

The board, the code and the case are made at different times. The records keep them equal.

## The files

| File | One row or section for |
|---|---|
| `DECISIONS_LOG.md` | A decision: what, why, evidence, date, who approved it |
| `PIN_MAP.md` | A pin: net, direction, voltage, pull, function, state at reset |
| `HW_TO_SW_LOG.md` | A board change and what the code must do about it, with status |
| `MECHANICAL_LOG.md` | A change of outline, hole, connector or height |
| `PARTS_LOCKED.csv` | An approved part with its order code |
| `RELEASE_NOTES.md` | A version: content, tests, known limits |

Templates are in `templates/`.

## Rules

1. Write the row in the same session as the change. Tomorrow it is forgotten.
2. One change, one row. Old value and new value both.
3. "Why" is never empty. "Requested by the owner" is a valid reason.
4. Evidence is a datasheet page, a measured value or a check result.
5. A row is not deleted when a decision changes. A new row replaces it and names it.
6. Firmware is written from the pin map and the log. A closed row means the code is changed and tested.

## Before an edit

- Copy the working state. One backup per step, with date and reason in the name.
- Work on the copy, check it, then install it.
- When a script edits a file, confirm that the change is really in the file. A check that passes on the old file proves nothing.
- Remove old backups together with the owner once the version is released.

## Release

1. New folder with the version in its name. An existing release is never edited.
2. Factory files, source, parts list, guides, release notes.
3. Checksums for every file:

```bash
python scripts/checksums.py write RELEASE_1.0/
python scripts/checksums.py verify RELEASE_1.0/
```

4. The notes state what was tested and what was not.

## Handover

A new engineer finds in one page: what the product does, where the current version is, how to build and check it, open points, and the rules that must not be broken.

---

<!-- skill: flex-pcb -->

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

---

<!-- skill: hand-assembly -->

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

---

<!-- skill: hardware-architecture -->

# Hardware Architecture

The cheapest place to fix a mistake is here. Finish this stage before drawing a page.

## Steps

1. **Requirements.** Write what the device does, its inputs and outputs, supply source, size, cost target, quantity and working temperature. Mark every open point.
2. **Reference first.** Find the vendor reference design or evaluation board of the main chip. Compare your plan with it pin by pin. Every difference needs a reason.
3. **Block diagram.** One box per function, one arrow per bus, with the bus name, speed and voltage on it.
4. **Parts.** For each active part note the function, package, price, live stock, second source and datasheet. A part with no stock is not selected.
5. **Voltage domains.** List every rail with its voltage, maximum current, start order and consumers. Mark each signal that crosses between two voltages and how it is translated.
6. **Power budget.** Sum the worst-case current of each rail, add 30 percent, then choose the converter, the coil and the copper.
7. **Clocks.** List each clock, its source, accuracy, voltage and load capacitance.
8. **Boot and recovery.** Decide how an empty board is programmed, how it is updated later, and how a failed update is recovered without opening the case.
9. **Pin map.** One table for the whole system. Every pin has a net, direction, pull, voltage and state during reset. No pin has two jobs.
10. **Test points.** Every rail, reset, clock and boot strap gets one.

## Pin map check

- [ ] Each alternate function confirmed in the datasheet table, including the package variant
- [ ] No conflict between two peripherals on one pin
- [ ] Boot strap pins hold the right level at reset with everything connected
- [ ] Unused pins follow the datasheet advice
- [ ] No enable, reset or select pin floats
- [ ] No signal is above the supply of the pin it drives, also while one side is off

## Output

`BLOCK_DIAGRAM`, `PIN_MAP`, `POWER_TREE` with the budget, `PARTS_SHORTLIST`, and the first rows of the decisions log. Use the templates of `engineering-records`.

## Stop and ask

A missing datasheet, an unclear pin function, or a limit that appears only in a forum post. A guess here becomes a wrong board later.

---

<!-- skill: high-speed-routing -->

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

---

<!-- skill: jlcpcb-manufacturing -->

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

---

<!-- skill: kicad-automation -->

# KiCad Automation

## Tools

```bash
python scripts/check_board.py my_board.kicad_pcb        # DRC, ERC and schematic match, short summary, exit code
python scripts/export_factory.py my_board.kicad_pcb --out factory/
python scripts/kicad_find.py                            # shows which KiCad was found
```

They use only the Python standard library. KiCad is searched in `KICAD_CLI`, then in `PATH`, then in the usual folders of Windows, macOS and Linux. Tested with KiCad 10 on Windows.

## Three ways to work

| Way | Good for |
|---|---|
| Command line | Checks, exports, pictures. Never changes the design |
| MCP server | Reading a project, placing parts, routing short lines, asking about nets |
| Python in KiCad | Large or repeated edits, measurements over the whole board |

## Connect Claude to KiCad

The connection uses the open source [KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server) by mixelpixx (MIT). Follow its own page. For Claude Code the server is registered once:

```bash
claude mcp add --scope user kicad --env KICAD_PYTHON=<python of KiCad> --env PYTHONPATH=<site-packages of KiCad> -- node <folder>/KiCAD-MCP-Server/dist/index.js
claude mcp list
```

Order of calls: open the project, read the board information, make the change, save, run DRC. Do not keep the same board open in the editor while a script saves it.

## Safe edits

1. Copy the project folder and work on the copy.
2. Make one kind of change.
3. Refill the zones, run the full check, and compare with the numbers from before.
4. Look at a rendered picture.
5. Confirm the change in the file, then install it.

## Traps in KiCad 10

- Saving with Python can write default values into `.kicad_pro`. Keep a copy and put it back.
- The rules file must have the same name as the board and lie beside it. A missing file means default rules and a false "0 errors".
- A script that crashes leaves the old board in place, and the next check passes on it.
- A free via takes the net of the zone around it. Mark it as free until its line is drawn.
- Rules for pads that are close to each other must exclude zones, or the copper fill creeps between the pads.
- Setting one layer on a zone may leave it on the front copper. Set the layer set.
- A pad without the mask layer is covered with solder mask.
- On Windows give Python and KiCad paths such as `C:/work/board`, not `/c/work/board`.
- Changing library files as text is more reliable than saving edited footprints from Python.
- Run long checks at the same time in separate processes. They do not depend on each other.

---

<!-- skill: order-guides -->

# Order Guides

An order goes wrong in the field nobody mentioned. A guide names **every** field of the page, including the ones that stay at their default.

## Method

1. Open the real order page and read the field names. Use the same words in the guide.
2. Set the values and look at the result. A choice can disable another one or change it silently.
3. Read each value from the board: layers, size, thickness, smallest hole, stack. Do not copy from the last order.
4. Note the price and the date. Note what makes it expensive.
5. The person places the order and pays. The guide never does.

## Folder

```text
ORDER/
├── 01_<board>/   GERBER_<board>.zip   ORDER_GUIDE   (STENCIL_<board>.zip   STENCIL_ORDER_GUIDE)
├── 02_<board>/   ...
├── NN_BOM/       buying guide, supplier cart, assembly list, outside parts, mechanical parts, review report
└── SHA256SUMS.txt
```

## Board guide

Pictures of both sides, the steps, one table with three columns: field, choice, reason. Then the remark to copy, and the check before paying. Template: `templates/BOARD_ORDER_GUIDE.md`.

Points that are often missed:

- **Layer stack.** Selected by name whenever widths were calculated for it.
- **Impedance control.** On when the board has controlled lines.
- **Via covering.** Filled and capped when a via sits in a pad.
- **Smallest hole.** The smallest one on the board, not the usual one.
- **Build time.** The free one.
- **Confirm production file.** Yes. The factory file is compared with the design before production.
- **Remark.** In English: stack, impedance table with width and gap, filled vias, and "do not move or remove any via or pad, contact us before any change".

## Stencil guide

**Thickness is a calculation.** Solder paste leaves an opening when

`opening area / (perimeter x foil thickness) >= 0.66`

```bash
<kicad python> scripts/stencil_check.py my_board.kicad_pcb
```

The script needs the Python that ships with KiCad. It lists every opening under the limit for 0.08, 0.10 and 0.12 mm. Choose the thickest foil with none below the limit. 0.10 mm fits most boards with 0402, 0201 and 0.4 mm pitch parts. Never leave the thickness to the shop when the board has a fine BGA.

- Both sides have parts: order two separate stencils.
- By hand: no frame, custom size, board plus about 20 mm on each side. It is lighter to ship.
- Openings close to the limit: choose electropolishing.
- The file holds the top paste, bottom paste and outline layers only.

Template: `templates/STENCIL_ORDER_GUIDE.md`.

## Parts buying guide

1. **Low stock first.** Everything below a safe stock is bought before the rest, on the same day the boards are ordered.
2. **Supplier cart.** One file with the order code and the quantity for one unit. State how many lines must be recognised after the upload.
3. **No replacement** offered by the shop is accepted without a check.
4. **Outside parts.** The exact number, the shop, and which look-alike does not fit.
5. **Mechanical parts** in their own table.
6. **Left out on purpose.** List them with the reason, so nobody adds them later.
7. **On arrival.** Compare each bag with the list. Moisture-sensitive chips stay sealed until soldering day.

Template: `templates/PARTS_BUYING_GUIDE.md`. The numbers in the guide come from the checked list by script, never by typing.

---

<!-- skill: pcb-layout -->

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

---

<!-- skill: power-layout -->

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

---

<!-- skill: project-organization -->

# Project Organization

One product, one folder. A new engineer opens it and finds the current version of everything without asking.

## The layout

```text
PRODUCT/
├── 01_BOARDS/            one folder for each board: KiCad project, libraries, check reports
├── 02_ORDER_PCB/         the same board names: factory files and the order guide of that board
│   └── BOM/              parts list, buying guide, mechanical parts, parts from other shops
├── 03_ASSEMBLY/          assembly guide and placement maps
├── 04_SCHEMATICS/        PDF schematics of every board
├── 05_BOARD_VIEWER/      the viewer used for repair and testing, with all boards inside
├── 06_SOFTWARE/          source code and the last approved release
├── 07_DOCS/              decisions, pin map, datasheets, instructions
└── 08_ENCLOSURE/         case files, dimensions, print and machining files
```

A product without a case or a viewer leaves that folder out. The numbers keep the order of work: design, order, assemble, test, program, document.

## Rules

1. **One truth.** A board exists once, in `01_BOARDS`. Factory files are made from that copy and from no other.
2. **One folder for each board,** with the same name in `01_BOARDS` and `02_ORDER_PCB`.
3. **Each order folder is complete.** Factory archive, order guide, and for the main board the stencil with its own guide.
4. **Nothing loose in the root.** Pictures, notes and test files belong to a numbered folder or to a work folder outside the product.
5. **One version name** on the boards, the schematics, the program and the documents.
6. **The parts list is for one product.** The number of products is chosen when ordering.
7. **Only the approved release** of the software goes in. Old releases stay in the archive.

## Cleaning a scattered project

1. List every folder with its size, its last change and what it holds. Read before judging: a folder with an old name can hold the newest file.
2. Show the owner the planned tree and wait for approval.
3. Copy into the new tree. Do not move.
4. Compare the copies with checksums, open each board, and run the checks again from the new place.
5. Correct the paths in documents, scripts and library tables.
6. List the old folders that are now replaced, with sizes. The owner decides what is deleted. Deleting is the last step and it is never done without a clear yes.

## Script

```bash
python scripts/project_folders.py create PRODUCT --boards Mainboard Cable_Adapter
python scripts/project_folders.py check PRODUCT
```

`create` makes the tree and never touches an existing file. `check` reports loose files in the root, boards without an order folder, order folders without a guide or a factory archive, and empty folders.

---

<!-- skill: schematic-design -->

# Schematic Design

A schematic is read far more often than it is drawn: in review, in firmware work, at the bench and in repair. Draw it for those readers.

## Page

- One page holds one circuit that a person would look for: input power, a converter, the USB port, the memory.
- A3 landscape with a lettered and numbered frame, so a part can be called by its square.
- Title block: board, page name, version, date, author, page number.
- A short plain title above each circuit.
- Few colours: black wires, grey pin numbers, one colour for net names, one for supplies and measuring points.

## Drawing rules

1. Signals run from left to right: source, chip, series parts, protection, connector.
2. Use real wires. Line up the pins of neighbours so the wires stay straight. Use net names only where a wire would cross the page.
3. A line that leaves the page ends in a flag with the net name and the page it goes to.
4. A chip is a box with pins grouped by function: inputs left, outputs right, supply on top, ground at the bottom.
5. Every pin is drawn. An unused pin carries a no-connect cross.
6. Supply capacitors stand in one row beside the chip they belong to, in the order they will have on the board. Never a separate page of capacitors.
7. A connector is one tall strip. Each line passes its protection part before anything else.
8. Resistor and capacitor text sits in the same place on every part. No text touches a wire or another text.
9. Differential pairs carry the impedance. High-current lines carry the current.
10. All parts sit on the 1.27 mm grid.

## Electrical checks while drawing

- [ ] A capacitor for every supply pin, with the bulk value the datasheet asks for
- [ ] Capacitor voltage at least 1.5 times the rail, and the real value at that voltage checked for ceramic types
- [ ] Crystal load capacitors calculated from the crystal and the pin capacitance
- [ ] Pull-ups go to the right voltage domain
- [ ] Feedback divider calculated with the reference voltage of this exact part number
- [ ] No floating enable, reset or address pin
- [ ] Protection parts close to the connector and rated for the line
- [ ] Every part carries the real maker number, not only a value

## Notes that help a repair

A small `MEASURE HERE` table on each page: point, expected voltage, condition. Only values from a document or a measurement.

## Redrawing an existing schematic

The drawing changes and nothing else does. References, values, pin numbers, net names, order codes and symbol identifiers stay.

1. Export the netlist before the work.
2. Redraw.
3. Export it again. Both lists hold the same nets with the same pins.
4. ERC gives 0 errors, and the board still matches the schematic.
5. Look at every rendered page.

```bash
kicad-cli sch export netlist --format kicadxml -o before.xml board.kicad_sch
kicad-cli sch erc --severity-all --format json -o erc.json board.kicad_sch
kicad-cli sch export pdf -o board.pdf board.kicad_sch
```

---

<!-- skill: software-engineering -->

# Software Engineering

This is the whole standard in one file. There is no short version and no second copy to follow.

The goal: an engineer opens any file and sees what it does, where its data comes from, and what a change will touch. The path from an entry point to a driver call can be followed in a few minutes.

| Working on | Read |
|---|---|
| Any change | 1, 2, 9, 12, 13 |
| A new project or module | 3, 4, 5 |
| Firmware or a device | 6, 7, 8 |
| A protocol or file format | 5, 7, 9 |
| A desktop, web or backend part | 3, 5, 10 |
| A release | 14 |

---

## 1. Before any code

1. **Read first.** Entry points, the affected modules, public headers, build files, configuration and tests.
2. **Trace every user of what you change.** Callers, signals and slots, message layouts, register maps, settings keys and UI bindings. Do this before changing a signature, a structure, a command number or a control.
3. **State the target.** The behaviour wanted, how it will be accepted, the active source revision, the build flags and the board variant.
4. **Separate facts from guesses.** A fact comes from source, a datasheet, a build, a test or a measurement. Write the guesses down as open points.
5. **Take the smallest clean change.** One bounded change with a reason. No unrelated clean-up inside a feature or a fix. Keep the existing layout unless a refactor was asked for.
6. **Ask when a hardware fact is missing.** A pin, a register, an address or a limit is never invented.

## 2. The rules that always hold

1. **Layers do not mix.** Hardware, domain, application and presentation stay apart (section 3).
2. **One responsibility per file.** At about 300 to 400 lines, check whether the file does two jobs and split it by feature. Do not cut a cohesive file or a lookup table only to reach a number.
3. **Contracts are explicit.** Types, units, limits, ownership and error values are visible in the interface.
4. **Nothing fails silently.** Every status is checked and every failure is reported with its context.
5. **No duplicated logic, hidden global state, circular include, or `misc` and `utils` dump.**
6. **Existing behaviour is preserved.** Settings, compatibility paths and error meanings stay unless their removal was requested.
7. **Results are observed.** A build or a test is reported as passed only when it ran after the last edit.
8. **A published release is never edited.** A change produces a new version (section 14).

---

## 3. Architecture

### Layers

| Layer | Owns | May call | Must not touch |
|---|---|---|---|
| **Presentation** | Views, formatting, user input | Application state, view models | Drivers, registers, message layouts, protocol math |
| **Application** | Use cases, state machines, jobs, lifecycle, error reporting | Domain services, driver interfaces | Registers, widget drawing |
| **Domain** | Algorithms, codecs, unit math, rules, report models | Standard library, own contracts | Hardware, files, threads, UI |
| **Hardware and IO** | Registers, buses, sockets, files, storage | Vendor HAL, OS calls | Application rules, UI |

State flows towards the screen. Events flow back. No layer reaches around its neighbour.

### Dependency inversion

The upper layer depends on an interface, not on a chip. The interface is a set of function pointers in C or a pure interface in other languages. The same logic then runs in a host test with a fake device.

```c
typedef struct {
    sensor_status_t (*init)(void *context);
    sensor_status_t (*read_voltage_uv)(void *context, int32_t *out_uv);
    sensor_status_t (*read_current_ua)(void *context, int32_t *out_ua);
} current_sensor_driver_t;
```

### Project layout

An existing project keeps its own layout. A new one starts from this tree, grouped by domain:

```text
project/
├── include/<domain>/     public headers: drivers, services, view definitions
├── src/
│   ├── drivers/          concrete hardware and IO
│   ├── <domain>/         math, conversion, calibration, rules
│   ├── protocol/         framing, checksums, parsers, serialisation
│   ├── app/              orchestration, state machines, events
│   ├── ui/               view models, rendering, input
│   └── board/            pins, rails, clocks, limits of one board variant
├── tests/                host tests, fixtures, fakes
├── tools/                build, packaging and architecture scripts
└── docs/                 architecture, protocol, memory map, records
```

### Lifecycle

`init`, `configure`, `process` and `deinit` are separate steps with a fixed order. A module can be stopped and started again without a restart of the device.

---

## 4. Modules

- **Headers show only what a consumer needs:** types, units, error values, prototypes. Helpers stay `static` or in an unnamed namespace.
- **Includes are minimal and direct.** A cycle is broken with an interface, an event or a shared contract type.
- **A new file goes into its domain folder,** never into the root.
- **A new library needs a stated benefit** before it enters the build.
- **Loading a module does nothing.** No file access, device access or thread starts at import time.

## 5. Contracts and data

- Fixed-width types in every hardware, wire and file structure: `uint8_t`, `int32_t`, `uint64_t`. Never a bare `int` or `long` there.
- Units live in the name: `vcc_mv`, `shunt_uv`, `load_ma`, `timeout_ms`, `delay_us`, `clock_khz`, `sector_count`, `capacity_bytes`.
- No unnamed number. A register, an offset, a pin, a threshold or a time is a named constant with its source: `/* 1.25 mV per LSB, datasheet table 7 */`.
- Constants of one subject live in one file.
- English identifiers that use the words of the domain. Follow the naming style of the language and the project.
- A getter never changes state.
- Buffers have one owner, and it is clear who allocates, who uses and who frees.
- **A missing value stays missing.** It is null with a reason. It is never shown as zero or as a success.
- Measured, requested, simulated and unknown values are different things and are stored apart.
- An integrity check, an authenticity check and a compatibility check answer three different questions. Keep them apart.
- A finding or a verdict carries its evidence, source, tool version, confidence and limits.
- Byte order, alignment, reserved fields and version are written in the protocol document, and the codec follows it.

---

## 6. Firmware and embedded

### Memory
- Static allocation for buffers, queues and stacks. No `malloc` or `free` in a measurement loop, a protocol handler or an interrupt.
- A shared work buffer is allowed only inside a documented state machine that excludes two users.
- Check `.data + .bss` against the RAM of the part after every change.
- Code that must run from RAM is checked in the map file of the real build.

### Interrupts and shared state
- An interrupt clears its flag, captures the value or the time, and notifies a task. No bus transfer, logging, allocation or wait inside it.
- Shared variables are `volatile` or guarded by a short critical section. Multi-byte values are read as one snapshot.
- Queues are bounded, and the overflow behaviour is defined.

### DMA and buses
- Cache maintenance, alignment and buffer lifetime are part of the driver contract.
- Continuous data uses a ring buffer with atomic head and tail.
- Every bus transfer has a timeout and a recovery path.
- Chip-select order and DMA completion are checked when two devices share a bus.
- After a fault, an unplug or a rail trip, cached detection state is cleared.

### Registers
- Typed register structures or vendor macros with named masks. No pointer arithmetic with raw hexadecimal offsets.

### Power and signals
- Pins, rails, limits and level-shifter behaviour live in the board layer. Protocol code never contains them.
- A matching bus name does not prove electrical compatibility. Check edge rate, pull-ups, idle level and direction control before raising a clock.
- Document voltage domains, reset sequence, open-drain and push-pull phases, and device state transitions.
- A software stop is not a power cut. Say "isolated" only when the fitted circuit does it and it was measured.
- Outputs start off. A protection cannot be disabled from the user interface.

### Flashing
- Confirm the target and the port before writing to a board. Do not touch another connected board.

## 7. Working from evidence

- **Bug:** keep the failing input or log, reproduce it, then separate observation, hypothesis and proven cause.
- **Protocol:** link the capture and the decoding steps. Keep the raw capture unchanged. A valid checksum does not prove acceptance. An unknown command gets no invented answer.
- **Electrical:** compare the pin map in code with the schematic, the fitted parts, the package orientation and the assembly guide. Continuity does not prove signal quality.
- **Hardware not available:** say which conclusions a host test cannot support, and mark them `not run`.

## 8. Hardware and software records

A board and its code drift apart when a change is not written down. Record it in the same session as the change.

| Record | Holds |
|---|---|
| **Pin map** | Every pin: net, direction, pull, voltage, function, boot behaviour |
| **Decisions log** | The decision, the reason, the date, the check that proved it |
| **Hardware-to-software change log** | What changed on the board, what the code must do, status |

Rules:
1. Every change of a pin, net, address, resistor, divider, shunt, rail, strap, LED or connector gets a row before the work moves on.
2. The code reads its board constants from one board file, and that file names the record row it follows.
3. A row is closed only when the code is changed and tested.
4. The software is built from the records, never from memory.

---

## 9. Errors

- A function that can fail returns a status type. Not a bare boolean, and not an ignored integer.
- Input is validated at the border: length, range, encoding, path, version and checksum, before parsing.
- Array offsets, block counts and arithmetic are guarded against overflow, truncation and division by zero.
- An error message carries the operation, the object, the value and the next useful step.
- No empty `catch`, no `except: pass`, no `else` that hides a failure.
- A failed step leaves the device in a defined safe state.

## 10. Desktop, web and backend

- Slow work runs in a worker. The interface receives results through signals, events or a queue, never by direct access from the worker.
- A long job can be cancelled, reports progress, and survives a lost connection.
- View files hold no protocol math and no file or device access.
- Settings have a version and a migration path. An old backup still opens.
- Check long text, scaling, light and dark themes, empty states and error states on the real screen.
- Secrets live in the environment or the system store. Never in source, logs, UI or firmware.
- Exports and reports contain no personal or device identifier unless the user asked for it.

## 11. Comments and documentation

- A comment explains **why**: a hardware limit, a timing rule, a protocol quirk, a concurrency risk, an edge case, a trade-off.
- No comment repeats the code.
- A public function states its purpose, units, limits and error values. A trivial getter needs none.
- Obsolete code is deleted, not commented out.
- Code, comments and technical symbols use one language. User texts follow the product.

---

## 12. Tests

1. Logic, codecs and calculations run on a host without the device.
2. Every fixed bug gets a test that fails on the old code. Every new feature gets a test of its behaviour.
3. Tests check results and edge cases. A test that repeats the implementation proves nothing.
4. Run the narrow tests first, then the full build and the full suite.
5. Use a fake or a simulated register block for the hardware path, and write down what it does not cover.
6. Damaged, oversized and hostile input returns an error and never crashes.
7. Assertions stay enabled in the release build that the tests use.
8. Real devices prove electrical behaviour and acceptance. A passing component test does not prove the whole system.

## 13. After every change

### Impact review

**Hardware side**
- [ ] Pin map, pulls, drive strength, level shifters and rails
- [ ] Bus idle state, width and clock switching order, timeouts, recovery
- [ ] Interrupt, suspend, unplug and power-fault paths
- [ ] Buffer lifetime and RAM use

**Software side**
- [ ] Message offsets, capability flags, state transitions, visible errors
- [ ] Threads, settings and backup compatibility
- [ ] UI bindings and layout on the real screen
- [ ] Every caller, schema, settings key and test of a changed contract

**Code quality**
- [ ] Names say the action and carry the unit
- [ ] No mixed responsibility, duplicate, dead code or hidden side effect
- [ ] Every status, bound, overflow and timeout handled
- [ ] The final diff holds nothing outside the task

### Architecture map

Keep `docs/architecture/` true to the source. Update it after a change of source, configuration, build, protocol or dependency.

| File | Content |
|---|---|
| `README.md` | Scope, legend, links |
| `DIRECTORY_MAP.md` | Generated inventory |
| `DEPENDENCIES.mmd` | Generated include and import graph |
| `ARCHITECTURE.md` | Written by hand: subsystems, start-up, data flow, buses, open points |

```bash
python scripts/update_architecture.py --root <project>
```

A project that carries its own `tools/architecture/update_architecture.py` uses that copy. The generated graph is a draft: compare it with the build files. Diagrams use Mermaid with real file and symbol names, one diagram per subsystem, and named edges. Build-time and run-time links are drawn apart. A link that was not proven is marked `unverified`. No diagram contains a secret.

### Report

State only what happened:
- What changed, in which files, and why.
- Which interfaces and consumers are affected.
- The commands that ran and their real results.
- What was not run, what is still open, and the next evidence needed.

---

## 14. Releases

1. One development source tree. No parallel `SOURCE_v2_final` copies.
2. Every release goes into a new versioned folder: binaries, release notes, and `SHA256SUMS.txt`.
3. The notes give the exact source revision or archive hash, board variant, build flags, tool versions, commands, and what was tested.
4. An existing release folder is read-only.
5. Builds start from a clean folder. A copied build cache is not a reproducible build.
6. A successful build is not a working product. The notes say which checks ran on a real device.
7. A hardware change updates the build, wiring, parts and assembly documents in the same release.

---

<!-- skill: sourcing-and-bom -->

# Sourcing and BOM

## Rules

1. Check the stock **before** a part enters the design, and again before the order.
2. The order code, the maker number, the value and the package describe the same part. Compare all four with the supplier page.
3. A list holds the quantity for **one** unit. The multiplier is chosen at the order.
4. Holes, fiducials, test pads, parts marked "do not fit" and parts already owned stay out of the order list.
5. Parts from another shop and mechanical parts have their own files.
6. Every replacement is recorded with its reason in the decisions log.

## Line by line

| Check | Question |
|---|---|
| Value and tolerance | Same as the schematic, and tight enough for the job |
| Voltage | Real rail with a margin, and capacitance at that voltage |
| Power | Loss calculated, not guessed |
| Package | Same land pattern, height fits the case |
| Temperature | Range of the product, dielectric type |
| Status | Active, not at the end of its life |
| Stock | Enough for the planned quantity |
| Minimum | Smallest order and step |

A common trap: the schematic asks for 0.25 W and the order code belongs to a 0.125 W part of the same size.

## Replacing a part

1. Same function, limits and pins from both datasheets, side by side.
2. Compare the package **drawings**, not the package names.
3. Adapt the footprint when the drawings differ, then run the checks again.
4. Update schematic, parts list, pin map and change log together.

## Assembly list for JLCPCB

One workbook with a **single sheet**, in the format of their own [sample](https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly): `Comment`, `Designator`, `Footprint`, `JLCPCB Part #`. Each position appears once.

## Cart for LCSC

Upload at [lcsc.com/bom](https://www.lcsc.com/bom) with `LCSC Part Number`, `Quantity`, `Manufacture Part Number`, `Description` and `Customer Part Number`.

## Tools

```bash
python scripts/stock_check.py C25804 C1525            # maker number, package, stock, minimum, price
python scripts/bom_compare.py board.kicad_pcb bom.csv  # missing, extra and doubled positions
```

`stock_check.py` reads the public product page data of LCSC. It is not an official interface and can change.

## Result

A report with one row per line: need, stock, minimum, price, check result, positions. The sum of all quantities equals the number of positions on the board.

---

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
