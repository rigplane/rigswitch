# Открытые эксперименты

[Основной комплект](../print/) · [Калибры](../calibration/) · [Результаты испытаний](../docs/engineering-log.md) · [Ветка разработки](https://github.com/rigplane/rigswitch/tree/develop)

Здесь лежат детали, у которых ещё есть конкретный открытый вопрос. Для сборки механического стенда они не нужны. Сравнивайте по одному изменению за раз, при отключённом приводе и отсоединённых ВЧ-кабелях.

## Общий корпус A1

[Один комплект для двух переключателей](universal/). Примерка без питания, с отдельными рамками DELTA-4 и CX-5, макетом платы и рычагом для измерения момента.

## Мостик энкодера

[Encoder09.3mf](encoder/Encoder09.3mf) · [Мостик](encoder/EncoderBridge.stl) · [Стойка, 2 шт.](encoder/EncoderPost.stl) · [Чертёж](../docs/EncoderAssembly09.pdf) · [Порядок сборки](../docs/controller.md)

На столе уже есть колпачок [MagnetCap415](../print/3mf/MagnetCap415.3mf). Если нужен только другой колпачок, не перепечатывайте стойки. Проверьте шаг крепления платы, выход J1 и свободное вращение без касаний. В модели зазор от магнита до корпуса чипа 1,02 мм. Запишите реальный зазор и углы во всех пяти положениях при подходе с обеих сторон. Проверьте метками, что колпачок не проворачивается на валу.

## Корпус контроллера

[Controller09.3mf](controller/Controller09.3mf) · [Основание](controller/ControllerBase.stl) · [Крышка](controller/ControllerLid.stl) · [Шаблон 1:1](../docs/Controller09.pdf)

Выполните [сухую сборку](../docs/controller.md) с макеткой, XIAO, TMC2130 и реальным преобразователем. Проверьте доступ к USB, крепление модулей, высоту радиатора и место для проводов при закрытой крышке. Запишите маркировку и размеры преобразователя. Его габариты и крепление пока не подтверждены.

## CX-5

[Рамка CX5.stl](cx-5/CX5.stl) · [Купоны ручки](../calibration/cx-5/CX5Fit.3mf) · [Первая примерка](../docs/fit-results.ru.md)

Рамка проверяет ширину корпуса. Примерьте её без усилия, затем с прокладками по 2 мм с обеих сторон. Запишите ширину по месту посадки и смещение оси ручки относительно краёв. Для следующей чашки нужен профиль утолщения ручки с масштабом. Привод и прошивка для CX-5 пока не готовы.

## English

These are optional, unpowered fit trials. The sensor bridge needs physical alignment and repeatability checks. The enclosure needs an actual converter and a cable fit test. The CX-5 frame is a width gauge only. Record results in the [engineering log](../docs/engineering-log.md) before promoting the corresponding files to the [build set](../print/).
