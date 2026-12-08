"""Tangkapan layar untuk laporan PDF Bagian 4 No 4.

Menangkap:
  - docs/docs-krs.png  : Swagger UI API KRS  (http://127.0.0.1:8000/docs)
  - docs/docs-resep.png: Swagger UI API Resep (http://127.0.0.1:8001/docs)
  - docs/web-uts.png    : Website UTS (http://localhost:5173/koleksi)

Jalankan dari folder prak-12-paw, saat ketiga server menyala:
    .venv/bin/python docs/screenshot.py
"""
import asyncio
from playwright.async_api import async_playwright

SHOTS = [
    ("docs/docs-krs.png", "http://127.0.0.1:8000/docs", None),
    ("docs/docs-resep.png", "http://127.0.0.1:8001/docs", None),
    ("docs/web-uts.png", "http://localhost:5173/koleksi", "Seblak"),
]


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        page = await browser.new_page(viewport={"width": 1280, "height": 860})
        for path, url, tunggu_teks in SHOTS:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            if tunggu_teks:
                await page.get_by_text(tunggu_teks).first.wait_for(timeout=15000)
            else:
                await page.wait_for_timeout(2000)
            await page.screenshot(path=path)
            print("disimpan:", path)
        await browser.close()


asyncio.run(main())
