---
name: project-organization
description: Organize a hardware product in one clean folder. Boards, order files, assembly, schematics, viewer, software, documents and enclosure each have a fixed place. Use when starting a project, when files are scattered in many folders, before a handover, and before old copies are removed.
---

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
