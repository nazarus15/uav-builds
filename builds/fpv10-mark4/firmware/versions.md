# Версії прошивок

Оновлювати при кожній перепрошивці. Стару версію не стирати, а переносити в історію.

## Поточні

| Компонент | Прошивка | Версія | Дата | Звідки |
|---|---|---|---|---|
| Польотний контролер (SpeedyBee F405 V4) | ArduCopter | ще не прошито | | firmware.ardupilot.org → Copter → stable → `speedybeef4v4` |
| ESC (SpeedyBee BLS 55A) | BLHeli_S (заводська) | уточнити | | — |
| Приймач (BAYCKRC ELRS 2.4 v1.0) | ExpressLRS | уточнити | | ExpressLRS Configurator |
| Пульт (Boxer, внутрішній модуль) | ExpressLRS | уточнити | | ExpressLRS Configurator / Lua-скрипт ELRS на пульті |
| Пульт (Boxer, система) | EdgeTX | уточнити | | EdgeTX Buddy |
| GPS | u-blox M10 | — | | Налаштовується ArduPilot автоматично |
| VTX (Reaper Extreme 2.5 Вт) | — | — | | Не прошивається |

## Як прошивати FC

1. Перша прошивка (з Betaflight на ArduPilot): затиснути кнопку BOOT на FC, підключити USB, прошити файл `arducopter_with_bl.hex` DFU-інструментом (STM32CubeProgrammer або Betaflight Configurator у режимі DFU).
2. Наступні оновлення: файл `.apj` через Mission Planner → Install Firmware.
3. Версію брати актуальну стабільну (stable) на момент прошивки, записати сюди точний номер.

## Плани

| Що | Навіщо | Коли |
|---|---|---|
| ESC: BLHeli_S → Bluejay | Двосторонній DShot: ArduPilot отримує оберти кожного мотора → notch-фільтр точно слідкує за вібраціями (`INS_HNTCH_MODE` = 3). На SpeedyBee F405 V4 двосторонній DShot доступний на виходах 1–4 | Після перших стабільних польотів на заводській прошивці |
| ELRS: однакова основна версія на пульті й приймачі | Без цього приймач не зв'яжеться з пультом | До першого прив'язування |

## Історія

| Дата | Компонент | Було → стало | Навіщо |
|---|---|---|---|
