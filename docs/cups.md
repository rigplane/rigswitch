# DELTA-4 · Сменные чашки 0.8.2

[Обе чашки на одном столе](../print/3mf/CupPair082.3mf) · [Архив 0.8.2](https://github.com/rigplane/rigswitch/blob/fa027997d215258b7f10e152308105789fd2992f/CupPair082-source.zip) · [STEP](../cad/CupPair082.step) · [Рамка 0.8](delta-4.md) · [English](#english)

**Если чашка упирается в кронштейн**, сними накладку с переключателя, отключи мотор и источники ВЧ. Посмотри снизу на чёрную площадку. Ориентируйся по расстоянию от оси чашки до края площадки.

| Сторона площадки | Кронштейн | Как узнать |
|---|---|---|
| Короткая, 34 мм от оси, напротив мотора | Left16 | В центре поперечины есть дополнительное отверстие Ø4,4 мм |
| Длинная, 85 мм от оси, под мотором | Right18 | Поперечина без отверстия |

Если метка у длинного края, поменяй кронштейны местами. Длинные лучи направь наружу, квадратные ножки к панели. Отверстия крепления расположены в 16 и 18 мм от оси. При перестановке кронштейнов поперечина на короткой стороне смещается к чашке на 2 мм. У старой чашки тогда получается расчётное пересечение 0,5 мм.

В версии 0.8.2 диаметр у шестигранника уменьшен с 47 до 39 мм на первых 4 мм высоты. Дальше идёт плавное расширение до Ø47 мм. Расчётный зазор до правильно установленной поперечины вырос с 1,5 до 5,5 мм. Расчёт проверен на моделях обеих опор. Примерка на реальном устройстве ещё нужна. Шестигранник и крепёж прежние.

## Как различить чашки

![Сравнение внутренних профилей до изменения наружного диаметра](images/D4Depth.png)

Цвета на схеме обозначают внутренние профили версии 0.8.1. Снаружи обе новые чашки заужены у шестигранника. Глубина от края до дна в обеих 18,8 мм. Размеры в таблице указаны в мм.

| Деталь | Прямой паз шириной 13,4 | Расширение у входа | Низ над панелью | Расчётный захват гребня |
|---|---:|---:|---:|---:|
| Исходная D4Cup | 4,2 | 4,6 | 12,3 | 3,1 |
| [Deep14.stl](../print/stl/delta-4/Deep14.stl) · слева, красная на схеме | 14,2 | 4,6 | 2,3 | 13,1 |
| [Relief10.stl](../print/stl/delta-4/Relief10.stl) · справа, зелёная на схеме | 10,2 | 8,6 | 2,3 | 9,1 |

**Быстрая примерка.** Печатай обе детали из одного PLA шестигранником к столу. Масштаб 100%, сопло 0,4 мм, слой 0,2 мм, два периметра, 10% Gyroid, без каймы и поддержек. После снятия со стола у Relief10 заметно глубже широкая круглая часть у входа. Эти настройки предназначены для ручной примерки без нагрузки.

1. Примерь каждую чашку на снятой раме без винта. Шестигранник должен сесть без усилия. Не подтягивай чашку винтом через сопротивление. Если остался контакт, проверь наплывы и место касания.
2. Отдельно надень Deep14 на ручку. Если гребень упирается утолщением в уступ, попробуй Relief10. При высоте ручки 20 мм и опор 35,6 мм зазор между нижней кромкой свободно надетой чашки и панелью должен быть меньше 2,3 мм. При большем зазоре рама может зависнуть на ручке. Уступ располагается в 6,9 мм от панели для Deep14 и 10,9 мм для Relief10. Фактическую форму ручки нужно проверить.
3. Установи одну подходящую чашку на снятую раму винтом M3 × 8 с утопленной головкой. Убедись, что она вращается без задевания и осевого перекоса при надёжном креплении. Опусти накладку на ручку. Проверь, что все четыре ножки стоят на панели, ободок её не касается и накладка снимается вертикально. Вручную проверь только штатные положения без усилия за упорами.

## English

With the motor and RF disconnected, identify the rails by the black deck edges. The marked Left16 rail belongs on the short side (34 mm from the shaft). Fit the plain Right18 rail under the motor (85 mm to the far edge). Reversing the rails shifts the short-side crossbar inwards by 2 mm. Do not pull the cup into place with the screw. The new Ø39 mm neck gives 5.5 mm nominal radial clearance with correctly installed rails. Physical fit is pending.

Deep14 (left, red in the section drawing) adds 10 mm of parallel grip over the original cup. Relief10 (right, green) gives 4 mm of that length back to the wider entry. Both cavities are 18.8 mm deep. The old section drawing shows the internal profiles only. For an unpowered fit test print both in the same PLA, hex down, 0.4 mm nozzle, 0.2 mm layers, two walls, 10% gyroid, no brim or supports. The neutral 3MF contains geometry only.

Check the hex fit on the loose frame, then try each cup separately on the stock knob. The loose cup rim must come within less than 2.3 mm of the panel. Fit one cup with a recessed M3 × 8 screw. Confirm free rotation off the switch, four-foot seating and clearance above the panel. Check only normal detents by hand. These lightweight parts have not been qualified for powered use.

From [source/v08](../source/v08/), install requirements.txt, run python deep.py to generate and check both meshes, then python export.py to recreate the faceted two-solid STEP. The STEP has not been tested in Fusion. CERN-OHL-S-2.0.

[Archive 0.8.1 · original full-diameter cups](https://github.com/rigplane/rigswitch/blob/fa027997d215258b7f10e152308105789fd2992f/D4Depth-source.zip)
