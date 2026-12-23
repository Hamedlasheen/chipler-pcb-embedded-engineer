"""Create or check the folder tree of a hardware product.

project_folders.py create PRODUCT --boards Mainboard Cable_Adapter
project_folders.py check PRODUCT
"""
import argparse
import sys
from pathlib import Path

BOARDS, ORDER, PARTS = "01_BOARDS", "02_ORDER_PCB", "BOM"
FOLDERS = {
    BOARDS: "KiCad projects, one folder for each board",
    ORDER: "factory files and order guides, one folder for each board",
    "03_ASSEMBLY": "assembly guide and placement maps",
    "04_SCHEMATICS": "PDF schematics",
    "05_BOARD_VIEWER": "viewer with all boards",
    "06_SOFTWARE": "source code and the last approved release",
    "07_DOCS": "decisions, pin map, datasheets, instructions",
    "08_ENCLOSURE": "case files and dimensions",
}
ROOT_FILES = {"README.md", "SHA256SUMS.txt", "LICENSE", ".gitignore", ".gitattributes"}


def subfolders(path):
    return sorted(p.name for p in path.iterdir() if p.is_dir()) if path.is_dir() else []


def create(root, boards):
    wanted = [root / name for name in FOLDERS] + [root / ORDER / PARTS]
    wanted += [root / parent / board for parent in (BOARDS, ORDER) for board in boards]
    made = [p for p in wanted if not p.exists()]
    for path in made:
        path.mkdir(parents=True)
    print(f"{len(made)} folders made, {len(wanted) - len(made)} were already there")
    return 0


def has_file(folder, *patterns):
    return any(True for pattern in patterns for _ in folder.rglob(pattern))


def problems(root):
    for path in sorted(root.iterdir()):
        if path.is_file() and path.name not in ROOT_FILES:
            yield f"loose file in the root: {path.name}"
        elif path.is_dir() and path.name not in FOLDERS and not path.name.startswith("."):
            yield f"folder outside the layout: {path.name}"
    boards = subfolders(root / BOARDS)
    orders = [name for name in subfolders(root / ORDER) if not name.upper().endswith(PARTS)]
    if not boards:
        yield f"{BOARDS} has no board"
    yield from (f"board without an order folder: {name}" for name in boards if name not in orders)
    yield from (f"order folder without a board: {name}" for name in orders if name not in boards)
    for name in boards:
        if not has_file(root / BOARDS / name, "*.kicad_pcb"):
            yield f"no board file in {BOARDS}/{name}"
    for name in orders:
        if not has_file(root / ORDER / name, "*.zip"):
            yield f"no factory archive in {ORDER}/{name}"
        if not has_file(root / ORDER / name, "*GUIDE*"):
            yield f"no order guide in {ORDER}/{name}"
    for name in FOLDERS:
        if (root / name).is_dir() and not has_file(root / name, "*.*"):
            yield f"empty folder: {name}"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["create", "check"])
    parser.add_argument("product", type=Path)
    parser.add_argument("--boards", nargs="+", default=[], help="board names for create")
    args = parser.parse_args()
    try:
        if args.action == "create":
            return create(args.product, args.boards)
        if not args.product.is_dir():
            print(f"not a folder: {args.product}", file=sys.stderr)
            return 2
        found = list(problems(args.product))
    except OSError as error:
        print(f"stopped: {error}", file=sys.stderr)
        return 2
    print("\n".join(found) if found else "The layout is complete.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
