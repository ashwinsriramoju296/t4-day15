"""Wind energy yield risk scorecard for a France wind farm operator.

Loads real Open-Meteo rows for Paris, computes a daily yield-risk band from
wind speed and solar irradiance, and reports observed counts by band.
No accuracy claim; observed values only.
"""
import csv
import json
import os
import sys

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def load_rows(path=DATA):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def score_row(row):
    wind = float(row["wind_speed_max_kmh"])
    solar = float(row["shortwave_radiation_sum_mjm2"])
    index = round(wind * 0.5 + solar * 2.0, 2)
    if wind >= 20 or solar >= 4.0:
        band = "HIGH YIELD"
    elif wind >= 10 or solar >= 2.0:
        band = "MEDIUM YIELD"
    else:
        band = "LOW YIELD"
    return {"date": row["date"], "wind": wind, "solar": solar, "index": index, "band": band}


def summarize(rows):
    scored = [score_row(r) for r in rows]
    counts = {}
    for s in scored:
        counts[s["band"]] = counts.get(s["band"], 0) + 1
    avg_index = round(sum(s["index"] for s in scored) / len(scored), 2)
    return {"n": len(scored), "counts": counts, "avg_index": avg_index, "rows": scored}


def main():
    rows = load_rows()
    result = summarize(rows)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
