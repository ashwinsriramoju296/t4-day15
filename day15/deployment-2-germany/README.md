# Deployment 2 - Germany - Satellite communications link risk

Simulated forward deployment. Country: Germany. Archetype: satellite ground station operations team (simulated client).
Industry: 40 Satellite Communications (Telecom/Chip 39-43).

## Saved skill applied

agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)

Open-Meteo Forecast API, Berlin (52.52N, 13.405E), fetched 2027-01-02, 7 daily rows.
Wind speed max (km/h) and temperature min (C) recorded. `data/sample.csv` holds 7 real rows. `data/SOURCE.txt` carries the citation.
Client, rollout and revenue figures are simulated. No real client named.

## What it does

Loads the real rows, scores each day with a transparent link-risk scorecard (wind speed fade, freezing temperature), classifies HIGH / MEDIUM / LOW risk, and reports observed counts and average index. No accuracy claim.

## Run

```
cd src && python score.py
cd src && python demo_server.py --port 8092   # /health, /summary
python neon_sync.py
```

Tests: `cd .. && python -m unittest discover -s tests` (9 tests, all pass).

## Pricing (EUR, Germany)

EUR 4,000 setup + EUR 600 per site per month.
Buyer: satellite ground station operations manager. Channel: direct outreach + aerospace cluster referral.
