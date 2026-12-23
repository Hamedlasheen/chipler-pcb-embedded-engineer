# Installation steps for Claude

This page is written for Claude. The person only pastes the request from the README. Ask before each step that installs or changes something, and report what was observed.

## 1. Skills

Check that the plugin command exists:

```bash
claude plugin --help
```

Then install:

```bash
claude plugin marketplace add Hamedlasheen/chipler-pcb-embedded-engineer
claude plugin install pcb-embedded-engineer@chipler
claude plugin list
```

The list must show `pcb-embedded-engineer` as enabled. The skills appear in the next session.

If the command is missing, copy every folder of `skills/` into the personal skills folder: `~/.claude/skills` on macOS, `%USERPROFILE%\.claude\skills` on Windows. Look for folders with the same names first and ask before replacing one.

## 2. KiCad

Run from the repository or the installed plugin folder:

```bash
python skills/kicad-automation/scripts/kicad_find.py
```

On macOS use `python3`. Two paths must be printed. If KiCad is installed in another place, set `KICAD_CLI` and `KICAD_PYTHON` to the full paths. If KiCad is not installed, tell the person to install it from [kicad.org](https://www.kicad.org/download/) and continue with step 3 later. The skills work without it.

## 3. Connection between Claude and KiCad

This part comes from another project, [KiCAD MCP Server](https://github.com/mixelpixx/KiCAD-MCP-Server) (MIT). Tell the person this and ask for permission. Read its README first, because its steps can change.

1. Check the tools: `git --version`, `node --version` (18 or later), `python --version`.
2. Ask where to put it. A folder without spaces in the path avoids problems.
3. Follow the steps for the system in the README of this repository.
4. Register it for Claude Code, with the paths found in step 2:

```bash
claude mcp add --scope user kicad --env KICAD_PYTHON=<python of KiCad> --env PYTHONPATH=<site-packages of KiCad> -- node <folder>/KiCAD-MCP-Server/dist/index.js
claude mcp list
```

`kicad` must be shown as connected.

| System | Usual `PYTHONPATH` |
|---|---|
| Windows | `C:\Program Files\KiCad\<version>\bin\Lib\site-packages` |
| macOS | `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/lib/python<version>/site-packages` |

## 4. Finish

Tell the person:
- What was installed and where
- What was skipped or failed, with the message
- To start a new session, then ask, for example: "Review my KiCad project in <folder> before manufacturing"

## Remove

```bash
claude plugin uninstall pcb-embedded-engineer@chipler
claude plugin marketplace remove chipler
claude mcp remove kicad --scope user
```
