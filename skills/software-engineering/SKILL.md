---
name: software-engineering
description: >-
  The complete software engineering standard for firmware, embedded, desktop, backend and web work:
  layered architecture, project layout, module boundaries, explicit contracts and units, error handling,
  tests, hardware-to-software records, architecture maps, change-impact review and reproducible releases.
  Use before writing, changing, refactoring, debugging, designing, mapping or reviewing any code or configuration.
---

# Software Engineering

This is the whole standard in one file. There is no short version and no second copy to follow.

The goal: an engineer opens any file and sees what it does, where its data comes from, and what a change will touch. The path from an entry point to a driver call can be followed in a few minutes.

| Working on | Read |
|---|---|
| Any change | 1, 2, 9, 12, 13 |
| A new project or module | 3, 4, 5 |
| Firmware or a device | 6, 7, 8 |
| A protocol or file format | 5, 7, 9 |
| A desktop, web or backend part | 3, 5, 10 |
| A release | 14 |

---

## 1. Before any code

1. **Read first.** Entry points, the affected modules, public headers, build files, configuration and tests.
2. **Trace every user of what you change.** Callers, signals and slots, message layouts, register maps, settings keys and UI bindings. Do this before changing a signature, a structure, a command number or a control.
3. **State the target.** The behaviour wanted, how it will be accepted, the active source revision, the build flags and the board variant.
4. **Separate facts from guesses.** A fact comes from source, a datasheet, a build, a test or a measurement. Write the guesses down as open points.
5. **Take the smallest clean change.** One bounded change with a reason. No unrelated clean-up inside a feature or a fix. Keep the existing layout unless a refactor was asked for.
6. **Ask when a hardware fact is missing.** A pin, a register, an address or a limit is never invented.

## 2. The rules that always hold

1. **Layers do not mix.** Hardware, domain, application and presentation stay apart (section 3).
2. **One responsibility per file.** At about 300 to 400 lines, check whether the file does two jobs and split it by feature. Do not cut a cohesive file or a lookup table only to reach a number.
3. **Contracts are explicit.** Types, units, limits, ownership and error values are visible in the interface.
4. **Nothing fails silently.** Every status is checked and every failure is reported with its context.
5. **No duplicated logic, hidden global state, circular include, or `misc` and `utils` dump.**
6. **Existing behaviour is preserved.** Settings, compatibility paths and error meanings stay unless their removal was requested.
7. **Results are observed.** A build or a test is reported as passed only when it ran after the last edit.
8. **A published release is never edited.** A change produces a new version (section 14).

---

## 3. Architecture

### Layers

| Layer | Owns | May call | Must not touch |
|---|---|---|---|
| **Presentation** | Views, formatting, user input | Application state, view models | Drivers, registers, message layouts, protocol math |
| **Application** | Use cases, state machines, jobs, lifecycle, error reporting | Domain services, driver interfaces | Registers, widget drawing |
| **Domain** | Algorithms, codecs, unit math, rules, report models | Standard library, own contracts | Hardware, files, threads, UI |
| **Hardware and IO** | Registers, buses, sockets, files, storage | Vendor HAL, OS calls | Application rules, UI |

State flows towards the screen. Events flow back. No layer reaches around its neighbour.

### Dependency inversion

The upper layer depends on an interface, not on a chip. The interface is a set of function pointers in C or a pure interface in other languages. The same logic then runs in a host test with a fake device.

```c
typedef struct {
    sensor_status_t (*init)(void *context);
    sensor_status_t (*read_voltage_uv)(void *context, int32_t *out_uv);
    sensor_status_t (*read_current_ua)(void *context, int32_t *out_ua);
} current_sensor_driver_t;
```

### Project layout

An existing project keeps its own layout. A new one starts from this tree, grouped by domain:

```text
project/
├── include/<domain>/     public headers: drivers, services, view definitions
├── src/
│   ├── drivers/          concrete hardware and IO
│   ├── <domain>/         math, conversion, calibration, rules
│   ├── protocol/         framing, checksums, parsers, serialisation
│   ├── app/              orchestration, state machines, events
│   ├── ui/               view models, rendering, input
│   └── board/            pins, rails, clocks, limits of one board variant
├── tests/                host tests, fixtures, fakes
├── tools/                build, packaging and architecture scripts
└── docs/                 architecture, protocol, memory map, records
```

### Lifecycle

`init`, `configure`, `process` and `deinit` are separate steps with a fixed order. A module can be stopped and started again without a restart of the device.

---

## 4. Modules

- **Headers show only what a consumer needs:** types, units, error values, prototypes. Helpers stay `static` or in an unnamed namespace.
- **Includes are minimal and direct.** A cycle is broken with an interface, an event or a shared contract type.
- **A new file goes into its domain folder,** never into the root.
- **A new library needs a stated benefit** before it enters the build.
- **Loading a module does nothing.** No file access, device access or thread starts at import time.

## 5. Contracts and data

- Fixed-width types in every hardware, wire and file structure: `uint8_t`, `int32_t`, `uint64_t`. Never a bare `int` or `long` there.
- Units live in the name: `vcc_mv`, `shunt_uv`, `load_ma`, `timeout_ms`, `delay_us`, `clock_khz`, `sector_count`, `capacity_bytes`.
- No unnamed number. A register, an offset, a pin, a threshold or a time is a named constant with its source: `/* 1.25 mV per LSB, datasheet table 7 */`.
- Constants of one subject live in one file.
- English identifiers that use the words of the domain. Follow the naming style of the language and the project.
- A getter never changes state.
- Buffers have one owner, and it is clear who allocates, who uses and who frees.
- **A missing value stays missing.** It is null with a reason. It is never shown as zero or as a success.
- Measured, requested, simulated and unknown values are different things and are stored apart.
- An integrity check, an authenticity check and a compatibility check answer three different questions. Keep them apart.
- A finding or a verdict carries its evidence, source, tool version, confidence and limits.
- Byte order, alignment, reserved fields and version are written in the protocol document, and the codec follows it.

---

## 6. Firmware and embedded

### Memory
- Static allocation for buffers, queues and stacks. No `malloc` or `free` in a measurement loop, a protocol handler or an interrupt.
- A shared work buffer is allowed only inside a documented state machine that excludes two users.
- Check `.data + .bss` against the RAM of the part after every change.
- Code that must run from RAM is checked in the map file of the real build.

### Interrupts and shared state
- An interrupt clears its flag, captures the value or the time, and notifies a task. No bus transfer, logging, allocation or wait inside it.
- Shared variables are `volatile` or guarded by a short critical section. Multi-byte values are read as one snapshot.
- Queues are bounded, and the overflow behaviour is defined.

### DMA and buses
- Cache maintenance, alignment and buffer lifetime are part of the driver contract.
- Continuous data uses a ring buffer with atomic head and tail.
- Every bus transfer has a timeout and a recovery path.
- Chip-select order and DMA completion are checked when two devices share a bus.
- After a fault, an unplug or a rail trip, cached detection state is cleared.

### Registers
- Typed register structures or vendor macros with named masks. No pointer arithmetic with raw hexadecimal offsets.

### Power and signals
- Pins, rails, limits and level-shifter behaviour live in the board layer. Protocol code never contains them.
- A matching bus name does not prove electrical compatibility. Check edge rate, pull-ups, idle level and direction control before raising a clock.
- Document voltage domains, reset sequence, open-drain and push-pull phases, and device state transitions.
- A software stop is not a power cut. Say "isolated" only when the fitted circuit does it and it was measured.
- Outputs start off. A protection cannot be disabled from the user interface.

### Flashing
- Confirm the target and the port before writing to a board. Do not touch another connected board.

## 7. Working from evidence

- **Bug:** keep the failing input or log, reproduce it, then separate observation, hypothesis and proven cause.
- **Protocol:** link the capture and the decoding steps. Keep the raw capture unchanged. A valid checksum does not prove acceptance. An unknown command gets no invented answer.
- **Electrical:** compare the pin map in code with the schematic, the fitted parts, the package orientation and the assembly guide. Continuity does not prove signal quality.
- **Hardware not available:** say which conclusions a host test cannot support, and mark them `not run`.

## 8. Hardware and software records

A board and its code drift apart when a change is not written down. Record it in the same session as the change.

| Record | Holds |
|---|---|
| **Pin map** | Every pin: net, direction, pull, voltage, function, boot behaviour |
| **Decisions log** | The decision, the reason, the date, the check that proved it |
| **Hardware-to-software change log** | What changed on the board, what the code must do, status |

Rules:
1. Every change of a pin, net, address, resistor, divider, shunt, rail, strap, LED or connector gets a row before the work moves on.
2. The code reads its board constants from one board file, and that file names the record row it follows.
3. A row is closed only when the code is changed and tested.
4. The software is built from the records, never from memory.

---

## 9. Errors

- A function that can fail returns a status type. Not a bare boolean, and not an ignored integer.
- Input is validated at the border: length, range, encoding, path, version and checksum, before parsing.
- Array offsets, block counts and arithmetic are guarded against overflow, truncation and division by zero.
- An error message carries the operation, the object, the value and the next useful step.
- No empty `catch`, no `except: pass`, no `else` that hides a failure.
- A failed step leaves the device in a defined safe state.

## 10. Desktop, web and backend

- Slow work runs in a worker. The interface receives results through signals, events or a queue, never by direct access from the worker.
- A long job can be cancelled, reports progress, and survives a lost connection.
- View files hold no protocol math and no file or device access.
- Settings have a version and a migration path. An old backup still opens.
- Check long text, scaling, light and dark themes, empty states and error states on the real screen.
- Secrets live in the environment or the system store. Never in source, logs, UI or firmware.
- Exports and reports contain no personal or device identifier unless the user asked for it.

## 11. Comments and documentation

- A comment explains **why**: a hardware limit, a timing rule, a protocol quirk, a concurrency risk, an edge case, a trade-off.
- No comment repeats the code.
- A public function states its purpose, units, limits and error values. A trivial getter needs none.
- Obsolete code is deleted, not commented out.
- Code, comments and technical symbols use one language. User texts follow the product.

---

## 12. Tests

1. Logic, codecs and calculations run on a host without the device.
2. Every fixed bug gets a test that fails on the old code. Every new feature gets a test of its behaviour.
3. Tests check results and edge cases. A test that repeats the implementation proves nothing.
4. Run the narrow tests first, then the full build and the full suite.
5. Use a fake or a simulated register block for the hardware path, and write down what it does not cover.
6. Damaged, oversized and hostile input returns an error and never crashes.
7. Assertions stay enabled in the release build that the tests use.
8. Real devices prove electrical behaviour and acceptance. A passing component test does not prove the whole system.

## 13. After every change

### Impact review

**Hardware side**
- [ ] Pin map, pulls, drive strength, level shifters and rails
- [ ] Bus idle state, width and clock switching order, timeouts, recovery
- [ ] Interrupt, suspend, unplug and power-fault paths
- [ ] Buffer lifetime and RAM use

**Software side**
- [ ] Message offsets, capability flags, state transitions, visible errors
- [ ] Threads, settings and backup compatibility
- [ ] UI bindings and layout on the real screen
- [ ] Every caller, schema, settings key and test of a changed contract

**Code quality**
- [ ] Names say the action and carry the unit
- [ ] No mixed responsibility, duplicate, dead code or hidden side effect
- [ ] Every status, bound, overflow and timeout handled
- [ ] The final diff holds nothing outside the task

### Architecture map

Keep `docs/architecture/` true to the source. Update it after a change of source, configuration, build, protocol or dependency.

| File | Content |
|---|---|
| `README.md` | Scope, legend, links |
| `DIRECTORY_MAP.md` | Generated inventory |
| `DEPENDENCIES.mmd` | Generated include and import graph |
| `ARCHITECTURE.md` | Written by hand: subsystems, start-up, data flow, buses, open points |

```bash
python scripts/update_architecture.py --root <project>
```

A project that carries its own `tools/architecture/update_architecture.py` uses that copy. The generated graph is a draft: compare it with the build files. Diagrams use Mermaid with real file and symbol names, one diagram per subsystem, and named edges. Build-time and run-time links are drawn apart. A link that was not proven is marked `unverified`. No diagram contains a secret.

### Report

State only what happened:
- What changed, in which files, and why.
- Which interfaces and consumers are affected.
- The commands that ran and their real results.
- What was not run, what is still open, and the next evidence needed.

---

## 14. Releases

1. One development source tree. No parallel `SOURCE_v2_final` copies.
2. Every release goes into a new versioned folder: binaries, release notes, and `SHA256SUMS.txt`.
3. The notes give the exact source revision or archive hash, board variant, build flags, tool versions, commands, and what was tested.
4. An existing release folder is read-only.
5. Builds start from a clean folder. A copied build cache is not a reproducible build.
6. A successful build is not a working product. The notes say which checks ran on a real device.
7. A hardware change updates the build, wiring, parts and assembly documents in the same release.
