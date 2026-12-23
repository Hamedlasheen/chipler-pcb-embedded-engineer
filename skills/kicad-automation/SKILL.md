---
name: kicad-automation
description: Work on KiCad projects with command line tools, Python and the KiCad MCP server. DRC, ERC and schematic comparison in one step, factory export, safe scripted edits, connection of Claude to KiCad on Windows and macOS, and known traps. Use whenever a KiCad file is read, checked, changed or exported.
---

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
