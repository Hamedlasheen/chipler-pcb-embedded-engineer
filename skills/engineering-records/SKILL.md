---
name: engineering-records
description: Keep a hardware and firmware project traceable. Decisions log, pin map, hardware-to-software log, mechanical log, parts changes, backups before edits, versioned releases with checksums, and handover to another engineer. Use when something is decided or changed, and when a version is released.
---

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
