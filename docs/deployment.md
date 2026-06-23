# Deployment Plan

## Recommended Production Topology

- Frontend: Vercel project connected to this GitHub repo, root directory `apps/web`.
- Backend: Railway service connected to this GitHub repo, root directory `apps/api`.
- Database: Railway Postgres for the first production version.
- DNS/CDN: Cloudflare manages `bullbazaar.in`.

## Vercel Frontend

Create a Vercel project from GitHub:

- Repository: `thetridentgamestudio-ux/indianStockMarket`
- Root directory: `apps/web`
- Framework preset: Other
- Build command: `npm run build`
- Output directory: `dist`

Domains:

- `bullbazaar.in`
- `www.bullbazaar.in`

## Railway Backend

Create a Railway project from GitHub:

- Repository: `thetridentgamestudio-ux/indianStockMarket`
- Root directory: `apps/api`
- Start command: handled by `railway.json`

Environment variables:

- `APP_NAME`
- `ENVIRONMENT`
- `DATABASE_URL`
- `ALLOWED_ORIGINS`

Suggested domain:

- `api.bullbazaar.in`

## Cloudflare DNS

Once Vercel and Railway provide target hostnames:

- Point `bullbazaar.in` and `www.bullbazaar.in` to Vercel.
- Point `api.bullbazaar.in` to Railway.

Keep Cloudflare as DNS/CDN and TLS layer.

