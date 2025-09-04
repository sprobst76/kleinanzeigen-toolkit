
import asyncio, json
from playwright.async_api import async_playwright
from common.config import KLEINANZEIGEN_EMAIL, KLEINANZEIGEN_PASSWORD

DRAFT_JSON = "draft_to_post.json"  # aus Tool 01 exportieren/ablegen

async def main():
    with open(DRAFT_JSON, "r", encoding="utf-8") as f:
        draft = json.load(f)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=200)
        ctx = await browser.new_context()
        page = await ctx.new_page()

        # Login
        await page.goto("https://www.kleinanzeigen.de/m-einloggen.html")
        await page.fill("input[name=email]", KLEINANZEIGEN_EMAIL)
        await page.fill("input[name=password]", KLEINANZEIGEN_PASSWORD)
        await page.click("button[type=submit]")
        await page.wait_for_timeout(3000)

        # Insert-Flow (URL kann sich ändern – ggf. anpassen)
        await page.goto("https://www.kleinanzeigen.de/p-anzeige-aufgeben.html")

        # Beispiel-Selektoren (platzhalterhaft; bitte im DevTools prüfen/anpassen)
        await page.fill("input[name=title]", draft.get("title",""))
        await page.fill("textarea[name=description]", draft.get("long_desc",""))
        if draft.get("price"):
            await page.fill("input[name=price]", str(draft["price"]))

        # Bilder hochladen (falls Upload-Feld dynamisch ist: Selektor updaten)
        for img_path in draft.get("images", [])[:10]:
            input_handle = await page.query_selector("input[type=file]")
            await input_handle.set_input_files(img_path)
            await page.wait_for_timeout(1500)

        print("Bitte Kategorie/Optionen prüfen, Captcha lösen und manuell auf Veröffentlichen klicken.")
        await page.wait_for_timeout(120000)  # 2 Minuten warten
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
