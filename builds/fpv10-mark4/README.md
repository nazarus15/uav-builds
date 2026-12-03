# fpv10-mark4

> Паспорт борту. Оновлювати при кожній зміні ревізії.

| | |
|---|---|
| **Ревізія** | Rev A |
| **Статус** | Збирання |
| **Призначення** | Навчальний борт: ArduPilot на FPV-платформі, далекі польоти, режими з GPS (AltHold, Loiter, RTL) |
| **Автопілот** | ArduCopter, ціль `speedybeef4v4` (ще не прошито) |
| **Актуальні параметри** | ще немає, план у [`params/changelog.md`](params/changelog.md) |
| **BOM** | [таблиця BOM](https://docs.google.com/spreadsheets/d/1RQp3eeCCh49ILBeSKkEZEngDaWIv4euYzK-_yUWCEzc/edit) |
| **Drive** | [UAV Builds / fpv10-mark4](https://drive.google.com/drive/folders/1UlVg9hRg3YakT5ATU_FMBoBWaMDCTT_r) |

## Склад (Rev A)

| Вузол | Компонент | Примітка |
|---|---|---|
| Рама | Mark4 10" V2 | Колісна база ~427 мм, промені 7–7.5 мм |
| Мотори | BrotherHobby Avenger 2810 900KV × 4 | ~72 г, вал M5, кріплення 19×19 M3 |
| ESC | SpeedyBee BLS 55A 4-in-1 | Стек з FC, 30.5×30.5, BLHeli_S |
| Пропелери | 10×5 | Купити |
| Польотний контролер | SpeedyBee F405 V4 | STM32F405, ICM42688, DPS310, OSD AT7456E, без компаса |
| Конденсатор | Rubycon 50 В 1000 мкФ | На силових падах ESC |
| GPS + компас | M10 з компасом | Купити |
| Приймач | BAYCKRC ELRS 2.4 ГГц v1.0 | UART2, CRSF, антена з комплекту |
| Камера | Аналогова 19 мм | Купити, орієнтир Caddx Ratel 2 |
| VTX | Foxeer Reaper Extreme 2.5 Вт | UART3 Tramp, MMCX, 20×20, живлення від VBAT |
| Антена VTX | Foxeer Lollipop 4 Plus RHCP | |
| АКБ | 6S3P, Samsung INR21700-50E × 18 | Див. [`battery/`](battery/) |
| Бузер | 5 В / автономний | Купити |

## Наземне обладнання

| | |
|---|---|
| Пульт | RadioMaster Boxer ELRS 2.4 ГГц (EdgeTX) |
| Окуляри | Skyzone Cobra S V2, комплектні антени |
| Зарядний | Купити, орієнтир ToolkitRC M7 + блок живлення |

## Вага (оцінка, уточнити зважуванням)

| Вузол | г |
|---|---|
| Рама | 270 |
| Мотори 4 × 72 | 288 |
| Пропелери 4 × ~12 | 48 |
| Стек FC + ESC | ~30 |
| VTX + камера + антена | ~30 |
| GPS + приймач + бузер | ~20 |
| Дроти, конденсатор, ремені, кріплення | ~60 |
| **Без паку** | **~750** |
| Пак 6S3P (комірки ~1242 + нікель, ізоляція, дроти ~60) | ~1300 |
| **Злітна вага** | **~2050** |

## Ключові характеристики (розрахунок, уточнити логами)

| | Значення | Звідки |
|---|---|---|
| Злітна вага | ~2.05 кг | Таблиця вище |
| Навантаження на мотор у висінні | ~515 г | 2050 / 4 |
| Енергія паку | ~318 Вт·год | 21.6 В × 14.7 А·год |
| Тривалий струм паку | ~29 А | Ліміт 50E: 3 × 9.8 А |
| Струм у висінні | А | Заміряти: `BAT.Curr` у лозі першого висіння |
| Час польоту (hover) | хв | Порахувати після першого висіння: 0.8 × 14 700 мА·год / струм висіння |

## Ризики та обмеження

| Ризик | Чим загрожує | Що робимо |
|---|---|---|
| Струм паку обмежений ~29 А | Просідання напруги й перегрів комірок на різкому газі | Літати плавно, стежити за `BAT.Curr`, пороги BATT_* з запасом |
| Reaper Extreme 2.5 Вт гріється | Перегрів VTX на землі | На землі 25 мВт / PIT, потужність з перемикача в повітрі |
| Компас біля силових дротів 6S | Невірний курс, кружляння по спіралі в Loiter (toilet bowl) | GPS з компасом винести на щоглу подалі від ESC і силових дротів |
| Важкий пак ~1.3 кг | Пак зсувається, ламає кріплення | Два ремені, гумова прокладка, перевіряти перед кожним польотом |
| Комірки з розібраних паків | Різна деградація, розбаланс | Заміри кожної комірки перед збиранням, журнал циклів |

## Що зробити до першого польоту

- [ ] Докупити позиції зі статусом «Купити» в BOM
- [ ] Зібрати й перевірити пак ([`battery/`](battery/))
- [ ] Спаяти за [`wiring/uart-map.md`](wiring/uart-map.md)
- [ ] Прошити ArduCopter, записати версії в [`firmware/versions.md`](firmware/versions.md)
- [ ] Пройти [`checklists/first-power-up.md`](checklists/first-power-up.md)
- [ ] Застосувати план параметрів з [`params/changelog.md`](params/changelog.md)
- [ ] Перший політ за планом у [`flights/flight-log.md`](flights/flight-log.md)

## Документація

| Що | Де |
|---|---|
| Плата в ArduPilot (UART, батарея, прошивка) | [ardupilot.org — Speedy Bee F4 V3/V4](https://ardupilot.org/copter/docs/common-speedybeef4-v3.html) |
| Керування VTX з ArduPilot | [ardupilot.org — Video Transmitter Control](https://ardupilot.org/copter/docs/common-vtx.html) |
| Процес налаштування Copter | [ardupilot.org — Tuning Process Instructions](https://ardupilot.org/copter/docs/tuning-process-instructions.html) |
| PDF мануали компонентів | Drive → `fpv10-mark4/Datasheets` |
