
# Kleinanzeigen Toolkit – modulare Mini-Tools (MVP)

Schrittweise, risikoarm Features testen – erst einzelne, klar umrissene Tools, dann als App zusammenführen. Alles in **Python**, lauffähig lokal per `venv`.

## Projektstruktur
```
kleinanzeigen-toolkit/
├─ README.md
├─ requirements.txt
├─ .env.example
├─ data/
│  ├─ media/
│  └─ db.sqlite3
├─ common/
│  ├─ config.py
│  ├─ db.py
│  └─ utils.py
├─ tools/
│  ├─ 01_ad_gen_streamlit.py        # Text+Bild → Anzeige generieren (LLM)
│  ├─ 02_link_importer.py           # URL → Metadaten auslesen (Apify o. Fallback)
│  ├─ 03_ad_poster_playwright.py    # (halb-)automatisches Einstellen (Playwright)
│  ├─ 04_price_estimator.py         # Preisrange aus Snapshots/Komps
│  └─ 05_ad_export.py               # Plain/MD/HTML-Export
└─ api/
   └─ server.py                     # FastAPI Stub (späteres Zusammenführen)
```

## Installation
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Einmalig:
playwright install chromium
```

## Start (Tool 01 – Generator)
```bash
streamlit run tools/01_ad_gen_streamlit.py
```
