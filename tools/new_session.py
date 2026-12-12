#!/usr/bin/env python3
"""Створює теку нової льотної сесії з шаблону.

Приклад (з кореня репозиторію):
    python tools/new_session.py --build fpv10-mark4 --date 2026-12-20 --stage 1 --site "Поле Х" --flights 3

Що робить:
  1. Знаходить наступний номер сесії S### у builds/<борт>/flight-tests/sessions/.
  2. Знаходить наступний номер польоту FLT-### за всіма session.yaml борту.
  3. Створює теку S###_YYYY-MM-DD з session.yaml і summary.md, підставивши номери.
  4. Друкує імена файлів, під якими зберігати Blackbox, DVR і лог пульта в Drive.

Лише стандартна бібліотека Python 3.8+.
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESSION_RE = re.compile(r"^S(\d{3})_")
FLIGHT_RE = re.compile(r"FLT-(\d{3})")


def next_session(sessions_dir: Path) -> int:
    nums = [int(m.group(1)) for p in sessions_dir.iterdir() if p.is_dir() and (m := SESSION_RE.match(p.name))]
    return max(nums, default=0) + 1


def next_flight(sessions_dir: Path) -> int:
    nums = []
    for f in sessions_dir.glob("S*/session.yaml"):
        nums += [int(n) for n in FLIGHT_RE.findall(f.read_text(encoding="utf-8"))]
    nums = [n for n in nums if n > 0]
    return max(nums, default=0) + 1


def render(text: str, values: dict) -> str:
    for key, val in values.items():
        text = text.replace("{{" + key + "}}", str(val))
    return text


def main() -> int:
    ap = argparse.ArgumentParser(description="Нова льотна сесія з шаблону")
    ap.add_argument("--build", required=True, help="назва борту, наприклад fpv10-mark4")
    ap.add_argument("--date", default=dt.date.today().isoformat(), help="YYYY-MM-DD, за замовчуванням сьогодні")
    ap.add_argument("--stage", default="", help="етап FTP-001, наприклад 1")
    ap.add_argument("--site", default="", help="назва майданчика")
    ap.add_argument("--flights", type=int, default=1, help="скільки польотів заплановано")
    args = ap.parse_args()

    try:
        dt.date.fromisoformat(args.date)
    except ValueError:
        print(f"Дата {args.date!r} не у форматі YYYY-MM-DD", file=sys.stderr)
        return 1

    ft_dir = ROOT / "builds" / args.build / "flight-tests"
    sessions_dir = ft_dir / "sessions"
    template_dir = sessions_dir / "_template"
    if not template_dir.is_dir():
        print(f"Немає шаблону {template_dir.relative_to(ROOT)}", file=sys.stderr)
        return 1

    s_num = next_session(sessions_dir)
    f_first = next_flight(sessions_dir)
    session_id = f"S{s_num:03d}"
    flights = [f"FLT-{n:03d}" for n in range(f_first, f_first + args.flights)]
    flights_yaml = "\n".join(
        f"  - id: {fid}\n"
        f"    test_points: []        # [TP-1.01, TP-1.02]\n"
        f"    result: \"\"             # Виконано / Частково / Не виконано / NO-GO\n"
        f"    config: \"\"             # bfNN\n"
        f"    duration_min: null\n"
        f"    anomaly: \"\"            # ANM-### або порожньо\n"
        f"    blackbox: {session_id}_{fid}_TP-x.xx.BBL   # x.xx замінити на тест-пункт\n"
        f"    dvr: {session_id}_{fid}_dvr.avi"
        for fid in flights
    )

    out_dir = sessions_dir / f"{session_id}_{args.date}"
    out_dir.mkdir()
    values = {
        "SESSION": session_id,
        "DATE": args.date,
        "BUILD": args.build,
        "STAGE": args.stage,
        "SITE": args.site,
        "FLIGHTS": flights_yaml,
        "FLIGHT_RANGE": f"{flights[0]} … {flights[-1]}",
    }
    for name in ("session.yaml", "summary.md"):
        src = template_dir / name
        (out_dir / name).write_text(render(src.read_text(encoding="utf-8"), values), encoding="utf-8")

    print(f"Створено {out_dir.relative_to(ROOT)}")
    print(f"Польоти: {', '.join(flights)}")
    print("\nІмена файлів у Drive, тека Logs/" + session_id + "/:")
    for fid in flights:
        print(f"  {session_id}_{fid}_TP-x.xx.BBL   {session_id}_{fid}_dvr.avi   {session_id}_{fid}_card.jpg")
    print(f"  {session_id}_edgetx.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
