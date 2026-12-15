# RigSwitch

[Руководство по печати](print/README.md) · [Сборка DELTA-4](docs/delta-4.md) · [English](#english)

Съёмный привод антенного переключателя. Горизонтальный NEMA 17 через коническую передачу 3:1 поворачивает чашку поверх штатной ручки. Накладку можно снять целиком. Вскрывать переключатель и снимать ручку не нужно.

**Стадия проекта — ручная примерка.** Перед проверкой отключите двигатель и отсоедините источники ВЧ. [Стендовая прошивка и панель USB](firmware/) прошли программные тесты. На оборудовании привод не проверен. Блокировки передачи нет.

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

**Крепления электроники 0.9** · [Корпус](print/3mf/Controller09.3mf) · [Мостик MT6701 и съёмный колпачок](print/3mf/Encoder09.3mf) · [Шаблон 1:1](docs/Controller09.pdf) · [Инструкция](docs/controller.md)

## Файлы проекта

| Каталог | Содержимое |
|---|---|
| [print/3mf](print/3mf/) | Наборы для слайсера, без привязки к принтеру |
| [print/stl](print/stl/) | Отдельные детали для [редуктора](print/stl/gearbox/), [DELTA-4](print/stl/delta-4/), [CX-5](print/stl/cx-5/) и [электроники](print/stl/electronics/) |
| [cad](cad/) | STEP для просмотра сборок и сравнения чашек |
| [docs](docs/) | Инструкции, результаты примерок и [иллюстрации](docs/images/) |
| [firmware](firmware/) | ESP32-C6, датчик угла, TMC2130, локальная USB-панель и тесты |
| [source](source/) | Параметрические модели, проверки и скрипты импорта в Fusion |
| [archive](archive/) | Предыдущие версии и ZIP по постоянным ссылкам |

## English

RigSwitch is a removable, 3D-printable actuator for manual coaxial antenna switches. A horizontal NEMA 17 drives a slotted cup through a 3:1 bevel pair. The original knob stays in place. This is a hand-fit prototype. Disconnect the motor and RF sources before testing.

1. Build the [gearbox](docs/gearbox.md#english) using [Full07](print/3mf/Full07.3mf). Use [Stand07](print/3mf/Stand07.3mf) instead if you already have the Fit10 motor plate and gauge.
2. For the DELTA-4, print the [frame](print/3mf/Frame08.3mf) and [two test cups](print/3mf/CupPair082.3mf). Follow the [frame guide](docs/delta-4.md#english) and [fit one cup](docs/cups.md#english). The assembly image shows the original short cup.
3. The OPEK CX-5 is at the [grip gauge](print/3mf/CX5Fit.3mf) stage. No complete CX-5 mount has been qualified.

[Controller enclosure and encoder mount](docs/controller.md#english) · [Perfboard template](docs/Controller09.pdf)

[Bench firmware and USB panel](firmware/#english) · [Rebuild the models](source/README.md) · [Report a fit result](https://github.com/rigplane/rigswitch/issues) · [Earlier releases](archive/README.md)

## Open hardware

Copyright 2026 RigSwitch contributors. Licensed under [CERN-OHL-S-2.0](LICENSE). This covers the mechanical design, its source generators, drawings, controller firmware, USB panel, tests and accompanying build information. Source location is <https://github.com/rigplane/rigswitch>. Keep the notices and identify any modifications when redistributing. Independent amateur radio project, unaffiliated with the switch manufacturers. No warranty.
