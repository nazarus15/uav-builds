# Карта підключень — SpeedyBee F405 V4 (ArduPilot)

Джерело: сторінка плати в документації ArduPilot — [Speedy Bee F4 V3/V4](https://ardupilot.org/copter/docs/common-speedybeef4-v3.html). Ціль прошивки: `speedybeef4v4`.

## UART-порти

На платі піни підписані `Rn` / `Tn`: `Rn` — прийом UARTn, `Tn` — передача UARTn.

| Порт на платі | SERIALx | Призначення за замовчуванням | Пристрій на борту | SERIALx_PROTOCOL | Підключення |
|---|---|---|---|---|---|
| USB | SERIAL0 | USB | Mission Planner | 2 (MAVLink2) | USB-C |
| UART1 | SERIAL1 | DJI VTX (роз'єм DJI) | Вільний (аналогове відео) | залишити / вимкнути | — |
| UART2 | SERIAL2 | Приймач (RCIN) | BAYCKRC ELRS 2.4 | 23 (RCIN) | RX приймача → **T2**, TX приймача → **R2**, 5V, GND |
| UART3 | SERIAL3 | Вільний | Foxeer Reaper Extreme (Tramp) | 44 (IRC Tramp) | Tramp VTX → **T3** |
| UART4 | SERIAL4 | Bluetooth-модуль | — | ArduPilot не використовує | — |
| UART5 | SERIAL5 | Телеметрія ESC | Не використовується (BLHeli_S без телеметрії) | — | Роз'єм ESC |
| UART6 | SERIAL6 | GPS | HGLRC M100-5883 | 5 (GPS) | TX GPS → **R6**, RX GPS → **T6**, 5V, GND. 115200 бод, ArduPilot налаштовує модуль сам |

Для CRSF/ELRS потрібні обидва дроти: приймач підключається і до R2, і до T2 (двосторонній зв'язок, телеметрія та link quality).

## Інші підключення

| Сигнал | Пад на FC | Пристрій | Примітка |
|---|---|---|---|
| I2C SDA / SCL | SDA, SCL | Компас QMC5883 на M100-5883 | SCL → SCL, SDA → SDA. Вбудованого компаса на FC немає. GPS на верхній пластині, стрілкою вперед |
| CAM | CAM | Камера (відео) | Вбудований OSD AT7456E, `OSD_TYPE` = 1 |
| VTX | VTX | Reaper Extreme (відео) | Антена Lollipop SMA через пігтейл MMCX → SMA, SMA закріпити на рамі |
| Живлення VTX | VBAT (напряму від паку) | Reaper Extreme | Вхід VTX 9–36 В; від 9 В BEC плати (2 А) 2.5 Вт VTX не живити |
| Живлення камери | 5 В з VTX або 5 В FC | Камера | |
| Бузер | BZ+ / BZ−, GND | VIFLY Finder 2 | GND → GND, два інші дроти → BZ+ і BZ−. Заряджається від FC, працює й без паку. Підтримку бузер-пада в ArduPilot для цієї плати перевірити на першому запуску (пищить на arm/disarm) |
| LED | LED (PWM9) | — | Для стрічки NeoPixel, не використовується |
| Мотори M1–M4 | Роз'єм ESC (8 pin) | BLS 55A | DShot; двосторонній DShot можливий на виходах 1–4 |
| Датчик струму | Роз'єм ESC | BLS 55A | `BATT_CURR_PIN` = 11, `BATT_AMP_PERVLT` = 52.7 (стартове) |
| Напруга | Роз'єм ESC | Пак 6S | `BATT_VOLT_PIN` = 10, `BATT_VOLT_MULT` = 11.2 (стартове) |

## Живлення

| Шина | Звідки | Хто живиться |
|---|---|---|
| VBAT 6S (18.0–25.2 В) | Пак через ESC | ESC, FC, VTX |
| 9 В / 2 А | BEC FC | Вільна (призначена для HD VTX) |
| 5 В / 2 А | BEC FC | Приймач, GPS, бузер, камера |

## Схема

Після пайки сфотографувати плату з обох боків і покласти схему сюди: `wiring/wiring-revA.png`.
