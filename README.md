# RigSwitch

[Руководство по печати](print/README.md) · [Сборка DELTA-4](docs/delta-4.md) · [English](#english)

Съёмный привод антенного переключателя. Горизонтальный NEMA 17 через коническую передачу 3:1 поворачивает чашку поверх штатной ручки. Накладку можно снять целиком. Вскрывать переключатель и снимать ручку не нужно.

**Основная прошивка — [ESPHome для DELTA-4](esphome/)** с управлением через Home Assistant. Первая сборка работает с датчиком, движение отключено. Начните с [калибровки](esphome/#3-обучите-пять-положений) без двигателя и ВЧ-кабелей. Стендовые проверки на реальном оборудовании ещё не выполнены. Вход TX inhibit запрещает движение привода. Блокировки самого передатчика нет.

![Рама и горизонтальный двигатель на условной модели DELTA-4](docs/images/Delta08.png)

## Что печатать

| Что уже есть | Следующий комплект | Инструкция |
|---|---|---|
| Начинаю с нуля | [Full07.3mf](print/3mf/Full07.3mf) с моторной пластиной | [Редуктор](docs/gearbox.md) |
| Уже есть моторная пластина и калибр Fit10 | [Stand07.3mf](print/3mf/Stand07.3mf) вместо Full07 | [Сборка стенда](docs/gearbox.md) |
| Редуктор собран, нужна накладка DELTA-4 | [Frame08.3mf](print/3mf/Frame08.3mf) и [CupPair082.3mf](print/3mf/CupPair082.3mf) | [Рама и опоры](docs/delta-4.md) |
| Рама DELTA-4 уже есть | [CupPair082.3mf](print/3mf/CupPair082.3mf) или одна из [двух чашек](print/stl/delta-4/) | [Зазор и выбор чашки](docs/cups.md) |
| Проверяю OPEK CX-5 | [CX5Fit.3mf](print/3mf/CX5Fit.3mf) с купонами №2 и №3 | [Результаты примерки](docs/fit-results.ru.md) |

Для DELTA-4 используйте один редуктор, одну раму и одну подходящую чашку. Для CX-5 пока проверена только частичная посадка купонов.

**Крепления электроники 0.9** · [Корпус](print/3mf/Controller09.3mf) · [Мостик MT6701 и съёмный колпачок](print/3mf/Encoder09.3mf) · [Только колпачок под магнит Ø3,98 × 1,98 мм](print/3mf/MagnetCap415.3mf) · [Сборочный чертёж датчика](docs/EncoderAssembly09.pdf) · [Шаблон 1:1](docs/Controller09.pdf) · [Инструкция](docs/controller.md)

## Файлы проекта

| Каталог | Содержимое |
|---|---|
| [print/3mf](print/3mf/) | Наборы для слайсера, без привязки к принтеру |
| [print/stl](print/stl/) | Отдельные детали для [редуктора](print/stl/gearbox/), [DELTA-4](print/stl/delta-4/), [CX-5](print/stl/cx-5/) и [электроники](print/stl/electronics/) |
| [cad](cad/) | STEP для просмотра сборок и сравнения чашек |
| [docs](docs/) | Инструкции, результаты примерок и [иллюстрации](docs/images/) |
| [esphome](esphome/) | Основная конфигурация XIAO ESP32-C6 и компонент RigSwitch с TMC2130, MT6701 или AS5600 |
| [firmware](firmware/) | Резервная прошивка для USB, панель и общие тесты |
| [source](source/) | Параметрические модели, проверки и скрипты импорта в Fusion |
| [archive](archive/) | Предыдущие версии и ZIP по постоянным ссылкам |

## English

RigSwitch is a removable, 3D-printable actuator for manual coaxial antenna switches. A horizontal NEMA 17 drives a slotted cup through a 3:1 bevel pair. The original knob stays in place. This is a hand-fit prototype. Disconnect the motor and RF sources before testing.

1. Build the [gearbox](docs/gearbox.md#english) using [Full07](print/3mf/Full07.3mf). Use [Stand07](print/3mf/Stand07.3mf) instead if you already have the Fit10 motor plate and gauge.
2. For the DELTA-4, print the [frame](print/3mf/Frame08.3mf) and [two test cups](print/3mf/CupPair082.3mf). Follow the [frame guide](docs/delta-4.md#english) and [fit one cup](docs/cups.md#english). The assembly image shows the original short cup.
3. The OPEK CX-5 is at the [grip gauge](print/3mf/CX5Fit.3mf) stage. No complete CX-5 mount has been qualified.

[Controller enclosure and encoder mount](docs/controller.md#english) · [Perfboard template](docs/Controller09.pdf)

[ESPHome and Home Assistant](esphome/#english) · [USB fallback](firmware/#english) · [Rebuild the models](source/README.md) · [Report a fit result](https://github.com/rigplane/rigswitch/issues) · [Earlier releases](archive/README.md)

## Open hardware

Copyright 2026 RigSwitch contributors. Licensed under [CERN-OHL-S-2.0](LICENSE). This covers the mechanical design, its source generators, drawings, controller firmware, USB panel, tests and accompanying build information. Source location is <https://github.com/rigplane/rigswitch>. Keep the notices and identify any modifications when redistributing. Independent amateur radio project, unaffiliated with the switch manufacturers. No warranty.
