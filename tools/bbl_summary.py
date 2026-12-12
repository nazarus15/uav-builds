#!/usr/bin/env python3
"""Підсумок польоту з Blackbox Betaflight для звіту сесії.

Вхід: CSV, отриманий з .BBL утилітою blackbox_decode
(https://github.com/betaflight/blackbox-tools) або експортом з Blackbox Explorer.
    blackbox_decode S001_FLT-003_TP-1.03.BBL
    python tools/bbl_summary.py S001_FLT-003_TP-1.03.01.csv --cells 6 --out summary_FLT-003.md

Що рахує (Markdown-таблиця, готова до вставки в summary.md сесії):
  - тривалість запису і частота логування;
  - напруга паку: на старті, мінімум, в кінці, на банку;
  - струм: середній, максимальний, 95-й перцентиль; витрата мА·год;
  - газ: середній, у рівному польоті (стіки по центру) разом зі струмом — оцінка висіння;
  - мотори: середнє по кожному, розкид між моторами, частка часу в насиченні;
  - шум гіроскопа в рівному польоті (СКВ по осях) і найбільші піки спектра (потрібен numpy).

Скрипт не змінює вхідний файл. Колонки шукає за початком назви, тому працює
з різними версіями blackbox_decode і Blackbox Explorer. Якщо колонки немає, відповідний
рядок пропускається.
"""
import argparse
import csv
import statistics as st
import sys
from pathlib import Path

try:
    import numpy as np
except ImportError:  # спектр не рахується, решта працює
    np = None


def find_col(header, *prefixes):
    for p in prefixes:
        for i, h in enumerate(header):
            if h.strip().startswith(p):
                return i
    return None


def load(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        rows = list(csv.reader(f))
    # blackbox_decode інколи пише службові рядки до заголовка: шукаємо рядок з "time"
    for k, r in enumerate(rows[:50]):
        if any(c.strip().startswith("time") for c in r):
            return [c.strip() for c in r], rows[k + 1:]
    raise SystemExit(f"{path}: не знайдено заголовок з колонкою time")


def column(rows, idx, scale=1.0):
    out = []
    for r in rows:
        try:
            out.append(float(r[idx]) * scale)
        except (IndexError, ValueError):
            out.append(None)
    return out


def clean(values):
    return [v for v in values if v is not None]


def pct(values, q):
    v = sorted(clean(values))
    if not v:
        return None
    k = min(len(v) - 1, max(0, round(q / 100 * (len(v) - 1))))
    return v[k]


def fmt(v, nd=1, unit=""):
    if v is None:
        return "—"
    return f"{v:.{nd}f}{(' ' + unit) if unit else ''}"


def spectrum_peaks(signal, fs, fmin=30.0, n_peaks=3, seg_s=1.0):
    """Усереднений спектр (Welch без перекриття) і найбільші локальні піки вище fmin."""
    x = np.asarray([s for s in signal if s is not None], dtype=float)
    n = int(fs * seg_s)
    if n < 64 or len(x) < n:
        return []
    segs = len(x) // n
    win = np.hanning(n)
    acc = np.zeros(n // 2 + 1)
    for i in range(segs):
        seg = x[i * n:(i + 1) * n]
        seg = (seg - seg.mean()) * win
        acc += np.abs(np.fft.rfft(seg)) ** 2
    acc /= segs
    freqs = np.fft.rfftfreq(n, 1.0 / fs)
    mask = freqs >= fmin
    f, p = freqs[mask], acc[mask]
    peaks = [i for i in range(1, len(p) - 1) if p[i] > p[i - 1] and p[i] >= p[i + 1]]
    peaks.sort(key=lambda i: p[i], reverse=True)
    ref = p.max() if len(p) else 1.0
    return [(f[i], 10 * np.log10(p[i] / ref)) for i in peaks[:n_peaks]]


def main():
    ap = argparse.ArgumentParser(description="Підсумок польоту з CSV Blackbox")
    ap.add_argument("csv", type=Path)
    ap.add_argument("--cells", type=int, default=6, help="кількість банок послідовно (6S = 6)")
    ap.add_argument("--motor-min", type=float, default=48, help="мінімальне значення motor[] (DShot: 48)")
    ap.add_argument("--motor-max", type=float, default=2047, help="максимальне значення motor[] (DShot: 2047)")
    ap.add_argument("--stick-deadband", type=float, default=20,
                    help="|rcCommand roll/pitch/yaw| менше цього = стіки по центру")
    ap.add_argument("--out", type=Path, help="записати Markdown у файл замість stdout")
    a = ap.parse_args()

    header, rows = load(a.csv)
    rows = [r for r in rows if len(r) >= len(header) // 2]
    if len(rows) < 10:
        raise SystemExit("Замало рядків даних")

    lines = [f"### {a.csv.name}", "", "| Параметр | Значення |", "|---|---|"]
    add = lambda k, v: lines.append(f"| {k} | {v} |")

    # Час
    t_idx = find_col(header, "time (us)", "time")
    t = clean(column(rows, t_idx, 1e-6))
    dur = t[-1] - t[0]
    dts = [b - a_ for a_, b in zip(t, t[1:]) if b > a_]
    fs = 1.0 / st.median(dts) if dts else None
    add("Тривалість запису", fmt(dur, 1, "с") + f" ({fmt(dur / 60, 2, 'хв')})")
    add("Частота логування", fmt(fs, 0, "Гц"))

    # Напруга
    v_idx = find_col(header, "vbatLatest (V)", "vbatLatest", "vbat")
    if v_idx is not None:
        v = column(rows, v_idx)
        vc = clean(v)
        if vc and max(vc) > 100:  # сирі значення в сотих або тисячних вольта
            div = 100.0 if max(vc) < 10000 else 1000.0
            v = [x / div if x is not None else None for x in v]
            vc = clean(v)
        head = vc[: max(1, len(vc) // 50)]
        tail = vc[-max(1, len(vc) // 50):]
        v0, vmin, v1 = st.median(head), min(vc), st.median(tail)
        add("Напруга на старті / мін. / в кінці, В", f"{fmt(v0, 2)} / {fmt(vmin, 2)} / {fmt(v1, 2)}")
        add("Те саме на банку, В", f"{fmt(v0 / a.cells, 2)} / {fmt(vmin / a.cells, 2)} / {fmt(v1 / a.cells, 2)}")

    # Струм і енергія
    i_idx = find_col(header, "amperageLatest (A)", "amperageLatest")
    cur = None
    if i_idx is not None:
        cur = column(rows, i_idx)
        cc = clean(cur)
        if cc and max(cc) > 300:  # сирі значення в сотих ампера
            cur = [x / 100 if x is not None else None for x in cur]
            cc = clean(cur)
        add("Струм середній / 95-й перцентиль / макс., А",
            f"{fmt(st.mean(cc))} / {fmt(pct(cur, 95))} / {fmt(max(cc))}")
    e_idx = find_col(header, "energyCumulative (mAh)", "energyCumulative")
    if e_idx is not None:
        e = clean(column(rows, e_idx))
        add("Витрачено (energyCumulative), мА·год", fmt(e[-1] - e[0], 0))
    elif cur is not None and fs:
        mah = sum(clean(cur)) / fs / 3.6
        add("Витрачено (інтеграл струму), мА·год", fmt(mah, 0))

    # Газ і рівний політ
    thr_idx = find_col(header, "rcCommand[3]")
    rc_idx = [find_col(header, f"rcCommand[{k}]") for k in range(3)]
    steady = None
    if thr_idx is not None:
        thr = [(x - 1000) / 10 if x is not None else None for x in column(rows, thr_idx)]
        add("Газ середній, %", fmt(st.mean(clean(thr))))
        if all(i is not None for i in rc_idx):
            rc = [column(rows, i) for i in rc_idx]
            steady = [all(c[j] is not None and abs(c[j]) < a.stick_deadband for c in rc) and thr[j] is not None
                      and thr[j] > 15 for j in range(len(rows))]
            share = sum(steady) / len(steady) * 100
            st_thr = [thr[j] for j in range(len(rows)) if steady[j]]
            add("Частка часу зі стіками по центру, %", fmt(share, 0))
            if st_thr:
                add("Газ зі стіками по центру (≈ висіння / рівний політ), медіана %", fmt(st.median(st_thr)))
                if cur is not None:
                    st_cur = [cur[j] for j in range(len(rows)) if steady[j] and cur[j] is not None]
                    if st_cur:
                        add("Струм зі стіками по центру, медіана А", fmt(st.median(st_cur)))

    # Мотори
    m_idx = [find_col(header, f"motor[{k}]") for k in range(8)]
    m_idx = [i for i in m_idx if i is not None]
    if m_idx:
        span = a.motor_max - a.motor_min
        means, sat = [], 0
        mcols = [column(rows, i) for i in m_idx]
        for c in mcols:
            means.append((st.mean(clean(c)) - a.motor_min) / span * 100)
        for j in range(len(rows)):
            if any(c[j] is not None and c[j] >= a.motor_max * 0.98 for c in mcols):
                sat += 1
        add(f"Мотори, середнє у % (M1…M{len(m_idx)})", " / ".join(fmt(m, 1) for m in means))
        add("Розкид між моторами, п.п.", fmt(max(means) - min(means), 1))
        add("Час у насиченні (будь-який мотор ≥ 98 %), %", fmt(sat / len(rows) * 100, 2))

    # Гіроскоп
    g_idx = [find_col(header, f"gyroADC[{k}]") for k in range(3)]
    axes = ("roll", "pitch", "yaw")
    if all(i is not None for i in g_idx):
        gyro = [column(rows, i) for i in g_idx]
        sel = (lambda j: steady[j]) if steady and any(steady) else (lambda j: True)
        noise = []
        for g in gyro:
            vals = [g[j] for j in range(len(rows)) if sel(j) and g[j] is not None]
            noise.append(st.pstdev(vals) if len(vals) > 1 else None)
        add("СКВ gyro у рівному польоті roll / pitch / yaw, од. логу", " / ".join(fmt(n, 1) for n in noise))
        if np is not None and fs:
            for name, g in zip(axes, gyro):
                peaks = spectrum_peaks(g, fs)
                if peaks:
                    add(f"Піки спектра gyro {name} (Гц, дБ від макс.)",
                        ", ".join(f"{f:.0f} Гц ({d:.0f})" for f, d in peaks))
        elif np is None:
            add("Спектр gyro", "не пораховано: немає numpy (pip install numpy)")

    lines += ["", "_Пороги для порівняння: FTP-001, розділи 8 і 10. Висновки пиши у звіт сесії._", ""]
    text = "\n".join(lines)
    if a.out:
        a.out.write_text(text, encoding="utf-8")
        print(f"Записано {a.out}")
    else:
        print(text)


if __name__ == "__main__":
    sys.exit(main())
