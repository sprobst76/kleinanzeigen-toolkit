
from common.db import SessionLocal, Draft
import sys

if len(sys.argv) < 2:
    print("Usage: python tools/05_ad_export.py <draft_id>")
    sys.exit(1)

draft_id = int(sys.argv[1])
session = SessionLocal()
d = session.query(Draft).get(draft_id)

print(d.llm_response_md)
