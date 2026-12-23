![CHIPLER PCB & Embedded Engineer](assets/banner.png)

Specialist skills that turn Claude into a senior PCB and embedded systems engineer. They cover board design from 2 to 8 layers and flex, high-speed and power layout, manufacturing at JLCPCB, firmware, and the desktop software that talks to the device.

The rules come from our own design work on complex boards. Each one is here because it solved a problem, prevented one, or was confirmed by a datasheet or by the factory.

![From schematic to release](assets/demo.gif)

The video follows one board from the first plan to its software, and names the skill at work in each step. A [full quality version](assets/demo.mp4) is in the repository. The board is a complex 8-layer design from our own work, shown without part names. The schematic, the tables, the log and the code are simplified examples.

## What you gain

- **A plan before the first line is drawn.** Layer stack, placement and routing order are decided early, where a mistake is still cheap.
- **Answers with evidence.** Pins, values and limits come from the datasheet or the factory page, with the source stated.
- **Boards a factory accepts.** The limits for each layer count are built in, and the files are checked before they are sent.
- **Parts you can buy.** Every line of the parts list is checked for stock, rating and package.
- **Firmware that matches the board.** Each hardware change is recorded with its effect on the code.

## Skills

| Skill | What it covers |
|---|---|
| **PCB design** | |
| `hardware-architecture` | Block diagram, part selection, power budget, pin map without conflicts |
| `schematic-design` | Page structure, signal flow, naming, decoupling, title block, measurement notes |
| `pcb-layout` | Layer stacks from 2 to 8, placement, ground, crystals, routing order |
| `high-speed-routing` | Impedance, differential pairs, length matching, reference planes, return paths |
| `power-layout` | Converter loops, copper width, current sensing, thermal vias, power islands |
| `bga-and-memory` | Fan-out by ball pitch, via in pad, RAM groups, decoupling under the chip |
| `flex-pcb` | Copper, bend area, stiffener, soldering pads on both sides |
| `design-review` | Line by line audit, DRC, ERC, schematic match, independent review package |
| **Manufacturing** | |
| `jlcpcb-manufacturing` | Limits for every layer count, KiCad rule files, factory files, what drives the price |
| `order-guides` | Every field of the order page for each board, stencil thickness by calculation, parts buying guide |
| `sourcing-and-bom` | Live stock, equivalent parts, rating checks, one clean parts list per board |
| `hand-assembly` | Assembly guide with placement maps, stencil and paste, soldering order, BGA, flex cables |
| `board-bring-up` | First power-on in safe steps, rails, clocks, programming, recovery, test sheet |
| `enclosure-fit` | Board to case coordinates, connector openings, heights, tolerances |
| **Software** | |
| `software-engineering` | The complete standard in one file: layered architecture, project layout, contracts and units, firmware, interrupts and DMA, protocols, desktop applications, errors, tests, change impact, releases |
| **Engineering process** | |
| `engineering-records` | Decision log, hardware to software log, mechanical log, backups, versioned releases |
| `project-organization` | One folder for the whole product, a fixed place for every file, safe cleaning of old copies |
| `kicad-automation` | Command line checks, Python scripts, MCP connection, known pitfalls |

A main skill, `pcb-embedded-engineer`, reads the request and loads only the parts that apply.

## How the skills work together

![Workflow](assets/flow.png)

The records connect the two halves. When a pin, a part or a voltage changes on the board, the change is logged with its reason and its effect on the code. Firmware is then written from the log and the pin map, so hardware and software stay in step.

## Installation

One installation adds all 18 skills, on Windows and on macOS.

**The quick way.** Paste this into Claude Code:

```
Install the skills from https://github.com/Hamedlasheen/chipler-pcb-embedded-engineer
and connect Claude to KiCad. Follow INSTALL.md in the repository.
```

Claude reads the steps, asks before it installs anything, and checks the result. Start a new session when it finishes, and begin with your board. KiCad must already be on the computer.

The same steps by hand:

**Claude Code, both systems.** Run these two commands in a session:

```
/plugin marketplace add Hamedlasheen/chipler-pcb-embedded-engineer
/plugin install pcb-embedded-engineer@chipler
```

**Claude app and claude.ai, both systems.** Download [pcb-embedded-engineer.zip](downloads/pcb-embedded-engineer.zip) and upload it from the Skills page. The archive holds the same complete content in one skill.

**Manual copy.** Download the repository, open a terminal inside its folder, and run the lines for your system.

Windows (PowerShell):

```
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item skills\* "$HOME\.claude\skills" -Recurse -Force
```

macOS (Terminal):

```
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

**Single file.** [PCB_EMBEDDED_ENGINEER.md](downloads/PCB_EMBEDDED_ENGINEER.md) holds the full text of all skills in one document. Add it to a project when skills are not available. It is built from the same source, so nothing is shortened.

## Connect Claude to KiCad

With this link Claude opens your KiCad project, reads the board and the schematic, runs DRC and ERC, and exports the factory files. It uses the open source [KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server) by mixelpixx (MIT). It is a separate project and is installed from its own page. KiCad 9 or later, Node.js, Git and Python are needed. Its authors list Windows as fully supported and macOS as experimental.

Windows (PowerShell):

```
git clone --branch stable https://github.com/mixelpixx/KiCAD-MCP-Server.git
cd KiCAD-MCP-Server
.\setup-windows.ps1
```

macOS (Terminal):

```
git clone --branch stable https://github.com/mixelpixx/KiCAD-MCP-Server.git
cd KiCAD-MCP-Server
KICAD_PY=/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework
$KICAD_PY/Versions/Current/bin/python3 -m venv venv --system-site-packages
source venv/bin/activate
npm install
pip install -r requirements.txt
npm run build
./setup-macos.sh --apply
```

Restart Claude, then ask it to open your board. The `kicad-automation` skill explains the Claude Code setup, the order of the calls, the checks after every change, and the mistakes to avoid.

**Requirements for the scripts.** Python 3.9 or later and KiCad. The scripts find KiCad on both systems, and a different location can be set with the `KICAD_CLI` variable. The skills work without them. The scripts were tested on Windows 11 with KiCad 10. The macOS paths follow the KiCad documentation and have not been tested on a Mac yet.

## Usage

Describe the task in plain language. For example:

- Plan the layer stack and placement for a 4-layer board with USB-C and a 3.3 V buck converter.
- Review this KiCad project before manufacturing and list every issue with its location.
- Build the parts list for one board and verify the stock and rating of every line.
- Write the driver configuration from the pin map and the change log.

Each answer states its source, the checks that were run and their results.

## Manufacturing rules by layer count

JLCPCB, 1 oz copper, taken from the official [capabilities page](https://jlcpcb.com/capabilities/pcb-capabilities) on 2026-12-23.

| | 2 layers | 4 layers | 6 layers | 8 layers |
|---|---|---|---|---|
| Typical use | Simple boards | MCU, USB, one converter | Dense boards, small BGA | Processor with RAM |
| Recommended stack | S, G | S, G, P, S | S, G, S, P, G, S | S, G, S, P, G, S, G, S |
| Minimum trace and gap | 0.10 / 0.10 mm | 0.09 / 0.09 mm | 0.09 / 0.09 mm | 0.09 / 0.09 mm |
| Minimum via, hole and pad | 0.15 / 0.25 mm | 0.15 / 0.25 mm | 0.15 / 0.25 mm | 0.15 / 0.25 mm |
| Via hole spacing | 0.20 mm | 0.20 mm | 0.20 mm | 0.20 mm |
| Filled via in pad | Optional | Optional | Standard | Standard |
| Copper to routed edge | 0.20 mm | 0.20 mm | 0.20 mm | 0.20 mm |
| Surface finish | HASL, ENIG, OSP | HASL, ENIG, OSP | ENIG, OSP | ENIG, OSP |

S is signal, G is ground, P is power. These are limits, and the skills keep a margin above them. KiCad rule files are included for every layer count, with separate files for flex and 2 oz copper.

## Repository

```
INSTALL.md             installation steps written for Claude to follow
skills/                18 specialist skills and the main router
  <skill>/scripts      checks for the board, stencil, stock, parts list, folders
  <skill>/templates    KiCad rule files, order guides, assembly guide, engineering records
examples/              a board change followed from the records into tested code
assets/                pictures and video
downloads/             the package as one ZIP and as one text file
tools/                 builds the download files from the skills
```

Approaches that failed, the reason, and what replaced them are collected in [lessons.md](skills/pcb-embedded-engineer/references/lessons.md).

## Scope and limits

The skills support engineering judgment and do not replace it. Verify critical values in the datasheet, confirm factory limits before ordering, and test a prototype before production. The board shown above has passed its design checks, and its prototype is the next step.

## Contributing

Corrections and field experience are welcome. Open an issue with the board type, what happened, and the evidence.

## About me

**I'm Hamed Lasheen, a Computer Science Engineer and the engineer behind [CHIPLER](https://chipler.net/). I design electronic products from the first idea to the finished device on the bench.**

I carry a product through every stage myself: I draw the circuit, route the board, write the firmware, build the PC program, and test the result.

| | What I do |
|---|---|
| **Hardware** | Product architecture, schematics and PCB design, up to 8 layers, with BGA processors, external memory and high-speed lines |
| **Firmware** | Embedded firmware for the boards I design: drivers, power control, protocols, displays and safe updates |
| **Software** | Desktop programs that control the hardware, test it and report what it sees |
| **Reverse engineering** | Reading unknown boards, chips and protocols, from the signal up to the code |
| **Product** | Enclosure, parts list, factory files, assembly and testing |

**What I have built**

- **[CHIPLER Vitals Pro](https://chipler.net/)**: five bench instruments in one device. Power monitor, auto-range multimeter, iPhone battery emulator, charging tester and board scanner.
- **[Free firmware and build guides](https://chipler.net/)** from the CHIPLER bench, open to everyone.
- **This package**: the method I use on my own boards, written down so that others can use it.

I also work on phone boards at component level. That bench taught me what really fails, what is hard to measure, and what an engineer needs from a tool. I design with that in mind.

> **ENGINEER THE UNSEEN.**

- Website: [chipler.net](https://chipler.net/)
- Facebook: [CHIPLER](https://www.facebook.com/Chipler.eg)

## License

MIT. Developed by Hamed Lasheen, [CHIPLER](https://chipler.net/).
