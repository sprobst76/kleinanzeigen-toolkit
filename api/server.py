
from fastapi import FastAPI
from pydantic import BaseModel
from common.db import SessionLocal, Listing

app = FastAPI(title="Kleinanzeigen Toolkit API")

class ListingIn(BaseModel):
    title: str

@app.post("/listings")
def create_listing(inp: ListingIn):
    s = SessionLocal()
    l = Listing(title=inp.title)
    s.add(l); s.commit()
    return {"id": l.id, "title": l.title}
