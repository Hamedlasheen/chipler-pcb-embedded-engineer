#ifndef TEMP_SENSOR_H
#define TEMP_SENSOR_H

#include <stddef.h>
#include <stdint.h>

typedef enum {
    TEMP_SENSOR_OK = 0,
    TEMP_SENSOR_ERR_ARGUMENT,
    TEMP_SENSOR_ERR_BUS
} temp_sensor_status_t;

/* Supplied by the board layer. Returns 0 when all bytes were transferred within the timeout. */
typedef struct {
    int (*read_register)(void *context, uint8_t address, uint8_t reg, uint8_t *data, size_t length, uint32_t timeout_ms);
    void *context;
} i2c_bus_t;

/* Writes the temperature in thousandths of a degree Celsius. *out_mdeg_c is unchanged on error. */
temp_sensor_status_t temp_sensor_read_mdeg_c(const i2c_bus_t *bus, int32_t *out_mdeg_c);

#endif
