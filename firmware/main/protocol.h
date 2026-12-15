#pragma once
#include "board.h"

extern controller state;
extern bool storage_ok;
bool save(const calibration *cal);
bool send_reply(const char *text, int len);
void receive(const char *data, int n);
