#include "local.h"
#include <string.h>

void local_init(local_drive *d, int addr, const calibration *saved, int polarity) {
    *d = (local_drive){.polarity=polarity, .result="ready", .inhibited=true};
    init(&d->motor,addr,saved);
}

int local_tick(local_drive *d, sample in, bool rx_clear) {
    controller *s = &d->motor;
    d->inhibited = !rx_clear;
    in.autonomous = true;
    if (!rx_clear && (s->state==ARMED || s->state==MOVING || s->state==SETTLING))
        trip(s,"tx_inhibit");
    return tick(s,in);
}

// Commands run on the motor task after a fresh measurement. An accepted
// transition has one fixed destination and needs no network heartbeat.
void local_command(local_drive *d, const char *request, bool (*save_cal)(const calibration *)) {
    controller *s = &d->motor;
    if (!strcmp(request,"stop")) {
        d->result=command(s,"stop",save_cal);
        return;
    }
    if (!s->connected) { d->result="offline"; return; }
    if (!strcmp(request,"arm")) {
        if (d->polarity!=1 && d->polarity!=-1) { d->result="monitor_only"; return; }
        if (d->inhibited) { d->result="tx_inhibit"; return; }
        request=d->polarity>0 ? "arm +" : "arm -";
    } else if (!strncmp(request,"go ",3)) {
        if (s->state!=ARMED) { d->result="not_armed"; return; }
    } else if (!strcmp(request,"mark")) {
        static const char *const marks[]={"mark 1","mark 2","mark G","mark 3","mark 4"};
        if (!s->teaching || s->taught>=NPOS) { d->result="order"; return; }
        request=marks[s->taught];
    } else if (strcmp(request,"teach") && strcmp(request,"save") && strcmp(request,"reset")) {
        d->result="invalid";
        return;
    }
    d->result=command(s,request,save_cal);
}
