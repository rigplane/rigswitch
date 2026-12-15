#include "protocol.h"
#include <stdio.h>

controller state;
bool storage_ok;

static void reply(const char *result) {
    controller *s = &state;
    char buf[384];
    int n = snprintf(buf,sizeof buf,
        "{\"device\":\"RigSwitch\",\"v\":1,\"result\":\"%s\",\"state\":\"%s\","
        "\"fault\":\"%s\",\"addr\":%d,\"angle\":%d,\"position\":\"%s\","
        "\"permit\":%d,\"storage\":%d,\"calibrated\":%d,\"marked\":%d,"
        "\"points\":[%u,%u,%u,%u,%u],\"pulses\":%d}\n",
        result,phase_name(s),s->fault,s->address,s->angle,position(s),
        s->permit,storage_ok,!s->teaching && valid_cal(&s->cal,s->address),s->taught,
        s->cal.point[0],s->cal.point[1],s->cal.point[2],s->cal.point[3],
        s->cal.point[4],s->pulses);
    if (n <= 0 || n >= (int)sizeof buf || !send_reply(buf,n)) {
        if (s->state == ARMED || s->state == MOVING || s->state == SETTLING) {
            disable_motor();
            trip(s,"usb_tx");
        }
    }
}

static void dispatch(const char *line) {
    phase before = state.state;
    const char *result = command(&state,line,save);
    if (state.state != MOVING) disable_motor();
    else if (before != MOVING && !prepare_motor(state.direction * state.polarity)) {
        disable_motor();
        trip(&state,"driver");
        result = "driver";
    }
    reply(result);
}

// Discard a malformed line through its terminator. Never execute a valid suffix.
void receive(const char *data, int n) {
    static char line[32];
    static unsigned used;
    static bool bad;
    if (!state.connected) {
        used = 0;
        bad = false;
        return;
    }
    for (int i=0; i<n; ++i) {
        char c = data[i];
        if (c=='\n' || c=='\r') {
            line[used]=0;
            if (bad || used) dispatch(bad ? "invalid" : line);
            used = 0;
            bad = false;
        } else if (c < ' ' || c > '~' || used >= sizeof(line)-1) bad = true;
        else line[used++] = c;
    }
}
