"""Assembly sheets, US Letter. Run after v08/world.py. CERN-OHL-S-2.0.
Set RIGSWITCH_FONT and RIGSWITCH_BOLD to Cyrillic TrueType fonts if needed.
"""
import os
from pathlib import Path
from math import hypot, ceil, floor
import numpy as np
import trimesh
from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from mounts import arm, post, pin, block, ARM_Z, DECK, POST_X, POST_Y, SENSOR_PITCH
from magnet_cap import make_cap, SEAT, TOP, FLOOR, POCKET_R, MAGNET_D, MAGNET_H, THROAT, START

ink='#142F43'
muted='#475F72'
teal='#006E68'
green='#388249'
terra='#B3451A'
blue='#2758A0'
gray='#D2DFE7'
paper='#F2F6F8'
white='#FFFFFF'
gold='#D98711'
out=Path('Print')
out.mkdir(exist_ok=True)
for family,env,name in [('R','RIGSWITCH_FONT','Arial'),('B','RIGSWITCH_BOLD','Arial Bold')]:
    pdfmetrics.registerFont(TTFont(family,os.getenv(env,'/System/Library/Fonts/Supplemental/'+name+'.ttf')))
c=canvas.Canvas(str(out/'EncoderAssembly09.pdf'),pagesize=(792,612),invariant=1)
c.setTitle('RigSwitch 0.9 • DELTA-4 | Мостик датчика и магнит')
c.setAuthor('RigSwitch contributors')
def txt(x,y,s,sz=10,col=ink,b=True,align='left',limit=None):
    font='B' if b else 'R'
    if limit and pdfmetrics.stringWidth(s,font,sz)>limit:
        print('Wide',round(pdfmetrics.stringWidth(s,font,sz)-limit,1),s)
    c.setFillColor(HexColor(col)); c.setFont(font,sz)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,612-y,s)
def box(x,y,w,h,color,edge=None,r=0):
    c.setFillColor(HexColor(color));c.setLineWidth(.7);c.setStrokeColor(HexColor(edge or color))
    c.roundRect(x,612-y-h,w,h,r,fill=1,stroke=int(bool(edge)))
def line(a,b,color=muted,lw=.8,dash=()):
    c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.setDash(dash)
    c.line(a[0],612-a[1],b[0],612-b[1]);c.setDash()
def poly(points,col,edge=None):
    p=c.beginPath();p.moveTo(points[0][0],612-points[0][1])
    for x,y in points[1:]:p.lineTo(x,612-y)
    p.close();c.setLineWidth(.7);c.setStrokeColor(HexColor(edge or col));c.setFillColor(HexColor(col))
    c.drawPath(p,fill=1,stroke=int(bool(edge)))
def dot(x,y,r,col,edge=None):
    c.setFillColor(HexColor(col));c.setLineWidth(.8);c.setStrokeColor(HexColor(edge or col))
    c.circle(x,612-y,r,fill=1,stroke=int(bool(edge)))
def arrow(a,b,col=ink,sw=1.1,sz=5):
    x,y=b; dx=x-a[0]; dy=y-a[1]; k=sz/hypot(dx,dy);u,v=dx*k,dy*k
    line(a,b,col,sw)
    poly([b,(x-u+v*.45,y-v-u*.45),(x-u-v*.45,y-v+u*.45)],col)
def num(x,y,i,color):
    dot(x,y,10.7,white);dot(x,y,9.4,color)
    txt(x,y+3.7,str(i),10,white,True,'center')
def header(i,title,sub):
    box(28,24,10,10,teal)
    txt(46,33,'RIGSWITCH    /    DELTA-4     •     0.9',10,teal)
    txt(764,33,'MT6701     /     MAGNETCAP415                         %02d   /   02'%i,9,muted,True,'right')
    txt(28,64,title,24)
    txt(28,84,sub,11,muted,False)
    line((28,96),(764,96),gray)
def footer():
    line((28,567),(764,567),gray)
    txt(28,584,'RIGPLANE  /  RIGSWITCH      •      CERN-OHL-S-2.0',8,muted)
    txt(764,584,'Размеры в мм    /    Схема без масштаба    /    Ручная примерка',9,muted,False,'right')
    c.showPage()

def solid(m):
    a=m.to_mesh()
    return trimesh.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
capz=18.25+2.4-SEAT
gap=ARM_Z-1.6-1.75-(capz+FLOOR+MAGNET_H)
assert np.isclose(gap,1.02) and np.isclose(POCKET_R,2.075)
def scene():
    items=[]
    def add(m,color,z=0):
        if not isinstance(m,trimesh.Trimesh):m=solid(m)
        items.append((m.copy().apply_translation([0,0,z]),color))
    for n,col in dict(Deck='7896AC',Guide='B5BCC1',Thrust='B7C4C9',Gear54='F5AF4A',
                      Gear18='EC8D40',MotorPlate='708CA1',REF_Motor='415365',
                      REF_Shaft='ABBCC6',Retainer='3176BC',Output='718895').items():
        add(trimesh.load('../v08/Assembly/'+n+'.stl'),col)
    # Show only the part of the lower frame directly under the deck.
    from mounts import M
    import manifold3d as md
    for lower in ['Left16','Right18']:
        m=trimesh.load('../v08/Assembly/'+lower+'.stl')
        base=M(md.Mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32)))
        add(base ^ block(-34,-32,-7,119,64,7),'536F86')
    def screw(x,y,z,d,length,up=False):
        h=d
        a=pin(x,y,z,z+length,d) if up else pin(x,y,z-length,z,d)
        z0=z-h if up else z
        head=pin(x,y,z0,z0+h,1.85*d)
        head-=pin(x,y,z0-.1 if up else z0+.6*h,z0+.4*h if up else z0+h+.1,.88*d)
        add(head+a,'94A1B3')
    for y in [-POST_Y,POST_Y]:
        add(post().translate((0,y,DECK)),'12A99D')
        screw(-16,y,6.4,3,12)
        add(pin(-26,y,102,102.6,7)-pin(-26,y,101,103,3.3),'A6B7C4')
        screw(-26,y,113,3,8)
    add(pin(0,0,20.65,21.45,7.2),'C0CCD9')
    screw(0,0,21.45,3,10)
    add(make_cap(),'407FD0',capz+13)
    add(pin(0,0,capz+FLOOR,capz+FLOOR+MAGNET_H,MAGNET_D),'D8592D',22)
    board=block(-11.5,-11.5,67.4,23,23,1.6)
    for x in [-8.5,8.5]:
        for y in [-8.5,8.5]:
            board-=pin(x,y,66,70,2.4)
            screw(x,y,57.4,2,5,True)
    add(board,'439553')
    add(block(-3,-2,65.65,6,4,1.75),'273545')
    for x in np.arange(-2,3)*2.54:
        add(pin(x,6.6,69,74,1.1),'DEA445')
    add(arm(),'13AA9D',92)
    return items

def render():
    # Orthographic depth raster with edge shading, sampled above print resolution.
    def unit(a):return np.array(a)/np.linalg.norm(a)
    eye=unit([-.43,-1,.39]);right=unit(np.cross([0,0,1],eye));up=np.cross(eye,right)
    rot=np.array([right,-up,eye]).T
    objs=scene()
    points=np.vstack([m.vertices@rot for m,_ in objs])
    W,H=432,413
    scale=min((W-56)/np.ptp(points[:,0]),(H-24)/np.ptp(points[:,1]))
    center=(points.min(0)+points.max(0))/2
    def proj(p):return (np.array(p)@rot-center)*scale+[W/2,H/2,0]
    factor=4
    w,h=W*factor,H*factor
    buf=np.full((h,w),-1e5,np.float32)
    rgb=np.zeros((h,w,3),np.uint8)
    rgb[:]=[242,246,248]
    for m,col in objs:
        vertices=proj(m.vertices)*factor
        normals=m.face_normals
        light=.51+.55*np.maximum(0,normals@unit([-.45,-.55,1]))+.19*np.maximum(0,normals@unit([1,.4,.6]))
        colors=np.minimum(255,light[:,None]*np.array(list(bytes.fromhex(col)))+3).astype('uint8')
        for i in np.where(normals@eye>1e-7)[0]:
            a,b,d=vertices[m.faces[i]]
            x,y,z=a
            A,B,C=b-a;D,E,F=d-a
            det=A*E-B*D
            if abs(det)<1e-8:continue
            for j in range(ceil(min(y,b[1],d[1])),floor(max(y,b[1],d[1]))+1):
                xs=[]
                for v,u in [(a,b),(b,d),(a,d)]:
                    if v[1]!=u[1] and min(v[1],u[1])<=j<=max(v[1],u[1]):
                        xs.append(v[0]+(u[0]-v[0])*(j-v[1])/(u[1]-v[1]))
                if len(xs)<2:continue
                lo,hi=ceil(min(xs)),floor(max(xs))+1
                if hi<=lo: continue
                depth=z+((np.arange(lo,hi)-x)*(E*C-B*F)+(j-y)*(A*F-D*C))/det
                sel=depth>buf[j,lo:hi]
                buf[j,lo:hi][sel]=depth[sel];rgb[j,lo:hi][sel]=colors[i]
    for step in [2,6,13,26]:
        for axis in [0,1]:
            for side in [step,-step]:
                mask=(buf>-1e4)&(np.roll(buf,side,axis)-buf>step*1.35)
                rgb[mask]=(rgb[mask]*.936).astype('uint8')
    img=Image.fromarray(rgb).resize((W*3,H*3),Image.Resampling.LANCZOS)
    img.save(out/'EncoderView.png')

def first():
    header(1,'Как собрать площадку датчика','Отключите питание и ВЧ-кабели. Снимите раму с переключателя и положите её шестернёй вверх, мотором вправо.')
    box(28,109,432,413,paper)
    c.drawImage(ImageReader(str(out/'EncoderView.png')),28,612-109-413,432,413)
    def tag(x,y,ex,ey,i,col,s,align='left'):
        line((x,y),(ex,ey),col,1)
        dot(ex,ey,2.4,col,white)
        num(x,y,i,col)
        txt(x+(15 if align=='left' else -15),y+3.5,s,10,col,True,align)
    tag(55,372,78,375,1,teal,'')
    txt(38,339,'Стойки',10,teal)
    tag(54,316,158,350,2,blue,'')
    txt(43,299,'Колпачок',10,blue)
    tag(260,254,211,270,3,green,'Плата снизу')
    tag(260,181,212,199,4,teal,'Мостик')
    tag(260,133,140,175,5,ink,'Винты с шайбами')
    txt(252,150,'2 × M3 × 8',9,muted,False)
    txt(280,231,'Окно J1',9.5,ink)
    line((275,228),(244,228),ink);line((244,228),(173,189),ink)
    dot(173,189,2,ink,white)
    txt(45,271,'4 × M2 × 5',9.5,muted)
    arrow((103,269),(142,285),muted)
    txt(45,283,'снизу вверх',9,muted,False)
    line((182,314),(188,323),terra)
    txt(189,329,'Магнит',9.5,terra)
    txt(322,347,'МОТОР',11,white)
    txt(270,494,'2 × M3 × 12',10,ink)
    line((265,491),(228,491),ink);arrow((228,491),(165,455),ink)
    txt(30,539,'Детали разнесены по высоте. Цвета условные.',9.5,muted,False)
    txt(30,552,'Головки винтов на лапках должны быть не выше 3 мм.',9.5,muted,False)
    def step(i,y,title,lines,color):
        num(490,y-4,i,color)
        txt(508,y,title,12,color,limit=256)
        for j,t in enumerate(lines):
            txt(508,y+17+13*j,t,10.4,ink,False,limit=257)
    step(1,124,'Закрепите обе стойки',[
        'Нарежьте M3 сверху в стойках. Слева на раме',
        'замените два M3 × 10 на M3 × 12. Поставьте',
        'лапки под головки, обе направьте вправо,',
        'к колесу. Если колесо мешает, снимите его.',
        'Наживите мостик для выравнивания стоек,',
        'подтяните лапки и снова снимите мостик.'],teal)
    step(2,232,'Поставьте колпачок с магнитом',[
        'Верните колесо и верхнюю шайбу Ø16.',
        'Поверх неё поставьте малую шайбу и винт',
        'M3 × 10. Накройте их широким концом',
        'колпачка. Магнит вставьте сверху в гнездо.',
        'Проверьте, что колпачок вращается с валом.'],blue)
    step(3,326,'Прикрутите плату к мостику',[
        'Сначала сверьте отверстия с платой. Резьбу',
        'M2 нарежьте в четырёх отверстиях Ø1,65.',
        'Плата под мостиком, чипом к магниту.',
        'J1 выведите вверх через окно. Четыре винта',
        'M2 × 5 вкрутите со стороны микросхемы.'],green)
    step(4,420,'Установите мостик',[
        'Поверните мостик ушками влево, к стойкам.',
        'Поставьте ушки на стойки. Наживите сверху',
        'два M3 × 8 с плоскими шайбами Ø7.',
        'Провода закрепите стяжкой через пару',
        'узких прорезей и отведите влево от зубьев.'],teal)
    step(5,514,'Совместите оси и подтяните винты',[
        'Сдвиньте мостик в пределах отверстий Ø4,6.',
        'Центр чипа должен быть над магнитом.',
        'Зазор и проверка вращения — на листе 2.'],ink)
    footer()

def plan():
    # Plan looking down, +X toward motor and +Y toward the connector.
    X,Y,S=237,278,3.88
    def p(x,y):return X+x*S,Y-y*S
    def rect(x,y,dx,dy,color,edge=None,r=0):
        box(*p(x,y+dy),dx*S,dy*S,color,edge,r*S)
    def circ(x,y,d,col,edge=None):dot(*p(x,y),S*d/2,col,edge)
    rect(-34,-32,69,64,paper,gray,2)
    circ(0,0,54.5,'#F9E8CD','#D69C49')
    rect(19,-9,15,18,'#F2C586','#D69C49',1)
    rect(32,-27,3,54,'#91A6B6')
    for y in [-24,24]:
        rect(-31,y-4,19,8,'#9ACAC3',teal,3.5)
        rect(-31,y-4,10,8,teal,None,2)
        circ(-16,y,5.6,white,teal); circ(-16,y,2.5,teal)
    # Projected silhouette of bridge, with mounting holes and cable slots.
    shell=arm().slice(2).to_polygons()
    for i,pts in enumerate(sorted(shell,key=lambda a:-abs(np.ptp(a[:,0])*np.ptp(a[:,1])))):
        poly([p(x,y) for x,y in pts],white if i else '#C1E9E4',teal)
    for y in [-24,24]:
        circ(-26,y,4.6,white,teal)
        x0,y0=p(-26,y)
        line((x0-4,y0),(x0+4,y0),teal)
        line((x0,y0-4),(x0,y0+4),teal)
    for x in [-11.5,11.5]:
        line(p(x,-11.5),p(x,11.5),green,.9,(3,2))
        line(p(-11.5,x),p(11.5,x),green,.9,(3,2))
    for x in [-8.5,8.5]:
        for y in [-8.5,8.5]:circ(x,y,1.65,white,green)
    for x in np.arange(-2,3)*2.54:circ(x,6.6,1.2,gold)
    circ(0,0,3.98,'#FFD3BD',terra)
    line(p(-4,0),p(4,0),terra);line(p(0,-3.5),p(0,3.5),terra)
    for y in [-24,24]:
        line(p(-39,y),p(-31.3,y),muted,.6)
    arrow(p(-38,0),p(-38,24),muted);arrow(p(-38,0),p(-38,-24),muted)
    box(52,Y-11,33,22,white)
    txt(69,Y+4,'48',12,ink,True,'center')
    txt(84,137,'Между стойками',9,muted)
    txt(249,137,'К мотору',10,ink)
    arrow((304,133),(366,133),ink)
    txt(252,193,'J1',10,teal,True,'center')
    arrow((254,197),(254,244),teal)
    txt(315,169,'Лапка',9.5,teal)
    arrow((309,165),(190,181),teal)
    txt(327,336,'Ось',9.5,terra)
    arrow((321,332),(247,284),terra)
    for x in [-8.5,8.5]:line(p(x,-10),p(x,-20.5),green,.55)
    arrow(p(-15,-19),p(-8.5,-19),green);arrow(p(15,-19),p(8.5,-19),green)
    box(X-12,Y+19*S-8,24,15,'#F9E8CD')
    txt(X,Y+19*S+3,'17',10,green,True,'center')
    txt(253,385,'Плата под мостиком',9.5,green,True,'center')
    txt(253,397,'23 × 23 • шаг 17 × 17',9.5,green,False,'center')

def section():
    # Section on the output axis. The centre screw and magnet are solid.
    X,Y,S=547,165,10.2
    def q(x,z):return X+x*S,Y+(39-z)*S
    def r(x,z,w,h,color,edge=None):
        box(*q(x,z+h),S*w,S*h,color,edge)
    def label(x,z,tx,ty,name,col=ink):
        a=q(x,z)
        line(a,(tx-7,ty-3),col,.75)
        dot(*a,2.2,col,white)
        txt(tx,ty,name,9.6,col,True,limit=764-tx)
    r(-12.5,35,25,4,'#BCE5E2',teal)
    r(-11.5,33.4,23,1.6,'#82C18A',green)
    r(-3,31.65,6,1.75,ink)
    r(-11,16.25,22,2,'#F4CA8F','#B98330')
    r(-5.15,16.25,10.3,2,'#9CAEBB')
    for side in [-1,1]:
        def tab(a,b,z,h,col,edge):
            r(min(side*a,side*b),z,b-a,h,col,edge)
        tab(1.7,8,18.25,2.4,'#ADCDF9',blue)
        tab(1.7,3.6,20.65,.8,'#C0CAD2',muted)
        pts=[(9.55,0),(9.8,.25),(9.8,3),(5.5,8.4),(5.5,12),
             (POCKET_R+.25,12),(POCKET_R,11.75),(POCKET_R,FLOOR),(1,FLOOR),
             (1,THROAT),(8.1,START),(8.1,.3),(8.4,0)]
        poly([q(side*x,z+capz) for x,z in pts],'#82AEED',blue)
    r(-1.5,16.25,3,5.2,'#8799AD',muted)
    r(-2.8,21.45,5.6,3,'#8799AD',muted)
    r(-MAGNET_D/2,capz+FLOOR,MAGNET_D,MAGNET_H,'#F67F4F',terra)
    line(q(0,40.4),q(0,15.1),muted,.65,(5,2,1,2))
    txt(547,148,'Общая ось',9,muted,False,'center')
    txt(440,189,'Мостик  4',10,teal)
    txt(440,217,'Плата  1,6',9.2,ink)
    txt(547,235,'ЧИП',8,white,True,'center')
    label(1.2,29.5,647,269,'Магнит  3,98 × 1,98',terra)
    label(4,27.1,647,294,'Колпачок',blue)
    label(1.7,23.6,677,321,'M3 × 10',ink)
    label(3.2,21.1,677,342,'Шайба Ø7,2',muted)
    label(6.4,19.3,677,367,'Ø16 × 2,4',blue)
    label(8.6,17.4,677,393,'Шестерня','#86571B')
    for z in [31.65,30.63]:line(q(-2,z),q(-10,z),terra,.7)
    arrow(q(-8.1,33.2),q(-8.1,31.65),terra,.9,4)
    arrow(q(-8.1,29.1),q(-8.1,30.63),terra,.9,4)
    txt(411,253,'1,02',13,terra)
    line((442,249),q(-8.1,31.14),terra)
    txt(418,292,'Широким',9.5,blue)
    txt(418,305,'краем вниз',9.5,blue)
    arrow((451,311),(451,341),blue,1.1,5)
    txt(547,411,'Винт показан частично. Зазор рассчитан по модели.',9,muted,False,'center')
def second():
    header(2,'Как выставить датчик над магнитом','Ориентир для сборки — центр микросхемы. Окно для контактов J1 находится сбоку от оси.')
    txt(28,117,'01    Вид сверху  /  положение стоек',12,teal)
    txt(405,117,'02    Разрез по оси  /  высота датчика',12,teal)
    line((391,110),(391,415),gray)
    plan();section()
    box(28,425,354,125,paper,None,6)
    box(401,425,363,125,'#EDF7F5',None,6)
    txt(41,446,'Перед нарезанием резьбы',12,ink)
    txt(415,446,'Проверка без питания мотора',12,teal)
    for x,lines in [(41,[
        'Приложите плату к нижней стороне мостика. Размеры',
        '23 × 23 и шаг 17 × 17 предварительные. Проверьте все',
        'четыре отверстия и совпадение J1 с окном 13,8 × 5,6.',
        'Плата должна лежать ровно. Если мешают выводы или',
        'пайка, не стягивайте детали винтами. Высота стоек',
        'над верхней плоскостью основания — 31 мм.']),
        (415,[
        'Зазор 1,02 мм измеряется от магнита до корпуса чипа.',
        'Проверьте его при медленном вращении. Если зазор мал,',
        'подложите одинаковые прокладки под оба ушка мостика.',
        'Сделайте метку на колпачке и колесе. При повороте',
        'метки должны оставаться на одной линии. До надёжной',
        'фиксации колпачка и магнита мотор не включайте.'])]:
        for i,s in enumerate(lines):txt(x,464+i*14,s,10.4,ink,False,limit=328)
    footer()

if __name__=='__main__':
    render()
    first()
    second()
    c.save()
