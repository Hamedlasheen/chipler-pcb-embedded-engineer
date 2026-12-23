"""Run DRC, ERC and the board-to-schematic comparison, then print one summary.

Usage: python check_board.py board.kicad_pcb [--out reports/] [--show 10]
Exit code: 0 = clean, 1 = errors, open lines or differences, 2 = the check could not run.
The project files are not changed: zones are refilled in memory only.
"""
import argparse
import collections
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from kicad_find import KiCadNotFound, find_cli

TIMEOUT_S = 1800


def run_check(command, report):
    """A report left from an earlier run must never be read as the new result."""
    report.unlink(missing_ok=True)
    done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT_S)
    if done.returncode or not report.is_file():
        raise RuntimeError(f"{' '.join(command[1:3])} failed with code {done.returncode}: {(done.stderr or done.stdout).strip()[-600:]}")
    return json.loads(report.read_text(encoding="utf-8"))


def position(violation):
    items = violation.get("items") or [{}]
    pos = items[0].get("pos") or {}
    place = f"({pos['x']:.2f}, {pos['y']:.2f})" if "x" in pos else ""
    return f"{place} {items[0].get('description', '')}".strip()


def summarise(title, violations, show):
    errors = [v for v in violations if v.get("severity") == "error"]
    warnings = [v for v in violations if v.get("severity") == "warning"]
    print(f"{title}: {len(errors)} errors, {len(warnings)} warnings")
    for name, count in collections.Counter((v["severity"], v["type"]) for v in errors + warnings).most_common():
        print(f"    {name[0]:8} {name[1]:32} {count}")
    for violation in errors[:show]:
        print(f"    > {violation['description']} {position(violation)}")
    return len(errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("board", type=Path)
    parser.add_argument("--out", type=Path, help="keep the raw JSON reports in this folder")
    parser.add_argument("--show", type=int, default=10, help="how many errors to list")
    args = parser.parse_args()
    # Windows consoles default to a code page that cannot print ohm or micro signs.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    board = args.board.resolve()
    schematic = board.with_suffix(".kicad_sch")
    if not board.is_file():
        print(f"Board not found: {board}", file=sys.stderr)
        return 2
    out = (args.out or Path(tempfile.mkdtemp(prefix="kicad_check_"))).resolve()
    out.mkdir(parents=True, exist_ok=True)

    try:
        cli = find_cli()
        drc = [cli, "pcb", "drc", "--refill-zones", "--severity-all", "--format", "json", "-o", str(out / "drc.json")]
        jobs = [([*drc, *(["--schematic-parity"] if schematic.is_file() else []), str(board)], out / "drc.json")]
        if schematic.is_file():
            jobs.append(([cli, "sch", "erc", "--severity-all", "--format", "json", "-o", str(out / "erc.json"), str(schematic)], out / "erc.json"))
        with ThreadPoolExecutor(len(jobs)) as pool:
            results = list(pool.map(lambda job: run_check(*job), jobs))
    except (KiCadNotFound, RuntimeError, OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as error:
        print(f"Check did not run: {error}", file=sys.stderr)
        return 2

    board_report = results[0]
    problems = summarise("DRC", board_report["violations"], args.show)
    open_lines = len(board_report["unconnected_items"])
    print(f"Open lines: {open_lines}")
    problems += open_lines
    if schematic.is_file():
        differences = len(board_report["schematic_parity"])
        print(f"Differences to the schematic: {differences}")
        problems += differences
        problems += summarise("ERC", [v for sheet in results[1]["sheets"] for v in sheet["violations"]], args.show)
    else:
        print("Schematic: not found beside the board, so ERC and the comparison were NOT run")
    if not board.with_suffix(".kicad_dru").is_file():
        print("Note: no .kicad_dru beside the board, so only the Board Setup rules were used")
    print(f"Reports: {out}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
