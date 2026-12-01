#ifndef PIPOD_PINS_H
#define PIPOD_PINS_H

#ifndef PIPOD_PINS_HEADER
#define PIPOD_PINS_HEADER "pipod_breadboard_pins.h"
#endif

#include PIPOD_PINS_HEADER

/* The map must provide every signal the app uses. */
#ifndef PIPOD_PIN_DISPLAY_CS
#error "PIPOD_PINS_HEADER did not define PIPOD_PIN_DISPLAY_CS"
#endif
#ifndef PIPOD_PIN_SD_MISO
#error "PIPOD_PINS_HEADER did not define PIPOD_PIN_SD_MISO"
#endif
#ifndef PIPOD_PIN_MPR121_SDA
#error "PIPOD_PINS_HEADER did not define PIPOD_PIN_MPR121_SDA"
#endif

#endif /* PIPOD_PINS_H */
