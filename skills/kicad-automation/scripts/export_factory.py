"""Export Gerber and drill files, check the set, and pack it for the factory.

Usage: python export_factory.py board.kicad_pcb --out factory/ [--name MY_BOARD] [--stencil]
Run check_board.py first. The export uses the zone fill that is saved in the board file.
"""
import argparse
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from kicad_find import KiCadNotFound, find_cli

TIMEOUT_S = 600
TECH_LAYERS = ["F.Mask", "B.Mask", "F.Paste", "B.Paste", "F.Silkscreen", "B.Silkscreen", "Edge.Cuts"]
STENCIL_FILES = (".gtp", ".gbp", ".gm1")


def copper_layers(board):
    head = board.read_text(encoding="utf-8")[:20000]
    return re.findall(r'\(\d+ "((?:F|B|In\d+)\.Cu)"', head)


def run(command):
    done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT_S)
    if done.returncode:
        raise RuntimeError(f"{' '.join(command[1:4])} failed: {(done.stderr or done.stdout).strip()[-600:]}")


def drill_sizes(files):
    sizes = {}
    for path in files:
        tools = [float(d) for d in re.findall(r"^T\d+C([\d.]+)", path.read_text(encoding="utf-8"), re.M)]
        if tools:
            sizes[path.name] = (min(tools), max(tools))
    return sizes


def problems_in(files, copper):
    """A missing layer or outline must stop the package, not reach the factory."""
    found = []
    copper_files = [f for f in files if re.fullmatch(r"\.(gtl|gbl|g\d+)", f.suffix.lower())]
    if len(copper_files) != len(copper):
        found.append(f"{len(copper_files)} copper files for {len(copper)} copper layers")
    outline = [f for f in files if f.suffix.lower() == ".gm1"]
    if not outline or "D01*" not in outline[0].read_text(encoding="utf-8"):
        found.append("the board outline is missing or empty")
    if not any(f.suffix.lower() == ".drl" for f in files):
        found.append("no drill file")
    found += [f"{name} contains a hole of 0 mm" for name, (small, _) in drill_sizes(files).items() if small <= 0]
    return found


def pack(target, files):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.name)
    print(f"{target.name}: {len(files)} files")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("board", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--name", help="name used for the ZIP files, default is the board name")
    parser.add_argument("--stencil", action="store_true", help="also pack a stencil file with paste layers and outline")
    args = parser.parse_args()
    # Windows consoles default to a code page that cannot print ohm or micro signs.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    board, out = args.board.resolve(), args.out.resolve()
    if not board.is_file():
        print(f"Board not found: {board}", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=True)
    name = args.name or board.stem
    copper = copper_layers(board)

    # A private folder keeps files of an older export out of the package.
    with tempfile.TemporaryDirectory(prefix="factory_") as work:
        try:
            cli = find_cli()
            run([cli, "pcb", "export", "gerbers", "-l", ",".join(copper + TECH_LAYERS), "--subtract-soldermask", "-o", work + "/", str(board)])
            run([cli, "pcb", "export", "drill", "--format", "excellon", "--excellon-units", "mm", "--excellon-separate-th", "-o", work + "/", str(board)])
        except (KiCadNotFound, RuntimeError, OSError, subprocess.TimeoutExpired) as error:
            print(f"Export failed: {error}", file=sys.stderr)
            return 2
        files = sorted(Path(work).iterdir())
        found = problems_in(files, copper)
        if found:
            print("Package not written: " + "; ".join(found), file=sys.stderr)
            return 1
        print(f"Copper layers: {len(copper)}")
        for file_name, (small, large) in drill_sizes(files).items():
            print(f"{file_name}: holes {small:.3f} to {large:.3f} mm")
        pack(out / f"GERBER_{name}.zip", files)
        if args.stencil:
            pack(out / f"STENCIL_{name}.zip", [f for f in files if f.suffix.lower() in STENCIL_FILES])
    print("Open the files in a Gerber viewer and look at every layer before the upload.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
