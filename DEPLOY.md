# Deployment Guide

## Recommended Route

Deploy this feature at:

`https://bullbazaar.in/stockscore/`

This keeps the existing BullBazaar app intact while adding a public product page for the AI stock score feature.

## Static Hosting

Upload `index.html` to:

```text
public/stockscore/index.html
```

## cPanel / File Manager

Create:

```text
public_html/stockscore/
```

Upload:

```text
index.html
```

Final URL:

```text
https://bullbazaar.in/stockscore/
```

## VPS / Nginx

Create a folder inside the site root:

```bash
mkdir -p /var/www/bullbazaar/stockscore
cp index.html /var/www/bullbazaar/stockscore/index.html
```

If Nginx already serves `/var/www/bullbazaar`, no route change is usually needed.

## Next.js / React App

Use this as the visual source and convert it into:

```text
app/stockscore/page.tsx
```

or:

```text
pages/stockscore.tsx
```

Move CSS into the project’s global CSS or a module file.

## Before Going Live

- Replace illustrative numbers with live or clearly labeled demo values.
- Add BullBazaar login/signup links.
- Add legal disclaimer approved for India.
- Add analytics.
- Confirm mobile layout.
- Confirm that the page does not imply guaranteed returns.

