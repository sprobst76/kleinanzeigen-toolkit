
import json, statistics
from common.db import SessionLocal, Snapshot

session = SessionLocal()

rows = session.query(Snapshot).order_by(Snapshot.fetched_at.desc()).limit(50).all()
prices = []
for r in rows:
    try:
        items = json.loads(r.raw_json)
        for it in items:
            p = it.get("price") or it.get("priceValue")
            if isinstance(p, (int,float)) and 1 <= p <= 10000:
                prices.append(p)
    except Exception:
        pass

if not prices:
    print("Keine Preise gefunden. Bitte zuerst Snapshots importieren (Tool 02).")
else:
    prices.sort()
    median = statistics.median(prices)
    p25 = prices[int(0.25*len(prices))]
    p75 = prices[int(0.75*len(prices))-1]
    print(f"Preisrange: {int(p25)}–{int(p75)} € | Median: {int(median)} € | n={len(prices)}")
