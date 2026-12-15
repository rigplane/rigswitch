# RigSwitch 0.8 · Съёмная накладка Alpha Delta DELTA-4

[Рама без чашки](../print/3mf/Frame08.3mf) · [Чашки 0.8.2](cups.md) · [Архив 0.8 с короткой чашкой](https://github.com/rigplane/rigswitch/blob/fa027997d215258b7f10e152308105789fd2992f/Delta08-source.zip) · [Стенд 0.7](gearbox.md) · [English](#english)

![Примерка на условной модели DELTA-4](images/Delta08.png)

Красным показаны новые детали. Серый корпус и чёрная ручка условные. По экземпляру измерены ширина 153 мм и высота верха ручки над панелью 20 мм. Другие размеры корпуса, форма ручки, положение оси, винты, проводка и вылеты разъёмов требуют проверки. Мотор на рисунке длиной 40 мм. Крепёж не показан. Накладку ставим сверху и снимаем целиком, ручка остаётся на месте. Это открытый макет для проверки руками. Питание мотора отключить, все источники ВЧ отсоединить. Не поднимать переключатель за привод.

## Начни с чашки

Для нового комплекта возьми [Frame08.3mf](../print/3mf/Frame08.3mf) и [CupPair082.3mf](../print/3mf/CupPair082.3mf). На первом столе две опоры, две боковины и запасное кольцо. Раму печатай при масштабе 100%, сопло 0,4 мм, слой 0,2 мм, четыре периметра, 30% Gyroid. Параметры чашек и проверка зазоров приведены в [инструкции по примерке](cups.md). На рисунках показана исходная короткая чашка 0.8.

1. Примерь каждую чашку отдельно на ручке. Проверь, что она снимается вертикально без усилия и не касается панели.
2. При высоте ручки 20 мм зазор под свободно надетой чашкой 0.8.2 должен быть **меньше 2,3 мм**. Если рама зависает на ручке, сними её. Раму можно проверить отдельно без чашки.
3. Проверь выходной вал. Если центральный винт удерживает колесо только в ослабленном положении, отложи испытание с нагрузкой. Проверь наплывы и плоскости. Для отдельного опыта **вместо** нижнего кольца Ø30 × 1,6 можно поставить красное Ø30 × 1,4. Верхнюю шайбу Ø16 оставить. Номинальный осевой зазор вырастет с 0,10 до 0,30 мм, поэтому заново проверь качание и плавность в обе стороны. Тонкое кольцо используй только если ход остался свободным и перекоса нет.

## Сборка

![Порядок установки опор, боковин и чашки](images/Delta08Parts.png)

| Деталь | Установка |
|---|---|
| Left16 | Дополнительное отверстие Ø4,4 посередине перемычки. Ставится со стороны большого колеса, напротив мотора, у короткого края чёрной площадки (34 мм от оси) |
| Right18 | Без метки. Ставится со стороны мотора, у длинного края чёрной площадки (85 мм от оси) |
| JawA и JawB | Две одинаковые Г-образные боковины с продольными пазами |
| Deep14 или Relief10 | Одна сменная чашка вместо D4Cup. На рисунке её место обозначено D4Cup |
| Thin14 | Запасное кольцо для проверки осевого зазора |

1. Сними четыре цилиндрические ножки. В каждой новой опоре нарежь резьбу M3 в четырёх отверстиях Ø2,56. Удали заусенцы. Не нарезай резьбу в отверстии-метке.
2. Положи опоры плоской стороной к низу основания, квадратными ножками вниз, длинными лучами наружу. Используй четыре свободных отверстия Ø3,4 по сторонам колеса, с межосевым расстоянием 48 мм вдоль каждой опоры. Вставь сверху четыре M3 × 10. Отверстия от старых ножек остаются свободными.
3. Под концы лучей установи боковины. Длинная часть Г смотрит вниз по внешней стороне корпуса, полка с двумя пазами направлена внутрь. Четыре M3 × 10 с плоскими шайбами Ø7 входят снизу через пазы в опоры. Выставь расстояние между внутренними стенками 154,2 мм. Диапазон 147–161 мм. Регулируй стороны независимо, не сдавливая корпус.
4. Сначала без чашки поставь раму так, чтобы её ось совпала с центром ручки. Мотор справа, антенные разъёмы сзади. Все четыре квадратные опоры должны одновременно лечь на панель. Проверь зазоры до винтов корпуса, кабелей и переднего скругления. Придерживай раму со стороны мотора. Боковины ограничивают разворот, но оставляют возможность сдвига вдоль корпуса. Это примерка без защёлок.
5. Сними раму и надень чашку шестигранным углублением на нижний конец выходного вала. Изнутри фигурного паза вкрути в вал один M3 × 8 с цилиндрической головкой Ø6 мм или меньше и высотой до 3 мм. Проверь, что головка утоплена, чашка притянута и свободно проходит мимо всех винтов втулки. На снятой раме проверни редуктор вручную. Если туго или винт не держит, остановись.
6. Совмести паз с текущим положением ручки, опусти раму вертикально. Если опоры зависли над панелью, сними раму. Не притягивай её винтами к корпусу. При хорошей посадке проверь вручную соседние щелчки, затем все положения и обратный ход, удерживая раму за основание. Не крути полные обороты на переключателе. Сними модуль и проверь обычное ручное переключение.

Нам нужны три результата — сели ли все четыре опоры, уверенно ли чашка захватывает гребень и смещается ли рама при смене направления. Проверка без питания не подтверждает работу с мотором или на передачу.

## English

[Revised cups and rail orientation check, v0.8.2](cups.md#english)

This is an unpowered DELTA-4 fit study for the v0.7 bench. The earlier bench turned smoothly with no perceptible play at light retainer preload. Greater preload caused binding. The optional 1.4 mm lower ring replaces the 1.6 mm ring only for a separate check. The wheel must turn freely with its fastener secure. Never run the drive with loose hardware.

Print the five Frame08 parts at 100% with a 0.4 mm nozzle, 0.20 mm layers, four walls and 30% gyroid. The cup bridges the small hex pocket in stages. Do not add supports inside the socket. Test the cup alone first. Its lower lip must reach below 2.3 mm above the panel without force. Check every detent with RF disconnected. Leave the original knob in place.

Remove the feet. Tap four M3 holes per rail. Mount the marked rail opposite the motor and the plain rail under the motor using four M3 × 10 screws from above through the unused 34 × 48 mm hole pattern. Fit the two slotted jaws from below with four M3 × 10 screws and flat washers. Set an initial 154.2 mm clear width for a measured 153 mm case. Verify four-point seating and alignment without the cup. Fasten the cup directly to the lower hex with a recessed M3 × 8 socket head screw. Confirm free rotation off the switch. Align the slot and lower the assembly onto the knob. Check only the switch's normal detents by hand. Support the motor side and watch for sliding. The jaws have no vertical lock. Stop at any resistance, lift or contact with the panel hardware.

Measured knob height is 20 mm. With a 35.6 mm deck height the nominal top gap is 1.1 mm and the nominal grip overlap is 13.1 mm for Deep14 or 9.1 mm for Relief10. The 13.4 mm slot and 39.6 mm skirt recess are estimates. For reproduction use [source/v08](../source/v08/) and install requirements.txt. Run delta08.py, world.py, audit08.py, exchange.py and show.py in that order. The STEP and assembly illustration show the original short cup. Use the separate cup pair for the two current alternatives. Assembly includes approximate reference parts in assembled coordinates. The faceted STEP and Fusion import script have not been tested in Fusion.
