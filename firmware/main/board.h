#pragma once
#include "control.h"

int board_init(void);
int read_angle(void);
bool permitted(void);
void disable_motor(void);
bool prepare_motor(int direction);
bool driver_ok(void);
bool steps(int count);
