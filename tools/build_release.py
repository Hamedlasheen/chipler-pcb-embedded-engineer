"""Build the download files from the skills folder, which is the only source.

downloads/pcb-embedded-engineer.zip   one skill with every specialty, for the Claude app and claude.ai
downloads/PCB_EMBEDDED_ENGINEER.md    the full text of all skills in one document
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
ROUTER = "pcb-embedded-engineer"
IGNORED = {"__pycache__"}


def split_header(path):
    match = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(encoding="utf-8"), re.S)
    if not match or not re.search(r"^name: ", match[1], re.M) or not re.search(r"^description:", match[1], re.M):
        raise ValueError(f"{path}: the header needs a name and a description")
    return match[1], match[2].strip() + "\n"


def specialties():
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir() and p.name != ROUTER)
    for folder in folders:
        header, _ = split_header(folder / "SKILL.md")
        if f"name: {folder.name}" not in header.splitlines():
            raise ValueError(f"{folder.name}: the name in the header differs from the folder")
    return folders


def files_of(folder):
    return [p for p in sorted(folder.rglob("*")) if p.is_file() and not IGNORED & set(p.parts)]


def build_zip(target, folders):
    header, body = split_header(SKILLS / ROUTER / "SKILL.md")
    note = "In this package each specialty is a folder: read `specialties/<name>/GUIDE.md`. Its scripts and templates are beside it.\n\n"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(f"{ROUTER}/SKILL.md", f"---\n{header}\n---\n\n{body.replace('Load only what', note + 'Load only what', 1)}")
        for path in files_of(SKILLS / ROUTER):
            if path.name != "SKILL.md":
                archive.write(path, f"{ROUTER}/{path.relative_to(SKILLS / ROUTER).as_posix()}")
        for folder in folders:
            for path in files_of(folder):
                name = path.relative_to(folder).as_posix()
                archive.write(path, f"{ROUTER}/specialties/{folder.name}/{'GUIDE.md' if name == 'SKILL.md' else name}")


def build_document(target, folders):
    parts = ["# PCB & Embedded Engineer\n\nThe full text of all skills. Scripts and templates are in the repository.\n"]
    for folder in [SKILLS / ROUTER, *folders]:
        parts.append(f"\n---\n\n<!-- skill: {folder.name} -->\n\n{split_header(folder / 'SKILL.md')[1]}")
    parts.append("\n---\n\n" + (SKILLS / ROUTER / "references/lessons.md").read_text(encoding="utf-8"))
    target.write_text("".join(parts), encoding="utf-8", newline="\n")


def main():
    downloads = ROOT / "downloads"
    downloads.mkdir(exist_ok=True)
    try:
        folders = specialties()
        build_zip(downloads / f"{ROUTER}.zip", folders)
        build_document(downloads / "PCB_EMBEDDED_ENGINEER.md", folders)
    except (OSError, ValueError) as error:
        print(f"Build stopped: {error}", file=sys.stderr)
        return 1
    print(f"{len(folders)} specialties and the router")
    for path in sorted(downloads.iterdir()):
        print(f"{path.name}: {path.stat().st_size / 1024:.0f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
