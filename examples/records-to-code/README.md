# From the records to the code

A small teaching example: a sensor node with one I2C temperature sensor, one status light and one button. It shows how a board change travels from the log into the firmware.

1. [records/PIN_MAP.md](records/PIN_MAP.md) and [records/HW_TO_SW_LOG.md](records/HW_TO_SW_LOG.md) are written while the board is designed.
2. [src/board/board_config.h](src/board/board_config.h) is the only file that knows pins and addresses. Each constant names its row in the log.
3. [src/drivers/temp_sensor.h](src/drivers/temp_sensor.h) uses an interface, so it does not know which bus or chip family is below it.
4. [tests/test_temp_sensor.c](tests/test_temp_sensor.c) replaces the bus with a fake one and runs on a computer.

```bash
gcc -std=c11 -Wall -Wextra -Werror -Isrc tests/test_temp_sensor.c src/drivers/temp_sensor.c -o test_temp_sensor
./test_temp_sensor
```

The sensor is an invented register model for teaching: a 16-bit signed value, 1/256 degree per step. The test proves the code against the fake bus. It says nothing about a real sensor.
