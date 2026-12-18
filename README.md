# PNC Showroom – Public (prototype)

Repo: `pnc-showroom-public` → Vercel project `pnc-showroom-public`
Live: https://pnc-showroom-public.vercel.app

Contents (top level of the repo):
```
index.html             public showroom page   (~75 KB, title "Showroom Equipment")
showroom-public.json   listing data (public fields only)
photos/                <Stock #>.jpg, 1200x900
tools/publish_public.py
vercel.json  robots.txt  .gitignore  README.md
```
The internal inventory / rep tool is a SEPARATE project (`pnc-equipment-inventory`). It must not be in this repo.
That project loads its unit photos from this site's `/photos/` folder, so keep photo names as `<Stock #>.jpg`.

Update the listing: `python tools/publish_public.py PNC_Equipment_Inventory.xlsx [--preview]`,
then upload the new `showroom-public.json` (and any new photos). Vercel redeploys automatically.
Never upload the inventory workbook – it contains loaded cost.

HubSpot: set `HUBSPOT_FORM_URL` near the top of the script in `index.html`
(hidden fields: `equipment_interest`, `equipment_stock_number`).
