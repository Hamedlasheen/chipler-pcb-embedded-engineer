# Pin map: teaching example

| Pin | Net | Direction | Voltage | Pull | Function | At reset |
|---|---|---|---|---|---|---|
| PB6 | I2C_SCL | Open drain | 3.3 V | 4.7 k on the board | Sensor clock | Input |
| PB7 | I2C_SDA | Open drain | 3.3 V | 4.7 k on the board | Sensor data | Input |
| PA5 | LED_STATUS | Output | 3.3 V | None | Light, active high | Input, light off |
| PC13 | BUTTON_N | Input | 3.3 V | 10 k up on the board | Button, active low | Input |
