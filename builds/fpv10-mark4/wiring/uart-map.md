# Карта підключень

## UART-порти

Номер `SERIALx` в ArduPilot не завжди збігається з написом UARTx на платі. Відповідність брати зі сторінки плати в документації ArduPilot (Hardware → <назва плати>).

| Порт на платі | SERIALx | Пристрій | SERIALx_PROTOCOL | SERIALx_BAUD | Примітка |
|---|---|---|---|---|---|
| USB | SERIAL0 | Mission Planner | 2 (MAVLink2) | | |
| | | Приймач BAYCKRC ELRS 2.4 | 23 (RCIN) | | CRSF |
| | | GPS M10 | 5 (GPS) | 115 | Компас окремо по I2C |
| | | VTX Reaper Extreme | 44 (IRC Tramp) | | Тільки TX FC → Tramp VTX |
| | | | | | |

Порти заповнити за сторінкою SpeedyBee F405 V4 у документації ArduPilot.

## Інші підключення

| Сигнал | Пад на FC | Пристрій | Примітка |
|---|---|---|---|
| I2C (SCL/SDA) | | Компас | |
| Buzzer +/- | | Бузер | |
| Відео вхід | | Камера | |
| Відео вихід | | VTX | |
| 5V / 9V / 10V | | | Хто звідки живиться |
| Датчик струму | | ESC | Коефіцієнт → `BATT_AMP_PERVLT` |

## Схема

Фото або схему класти поруч: `wiring/wiring-revA.png` (зображення схем дозволені в git).
