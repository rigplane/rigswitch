#pragma once
#include "control.h"

#ifdef __cplusplus
namespace esphome::rigswitch {
extern "C" {
#endif

bool drive_interlock(void);
int board_init(void);
int read_angle(void);
bool permitted(void);
void disable_motor(void);
bool prepare_motor(int direction);
bool driver_ok(void);
bool steps(int count);

#ifdef __cplusplus
}
}
#endif
