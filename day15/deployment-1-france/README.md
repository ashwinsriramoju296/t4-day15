# Deployment 1 - France - Wind energy yield risk

Simulated forward deployment. Country: France. Archetype: wind farm operations team (simulated client).
Industry: 5 Wind Energy (Energy 1-9).

## Saved skill applied

agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)

Open-Meteo Forecast API, Paris (48.8566N, 2.3522E), fetched 2027-01-02, 7 daily rows.
Wind speed max (km/h) and shortwave radiation sum (MJ/m2) recorded. `data/sample.csv` holds 7 real rows. `data/SOURCE.txt` carries the citation.
Client, rollout and revenue figures are simulated. No real client named.

## What it does

Loads the real rows, scores each day with a transparent yield-risk scorecard (wind speed, solar irradiance), classifies HIGH / MEDIUM / LOW yield, and reports observed counts and average index. No accuracy claim.

## Run

```
cd src && python score.py
cd src && python demo_server.py --port 8091   # /health, /summary
python neon_sync.py          # optional
```

Tests: `cd .. && python -m unittest discover -s tests` (9 tests, all pass).

## Pricing (EUR, France)

EUR 3,000 setup + EUR 500 per turbine per month.
Buyer: wind farm operations manager. Channel: direct outreach + renewable energy cluster referral.
