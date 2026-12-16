# RigSwitch 0.7 · Стенд с опорой выходного вала

[English instructions below](#english) · [Комплект с моторной пластиной](../print/3mf/Full07.3mf) · [Без повторной печати пластины](../print/3mf/Stand07.3mf) · [STEP](../cad/RigSwitch07.step)

![Открытый стенд с горизонтальным двигателем. Крепёж условно опущен.](images/Stand07.png)

**Первый тест проводим руками, отдельно от радиостанции, с отключённым от драйвера двигателем.** Для проверки втулки мотор вообще не нужен. Ручку переключателя оставляем на месте. Корпус, крепление на переключатель и чашка в этот тест не входят.

## Как собрать

**Если маленькая шайба проваливается в шестигранник.** Для ручной проверки замени верхнюю шайбу Ø14 из шага 3 на [печатную Ø16 × 2,4 мм](../print/stl/gearbox/TopWasher16.stl). Уложи её прямо на шестерню, поверх неё положи маленькую плоскую металлическую шайбу и вкрути M3 × 10 с плоской опорной поверхностью головки. Убедись, что винт зацепился за резьбу. Не затягивай до прогиба пластика. Кольцо Ø30 под шестернёй остаётся на месте. Пример ниже рассчитан на отключённый мотор.

![Вариант с двумя шайбами над шестернёй](images/WasherStack07.png)

### Основная сборка со стальной шайбой Ø14

![Разрез выходного узла с порядком шайб и обозначением зазора](images/Section07.png)

1. Сними наплывы с краёв отверстий, особенно со стороны стола. Проверь посадку гладкой части вала в обеих втулках без винтов. Начни с втулки с четырьмя отверстиями под винты (Ø12,24 мм). Если заедает, попробуй запасную (Ø12,40 мм), у неё есть пятое маленькое отверстие. Ставится **только одна**. Выбери самую плотную, в которой вал свободно вращается без усилия.
2. В отверстиях Ø2,56 мм под винты аккуратно нарежь резьбу M3. **Четыре ножки** прикрути через углы основания сверху винтами M3 × 10. Установи втулку сверху фланцем вверх. Закрепи её снизу четырьмя M3 × 8 с высотой головки до 3 мм. Подтяни крест-накрест без деформации пластика. Концы винтов должны оставаться ниже рабочей поверхности.
3. Вставь вал снизу маленьким шестигранником вверх. Большой шестигранник останется под основанием. Сверху надень **печатное кольцо Ø30 × 1,6 мм**, потом большое колесо зубьями вверх. Поставь **металлическую шайбу Ø14 × 1 мм** с отверстием под M3 и винт M3 × 10 в центр. Печатная шайба лежит на втулке, металлическая удерживает колесо на валу. Старые шайбы 4,0 и 3,6 мм здесь не применяются.
4. Удерживая основание, прокрути колесо на полный оборот в обе стороны. Винт должен удерживать колесо на валу, сохраняя свободный ход в опоре. Если без винта вал свободен, а с винтом зажимается, проверь осевой зазор и плоскость кольца. Не пытайся исправить это ослаблением крепежа. Измерь расстояние между уступами вала и вычти высоту втулки вместе с кольцом. Для этой модели разность равна 0,10 мм. Если нет зазора, отложи сборку с мотором.
5. Проверь мотор калибром из Fit10 или Full07. Расчётные размеры NEMA 17 — корпус 42,3 × 42,3 × 40 мм, шаг крепежа 31 мм, буртик Ø22 × 2 мм и вал Ø5 × 24 мм от плоскости мотора. При других размерах проверь совместимость до установки. Не запрессовывай шестерню на вал.
6. Для примерки надень малую шестерню узкой ступицей к мотору. Оставь 2,6 мм от плоскости мотора до заднего торца ступицы, то есть 0,6 мм от торца двухмиллиметрового буртика. После фиксации шестерни надень пластину через неё. Отверстие Ø22,6 мм пропускает шестерню Ø19,74 мм. Закрепи пластину на моторе четырьмя M3 × 10 с допустимой для мотора глубиной резьбы. Введи зубья в зацепление, слегка поворачивая колесо, и закрепи пластину снизу двумя M3 × 12.
7. Для проверки передачи на валу шестерню нужно зафиксировать. См. ниже способ для вала с лыской. Сначала медленно пройди полный оборот большого колеса в обе стороны. Если в одной точке ход туже, остановись. Отдельно проверь качание края и свободный ход при смене направления. Чтобы сравнить люфт, отметь на малой шестерне точку, измеряй перемещение по касательной на том же радиусе и придерживай большую за центр без прижима вниз. Запиши результат с лёгкой поддержкой края и без неё.

**Фиксация малой шестерни · уточнение 0.7.1.** Сначала отметь на валу 7,6 мм от плоской монтажной поверхности двигателя. Не включай в отсчёт выступающий круглый буртик. Проверь, что участок от 6,1 до 9,1 мм плоский по всей длине, без скругления и перехода. Проверь также ширину лыски под фактический торец винта. Если условия не выполнены, ограничься проверкой посадки. Старая отметка 2,2 мм на ступице может попасть на начало лыски.

**Разметка на снятой Gear18.** При штатном зазоре 2,6 мм центр отверстия получается в **5,0 мм от плоского заднего торца шестерни со стороны двигателя**. Это уже наклонный участок. Для разметки можно использовать [PinionGuide07](../calibration/motor/PinionGuide07.3mf). Печатай плоским дном вниз, слой 0,16 мм, 4 стенки. Проверь, что тонкий стержень свободно проходит в боковой канал Ø2,7 мм. Вставь шестерню узкой цилиндрической ступицей вниз до упора, зубья останутся сверху. Если она качается или не доходит до дна посадочного гнезда, прекрати примерку. Отметь центр через боковой канал, вынь шестерню и перепроверь отступ штангенциркулем. Шаблон не проверен на физической детали.

Надёжно закрепи снятую шестерню. Просверли радиальное отверстие Ø2,5 мм **только через ближнюю стенку до канала вала**, нарежь M3 и сними заусенцы. Проверь контакт винта M3 × 5 с лыской и проход через пластину. Если уже есть первое отверстие, не делай рядом второе. При трещине, провороте или заедании прекрати сборку. Не сверли мотор. Не подавай питание.

## English

**Alternative to the Ø14 steel washer for hand tests.** A small M3 washer can fall through the 10.34 mm hex opening. Fit the [Ø16 × 2.4 mm printed retainer](../print/stl/gearbox/TopWasher16.stl) directly on top of the wheel, followed by the small flat steel washer and a flat-bearing M3 × 10 screw. Check engagement before tightening. Stop if the plastic bows or the wheel binds. Keep the Ø30 ring under the wheel. The printed retainer is an optional addition outside the 0.7.1 archive. To regenerate the STL, run [top_washer.py](../source/v07/top_washer.py) from the [v0.7 source directory](../source/v07/). The [section source](../source/v07/washer_section.py) produces an SVG.

Use **Stand07** with the v0.6 Fit10 motor plate and gauge. **Full07** adds those two parts for a fresh build. Use only one plate. Both are printer-neutral, in millimetres, laid out for a 256 mm bed. Start with 0.16 mm layers, 0.20 mm first layer, four walls and 35% gyroid. Keep the supplied orientations. Stand07 needs no supports. Full07 adds two horizontal pilot holes in MotorPlate that may need cleaning. PLA is for unpowered fit only.

1. Deburr the Ø12 shaft and test both guides. The four-hole guide has a 12.24 mm bore. A fifth marker identifies the 12.40 mm spare. Use the snugger one that spins freely. Tap the 2.56 mm pilots M3.
2. Install four feet with M3 × 10 from above, then one guide flange up with four M3 × 8 from below. Keep head height at or below 3 mm. Insert the spindle small hex first from below. Fit the printed Ø30 × 1.6 thrust ring, 54T wheel teeth up, steel Ø14 × 1 washer and M3 × 10. Leave both old shims with the hand bench.
3. Check free rotation and rim lift before fitting the motor. The spindle shoulder span minus guide height and ring thickness should be positive. Nominal dimensions are 15.70 − 14.00 − 1.60 = 0.10 mm. Stop if tightening binds the wheel. Check burrs and stack dimensions. Never run with a loose retainer.
4. Check a disconnected motor against 42.3 mm square × 40 mm, 31 mm bolt pitch, Ø22 × 2 pilot and Ø5 × 24 shaft. Face the pinion hub towards the motor and leave 2.6 mm from its rear face to the motor face. Revision 0.7.1 supersedes the original drilling offset. Check that the flat covers 6.1–9.1 mm from the mounting face, excluding the raised pilot as a datum, and is wide enough for the screw tip. With the stated gap, the screw centre is 7.6 mm from the motor face or **5.0 mm from the pinion rear face**. This lies on the taper. If the pinion already has a hole, do not add another. For a new part, seat the removed pinion hub down in the optional [marking fixture](../calibration/motor/PinionGuide07.3mf), mark through the Ø2.7 side port, remove and verify the mark. Secure the pinion, drill Ø2.5 through the near wall only, tap M3 and deburr. The fixture and thread strength await physical tests. Before fitting the plate, tighten an M3 × 5 set screw on the flat. Slide the Ø22.6 plate opening over the Ø19.74 pinion. Verify boss and head clearance, screw engagement and no cracking. With a round shaft restrict the test to fit.
5. Attach the motor with four M3 × 10 and the plate from below with two M3 × 12. Engage the teeth by turning gently. Check one wheel revolution each way by hand. Compare reversal play at a marked radius with and without light rim support, stopping if tight. Keep clear of the mesh. No powered or RF operation.

## Test record · 2026-12-14

The 0.5 hand rig turned smoothly with the 4.0 mm spacer and the 3.6 mm spare on the outside of the horizontal support. No tooth skipping was observed. Reported travel was about 1–1.5 mm along the input, 2–2.5 mm rocking and 2–3 mm during reversal. The apparent reversal play disappeared when the wheel was held level. Measurement radius and hand load were uncontrolled. These readings are observations, not gear backlash specifications.

The 0.7 design keeps both v0.6 gears and the motor plate byte-identical. The guide grows from 10 to 14 mm and thrust diameter from 20 to 30 mm. The housing remains 119 × 64 × 51 mm above its underside. The optional coupler extends 19.3 mm below, 3.85 mm more than v0.6. Feet extend 24 mm and use the cover holes. Remove them before fitting the shell. The STEP shows the housing and example cup, while the photograph-style rendering above shows the open bench. Neither includes all hardware. No retaining frame for a switch is included.

The numerical test sweeps 181 positions over one tooth pitch. Parallel lift of 0.20 mm gave no intersections at nominal phase. A separate rigid tilt estimate uses the thrust radius of 15 mm and collar half-width of 7.5 mm, raising the rim near the pinion. At 0.20 mm end float, 100 positions intersected. At 0.10 mm, zero intersected. The model omits lateral motion, print errors, deflection, friction and load. It cannot establish zero backlash or adequate drive torque.

## Rebuild

Use [source/v07](../source/v07/) with Python 3.11+ in a virtual environment. The [0.7.1 snapshot](https://github.com/rigplane/rigswitch/blob/fa027997d215258b7f10e152308105789fd2992f/RigSwitch-0.7.1.zip) contains the original hardware/v07 directory. The editable dimensions are in build.py. The optional RigSwitch Fusion script reads Assembly into a new unsaved design. The faceted STEP and Fusion script have not been verified in Fusion. For the Russian diagram run section.py to generate SVG.

```sh
python3 -m pip install -r requirements.txt
python3 build.py
python3 pinion_guide.py
python3 world.py
python3 exchange.py
python3 render.py
python3 section.py
python3 audit.py
c++ -O3 -std=c++17 check.cpp -o gearcheck
./gearcheck
```

CERN-OHL-S-2.0 © 2026 RigSwitch contributors · https://github.com/rigplane/rigswitch
