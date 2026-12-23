"""Print the figures quoted in README.md, the charts and the promotion pack.
    python3 scripts/facts.py
"""
import csv, pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"
Y = {int(r["year"]): r for r in csv.DictReader(open(D / "yearly.csv"))}
days = list(csv.DictReader(open(D / "daily.csv")))
avg = lambda c, a, b: round(sum(float(Y[y][c]) for y in range(a, b + 1)) / (b - a + 1), 2)
top = lambda c, n=6: sorted(((float(r[c]), y) for y, r in Y.items() if r[c]), reverse=True)[:n]
print("days", len(days), "to", days[-1]["date"], "| complete years", sum(r["complete_year"] == "yes" for r in Y.values()))
for c in ("days_30c_or_more", "days_25c_or_more", "days_with_frost", "days_below_freezing_all_day"):
    print(c, {f"{a}-{b}": avg(c, a, b) for a, b in ((1901, 1930), (1901, 1950), (1931, 1960), (1961, 1990), (1991, 2020), (1996, 2025), (1997, 2026))}, "top", top(c))
print("mean temperature", {f"{a}-{b}": avg("mean_temperature_c", a, b) for a, b in ((1901, 1930), (1961, 1990), (1991, 2020), (1996, 2025))}, "top", top("mean_temperature_c", 7))
print("no day at 30", [y for y, r in Y.items() if r["days_30c_or_more"] == "0" and y > 1950])
print("no day below freezing all day", [y for y, r in Y.items() if r["days_below_freezing_all_day"] == "0"])
print("fewest frosts", sorted((int(r["days_with_frost"]), y) for y, r in Y.items())[:5])
s = lambda a, b: sum(int(Y[y]["heatwaves"]) for y in range(a, b + 1))
print("heatwaves 1901-1950", s(1901, 1950), "| 1951-2000", s(1951, 2000), "| 2001-2025", s(2001, 2025), "| 2026", s(2026, 2026))
print("days at 30, 1901-1950", sum(int(Y[y]["days_30c_or_more"]) for y in range(1901, 1951)))
print("hottest", sorted(((float(d["highest_temperature_c"]), d["date"]) for d in days), reverse=True)[:4], "| coldest", sorted((float(d["lowest_temperature_c"]), d["date"]) for d in days)[:3])
