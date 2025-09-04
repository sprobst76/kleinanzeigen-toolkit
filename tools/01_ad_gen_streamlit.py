
import streamlit as st
from openai import OpenAI
from PIL import Image
import io, json
from common.db import SessionLocal, Listing, Draft
from common.config import OPENAI_API_KEY, DEFAULT_LOCATION
from common.utils import render_plain

st.set_page_config(page_title="Anzeige-Generator", layout="wide")
client = OpenAI(api_key=OPENAI_API_KEY)
session = SessionLocal()

st.title("Kleinanzeigen – Anzeige generieren")

with st.form("gen_form"):
    notes = st.text_area("Kurzinfos (Alter, Zustand, Zubehör, Standort, Versand/Abholung, Wunschpreis)")
    category = st.text_input("Kategorie", value="Elektronik")
    condition = st.selectbox("Zustand", ["neu", "wie neu", "sehr gut", "gut", "gebraucht", "defekt"], index=3)
    target_price = st.text_input("Zielpreis/VB (optional)")
    location = st.text_input("Standort", value=DEFAULT_LOCATION)
    delivery = st.text_input("Lieferung (z.B. Abholung in Langenau, Versand möglich)")
    imgs = st.file_uploader("Bilder (optional)", type=["jpg","jpeg","png"], accept_multiple_files=True)
    style = st.selectbox("Stil", ["kurz", "ausführlich"], index=1)
    submitted = st.form_submit_button("Text erzeugen")

if submitted:
    image_inputs = []
    for f in imgs or []:
        image = Image.open(f).convert("RGB")
        buf = io.BytesIO()
        image.save(buf, format="JPEG")
        image_inputs.append({"type":"input_image","image": buf.getvalue()})

    prompt = f"""Rolle: Profi-Verkäufer auf kleinanzeigen.de. Schreibe eine Anzeige, die sich leicht kopieren lässt (keine Emojis/Sonderzeichen).
Sprache: Deutsch, du-Form, freundlich, präzise.
Eingaben:
- Kategorie: {category}
- Zustand: {condition}
- Standort: {location}
- Lieferung: {delivery}
- Zielpreis: {target_price}
- Notizen: {notes}
Output: JSON mit Feldern titleOptions(list[str]), short_desc, long_desc, bullets(list[str]), shipping_block, price_tip.
"""

    messages = [{"role":"user","content":[{"type":"text","text":prompt}] + image_inputs}]

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.4
    )
    txt = res.choices[0].message.content
    try:
        data = json.loads(txt)
    except Exception:
        start = txt.find("{")
        end = txt.rfind("}") + 1
        data = json.loads(txt[start:end])

    payload = {
        "title": data.get("titleOptions", ["Titel-Vorschlag"])[0],
        "short_desc": data.get("short_desc", ""),
        "long_desc": data.get("long_desc", ""),
        "bullets": data.get("bullets", []),
        "shipping_block": data.get("shipping_block", ""),
        "price_tip": data.get("price_tip", "")
    }

    st.subheader("Vorschau (Plaintext)")
    st.code(render_plain(payload), language="markdown")

    listing = Listing(title=payload["title"], category=category, condition=condition,
                      location=location, delivery=delivery, notes=notes)
    session.add(listing); session.commit()
    draft = Draft(listing_id=listing.id, raw_notes=notes, llm_prompt=prompt, llm_response_md=render_plain(payload))
    session.add(draft); session.commit()
    st.success(f"Entwurf gespeichert (Listing #{listing.id})")
