#ifndef BOARD_CONFIG_H
#define BOARD_CONFIG_H

/* The only file with pins and addresses. Rows refer to records/HW_TO_SW_LOG.md. */

#define BOARD_TEMP_SENSOR_ADDR 0x49u /* row 1: ADDR pin tied to 3.3 V */
#define BOARD_TEMP_SENSOR_TIMEOUT_MS 10u

#define BOARD_LED_STATUS_PORT 'A'
#define BOARD_LED_STATUS_PIN 5u /* row 2 */

#endif
