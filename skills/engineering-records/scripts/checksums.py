"""Write or verify SHA256SUMS.txt for a release folder.

Usage: python checksums.py write FOLDER | python checksums.py verify FOLDER
"""
import hashlib
import sys
from pathlib import Path

NAME = "SHA256SUMS.txt"


def digest(path):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            value.update(block)
    return value.hexdigest()


def files_in(folder):
    return {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob("*")) if p.is_file() and p != folder / NAME}


def write(folder):
    target = folder / NAME
    if target.exists():
        print(f"{target} exists. A release is not changed after it was made.", file=sys.stderr)
        return 1
    files = files_in(folder)
    target.write_text("".join(f"{digest(path)}  {name}\n" for name, path in files.items()), encoding="utf-8", newline="\n")
    print(f"{len(files)} files written to {target}")
    return 0


def verify(folder):
    lines = (folder / NAME).read_text(encoding="utf-8").splitlines()
    expected = {name: value for value, name in (line.split("  ", 1) for line in lines if line)}
    files = files_in(folder)
    problems = [f"missing: {n}" for n in expected if n not in files] + [f"not listed: {n}" for n in files if n not in expected]
    problems += [f"changed: {n}" for n, path in files.items() if n in expected and digest(path) != expected[n]]
    print("\n".join(problems) if problems else f"{len(files)} files are correct")
    return 1 if problems else 0


def main():
    actions = {"write": write, "verify": verify}
    if len(sys.argv) != 3 or sys.argv[1] not in actions or not Path(sys.argv[2]).is_dir():
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return actions[sys.argv[1]](Path(sys.argv[2]))
    except (OSError, ValueError) as error:
        print(f"Failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
