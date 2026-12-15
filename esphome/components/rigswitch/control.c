#include "control.h"
#include <stdlib.h>
#include <string.h>

static const char *const labels[] = {"1", "2", "G", "3", "4"};
enum { FORMAT = 1, LOCK = 68, STOP = 40, STILL = 16, STABLE_SAMPLES = 20 };

int decode_angle(int addr, unsigned hi, unsigned lo, unsigned status) {
    if (addr == 0x06 || addr == 0x46) return (hi << 6) | (lo >> 2);
    if (addr == 0x36 && (status & 0x38) == 0x20)
        return (((hi & 15) << 8) | lo) << 2;
    return INVALID;
}

int delta(int to, int from) {
    return ((to - from + TURN + TURN/2) % TURN) - TURN/2;
}

// A DELTA-4 covers less than half a turn. Never take a shortcut across its stops.
bool valid_cal(const calibration *c, int addr) {
    if (c->format != FORMAT || c->reserved || c->address != addr ||
        (addr != 6 && addr != 0x46 && addr != 0x36)) return false;
    int span = 0;
    for (int i = 0; i < NPOS; ++i) {
        if (c->point[i] >= TURN) return false;
        if (i == 0) continue;
        int d = delta(c->point[i], c->point[i-1]);
        if (abs(d) < 450 || abs(d) > 3000 || d * span < 0) return false;
        span += d;
    }
    return abs(span) < TURN/2 - 2*LOCK;
}

void init(controller *s, int addr, const calibration *saved) {
    *s = (controller){.address=addr, .angle=INVALID, .anchor=INVALID,
                     .target=INVALID, .fault="none"};
    if (saved && valid_cal(saved, addr)) s->cal = *saved;
}

static int match(const controller *s) {
    if (s->teaching || s->angle == INVALID || s->stable < STABLE_SAMPLES ||
        !valid_cal(&s->cal, s->address)) return INVALID;
    for (int i = 0; i < NPOS; ++i)
        if (abs(delta(s->cal.point[i], s->angle)) <= LOCK) return i;
    return INVALID;
}

const char *position(const controller *s) {
    int i = match(s);
    return (s->state == IDLE || s->state == ARMED) && i >= 0 ? labels[i] : "?";
}

const char *phase_name(const controller *s) {
    static const char *const names[] = {"idle", "armed", "moving", "settling", "fault"};
    return s->teaching ? "teach" : names[s->state];
}

void trip(controller *s, const char *reason) {
    s->state = FAULT;
    s->fault = reason;
    if (s->teaching) s->cal.format = 0;
    s->teaching = false;
    s->target = INVALID;
}

static int fail(controller *s, const char *msg) {
    trip(s, msg);
    return 0;
}

// One call per 10 ms. Return the number of STEP pulses allowed this cycle.
// No integrator, automatic retries or search for end stops.
int tick(controller *s, sample in) {
    int prev = s->angle;
    uint32_t gap = in.now - s->last;
    s->last = in.now;
    s->angle = in.angle >= 0 && in.angle < TURN ? in.angle : INVALID;
    s->connected = in.connected;
    s->permit = in.permit;
    if (s->angle == INVALID || s->anchor == INVALID || gap > 50 ||
        abs(delta(s->angle, s->anchor)) > STILL) {
        s->stable = 0;
        s->anchor = s->angle;
    } else if (s->stable < STABLE_SAMPLES) ++s->stable;
    if (s->state == IDLE || s->state == FAULT) return 0;
    if ((!in.connected && (!in.autonomous || s->state == ARMED)) || !in.permit) return fail(s,"inhibit");
    if (s->angle == INVALID) return fail(s,"encoder");
    if (gap > 50) return fail(s,"timing");
    if (s->state == ARMED) {
        if (in.now - s->since >= 10000 || match(s) != s->start)
            return fail(s,"arm_expired");
        return 0;
    }
    if (!in.autonomous && in.now - s->heartbeat > 600) return fail(s,"heartbeat");
    if (!in.driver_ok) return fail(s,"driver");
    if (abs(delta(s->angle, prev)) > 550) return fail(s,"angle_jump");
    if (s->state == SETTLING) {
        if (in.now - s->since >= 400) {
            if (match(s) != s->target) return fail(s,"not_seated");
            s->state = IDLE;
            s->target = INVALID;
        }
        return 0;
    }
    int remaining = s->direction * delta(s->cal.point[s->target], s->angle);
    if (remaining < -LOCK) return fail(s,"overshoot");
    if (remaining <= STOP) {
        s->state = SETTLING;
        s->since = in.now;
        s->stable = 0;
        return 0;
    }
    if (remaining > s->best + LOCK) return fail(s,"direction");
    if (remaining <= s->best - 12) {
        s->best = remaining;
        s->progress = in.now;
    }
    if (in.now - s->progress >= 220) return fail(s,"no_progress");
    if (in.now - s->since >= 12000 || s->pulses >= 2600) return fail(s,"limit");
    int count = remaining < 150 ? 1 : (s->pulses < 32 || remaining < 300 ? 2 : 4);
    if (count > 2600 - s->pulses) return fail(s,"limit");
    s->pulses += count;
    return count;
}

static int label(const char *arg) {
    for (int i = 0; i < NPOS; ++i) if (!strcmp(labels[i],arg)) return i;
    return INVALID;
}

const char *command(controller *s, const char *line, bool (*save)(const calibration *)) {
    if (!strcmp(line,"status")) { s->heartbeat = s->last; return "ok"; }
    if (!strcmp(line,"stop")) {
        trip(s,"stopped");
        return "ok";
    }
    if (!strcmp(line,"reset") && s->state == FAULT && !s->permit) {
        s->state = IDLE;
        s->fault = "none";
        return "ok";
    }
    if (s->state == ARMED) {
        int i = !strncmp(line,"go ",3) ? label(line+3) : INVALID;
        if (i < 0 || match(s) != s->start || !s->permit || !s->connected) {
            trip(s,"bad_go");
            return "bad_go";
        }
        if (s->start == i) {
            s->state = IDLE;
            return "already";
        }
        int d = delta(s->cal.point[i],s->angle);
        s->target = i;
        s->direction = d > 0 ? 1 : -1;
        s->best = abs(d);
        s->heartbeat = s->progress = s->since = s->last;
        s->pulses = 0;
        s->state = MOVING;
        return "ok";
    }
    if (s->state != IDLE) return "busy";
    if (!strcmp(line,"teach")) {
        if (s->permit || !s->address) return "inhibit";
        s->teaching = true;
        s->taught = 0;
        s->cal = (calibration){.format=FORMAT, .address=s->address};
        return "ok";
    }
    if (!strncmp(line,"mark ",5)) {
        if (!s->teaching || s->permit || label(line+5) != s->taught) return "order";
        if (s->angle == INVALID || s->stable < STABLE_SAMPLES) return "unstable";
        s->cal.point[s->taught++] = s->angle;
        return "ok";
    }
    if (!strcmp(line,"save")) {
        if (!s->teaching || s->permit || s->taught != NPOS ||
            !valid_cal(&s->cal,s->address)) return "calibration";
        if (!save(&s->cal)) return "storage";
        s->teaching = false;
        return "ok";
    }
    if (!strcmp(line,"arm +") || !strcmp(line,"arm -")) {
        if (!s->connected || !s->permit || match(s) < 0) return "inhibit";
        s->polarity = line[4] == '+' ? 1 : -1;
        s->start = match(s);
        s->since = s->last;
        s->state = ARMED;
        return "ok";
    }
    return "invalid";
}
