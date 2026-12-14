# Перші польоти fpv10-mark4

Проста покрокова програма: 11 тестів від перевірки на землі до GPS Rescue. До наступного тесту переходиш, тільки коли попередній пройдено.

## Документи

| Що | Де |
|---|---|
| Програма і чеклист | [Google Doc](https://docs.google.com/document/d/1-Y-JESszH9P5aCUXMQ_2c9aEaZ5xTT-a-dwUJucUBjA/edit) |
| Карта польоту (друкувати на кожен політ) | [Google Doc](https://docs.google.com/document/d/1myeSCVw8T7gmiKroSATBylerw6PhHqEzP1c8D1c27mw/edit) |
| Журнал польотів і статус тестів | [Google Sheets](https://docs.google.com/spreadsheets/d/1IA1XM_2taOrTo3Wthm3vPPdBSVKg3SVAO4P3aW5zL8Y/edit) |
| Логи (Blackbox, DVR) | [Drive: fpv10-mark4/Logs](https://drive.google.com/drive/folders/1NXVQQtZ_zlA16kvjMNXHoBBJENK3_-Xf), тека на кожен день `YYYY-MM-DD` |

## Тести

| № | Тест |
|---|---|
| 0 | На землі без пропів: мотори, failsafe, Blackbox, GPS, напруга |
| 1 | Пропи на землі, газ ~25 % без зльоту |
| 2 | Підскок 0.5–1 м |
| 3 | Висіння 1 хв |
| 4 | Висіння 3 хв |
| 5 | Квадрат 15 × 15 м у прямій видимості |
| 6 | Перший FPV |
| 7 | FPV-кола до 100 м |
| 8 | Довший політ 8 → 12 → 15 хв |
| 9 | ACRO на висоті |
| 10 | GPS Rescue перемикачем |

Статус — вкладка «Тести» журналу.

## Що в репозиторії

- Конфігурація Betaflight (`diff all`) після кожної зміни: [`../params/betaflight/`](../params/betaflight/).
- Логи сюди не кладуться, тільки в Drive.
- [`tools/bbl_summary.py`](../../../tools/bbl_summary.py) — необов'язковий скрипт, що робить короткий підсумок польоту з Blackbox (напруга, струм, газ висіння, мотори, шум гіроскопа). Вхід — CSV з `blackbox_decode`.
