#!/usr/bin/env python3
"""Generate a clean directory inventory and static local dependency graph for multi-language/embedded repos."""
from pathlib import Path
import argparse
import os
import re

SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "node_modules", "vendor",
    "build", "dist", "out", "target", ".pio", ".idea", ".vscode",
    "__pycache__", ".next", ".nuxt", "coverage", ".pytest_cache",
    "scratch", "logs", "loader", "Mockup_Ref", "test_images", "releases",
    ".agents", ".claude", ".githooks",
}
SKIP_DIR_PREFIXES = ("RELEASE_", "PC_Build_", "Firmware_Build_", "backup_", "Bench_Logs_", "Screenshots_", ".")
SKIP_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".rar",
    ".7z", ".gz", ".bin", ".elf", ".hex", ".uf2", ".o", ".obj", ".a", ".lib",
    ".so", ".dll", ".exe", ".class", ".pyc", ".mp4", ".mp3", ".wav", ".stldr",
    ".jsonl", ".log",
}
SOURCE_SUFFIXES = {
    ".py", ".pyi", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs",
    ".c", ".h", ".cc", ".hh", ".cpp", ".hpp", ".cxx", ".hxx",
    ".qml", ".S", ".s", ".ld", ".cmake",
    ".java", ".kt", ".go", ".rs", ".cs", ".php", ".rb", ".swift", ".dart", ".vue", ".svelte",
}
PATTERNS = [
    re.compile(r"^\s*from\s+([.\w]+)\s+import\s+", re.M),
    re.compile(r"^\s*import\s+([.\w]+)", re.M),
    re.compile(r"""(?:import|require)\s*(?:\([^)]*?\)\s*)?['"]([^'"]+)['"]"""),
    re.compile(r'^\s*#\s*include\s*"([^"]+)"', re.M),
    re.compile(r"^\s*use\s+([a-zA-Z0-9_:]+)", re.M),
]


def collect(root: Path) -> list[Path]:
    result: list[Path] = []
    for current, dirs, names in os.walk(root):
        dirs[:] = sorted(
            d for d in dirs
            if d not in SKIP_DIRS and not d.startswith(SKIP_DIR_PREFIXES)
        )
        for name in sorted(names):
            rel = (Path(current) / name).relative_to(root)
            if rel.suffix.lower() not in SKIP_SUFFIXES:
                result.append(rel)
    return result


def build_basename_index(files: list[Path]) -> dict[str, list[Path]]:
    idx: dict[str, list[Path]] = {}
    for rel in files:
        idx.setdefault(rel.name, []).append(rel)
    return idx


def resolve_local(spec: str, source: Path, all_files: set[Path], root: Path, by_name: dict[str, list[Path]]) -> Path | None:
    spec = spec.split("?", 1)[0].split("#", 1)[0].strip()
    if not spec or spec.startswith(("http:", "https:", "node:", "@")):
        return None
    base = source.parent / spec if spec.startswith(".") else Path(spec)
    candidates = [base, source.parent / spec, Path(str(base) + ".py")]
    candidates += [Path(str(base) + s) for s in (".js", ".jsx", ".ts", ".tsx", ".c", ".h", ".cpp", ".hpp", ".qml")]
    candidates += [base / ("index" + s) for s in (".js", ".ts", ".tsx")]
    for candidate in candidates:
        try:
            rel = candidate.resolve().relative_to(root.resolve())
        except (ValueError, OSError):
            continue
        if rel in all_files and rel != source:
            return rel

    # Fallback for C/C++ #include "sub/header.h" or "Header.h" resolved via compiler -I search dirs
    spec_posix = spec.replace("\\", "/")
    if "/" in spec_posix:
        suffix = "/" + spec_posix
        matches = [f for f in all_files if f.as_posix().endswith(suffix) and f != source]
        if len(matches) == 1:
            return matches[0]
    else:
        matches = [f for f in by_name.get(spec_posix, []) if f != source]
        if len(matches) == 1:
            return matches[0]
        # Prefer same top-level subsystem (e.g., PC/ or Firmware/) if duplicate names exist across layers
        same_top = [f for f in matches if f.parts and source.parts and f.parts[0] == source.parts[0]]
        if len(same_top) == 1:
            return same_top[0]
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--output", default="docs/architecture")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    out = root / args.output
    out.mkdir(parents=True, exist_ok=True)

    files = collect(root)
    source_files = [p for p in files if p.suffix.lower() in SOURCE_SUFFIXES]
    all_files = set(files)
    by_name = build_basename_index(files)
    edges: set[tuple[str, str]] = set()

    for rel in source_files:
        path = root / rel
        try:
            if path.stat().st_size > 1_000_000:
                continue
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pattern in PATTERNS:
            for match in pattern.finditer(content):
                target = resolve_local(match.group(1), rel, all_files, root, by_name)
                if target:
                    edges.add((rel.as_posix(), target.as_posix()))

    dirs = set()
    for p in files:
        parent = p.parent
        while str(parent) != ".":
            dirs.add(parent)
            parent = parent.parent
    listing = []
    entries = sorted([(d, True) for d in dirs] + [(p, False) for p in files],
                     key=lambda item: (str(item[0]).lower(), not item[1]))
    for path, is_dir in entries:
        depth = len(path.parts) - (0 if is_dir else 1)
        label = path.as_posix() + ("/" if is_dir else "")
        listing.append("  " * depth + ("[DIR] " if is_dir else "[FILE] ") + label)

    directory_doc = [
        "# Directory Map", "",
        f"- Repository: `{root.name}`",
        f"- Source/project files scanned: {len(files)}",
        f"- Code/QML/build-script files analyzed: {len(source_files)}", "",
        "## Inventory", "", "```text", *listing, "```", "",
        "## Scanner Scope", "",
        "Generated/release/backup/scratch/vendor/reference directories (`build/`, `scratch/`, `RELEASE_*`, `PC_Build_*`, `Firmware_Build_*`, `Mockup_Ref/`, `logs/`, `vendor/`) and binary artifacts are excluded.",
        "This inventory captures static file structure only; see `ARCHITECTURE.md` for subsystem boundaries, runtime flows, and hardware buses.", ""
    ]
    (out / "DIRECTORY_MAP.md").write_text("\n".join(directory_doc), encoding="utf-8")

    nodes = sorted({name for edge in edges for name in edge})
    ids = {name: f"n{i}" for i, name in enumerate(nodes)}
    graph = ["flowchart LR"]
    for name in nodes:
        graph.append(f'  {ids[name]}["{name.replace(chr(34), chr(39))}"]')
    for source, target in sorted(edges):
        graph.append(f"  {ids[source]} --> {ids[target]}")
    if not edges:
        graph.append('  none["No local dependencies detected by heuristic scanner"]')
    graph += ["", "%% Best-effort static include/import graph. Validate against build manifests and source."]
    (out / "DEPENDENCIES.mmd").write_text("\n".join(graph) + "\n", encoding="utf-8")

    (out / "README.md").write_text(
        "# Architecture Documentation\n\n"
        "- [Architecture](ARCHITECTURE.md): source-grounded subsystem boundaries, Mermaid flows, and hardware contracts.\n"
        "- [Directory map](DIRECTORY_MAP.md): clean repository inventory excluding build/release outputs.\n"
        "- [Dependencies](DEPENDENCIES.mmd): static `#include`/import Mermaid graph.\n\n"
        "Regenerate after source/config/build changes:\n"
        "```bash\npython tools/architecture/update_architecture.py\n```\n",
        encoding="utf-8"
    )

    arch = out / "ARCHITECTURE.md"
    if not arch.exists():
        arch.write_text(
            "# System Architecture\n\n"
            "## Purpose\nTODO: Describe the system using repository evidence.\n\n"
            "## Subsystems\nTODO: List verified subsystems, responsibilities, source paths, and interfaces.\n\n"
            "## Startup / Execution Flow\nTODO: Add a Mermaid diagram based on actual entry points.\n\n"
            "## Data Flow\nTODO: Trace important data across modules.\n\n"
            "## Hardware / External Interfaces\nTODO: Document verified buses, peripherals, APIs, and external services.\n\n"
            "## Assumptions and Unknowns\nTODO: Separate verified facts from assumptions requiring validation.\n",
            encoding="utf-8"
        )
    print(f"Updated {out}: {len(files)} files, {len(source_files)} source files, {len(edges)} dependency edges.")


if __name__ == "__main__":
    main()
