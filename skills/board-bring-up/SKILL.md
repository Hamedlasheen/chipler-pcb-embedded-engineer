---
name: board-bring-up
description: First power-on and test of a new board. Current-limited supply, rails in order, clocks, reset, programming, recovery mode, interface tests from slow to fast, measurement log, and what to do when a step fails. Use when a prototype comes back from assembly.
---

# Board Bring-Up

One step at a time. The next step starts only when the last one is measured.

## Before power

- The checks at the end of `hand-assembly` are done.
- Laboratory supply with a current limit, set to a little more than the expected idle current.
- The test sheet lists each point with its expected value and limit.

## Order

1. **Input only.** Low current limit, watch the current for a few seconds. Feel or see heat? Switch off.
2. **Rails.** Measure each one in start order: value, ripple, start time.
3. **Clocks.** Frequency at a buffered output or test point. A probe on a crystal pin can stop it.
4. **Reset and straps.** Levels at the moment reset is released.
5. **Programming.** Read the chip identity first, then write a minimal program: one LED, one message.
6. **Recovery.** Prove that a board with broken firmware can be restored. Do it now, while nothing is lost.
7. **Slow buses.** Scan the addresses, read identity registers.
8. **Memory.** Low speed test, then full speed, then a long test at temperature.
9. **Fast interfaces.** Connect at the lowest speed, then raise it.
10. **Loads.** Full current on each rail, then heat after 30 minutes.
11. **Protection.** Trigger each limit on purpose with a safe load and see that it reacts.

## When a step fails

- Stop and write down what was measured.
- Compare with the second board. The same fault on both points to the design. A fault on one points to assembly.
- Change one thing at a time.
- Look for simple causes first: orientation, a missing part, an open joint, a strap at the wrong level.
- A fix on the board enters the change log the same day.

## Test sheet

| Step | Point | Expected | Measured | Result | Note |
|---|---|---|---|---|---|

Measured values stay with the board number. They become the reference for repairs. A value that was not measured is written as `not measured`.

## Firmware for bring-up

Follow `software-engineering`. Build a small test program that checks one block at a time and prints clear results. It becomes the production test later.
