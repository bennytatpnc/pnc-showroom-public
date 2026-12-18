# PNC Showroom – Public (prototype)

Repo `pnc-showroom-public` → Vercel project `pnc-showroom-public` → https://pnc-showroom-public.vercel.app

Everything sits at the top level – no folders. Upload = select all files, drag, commit.
```
index.html            public showroom page (~75 KB, tab title "Showroom Equipment")
showroom-public.json  listing data (public fields only)
*.jpg                 equipment photos, named by equipment (e.g. wexxar-bel-505.jpg), 1200x900
publish_public.py     regenerates showroom-public.json from the inventory workbook
vercel.json  robots.txt  README.md  .gitignore
```
The internal inventory tool is a separate project (`pnc-equipment-inventory`); it loads photos from
this site, so keep file names in sync with the workbook's Photo URL column.

Update the listing: `python publish_public.py PNC_Equipment_Inventory.xlsx [--preview]`, then upload
the new `showroom-public.json` (plus any new photos). Vercel redeploys automatically.
Never upload the inventory workbook – it contains loaded cost.

HubSpot: set `HUBSPOT_FORM_URL` near the top of the script in `index.html`
(hidden fields: `equipment_interest`, `equipment_stock_number`).
