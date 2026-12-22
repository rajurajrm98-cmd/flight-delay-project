import csv
import sqlite3
from pathlib import Path

def clean(rows):
    """Remove duplicate and invalid rows, then flag delayed flights."""
    seen, good, bad = set(), [], []
    for r in rows:
        if r["flight_id"] in seen:
            continue
        seen.add(r["flight_id"])
        delay = r["delay_minutes"]
        if not delay.isdigit():
            bad.append(r)
            continue
        good.append({**r, "delay_minutes": int(delay), "is_delayed": int(int(delay) > 15)})
    return good, bad

def write_csv(path, rows):
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def main():
    with open("data_lake/raw/flights.csv", newline="") as f:
        good, bad = clean(list(csv.DictReader(f)))
    write_csv(Path("data_lake/curated/flights_clean.csv"), good)
    write_csv(Path("data_lake/rejected/flights_bad.csv"), bad)

    db = sqlite3.connect("warehouse.db")
    with db:
        db.execute("DROP TABLE IF EXISTS flights")
        db.execute("CREATE TABLE flights (flight_id TEXT PRIMARY KEY, flight_no TEXT, flight_date TEXT, "
                   "origin TEXT, destination TEXT, delay_minutes INTEGER, is_delayed INTEGER)")
        db.executemany("INSERT INTO flights VALUES (:flight_id,:flight_no,:flight_date,:origin,"
                       ":destination,:delay_minutes,:is_delayed)", good)
    print(f"Loaded: {len(good)}, Rejected: {len(bad)}")
    for row in db.execute("SELECT origin, COUNT(*), SUM(is_delayed) FROM flights GROUP BY origin ORDER BY 3 DESC"):
        print(row)
    db.close()

if __name__ == "__main__":
    main()
