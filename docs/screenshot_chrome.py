"""Tangkapan layar /docs dan website UTS memakai Google Chrome sistem.

Dipakai karena unduhan Chromium Playwright lambat; Playwright di sini
hanya mengendalikan Chrome yang sudah terpasang (/usr/bin/google-chrome).
Jalankan dari folder prak-12-paw saat ketiga server menyala:
    .venv/bin/python docs/screenshot_chrome.py
"""
from playwright.sync_api import sync_playwright

SHOTS = [
    ("docs/docs-krs.png", "http://127.0.0.1:8000/docs", ".swagger-ui .info"),
    ("docs/docs-resep.png", "http://127.0.0.1:8001/docs", ".swagger-ui .info"),
    ("docs/web-uts.png", "http://localhost:5173/koleksi", "text=Seblak"),
]

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--no-proxy-server"]
    )
    page = browser.new_page(viewport={"width": 1280, "height": 1000})
    for path, url, tunggu in SHOTS:
        page.goto(url, wait_until="networkidle", timeout=30000)
        page.wait_for_selector(tunggu, timeout=20000)
        page.wait_for_timeout(1500)
        page.screenshot(path=path, full_page=False)
        print("disimpan:", path)
    browser.close()
