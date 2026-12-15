"""Generate a US Letter drill guide. Set RIGSWITCH_FONT to a Cyrillic TTF."""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from mounts import PITCH, COLS, ROWS, BOARD_HOLES, X0, Y0, L, W, LEADS, SENSOR_PITCH

font = os.environ.get('RIGSWITCH_FONT', '/System/Library/Fonts/Supplemental/Arial.ttf')
pdfmetrics.registerFont(TTFont('Sans', font))
c = canvas.Canvas('Controller09.pdf', pagesize=letter, invariant=1)
c.setTitle('RigSwitch 0.9 | Carrier and encoder fit guide')
c.setAuthor('RigSwitch contributors')
c.scale(mm, mm)
navy, blue, pale, gray, red = '#132D40', '#006C67', '#E4F3F0', '#526879', '#B43918'


def style(color, width=.22, fill=None):
    c.setStrokeColor(HexColor(color))
    c.setFillColor(HexColor(fill or color))
    c.setLineWidth(width)


def txt(x,y,text,pt=10,col=navy):
    style(col)
    c.setFont('Sans',pt/mm)
    c.drawString(x,y,text)


def cross(x,y,d):
    style(red,.22)
    c.circle(x,y,d/2)
    c.line(x-1.8,y,x+1.8,y)
    c.line(x,y-1.8,x,y+1.8)


def zone(x,y,l,w,label,detail):
    style(blue,.26,pale)
    c.roundRect(x,y,l,w,1.2,fill=1)
    txt(x+1.6,y+w/2+1,label,8.5,blue)
    txt(x+1.6,y+w/2-3,detail,7,gray)


txt(16,263,'RIGSWITCH     /     0.9                                     FIT TEST     •     US LETTER     •     1:1',10,blue)
txt(16,250,'Шаблон макетной платы и датчика',21)
txt(16,241,'Печать в масштабе 100% без подгонки. Сначала проверьте линейкой отрезок внизу листа.',10,gray)
txt(16,228,'01    Макетная плата',13,blue)
txt(16,221,'Вид со стороны компонентов. Красные метки — четыре отверстия под крепёж M2,5.',10)
bx,by = 17,158
style(navy)
c.rect(bx,by,COLS*PITCH,ROWS*PITCH)
for i in range(COLS):
    for j in range(ROWS):
        x,y=bx+(i+.5)*PITCH,by+(j+.5)*PITCH
        if i in (1,COLS-2) and j in (1,ROWS-2):
            cross(x,y,2.7)
        else:
            style(gray,.1)
            c.circle(x,y,.38)
txt(17,212,'81,28 мм   /   32 отверстия',9)
txt(17,152,'50,80 мм   /   20 рядов   /   шаг 2,54 мм',9)
for i,t in enumerate(['Вторые отверстия от каждого края.','Между центрами 73,66 × 43,18 мм.','Крепёжные отверстия Ø2,7 мм.','Оставьте вокруг них свободное место','под головки винтов и стойки Ø6,4 мм.']):
    txt(110,206-i*6,t,10)
txt(110,170,'Сверьте шаг по реальной макетке.',10,red)
txt(110,164,'Края можно подрезать. Положение',10,gray)
txt(110,158,'центров важнее размера полей.',10,gray)
txt(16,139,'02    Пример компоновки в корпусе',13,blue)
txt(16,132,'Контуры модулей условные. Это проверка места, не схема пайки.',10,gray)
c.saveState()
c.translate(16,57)
style(navy,.38)
c.roundRect(0,0,L,W,4.3)
style(gray)
c.rect(X0,Y0,COLS*PITCH,ROWS*PITCH)
for x,y in BOARD_HOLES:cross(x,y,2.7)
zone(5,24,22,20,'XIAO','USB-C влево')
zone(30,8.6,23,21,'TMC2130','радиатор вверх')
zone(28,31.5,47,24,'DC-DC   /   5 В','резерв 47 × 24 мм')
style(blue,1)
c.line(0,34,5,34)
for y,name in zip(LEADS,['Мотор','Датчик','Питание']):
    style(gray,.25)
    for sy in (-5,5):c.rect(93,y+sy-1,4.4,2,fill=1)
    c.line(90,y,111,y)
    txt(113,y-1,name,9)
c.restoreState()
txt(16,50,'108 × 68 × 44 мм   /   Кабели закрепить стяжками в парах пазов у правой стенки.',9,gray)
txt(161,118,'MT6701',11,blue)
txt(161,112,'Проверка шага',9)
style(navy)
c.rect(161,81,23,23)
for sx in (-1,1):
    for sy in (-1,1):cross(172.5+sx*SENSOR_PITCH/2,92.5+sy*SENSOR_PITCH/2,2.2)
txt(161,74,'17 × 17 мм',9)
txt(161,68,'Предварительно',8,red)
txt(16,36,'03    Контроль масштаба',12,blue)
style(navy,.3)
c.line(17,23,117,23)
for k in range(11):c.line(17+10*k,23,17+10*k,28 if k%5==0 else 26)
txt(125,22,'100 мм   /   100 mm',10)
txt(16,11,'RigSwitch contributors     •     CERN-OHL-S-2.0     •     github.com/rigplane/rigswitch',8,gray)
c.save()
