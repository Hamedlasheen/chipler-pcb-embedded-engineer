#include <stdio.h>

#include "board/board_config.h"
#include "drivers/temp_sensor.h"

typedef struct {
    uint8_t data[2];
    int result;
    uint8_t seen_address;
} fake_bus_t;

static int failures;

static void check(int passed, const char *name)
{
    printf("%s %s\n", passed ? "ok  " : "FAIL", name);
    failures += !passed;
}

static int fake_read(void *context, uint8_t address, uint8_t reg, uint8_t *data, size_t length, uint32_t timeout_ms)
{
    fake_bus_t *fake = context;
    (void)reg;
    (void)timeout_ms;
    fake->seen_address = address;
    for (size_t i = 0; i < length; i++) {
        data[i] = fake->data[i];
    }
    return fake->result;
}

static int32_t read_with(uint8_t high, uint8_t low, fake_bus_t *fake)
{
    int32_t value = 0;
    *fake = (fake_bus_t){{high, low}, 0, 0};
    i2c_bus_t bus = {fake_read, fake};
    check(temp_sensor_read_mdeg_c(&bus, &value) == TEMP_SENSOR_OK, "read succeeds");
    return value;
}

int main(void)
{
    fake_bus_t fake;
    int32_t value = 1234;

    check(read_with(0x19, 0x80, &fake) == 25500, "test_positive_value");
    check(fake.seen_address == BOARD_TEMP_SENSOR_ADDR && fake.seen_address == 0x49, "test_address_comes_from_board_file");
    check(read_with(0xFF, 0x00, &fake) == -1000, "test_negative_value");

    fake.result = -1;
    i2c_bus_t bus = {fake_read, &fake};
    check(temp_sensor_read_mdeg_c(&bus, &value) == TEMP_SENSOR_ERR_BUS && value == 1234, "test_bus_error_keeps_old_value");
    check(temp_sensor_read_mdeg_c(NULL, &value) == TEMP_SENSOR_ERR_ARGUMENT, "test_missing_bus");
    return failures ? 1 : 0;
}
