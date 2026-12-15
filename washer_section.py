"""RigSwitch 0.7, washer fit detail. CERN-OHL-S-2.0."""
from pathlib import Path
from math import pi,cos,sin
svg=['<svg width="1160" height="685" viewBox="0 0 1160 685" xmlns="http://www.w3.org/2000/svg">']
def rect(x,y,w,h,col,r=0):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{col}"/>')
def dot(x,y,r,col):
 svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
def tx(x,y,label,size=18,col='#16334A',bold=400,anchor='start'):
 svg.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" text-anchor="{anchor}" font-weight="{bold}" font-size="{size}" fill="{col}">{label}</text>')
def path(points,col,w=1.6,dash=''):
 svg.append(f'<polyline points="{" ".join("%g,%g"%p for p in points)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash or "none"}"/>')
navy='#193348';silver='#778B9D';blue='#28569D';gold='#DE7621';teal='#0C8175';bg='#F2F5F8'
rect(0,0,1160,685,bg)
tx(40,45,'RigSwitch    /    0.7     •     Ручная проверка',19,teal,700)
tx(40,96,'Как закрепить большую шестерню',37,navy,700)
rect(35,125,730,420,'#ffffff',16)
rect(783,125,342,420,'#ffffff',16)
tx(62,164,'Разрез по оси вала',21,navy,700)
tx(808,164,'Вид сверху',21,navy,700)
# Through flats, 17 pixels per millimetre. Small M3 washer shown as an example.
cx=248
s=17
y=305
for sign in (-1,1):
 def bar(a,b,c,d,col):
  rect(cx+(a if sign==1 else -b)*s,y+c*s,(b-a)*s,(d-c)*s,col)
 bar(5.17,10.9,0,6.65,gold)
 bar(1.28,5,.37,6.65,teal)
 bar(1.28,6,6.65,10.2,teal)
 bar(1.7,8,-2.4,0,blue)
 bar(1.6,3.6,-3.2,-2.4,silver)
rect(cx-1.5*s,y-3.2*s,3*s,10*s,navy)
rect(cx-2.8*s,y-6.2*s,5.6*s,3*s,navy,5)
path([(cx,183),(cx,497)],'#ACC0D0',1.4,'6 5')
for n,(x,py,ty,title,subtitle,c) in enumerate([
(285,218,202,'Винт M3 × 10','С плоской опорой под головкой',navy),
(304,257,267,'Малая металлическая шайба','Распределяет усилие винта',silver),
(370,283,328,'Печатная шайба Ø16 × 2,4','Перекрывает шестигранник',blue),
(409,376,396,'Большая шестерня','Зубья за пределами разреза',gold),
(326,446,464,'Выходной вал','Винт входит в резьбу вала',teal)]):
 path([(x,py),(435,py),(461,ty-5),(475,ty-5)],c,2)
 dot(x,py,4,'#fff');dot(x,py,2.5,c)
 tx(483,ty,title,18,c,700);tx(483,ty+24,subtitle,16,navy)
tx(63,521,'Размер малой шайбы показан условно. Все размеры в мм.',16,silver)
# Plan: dashed outline of the wheel opening below the wide washer.
cx,cy=954,313
dot(cx,cy,125,gold)
dot(cx,cy,104,blue)
r=13*10.34/(2*cos(pi/6))
path([(cx+r*cos(i*pi/3),cy+r*sin(i*pi/3)) for i in range(7)],'white',2,'6 5')
dot(cx,cy,3.6*13,silver)
dot(cx,cy,1.7*13,'#fff')
tx(cx,468,'Пунктир — край отверстия',17,navy,700,'middle')
tx(cx,495,'За каждым углом остаётся',16,navy,400,'middle')
tx(cx,517,'около 2 мм опоры.',16,navy,400,'middle')
rect(35,565,1090,93,'#DCEFEB',13)
tx(61,600,'Снизу вверх — шестерня, широкая печатная шайба, малая металлическая, винт.',22,navy,700)
tx(61,633,'Подтяни без прогиба пластика. Проверь рукой полный оборот в обе стороны при отключённом моторе.',19,navy)
svg.append('</svg>')
Path('WasherStack07.svg').write_text('\n'.join(svg))
