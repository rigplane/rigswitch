#include "local.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

static local_drive drive;
static sample in;
static calibration saved;
static bool save_points(const calibration *c) { saved=*c; return true; }

static void send(const char *cmd,const char *expected) {
    local_command(&drive,cmd,save_points);
    if (strcmp(drive.result,expected)) fprintf(stderr,"%s expected %s got %s\n",cmd,expected,drive.result);
    assert(!strcmp(drive.result,expected));
}
static int cycle(bool clear) {
    in.now+=10;
    return local_tick(&drive,in,clear);
}
static void idle(int angle) {
    in.angle=angle;
    for (int i=0;i<25;++i) assert(cycle(true)==0);
}
static void ready(int polarity) {
    local_init(&drive,6,&saved,polarity);
    in=(sample){.permit=true,.driver_ok=true,.connected=true,.now=UINT32_MAX-450};
    idle(saved.point[0]);
    assert(drive.motor.state==IDLE);
}
static void run(void) {
    ready(1);
    send("arm","ok");
    send("go 4","ok");
    assert(drive.motor.state==MOVING);
}
int main(void) {
    local_init(&drive,6,NULL,0);
    in=(sample){.connected=true,.driver_ok=true};
    send("teach","offline");
    assert(!cycle(true));
    send("teach","ok");
    for (int i=0;i<5;++i) {
        idle((15400+1200*i)%TURN);
        send("mark","ok");
    }
    send("mark","order");
    send("save","ok");
    ready(0);
    send("arm","monitor_only");
    send("arm +","invalid");
    send("go 4","not_armed");
    assert(drive.motor.state==IDLE);

    ready(-1);
    assert(!cycle(false));send("arm","tx_inhibit");
    assert(!cycle(true));send("arm","ok");assert(drive.motor.polarity==-1);
    assert(!cycle(false));assert(!strcmp(drive.motor.fault,"tx_inhibit"));
    ready(1);
    in.connected=false;assert(!cycle(true));send("arm","offline");
    in.connected=true;assert(!cycle(true));send("arm","ok");
    in.connected=false;assert(!cycle(true));assert(drive.motor.state==FAULT);
    in.connected=true;assert(!cycle(true));send("go 4","not_armed");

    // Committed move completes without a client. No remote heartbeat is faked.
    run();
    in.connected=false;
    int angle=in.angle*4800;
    for (int i=0;i<1200 && drive.motor.state!=IDLE;++i) {
        const int pulses=cycle(true);
        assert(drive.motor.state!=FAULT);
        angle=(angle+pulses*TURN)%(TURN*4800);
        in.angle=angle/4800;
    }
    assert(drive.motor.state==IDLE && !strcmp(position(&drive.motor),"4"));
    in.connected=true;idle(in.angle);send("go 1","not_armed");
    run();in.connected=false;
    assert(cycle(true)>0);assert(!cycle(false));assert(!strcmp(drive.motor.fault,"tx_inhibit"));
    run();in.connected=false;in.angle=INVALID;
    assert(!cycle(true));assert(!strcmp(drive.motor.fault,"encoder"));
    run();in.connected=false;in.permit=false;
    assert(!cycle(true));assert(!strcmp(drive.motor.fault,"inhibit"));
    run();in.connected=false;
    for(int i=0;i<22;++i)cycle(true);
    assert(!strcmp(drive.motor.fault,"no_progress"));
    run();send("go 2","not_armed");assert(drive.motor.target==4);
    send("stop","ok");assert(!cycle(true));assert(drive.motor.state==FAULT);
    in.permit=false;assert(!cycle(true));send("reset","ok");
    assert(drive.motor.state==IDLE);
    puts("ESPHome local policy passed: monitor, calibration, API loss before/during motion, inhibit, stop and faults");
}
