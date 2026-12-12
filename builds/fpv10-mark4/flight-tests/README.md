# Льотні випробування fpv10-mark4

Програма перших польотів борту на Betaflight: сім етапів від наземних перевірок до польотів на дальність. Кожен етап відкривається тільки після звіту про завершення попереднього.

## Документи

| Документ | Де | Що в ньому |
|---|---|---|
| FTP-001. Програма льотних випробувань | [Google Doc](https://docs.google.com/document/d/1WLecjMP7mcuq2RlDq72ARsmC6YUCZON7VvSzmNfG4Ss/edit) | Етапи, тест-пункти, ліміти, пороги, ризики |
| SOP-001. Процедури та чеклисти | [Google Doc](https://docs.google.com/document/d/1-ScCf5SE5WedlOYEtE4vhCaKNUwomjpl0IPYhLjj-AM/edit) | Чеклисти польоту, аварійні процедури, батарея |
| FRM-001. Шаблони звітності | [Google Doc](https://docs.google.com/document/d/14dl1i8JL9ViLXOV_x6tiv3Au3dlC1ifbRRcR8dm5-S8/edit) | Карта польоту, звіт сесії, аномалія, завершення етапу |
| Журнал льотних випробувань | [Google Sheets](https://docs.google.com/spreadsheets/d/1IA1XM_2taOrTo3Wthm3vPPdBSVKg3SVAO4P3aW5zL8Y/edit) | Польоти, батарея, конфігурації, аномалії, ТО, етапи |
| Сирі дані | [Drive: fpv10-mark4/Logs](https://drive.google.com/drive/folders/1NXVQQtZ_zlA16kvjMNXHoBBJENK3_-Xf) | Blackbox, DVR, логи пульта, фото карт, звіти сесій |
| Тека програми в Drive | [Drive: fpv10-mark4/Flight Tests](https://drive.google.com/drive/folders/1K1htxYZlEaZAXa2HW9qwjJObc2_rWvKm) | Документи вище |

## Етапи

| Етап | Що | Статус |
|---|---|---|
| 0 | Наземні перевірки, failsafe, Blackbox, spool-up | В роботі |
| 1 | Перше висіння в прямій видимості, ANGLE | |
| 2 | Перші польоти FPV | |
| 3 | ACRO, PID і фільтри за Blackbox | |
| 4 | Енергетика: крива розряду, калібрування струму | |
| 5 | GPS Rescue і failsafe у повітрі | |
| 6 | Дистанція і висота | |

Актуальний статус — вкладка «Етапи» журналу. Тут оновлюється при закритті етапу.

## Що де зберігається

| Що | Де | Чому |
|---|---|---|
| Процедури, програма, звіти | Google Docs | Друк у поле, коментарі, зручне редагування |
| Числа польотів | Google Sheets | Фільтри, підсумки, графіки |
| Конфігурація Betaflight (`diff all`) | [`../params/betaflight/`](../params/betaflight/) | Історія змін у git, порівняння версій |
| Метадані й висновки сесій | `sessions/S###_YYYY-MM-DD/` | Короткий текстовий слід поруч із конфігурацією |
| `.BBL`, DVR, CSV пульта | Drive `Logs/S###/` | Важкі файли, у git не потрапляють (`.gitignore`) |

## Ідентифікатори

| Об'єкт | Формат | Приклад |
|---|---|---|
| Сесія | `S###` | `S001` |
| Політ (наскрізно) | `FLT-###` | `FLT-007` |
| Тест-пункт | `TP-<етап>.<номер>` | `TP-1.03` |
| Конфігурація | `bfNN` | `bf04` |
| Аномалія | `ANM-###` | `ANM-002` |
| Цикл паку | `P1-C##` | `P1-C05` |

Файли в Drive: `S001_FLT-003_TP-1.03.BBL`, `S001_FLT-003_dvr.avi`, `S001_FLT-003_card.jpg`, `S001_edgetx.csv`.

## Порядок роботи

### До сесії

1. Карти польотів (FRM-001, форма А) з тест-пунктами з FTP-001.
2. Тека сесії в репозиторії:
   ```
   python tools/new_session.py --build fpv10-mark4 --date 2026-12-20 --stage 1 --site "<майданчик>" --flights 2
   ```
   Скрипт сам бере наступні номери `S###` і `FLT-###` і друкує імена файлів для Drive.
3. `diff all` актуальний і закомічений; номер `bfNN` записаний у карти.

### Після сесії (до 24 год)

1. Blackbox, DVR, CSV пульта, фото карт → Drive `Logs/S###/`, перейменувати.
2. Декодувати Blackbox і зробити підсумок:
   ```
   blackbox_decode S001_FLT-003_TP-1.03.BBL
   python tools/bbl_summary.py S001_FLT-003_TP-1.03.01.csv --out summary_FLT-003.md
   ```
   Таблицю вставити в `summary.md` сесії.
3. Журнал (Google Sheets): польоти, батарея, аномалії.
4. `session.yaml` заповнити, звіт сесії (форма Б) у Google Docs.
5. Коміт: `fpv10-mark4: S001 перше висіння, TP-1.01–1.03`.

## Інструменти

| Інструмент | Навіщо |
|---|---|
| [Blackbox Explorer](https://blackbox.betaflight.com/) | Перегляд логу, спектр gyro (Analyser) |
| [blackbox-tools](https://github.com/betaflight/blackbox-tools) (`blackbox_decode`) | `.BBL` → CSV для `bbl_summary.py` |
| [PIDtoolbox](https://pidtoolbox.com/) | Step response і спектри для етапу 3 |
| [`tools/new_session.py`](../../../tools/new_session.py) | Нова тека сесії з номерами |
| [`tools/bbl_summary.py`](../../../tools/bbl_summary.py) | Підсумок польоту з CSV Blackbox у Markdown |

## Сесії

| Сесія | Дата | Етап | Польоти | Висновок |
|---|---|---|---|---|
| — | | | | |
