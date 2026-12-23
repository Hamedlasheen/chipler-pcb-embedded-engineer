"""Compare a parts list with the board: missing, extra and doubled positions, and wrong quantities.

Usage: python bom_compare.py board.kicad_pcb list.csv [--ignore "H*,FID*,TP*"]
The list needs a column with positions (Designator or Reference), separated by commas or spaces.
A quantity column (Quantity or Qty) is compared with the number of positions when it exists.
"""
import argparse
import collections
import csv
import fnmatch
import re
import sys
from pathlib import Path

POSITION_COLUMNS = ("designator", "reference", "references", "customer part number")
QUANTITY_COLUMNS = ("quantity", "qty")
FOOTPRINT = re.compile(r'^\s*\(footprint "', re.M)
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|[()]')


def block_end(text, start):
    """End of the bracket that opens at start. Brackets inside quoted text are skipped."""
    depth = 0
    for token in TOKEN.finditer(text, start):
        depth += {"(": 1, ")": -1}.get(token.group(), 0)
        if depth == 0:
            return token.end()
    raise ValueError("the board file ends inside a footprint")


def board_positions(path):
    """Return {reference: reason it is not ordered, or None}. The file is read as text, KiCad is not needed."""
    text = Path(path).read_text(encoding="utf-8")
    found = {}
    for match in FOOTPRINT.finditer(text):
        block = text[match.start():block_end(text, match.start())]
        name = re.search(r'\(property "Reference" "([^"]*)"', block)
        if not name or not name.group(1):
            continue
        attributes = re.search(r"\(attr ([^)]*)\)", block)
        flags = attributes.group(1).split() if attributes else []
        found[name.group(1)] = next((flag for flag in ("dnp", "exclude_from_bom") if flag in flags), None)
    return found


def column(header, names):
    return next((name for name in header if name and name.strip().lower() in names), None)


def list_positions(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        positions, quantity = column(reader.fieldnames or [], POSITION_COLUMNS), column(reader.fieldnames or [], QUANTITY_COLUMNS)
        if not positions:
            raise ValueError(f"no position column in {path}: {reader.fieldnames}")
        names, wrong = [], []
        for number, row in enumerate(reader, start=2):
            here = [n for n in re.split(r"[,;\s]+", row[positions] or "") if n]
            names += here
            if quantity and (row[quantity] or "").strip() and int(float(row[quantity])) != len(here):
                wrong.append(f"line {number}: quantity {row[quantity]}, {len(here)} positions")
    return names, wrong


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("board")
    parser.add_argument("list")
    parser.add_argument("--ignore", default="H*,FID*,TP*,MH*", help="positions that are never ordered")
    args = parser.parse_args()
    # Windows consoles default to a code page that cannot print ohm or micro signs.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        board, (listed, wrong) = board_positions(args.board), list_positions(args.list)
    except (OSError, ValueError) as error:
        print(f"Comparison did not run: {error}", file=sys.stderr)
        return 2
    skipped = [pattern.strip() for pattern in args.ignore.split(",") if pattern.strip()]
    needed = {n for n, reason in board.items() if not reason and not any(fnmatch.fnmatch(n, p) for p in skipped)}
    results = {
        "Missing in the list": sorted(needed - set(listed)),
        "Not on the board": sorted(set(listed) - set(board)),
        "On the board but not to be ordered": sorted(n for n in set(listed) & set(board) if n not in needed),
        "Listed twice": sorted(n for n, count in collections.Counter(listed).items() if count > 1),
        "Quantity does not match": wrong,
    }
    print(f"Board: {len(board)} parts, {len(needed)} to order. List: {len(listed)} positions.")
    for title, items in results.items():
        print(f"{title}: {len(items)}" + (f"  {', '.join(items)}" if items else ""))
    return 1 if any(results.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
