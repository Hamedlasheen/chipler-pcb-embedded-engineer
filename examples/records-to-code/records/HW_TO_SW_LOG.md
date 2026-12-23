# Hardware-to-software change log: teaching example

| No. | Board change, old to new | What the code must do | File | Status | Test |
|---|---|---|---|---|---|
| 1 | Sensor address pin ADDR moved from GND to 3.3 V | Address changes from 0x48 to 0x49 | `src/board/board_config.h` | tested | `test_address_comes_from_board_file` |
| 2 | Status light moved from PA4 to PA5 | Update the pin | `src/board/board_config.h` | coded | Needs the board |
