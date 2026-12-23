"""Find the KiCad command line tool and the Python that ships with KiCad.

Order: environment variable (KICAD_CLI, KICAD_PYTHON), PATH, then the usual folders of each system.
"""
import os
import re
import shutil
import sys
from pathlib import Path

INSTALL_FOLDERS = {
    "win32": [r"C:\Program Files\KiCad", r"C:\Program Files (x86)\KiCad", r"%LOCALAPPDATA%\Programs\KiCad"],
    "darwin": ["/Applications/KiCad/KiCad.app/Contents", "~/Applications/KiCad/KiCad.app/Contents"],
    "linux": ["/usr", "/usr/local"],
}


class KiCadNotFound(RuntimeError):
    """No KiCad installation was found."""


def _version_key(path):
    return [int(n) for n in re.findall(r"\d+", path.name)] or [0]


def _candidates(file_name):
    platform = "linux" if sys.platform.startswith("linux") else sys.platform
    for folder in INSTALL_FOLDERS.get(platform, []):
        root = Path(os.path.expandvars(folder)).expanduser()
        if platform == "win32":
            versions = sorted((p for p in root.glob("*") if p.is_dir()), key=_version_key, reverse=True)
            yield from (v / "bin" / file_name for v in [*versions, root])
        elif platform == "darwin" and file_name.startswith("python"):
            yield root / "Frameworks/Python.framework/Versions/Current/bin/python3"
        elif platform == "darwin":
            yield root / "MacOS" / file_name
        else:
            yield root / "bin" / file_name


def _find(variable, file_name, use_path):
    chosen = os.environ.get(variable)
    if chosen:
        if Path(chosen).is_file():
            return chosen
        raise KiCadNotFound(f"{variable} points to a file that does not exist: {chosen}")
    on_path = shutil.which(file_name) if use_path else None
    if on_path:
        return on_path
    for path in _candidates(file_name):
        if path.is_file():
            return str(path)
    raise KiCadNotFound(f"{file_name} was not found. Set {variable} to its full path.")


def find_cli():
    return _find("KICAD_CLI", "kicad-cli.exe" if sys.platform == "win32" else "kicad-cli", use_path=True)


def find_python():
    """The Python that can import pcbnew. PATH is skipped because it usually holds another Python."""
    if not os.environ.get("KICAD_PYTHON"):
        beside_cli = Path(find_cli()).with_name("python.exe" if sys.platform == "win32" else "python3")
        if sys.platform != "darwin" and beside_cli.is_file():
            return str(beside_cli)
    return _find("KICAD_PYTHON", "python.exe" if sys.platform == "win32" else "python3", use_path=False)


def main():
    status = 0
    for label, finder in (("kicad-cli", find_cli), ("python", find_python)):
        try:
            print(f"{label}: {finder()}")
        except KiCadNotFound as error:
            print(f"{label}: {error}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
