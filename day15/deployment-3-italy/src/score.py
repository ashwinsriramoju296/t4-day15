"""Water / desalination plant risk scorecard for an Italy utility operator.

Loads real Open-Meteo rows for Rome, computes a daily plant-risk band from
wind speed and solar irradiance, reports observed counts by band.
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
    index = round(wind * 0.6 + solar * 1.5, 2)
    if wind >= 15 or solar >= 3.0:
        band = "HIGH RISK"
    elif wind >= 10 or solar >= 2.0:
        band = "MEDIUM RISK"
    else:
        band = "LOW RISK"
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
