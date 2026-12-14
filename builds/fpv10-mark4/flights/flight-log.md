# Журнал польотів

Лог кожного польоту лежить у Drive: [fpv10-mark4 / Logs](https://drive.google.com/drive/folders/1NXVQQtZ_zlA16kvjMNXHoBBJENK3_-Xf).

## Перші польоти: Betaflight

Програма, карта польоту і журнал — у [`../flight-tests/`](../flight-tests/). Польоти записуються в [журнал у Google Sheets](https://docs.google.com/spreadsheets/d/1IA1XM_2taOrTo3Wthm3vPPdBSVKg3SVAO4P3aW5zL8Y/edit).

## Пізніше: перші польоти на ArduPilot

Після польотів на Betaflight і перепрошивки на ArduCopter; кожен етап починати лише після успішного попереднього. Пропи ставити тільки після проходження `checklists/first-power-up.md`.

| Етап | Режим | Мета | Критерій успіху | Що дивитися в лозі |
|---|---|---|---|---|
| F1 | Stabilize | Висіння на 1–2 м, 1–2 хв | Стабільно висить, немає осциляцій | `VIBE` (X/Y/Z < 30 м/с²), `BAT.Curr` у висінні, сирі дані IMU для FFT |
| F2 | Stabilize | Висіння після notch-фільтра | Вібрації нижчі, ніж у F1 | FFT до/після, `VIBE` |
| F3 | AltHold | Утримання висоти | Висота ±0.5 м без втручання | `CTUN.Alt` vs `CTUN.DAlt`, `MOT_THST_HOVER` вивчився |
| F4 | Loiter | Утримання позиції по GPS | Стоїть на місці, не «закручується» | `GPS.NSats`, `GPS.HDop`, `MAG`, `XKF4.SM` (узгодженість компаса) |
| F5 | RTL | Повернення тумблером | Набирає `RTL_ALT`, летить додому, сідає | Траєкторія, точність посадки |
| F6 | Loiter → failsafe | Вимкнути пульт на висоті | Спрацьовує RTL | `ERR`, `EV`, зміна режиму |
| F7 | AltHold | Autotune roll/pitch, потім yaw | Autotune завершився, PID збережені | `ATUN` |
| F8 | Будь-який | Тест дальності відео й зв'язку | Чиста картинка, LQ у нормі | `RSSI`/LQ, потужність VTX |

## Журнал польотів на ArduPilot

| № | Дата | Rev | Params | Пак | Час, хв | Етап / мета | Результат | Лог |
|---|---|---|---|---|---|---|---|---|
| | | A | | P1 | | F1 | | |
