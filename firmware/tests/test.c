#include "control.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

static const char *const names[] = {"1","2","G","3","4"};
static calibration saved;
static controller s;
static sample in;
static bool store(const calibration *c) { saved=*c; return true; }
static bool broken(const calibration *c) { (void)c; return false; }
static void send(const char *line,const char *result) {
    const char *actual = command(&s,line,store);
    if (strcmp(result,actual)) fprintf(stderr,"%s: wanted %s got %s\n",line,result,actual);
    assert(!strcmp(result,actual));
}
static int update(void) {
    in.now+=10;
    return tick(&s,in);
}
static void rest(int target) {
    in.angle=target;
    for (int i=0;i<24;++i) assert(update()==0);
}
static void teach(int dir, int addr) {
    init(&s,addr,NULL);
    in=(sample){.connected=true,.driver_ok=true,.now=UINT32_MAX-1700};
    send("teach","ok");
    send("mark 2","order");
    send("mark 1","unstable");
    for (int i=0;i<NPOS;++i) {
        char line[16];
        snprintf(line,sizeof line,"mark %s",names[i]);
        rest((TURN+150+dir*(i-2)*1280)%TURN);
        send(line,"ok");
        if (i!=4) send("save","calibration");
    }
    assert(!strcmp(command(&s,"save",broken),"storage"));
    assert(s.teaching);
    send("save","ok");
    assert(valid_cal(&saved,addr));
}
static void start(int a,int b,int polarity) {
    init(&s,saved.address,&saved);
    in=(sample){.connected=true,.driver_ok=true,.now=UINT32_MAX-600};
    rest(saved.point[a]);
    assert(!strcmp(position(&s),names[a]));
    send("arm +","inhibit");
    in.permit=true;
    update();
    send("go 2","invalid");
    send(polarity>0?"arm +":"arm -","ok");
    char line[16];
    snprintf(line,sizeof line,"go %s",names[b]);
    send(line,a==b?"already":"ok");
}
static void transition(int a,int b,int polarity) {
    start(a,b,polarity);
    int64_t numerator=in.angle*4800;
    for (int i=0;i<1250 && s.state!=IDLE;++i) {
        assert(!strcmp(position(&s),"?"));
        if (i%10==0) send("status","ok");
        int pulses=update();
        assert(pulses>=0 && pulses<=4);
        assert(s.state!=FAULT);
        numerator += pulses*s.direction*s.polarity*polarity*TURN;
        in.angle=(int)((numerator/4800+TURN)%TURN);
    }
    assert(s.state==IDLE && !strcmp(position(&s),names[b]));
    assert(s.pulses>0 || a==b);
    send("go 1","invalid");
}
static void fault(const char *what) {
    assert(s.state==FAULT && !strcmp(s.fault,what));
    assert(!strcmp(position(&s),"?"));
    assert(update()==0);
    send("arm +","busy");
    in.permit=false;
    update();
    send("reset","ok");
    assert(s.state==IDLE);
}
int main(void) {
    assert(delta(1,16383)==2 && delta(16383,1)==-2);
    for (int i=0;i<TURN;++i) {
        assert(decode_angle(6,i>>6,(i&63)*4+3,0)==i);
        assert(decode_angle(0x46,i>>6,(i&63)*4,0)==i);
        assert(decode_angle(0x36,i>>10,(i>>2)&255,32)==(i&~3));
    }
    for (int k=0;k<8;++k)
        assert((decode_angle(0x36,0,0,k*8)>=0)==(k==4));
    int cases=0;
    int addresses[]={6,0x46,0x36};
    for (int sensor=0;sensor<3;++sensor)
    for (int d=-1;d<=1;d+=2) {
        teach(d,addresses[sensor]);
        for (int a=0;a<5;++a)
        for (int b=0;b<5;++b)
        for (int p=-1;p<=1;p+=2) { transition(a,b,p); ++cases; }
    }
    printf("%d simulated moves/no-ops passed, both polarities, both angle orders, timer rollover\n",cases);
    calibration c=saved;
    assert(!valid_cal(&c,6));
    c.point[3]=c.point[2]; assert(!valid_cal(&c,c.address));
    c=saved; c.point[2]=c.point[0]; assert(!valid_cal(&c,c.address));
    c=saved; c.point[0]=TURN; assert(!valid_cal(&c,c.address));
    c=saved; for(int i=0;i<5;++i)c.point[i]=i*2100;
    assert(!valid_cal(&c,c.address));
    init(&s,0,NULL);send("teach","inhibit");
    init(&s,saved.address,&saved);
    in.permit=true; rest(saved.point[0]+200);send("arm +","inhibit");
    rest(saved.point[0]);send("arm +","ok");
    for(int i=0;i<1000;++i)assert(!update());
    fault("arm_expired");
    start(0,4,1); in.angle=INVALID; assert(!update());fault("encoder");
    start(0,4,1); in.permit=false; assert(!update());fault("inhibit");
    start(0,4,1); in.connected=false; assert(!update());fault("inhibit");
    start(0,4,1); in.driver_ok=false; assert(!update());fault("driver");
    start(0,4,1); in.now+=100; assert(!update());fault("timing");
    start(0,4,1); in.angle+=600; assert(!update());fault("angle_jump");
    start(0,4,1); in.angle-=80; assert(!update());fault("direction");
    start(0,4,1); for(int i=0;i<22;++i)update();fault("no_progress");
    start(0,4,1); for(int i=0;i<61;++i){in.angle+=10; update();}fault("heartbeat");
    start(0,4,1); send("stop","ok");fault("stopped");
    start(0,4,1); s.pulses=2600; assert(!update());fault("limit");
    start(0,1,1); in.angle+=500; update(); in.angle+=500; update();
    in.angle+=370;assert(!update());fault("overshoot");
    start(0,1,1); in.angle+=500; update(); in.angle+=500; update();
    in.angle+=280; assert(!update()); assert(s.state==SETTLING);
    in.angle-=140; for(int i=0;i<40;++i)assert(!update());fault("not_seated");
    send("teach","ok");send("mark 1","ok");send("stop","ok");fault("stopped");
    assert(!valid_cal(&s.cal,s.address));
    puts("Calibration, persistence rejection, encoder decoding and fault tests passed");
}
