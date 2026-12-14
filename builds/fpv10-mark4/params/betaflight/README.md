# Конфігурації Betaflight

Одна версія = один файл виводу `diff all` з вкладки CLI (Save to file).

```
YYYY-MM-DD_rev<X>_bf<NN>_<що>.txt
2026-12-14_revA_bf01_baseline.txt
2026-12-15_revA_bf02_ground-checks.txt
2026-12-28_revA_bf05_d-gain-roll-0.7.txt
```

- `bfNN` наскрізний для борту, окремий від версій ArduPilot (`vNN`).
- Кожна версія = рядок у [`../changelog.md`](../changelog.md) (розділ «Betaflight») і на вкладці «Конфігурації» [журналу](https://docs.google.com/spreadsheets/d/1IA1XM_2taOrTo3Wthm3vPPdBSVKg3SVAO4P3aW5zL8Y/edit).
- Порівняти дві версії: `git diff --no-index 2026-12-14_revA_bf01_baseline.txt 2026-12-15_revA_bf02_ground-checks.txt`.
- Відновити версію: CLI → вставити вміст файлу → `save`. Перед цим `defaults` лише якщо файл зроблено з тієї самої версії прошивки.
- Зміна конфігурації в полі (через додаток SpeedyBee) переноситься сюди того ж дня.
