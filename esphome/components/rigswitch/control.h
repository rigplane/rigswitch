// RigSwitch bench controller. Angles use 16384 counts per output revolution.
#pragma once
#include <stdbool.h>
#include <stdint.h>

#ifdef __cplusplus
namespace esphome::rigswitch {
extern "C" {
#endif

enum { TURN = 16384, NPOS = 5, INVALID = -1 };
typedef struct {
    uint16_t format;
    uint8_t address, reserved;
    uint16_t point[NPOS];
} calibration;

typedef enum { IDLE, ARMED, MOVING, SETTLING, FAULT } phase;
typedef struct {
    calibration cal;
    int address, angle, anchor, stable, taught;
    bool teaching, permit, connected;
    phase state;
    const char *fault;
    int target, direction, polarity, start, best, pulses;
    uint32_t since, progress, last, heartbeat;
} controller;

typedef struct {
    int angle; // INVALID on failed read or bad field
    bool permit, connected, driver_ok;
    bool autonomous; // local controller owns a committed transition
    uint32_t now;
} sample;

int decode_angle(int addr, unsigned hi, unsigned lo, unsigned status);
int delta(int to, int from);
bool valid_cal(const calibration *c, int addr);
void init(controller *s, int addr, const calibration *saved);
const char *position(const controller *s);
const char *phase_name(const controller *s);
void trip(controller *s, const char *reason);
int tick(controller *s, sample in);
const char *command(controller *s, const char *line, bool (*save)(const calibration *));

#ifdef __cplusplus
}
}
#endif
