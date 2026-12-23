"""Build data/ from archive/daily.csv: the temperature each day, and one row per year.
    python3 scripts/build.py        (standard library only)
"""
import csv, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def stop(msg):
    raise SystemExit("build: " + msg)


days = []
for r in csv.DictReader(open(ROOT / "archive" / "daily.csv")):
    if not (r["TG"] and r["TN"] and r["TX"]):
        stop(f"no temperature on {r['date']}")
    mean, low, high = (int(r[k]) for k in ("TG", "TN", "TX"))  # tenths of a degree, so the counts are exact
    if not -300 < low <= mean <= high < 450:
        stop(f"odd values on {r['date']}: {low} {mean} {high}")
    days.append((datetime.date.fromisoformat(r["date"]), mean, low, high))
if any(b[0] - a[0] != datetime.timedelta(1) for a, b in zip(days, days[1:])):
    stop("a day is missing or repeated")

# KNMI's heatwave: five or more days in a row at 25 degrees or more, three of them at 30 or more. It counts in the year it starts.
waves, run = {}, []
for d in days + [(datetime.date(9999, 1, 1), 0, 0, 0)]:
    if d[3] >= 250:
        run.append(d)
        continue
    if len(run) >= 5 and sum(x[3] >= 300 for x in run) >= 3:
        waves.setdefault(run[0][0].year, []).append(len(run))
    run = []
if sum(len(v) for y, v in waves.items() if y <= 2025) != 39:
    stop("KNMI counts 39 heatwaves from 1901 to 2025; the corrected series may have changed")
old = [d for d in days if d[0] < datetime.date(1951, 9, 1)]
if (sum(d[3] for d in old), sum(d[2] for d in old)) != (2419886, 913071):
    stop("KNMI has changed its corrected temperatures before September 1951: check every figure in the text")

years = {}
for d in days:
    years.setdefault(d[0].year, []).append(d)
t = lambda x: f"{x / 10:.1f}"
out = []
for y, v in sorted(years.items()):
    full = len(v) == (datetime.date(y + 1, 1, 1) - datetime.date(y, 1, 1)).days
    hot, cold = max(v, key=lambda d: d[3]), min(v, key=lambda d: d[2])
    out.append([y, len(v), f"{sum(d[1] for d in v) / len(v) / 10:.2f}" if full else "", sum(d[3] >= 300 for d in v), sum(d[3] >= 250 for d in v),
                len(waves.get(y, [])), sum(d[2] < 0 for d in v), sum(d[3] < 0 for d in v), t(hot[3]), hot[0], t(cold[2]), cold[0], "yes" if full else "no"])
if any(o[-1] == "no" for o in out[:-1]):
    stop("an earlier year is incomplete")


def write(name, head, rows):
    path = ROOT / "data" / name
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {path.stat().st_size:,} bytes")


write("yearly.csv", ["year", "days_measured", "mean_temperature_c", "days_30c_or_more", "days_25c_or_more", "heatwaves", "days_with_frost", "days_below_freezing_all_day",
                     "highest_temperature_c", "highest_date", "lowest_temperature_c", "lowest_date", "complete_year"], out)
write("daily.csv", ["date", "mean_temperature_c", "lowest_temperature_c", "highest_temperature_c"], [[d[0], t(d[1]), t(d[2]), t(d[3])] for d in days])
