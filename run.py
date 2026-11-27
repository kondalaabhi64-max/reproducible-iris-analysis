import csv
import io
import statistics
import sys
import urllib.request
import zipfile
from pathlib import Path

if sys.version_info[:3] != (3, 11, 9):
    raise SystemExit("Use Python 3.11.9")
root = Path(__file__).resolve().parent
raw = root / "data/raw/iris.zip"
raw.parent.mkdir(parents=True, exist_ok=True)
if not raw.exists():
    with urllib.request.urlopen("https://archive.ics.uci.edu/static/public/53/iris.zip", timeout=60) as response:
        raw.write_bytes(response.read())
with zipfile.ZipFile(raw) as archive:
    rows = list(csv.reader(io.StringIO(archive.read("iris.data").decode("ascii"))))
groups = {}
for row in rows:
    if row:
        groups.setdefault(row[4], []).append(float(row[2]))
assert len(groups) == 3 and all(len(v) == 50 for v in groups.values())
a, b = groups["Iris-setosa"], groups["Iris-versicolor"]
difference = statistics.mean(b) - statistics.mean(a)
assert round(difference, 2) == 2.80, f'Unexpected mean difference: {difference}'
out = root / "results"
out.mkdir(exist_ok=True)
with (out / "summary.csv").open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["species", "n", "mean_petal_cm", "sd_petal_cm"])
    for name, values in sorted(groups.items()):
        writer.writerow([name, len(values), f"{statistics.mean(values):.3f}", f"{statistics.stdev(values):.3f}"])
(out / "difference.txt").write_text(f"Versicolor minus setosa mean petal length: {difference:.3f} cm\n")
print((out / "difference.txt").read_text())
