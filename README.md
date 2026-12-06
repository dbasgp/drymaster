# Drymaster (drymaster.hk + drymaster.sg)

Showcase sites for the DBA UTC ultra-thin ceiling dehumidifiers only (UTC22, UTC55, UTC68, UTC120).
UTC20 is left out because it is discontinued and replaced by the UTC22.

## Build

    python3 build.py

This writes `site-hk/` (English at `/`, Traditional Chinese at `/zh/`) and `site-sg/` (English).
Edit `data.py`, `assets/` or `build.py`. Never hand-edit `site-*/`, the next build overwrites it.

## Where the content comes from

- Specs, features, configuration and control lists: the DBA UTC product page HTML in `~/Downloads`
  (`DBA-UTC22/55/68/120_product_page*.html`, Nov 2026, plus `utc.cat/` for the UTC22 CN/SG versions).
- Images: downloaded from the dba.hk Shopify CDN links inside those pages, converted to WebP in `assets/images/`.
- Phone and WhatsApp: same numbers as erv.hk (HK) and dryeaz.sg (SG). SG office address from dryeaz.sg.

## Open items

- **Brand name.** "Drymaster" is an existing ceiling-dehumidifier brand in Hong Kong (DM230R-1, sold via HKELE,
  listed in the EMSD energy-label registry). Confirm you have the rights before publishing.
- **Email.** No @drymaster address exists, so the sites use WhatsApp and phone only.
- **HK address.** None in the workspace, so the HK site shows none.
- **Canonical host.** Built for `https://www.drymaster.hk` / `https://www.drymaster.sg` (set in `SITES` in `build.py`).
  Match whatever the DNS/redirect setup serves.
- **UTC22 rated power.** Older product files say 220 W / 1.0 A; the newest (Nov 2–3) say 198 W / 0.9 A. Site uses 198 W / 0.9 A.
- **UTC22 Grade 1 Energy Label.** Hidden for now (`energy_label` in `build.py`), because the label was not yet issued as of Nov 2026. Set it to True once the EMSD registration is confirmed.
- **UTC55 and UTC68** share the same 800–1000 sq ft cover area in DBA's sheets. Shown as given.
- No warranty, prices or installation lead times are stated, because none are in the source files.

## Deploy

Repo `dbasgp/drymaster`. Two Render static sites auto-deploy on push to `main`:
- `drymaster-hk` (srv-dca3ruojo6nc73a46bng), publish dir `site-hk`, https://drymaster-hk.onrender.com
- `drymaster-sg` (srv-dca3rvh7lnhs73a971lg), publish dir `site-sg`, https://drymaster-sg.onrender.com

Run `python3 build.py` and commit the regenerated `site-*` folders before pushing.

DNS (Crazy Domains) still needs: `www` CNAME to the onrender host, apex A record `216.24.57.1`.
