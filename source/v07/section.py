"""Schematic through the bearing. Exaggerated play, simplified teeth, colours by part."""
from pathlib import Path
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="694" viewBox="0 0 1120 694">']
def rect(x,y,w,h,c,r=0):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def text(x,y,label,size=18,colour='#142f41',bold=400):
 svg.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{bold}" fill="{colour}">{label}</text>')
def line(x,y,a,b,c='#667888',w=1.5):
 svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}" fill="none"/>')
ink='#173348'
teal='#128579'
metal='#657989'
gold='#cc8e20'
orange='#e77221'
blue='#265879'
ring='#615ab6'
rect(0,0,1120,694,'#f4f7fa')
text(36,50,'RigSwitch   /   0.7',21,blue,700)
text(36,95,'Как зафиксировать большую шестерню',34,ink,700)
text(36,129,'Разрез по оси выхода. Зазоры увеличены, зубья показаны условно.',19,metal)
rect(32,157,595,408,'white',17)
for side in [-1,1]:
 def span(x,y,w,h,c):rect(329+(x if side==1 else -x-w),y,w,h,c)
 span(102,377,178,40,blue)
 span(61,317,149,60,gold)
 span(61,376,39,81,gold)
 span(63,299,87,16,ring)
 span(52,231,142,66,orange)
 span(194,259,72,38,orange)
 for i in (197,222,247):span(i,224,19,36,orange)
 span(16.5,219,53.5,10,metal)
 span(12.8,235,37.2,62,teal)
 span(12.8,297,46.2,172,teal)
 span(12.8,469,62.2,40,teal)
 span(154,337,30,80,metal)
 span(141,417,56,24,metal)
rect(314,219,30,100,ink)
rect(301,194,56,25,ink,4)
line(329,171,329,538,'#96aab7',1)
for y,c,main,extra in [
 (193,metal,'1   Стальная шайба Ø14 × 1 мм','Сверху, под винт M3 × 10.'),
 (261,orange,'2   Колесо на 54 зуба','Плоской стороной вниз.'),
 (329,ring,'3   Печатное кольцо Ø30 × 1,6 мм','Между колесом и фланцем втулки.'),
 (397,gold,'4   Одна направляющая втулка','Фланец сверху, узкая часть вниз.'),
 (465,blue,'5   Основание','Четыре винта M3 × 8 снизу во втулку.'),
 (533,teal,'6   Выходной вал','Вставить снизу малым шестигранником.')]:
 rect(654,y-19,6,48,c,3)
 text(676,y,main,20,ink,700)
 text(706,y+25,extra,17,metal)
line(398,462,493,462,teal,2)
line(493,462,515,488,teal,2)
text(466,514,'0,10 мм',18,teal,700)
text(466,537,'по модели',15,metal)
rect(32,592,1056,75,'#dceeea',12)
text(52,622,'Сначала проверь вращение без мотора. Втулка с лишним отверстием — запасная.',20,ink,700)
text(52,650,'Шайбы 4,0 и 3,6 мм от ручного стенда здесь не нужны. Если вал заедает, не затягивай сильнее.',18,ink)
svg.append('</svg>')
Path('Section07.svg').write_text('\n'.join(svg))
