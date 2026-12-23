"""Download the daily temperatures at De Bilt from the Dutch weather institute, KNMI.
    python3 scripts/fetch.py        (standard library only)

Writes archive/daily.csv (date, mean, lowest and highest temperature in tenths of a degree, as published) and archive/sources.json.
The file holds KNMI's corrected ("homogenised") temperatures, in version 2.0 since early 2026.
"""
import csv, datetime, hashlib, io, json, pathlib, time, urllib.request, zipfile

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
URL = "https://cdn.knmi.nl/knmi/map/page/klimatologie/gegevens/daggegevens/etmgeg_260.zip"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


raw = get(URL)
text = zipfile.ZipFile(io.BytesIO(raw)).read("etmgeg_260.txt").decode("latin-1")
head, rows = None, []
for line in text.splitlines():
    cells = [c.strip() for c in line.split(",")]
    if line.startswith("# STN"):
        head = cells
        t = [head.index(c) for c in ("YYYYMMDD", "TG", "TN", "TX")]
    elif head and cells[0] == "260":
        d = cells[t[0]]
        rows.append([f"{d[:4]}-{d[4:6]}-{d[6:]}"] + [cells[i] for i in t[1:]])
if len(rows) < 46000 or rows[0][0] != "1901-01-01":
    raise SystemExit(f"fetch: expected daily rows from 1901-01-01, got {len(rows)}")
ARCHIVE.mkdir(exist_ok=True)
with open(ARCHIVE / "daily.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "TG", "TN", "TX"])
    w.writerows(rows)
(ARCHIVE / "sources.json").write_text(json.dumps({
    "url": URL, "station": "260 De Bilt", "retrieved": datetime.date.today().isoformat(),
    "sha256_of_download": hashlib.sha256(raw).hexdigest()}, indent=2) + "\n")
print(len(rows), "days to", rows[-1][0])
