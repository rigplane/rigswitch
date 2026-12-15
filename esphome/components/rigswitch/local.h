#pragma once
#include "control.h"

#ifdef __cplusplus
namespace esphome::rigswitch {
extern "C" {
#endif

typedef struct {
    controller motor;
    int polarity;             // 0 = monitor only, +1 / -1 = DIR high sign
    const char *result;
    bool inhibited;
} local_drive;

void local_init(local_drive *d, int addr, const calibration *saved, int polarity);
int local_tick(local_drive *d, sample in, bool rx_clear);
void local_command(local_drive *d, const char *request, bool (*save_cal)(const calibration *));
#ifdef __cplusplus
}
}
#endif
