# RigSwitch

**Experimental / Work in progress** · [Что печатать](print/) · [Журнал разработки](docs/engineering-log.md) · [English](#english)

Съёмный привод антенного переключателя. Горизонтальный NEMA 17 через коническую передачу 3:1 поворачивает чашку поверх штатной ручки. Накладка снимается целиком, без вскрытия переключателя.

**Сейчас можно повторить ручную сборку DELTA-4.** Механика прошла ручную примерку. ESPHome загрузился на XIAO ESP32-C6. Чтение угла, работа под нагрузкой и управление станцией ещё не подтверждены. Для примерки отключите двигатель и ВЧ-кабели. Вход TX inhibit блокирует движение привода. Аппаратной блокировки передатчика нет.

![Пример компоновки DELTA-4 с исходной короткой чашкой](docs/images/Delta08.png)

## С чего начать

| Задача | Что открыть |
|---|---|
| Изучить экспериментальную плату A5 | [KiCad, схема и комплектующие](hardware/a5/) |
| Проверить мотор или ручку до большой печати | [Калибры и шаблоны](calibration/) |
| Собрать редуктор | [Full07](print/3mf/Full07.3mf) или [Stand07](print/3mf/Stand07.3mf), если уже есть пластина и калибр · [Сборка](docs/gearbox.md) |
| Поставить редуктор на DELTA-4 | [Frame08](print/3mf/Frame08.3mf) и [CupPair082](print/3mf/CupPair082.3mf) · [Рама](docs/delta-4.md) · [Выбор одной чашки](docs/cups.md) |
| Заменить только колпачок под магнит Ø3,98 × 1,98 мм | [MagnetCap415](print/3mf/MagnetCap415.3mf) · [Результаты примерки](docs/engineering-log.md) |
| Примерить мостик датчика и корпус | [Пробные детали](experiments/) · [Чертёж](docs/EncoderAssembly09.pdf) · [Шаблон 1:1](docs/Controller09.pdf) |
| Запустить контроллер | [ESPHome и Home Assistant](esphome/) · [Калибровка](esphome/README.md#3-обучите-пять-положений) · [Резервная USB-версия](firmware/) |
| Проверить OPEK CX-5 | [Купоны ручки](calibration/cx-5/CX5Fit.3mf) · [Пробная рамка](experiments/#cx-5). Полной накладки пока нет |

## Разработка

[main](https://github.com/rigplane/rigswitch/tree/main) содержит текущий комплект для воспроизведения и документацию испытаний. Новые варианты сначала попадают в [develop](https://github.com/rigplane/rigswitch/tree/develop). Стабильной версии пока нет. Готовые комплекты будут публиковаться в [Releases](https://github.com/rigplane/rigswitch/releases).

[Параметрические исходники](source/) · [STEP](cad/) · [Инструкции](docs/) · [Архив прототипов](archive/) · [Правила веток и выпусков](AGENTS.md) · [Как предложить изменение](CONTRIBUTING.md) · [Сообщить о примерке](https://github.com/rigplane/rigswitch/issues/new?template=fit.md)

## English

**Experimental, manual fit only.** [Build files](print/), [calibration tools](calibration/), [optional trials](experiments/) and [engineering log](docs/engineering-log.md). The default [ESPHome configuration](esphome/) disables motion. Boot verified on the XIAO ESP32-C6. Encoder tracking and powered operation remain unverified. Changes start on [develop](https://github.com/rigplane/rigswitch/tree/develop). No stable release yet.

RigSwitch is a removable, 3D-printable actuator for manual coaxial antenna switches. A horizontal NEMA 17 drives a slotted cup through a 3:1 bevel pair. The original knob stays in place. This is a hand-fit prototype. Disconnect the motor and RF sources before testing.

1. Build the [gearbox](docs/gearbox.md#english) using [Full07](print/3mf/Full07.3mf). Use [Stand07](print/3mf/Stand07.3mf) instead if you already have the Fit10 motor plate and gauge.
2. For the DELTA-4, print the [frame](print/3mf/Frame08.3mf) and [two test cups](print/3mf/CupPair082.3mf). Follow the [frame guide](docs/delta-4.md#english) and [fit one cup](docs/cups.md#english). The assembly image shows the original short cup.
3. The OPEK CX-5 is at the [grip gauge](calibration/cx-5/CX5Fit.3mf) stage. No complete CX-5 mount has been qualified.

[Controller enclosure and encoder mount](docs/controller.md#english) · [Perfboard template](docs/Controller09.pdf)

[ESPHome and Home Assistant](esphome/#english) · [USB fallback](firmware/#english) · [Rebuild the models](source/README.md) · [Report a fit result](https://github.com/rigplane/rigswitch/issues) · [Earlier prototypes](archive/README.md)

## Open hardware

Copyright 2026 RigSwitch contributors. Licensed under [CERN-OHL-S-2.0](LICENSE). This covers the mechanical design, its source generators, drawings, controller firmware, USB panel, tests and accompanying build information. Source location is <https://github.com/rigplane/rigswitch>. Keep the notices and identify any modifications when redistributing. Independent amateur radio project, unaffiliated with the switch manufacturers. No warranty.
