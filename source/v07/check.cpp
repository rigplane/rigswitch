#include <cmath>
#include <cstdio>
#include <algorithm>
#include <vector>
using namespace std;
struct V{
 double x,y,z;
 V operator-(V a)const{return{x-a.x,y-a.y,z-a.z};}
 double dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 V cross(V a)const{return{y*a.z-z*a.y,z*a.x-x*a.z,x*a.y-y*a.x};}
};
struct Tri{V v[3];V lo,hi;
void bounds(){lo=hi=v[0];for(auto p:v){lo={min(lo.x,p.x),min(lo.y,p.y),min(lo.z,p.z)};hi={max(hi.x,p.x),max(hi.y,p.y),max(hi.z,p.z)};}}
bool edge(V a,V b)const{
 V d=b-a,e=v[1]-v[0],f=v[2]-v[0],h=d.cross(f),s=a-v[0];
 double det=e.dot(h);if(fabs(det)<1e-11)return false;
 double u=s.dot(h)/det;if(u<0||u>1)return false;
 V q=s.cross(e);double t=d.dot(q)/det;
 if(t<0||u+t>1)return false;
 double r=f.dot(q)/det;return r>1e-9&&r<1-1e-9;
}
bool hit(const Tri& b)const{
 if(hi.x<b.lo.x||hi.y<b.lo.y||hi.z<b.lo.z||lo.x>b.hi.x||lo.y>b.hi.y||lo.z>b.hi.z)return false;
 for(int i=0;i<3;i++)if(edge(b.v[i],b.v[(i+1)%3])||b.edge(v[i],v[(i+1)%3]))return true;
 return false;
}};
vector<Tri> readMesh(const char* file){
 FILE*f=fopen(file,"rb");if(!f)abort();fseek(f,80,0);int n;fread(&n,4,1,f);vector<Tri> a(n);
 for(auto &t:a){float b[12];fread(b,4,12,f);fseek(f,2,1);for(int i=0;i<3;i++)t.v[i]={b[3+3*i],b[4+3*i],b[5+3*i]};}fclose(f);double x=0,y=0;for(auto t:a)for(auto p:t.v){x=max(x,p.x);y=max(y,p.y);}for(auto &t:a)for(auto &p:t.v){p.x-=x/2;p.y-=y/2;}return a;
}
vector<Tri> orient(const vector<Tri>&src,bool wheel,double ang,double shift,double tilt=0){
 double c=cos(ang),s=sin(ang);vector<Tri> out;
 for(Tri t:src){
  for(auto&p:t.v){auto [x,y,z]=p;
   if(wheel){
    double u=x*c-y*s;
    p={u*cos(tilt)-z*sin(tilt),x*s+y*c,u*sin(tilt)+z*cos(tilt)-14+shift};
   }
   else p={37.4-z,y*c-x*s,y*s+x*c};
  }t.bounds();
  if(t.hi.x>18.99&&t.lo.z< -4.0&&t.hi.z> -10.1&&t.lo.y<10&&t.hi.y> -10)out.push_back(t);
 }return out;
}
int main(){
 auto a=readMesh("Print/Gear54.stl"),b=readMesh("Print/Gear18.stl");int bad=0;
 for(double offset:{0.,.1,.2,.25,.30,.4})for(double phase:{0.,-4.,4.}){
  int hits=0;
  for(int i=0;i<=180;i++){
   double q=i*(2*M_PI/54)/180;
   auto A=orient(a,true,q,offset),B=orient(b,false,q*3+phase*M_PI/180,0);
   bool h=false;for(auto &x:A){for(auto &y:B)if(x.hit(y)){h=true;break;}if(h)break;}
   hits+=h;
  }
  printf("axial lift %.2f mm, phase %+.1f deg: %d / 181 intersecting\n",offset,phase,hits);
  if(phase ? hits!=181 : (offset<=.25 ? hits!=0 : hits==0))bad++;

 }
 // Rigid stack tipping against the thrust ring and the opposite lower collar flat.
 // Direction of rising rim points at the pinion. No lateral translation or compliance.
 for(double gap:{.08,.10,.12,.14,.16,.18,.20,.24}){
  double tilt=atan(gap/(15+7.5));
  int hits=0;
  for(int i=0;i<=180;i++){
   double q=i*(2*M_PI/54)/180;
   auto A=orient(a,true,q,15*sin(tilt),tilt),B=orient(b,false,q*3,0);
   bool h=false;for(auto &x:A){for(auto &y:B)if(x.hit(y)){h=true;break;}if(h)break;}
   hits+=h;
  }
  if(gap<=.12 ? hits!=0 : (gap>=.20 && hits==0))bad++;
  printf("end float %.2f mm, tilt %.3f deg: %d / 181 intersecting\n",gap,tilt*180/M_PI,hits);
 }
 return bad;
}
