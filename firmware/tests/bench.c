// Run the same parser and controller with a virtual TMC and absolute encoder.
#include "protocol.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

static calibration stored;
static sample in = {.driver_ok=true,.connected=true};
static bool enabled, spi_ok=true, usb_ok=true;
static int dir, angle;
static char reply[512];

bool prepare_motor(int direction) { dir=direction; enabled=spi_ok; return spi_ok; }
void disable_motor(void) { enabled=false; }
bool save(const calibration *cal) { stored=*cal; return true; }
bool send_reply(const char *text, int len) {
    assert(len>0 && len<(int)sizeof reply);
    memcpy(reply,text,len);reply[len]=0;
    return usb_ok;
}
static void cycle(int count) {
    for (int i=0;i<count;++i) {
        in.now+=10;
        in.angle=angle/4800;
        int n=tick(&state,in);
        if (state.state!=MOVING) disable_motor();
        if (n) {
            assert(enabled && in.permit);
            angle=(angle+dir*TURN*n+TURN*4800)%(TURN*4800);
        }
    }
}
static void line(const char *cmd) {
    reply[0]=0;
    for (size_t i=0;i<strlen(cmd);++i) receive(cmd+i,1);
    receive("\r\n",2);
    assert(reply[0]);
}
int main(void) {
    init(&state,6,NULL);storage_ok=true;
    cycle(30);
    line("teach");
    const char *marks[]={"mark 1","mark 2","mark G","mark 3","mark 4"};
    for(int i=0;i<5;++i) {
        angle=((TURN-1800+i*1100)%TURN)*4800;
        cycle(30);line(marks[i]);
    }
    line("save");assert(valid_cal(&stored,6));
    init(&state,6,&stored);in.permit=true;cycle(30);
    line("arm +");line("go 1");assert(enabled);
    for(int i=0;i<150 && state.state!=IDLE;++i) {
        cycle(10);line("status");assert(state.state!=FAULT);
    }
    assert(!enabled && !strcmp(position(&state),"1"));
    fputs(reply,stdout);
    line("arm +");line("go 4");cycle(10);line("stop");assert(!enabled && state.state==FAULT);
    in.permit=false;cycle(1);line("reset");
    angle=stored.point[0]*4800;in.permit=true;cycle(30);
    line("arm +");line("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxgo 4");
    assert(!enabled && state.state==FAULT);
    in.permit=false;cycle(1);line("reset");in.permit=true;cycle(30);
    line("arm +");spi_ok=false;line("go 4");
    assert(!enabled && !strcmp(state.fault,"driver"));
    in.permit=false;cycle(1);line("reset");in.permit=true;cycle(30);
    line("arm +");spi_ok=true;usb_ok=false;line("go 4");
    assert(!enabled && !strcmp(state.fault,"usb_tx"));
    puts("USB framing, reboot, motor enable/disable, feedback, stop and driver failures passed");
}
