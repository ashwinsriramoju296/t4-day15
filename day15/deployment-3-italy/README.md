# Deployment 3 - Italy - Water / desalination plant risk

Simulated forward deployment. Country: Italy. Archetype: water utility / desalination plant operations team (simulated client).
Industry: 58 Water / Desalination (Bio/Medical/Water 55-59).

## Saved skill applied

agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)

Open-Meteo Forecast API, Rome (41.9028N, 12.4964E), fetched 2027-01-02, 7 daily rows.
Wind speed max (km/h) and shortwave radiation sum (MJ/m2) recorded. `data/sample.csv` holds 7 real rows. `data/SOURCE.txt` carries the citation.
Client, rollout and revenue figures are simulated. No real client named.

## What it does

Loads the real rows, scores each day with a transparent plant-risk scorecard (wind speed, solar irradiance), classifies HIGH / MEDIUM / LOW risk, and reports observed counts and average index. No accuracy claim.

## Run

```
cd src && python score.py
cd src && python demo_server.py --port 8093   # /health, /summary
python neon_sync.py
```

Tests: `cd .. && python -m unittest discover -s tests` (9 tests, all pass).

## Pricing (EUR, Italy)

EUR 2,500 setup + EUR 450 per site per month.
Buyer: water utility operations manager. Channel: direct outreach + utility cluster referral.
