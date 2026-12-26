"""Pendulum: g and its uncertainty from length and period readings.

Run:  python analysis.py      (standard library only)
"""
import csv
import math
from pathlib import Path

SWINGS = 10          # swings per timing
U_LENGTH = 0.001     # m, standard uncertainty of the length
FILE = Path(__file__).with_name("data") / "pendulum.csv"


def read(path=FILE):
    lines = [line for line in path.read_text().splitlines() if not line.startswith("#")]
    return [[float(v) for v in row.values()] for row in csv.DictReader(lines)]


def period(times):
    """Mean period and its standard uncertainty (repeat scatter only)."""
    n = len(times)
    mean = sum(times) / n
    s = math.sqrt(sum((t - mean) ** 2 for t in times) / (n - 1))
    return mean / SWINGS, s / math.sqrt(n) / SWINGS


def line_fit(x, y):
    """Least-squares line y = a + b x with standard uncertainties of a and b."""
    n = len(x)
    xm, ym = sum(x) / n, sum(y) / n
    sxx = sum((xi - xm) ** 2 for xi in x)
    b = sum((xi - xm) * (yi - ym) for xi, yi in zip(x, y)) / sxx
    a = ym - b * xm
    s = math.sqrt(sum((yi - a - b * xi) ** 2 for xi, yi in zip(x, y)) / (n - 2))
    return a, b, s * math.sqrt(1 / n + xm**2 / sxx), s / math.sqrt(sxx)


def main():
    rows = read()
    lengths = [r[0] for r in rows]
    periods = [period(r[1:]) for r in rows]
    squares = [t**2 for t, _ in periods]
    print("L (m)   T (s)    u(T) (s)  T^2 (s^2)  g (m/s^2)  u(g) (m/s^2)")
    for length, (t, u), square in zip(lengths, periods, squares):
        g = 4 * math.pi**2 * length / square
        ug = g * math.hypot(U_LENGTH / length, 2 * u / t)
        print(f"{length:.3f}  {t:.4f}  {u:.4f}    {square:.4f}     {g:.3f}      {ug:.3f}")
    a, b, ua, ub = line_fit(lengths, squares)
    g = 4 * math.pi**2 / b
    print(f"fit: T^2 = {a:.4f} + {b:.4f} L   u(a) = {ua:.4f}   u(b) = {ub:.4f}")
    print(f"g = {g:.3f} m/s^2, u(g) = {g * ub / b:.3f}, difference from 9.81: {100 * (g - 9.81) / 9.81:.2f} %")


if __name__ == "__main__":
    main()
