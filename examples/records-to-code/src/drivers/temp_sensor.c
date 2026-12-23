#include "drivers/temp_sensor.h"

#include "board/board_config.h"

#define REG_TEMPERATURE 0x00u
#define RAW_STEPS_PER_DEGREE 256
#define MDEG_PER_DEGREE 1000

temp_sensor_status_t temp_sensor_read_mdeg_c(const i2c_bus_t *bus, int32_t *out_mdeg_c)
{
    uint8_t data[2];

    if (bus == NULL || bus->read_register == NULL || out_mdeg_c == NULL) {
        return TEMP_SENSOR_ERR_ARGUMENT;
    }
    if (bus->read_register(bus->context, BOARD_TEMP_SENSOR_ADDR, REG_TEMPERATURE, data, sizeof data, BOARD_TEMP_SENSOR_TIMEOUT_MS) != 0) {
        return TEMP_SENSOR_ERR_BUS;
    }
    /* High byte first on the wire. The sign bit is extended by hand to stay independent of the compiler. */
    int32_t raw = ((int32_t)data[0] << 8) | data[1];
    if (raw >= 0x8000) {
        raw -= 0x10000;
    }
    *out_mdeg_c = raw * MDEG_PER_DEGREE / RAW_STEPS_PER_DEGREE;
    return TEMP_SENSOR_OK;
}
