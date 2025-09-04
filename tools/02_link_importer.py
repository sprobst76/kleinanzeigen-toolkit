
import json, sys
from datetime import datetime
from apify_client import ApifyClient
from common.db import SessionLocal, Listing, Snapshot
from common.config import APIFY_API_TOKEN

"""
Nutzung:
python tools/02_link_importer.py https://www.kleinanzeigen.de/s-anzeige/...
Speichert Titel/Preis/Bilder-JSON als Snapshot, verknüpft Listing.
Voraussetzung: Ein passender Apify Actor (z.B. ein Kleinanzeigen-Scraper) ist in deinem Account verfügbar.
"""

if len(sys.argv) < 2:
    print("Bitte URL übergeben.")
    sys.exit(1)

url = sys.argv[1]
client = ApifyClient(APIFY_API_TOKEN)
session = SessionLocal()

actor_id = "your-actor-id"  # TODO: anpassen
run_input = {"startUrls":[{"url": url}]}
run = client.actor(actor_id).call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).list_items().items)
raw = json.dumps(items, ensure_ascii=False)

listing = Listing(title=(items[0].get("title") if items else ""), url=url, status="posted")
session.add(listing); session.commit()

snap = Snapshot(listing_id=listing.id, provider="Kleinanzeigen", raw_json=raw, fetched_at=datetime.utcnow())
session.add(snap); session.commit()

print(f"Snapshot gespeichert für Listing #{listing.id} – {url}")
