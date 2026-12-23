---
name: pcb-embedded-engineer
description: Main entry for complete electronics work, from idea to a tested product. Reads the request and picks the right specialist skills for architecture, schematic, layout, manufacturing, ordering, assembly, firmware and records. Use when a request covers more than one of these areas or when it is not clear where to start.
---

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
