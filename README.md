# BullBazaar Alpha

StockScreen-style AI stock ranking feature for the Indian market, designed as a public product page for BullBazaar.

## What This Includes

- Daily AI stock score positioning for Indian markets.
- Track record and walk-forward backtest section.
- Public SHA-256 prediction audit log concept.
- Honest "what it is / what it is not" expectation setting.
- Sector rotation heatmap.
- Results and event calendar.
- Promoter and pledge radar.
- Risk management and position sizing tools.
- Paper trading leaderboard.
- Options crowding and expiry pressure monitor.
- SEBI-aware Algo Passport.
- Pricing and FAQ sections.

## Recommended Deployment URL

`https://bullbazaar.in/stockscore/`

## Local Preview

From this folder:

```bash
python3 -m http.server 4174
```

Then open:

```text
http://localhost:4174/
```

## Production Integration Notes

This is currently a static HTML prototype. To turn it into a live BullBazaar product feature, the next backend pieces are:

- NSE/BSE historical price and bhavcopy pipeline.
- Corporate announcements/results calendar ingestion.
- Promoter pledge and shareholding-pattern ingestion.
- Option-chain/OI ingestion.
- BullBazaar paper trading portfolio integration.
- User watchlists and alerts.
- Model run scheduler and prediction audit table.
- Payment/subscription integration.
- Compliance review for advisory, algo, and execution workflows.

