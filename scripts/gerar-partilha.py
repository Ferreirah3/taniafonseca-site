"""Gera a imagem que aparece quando o link do site é partilhado (1200 x 630).

Uso, a partir da raiz do projeto:
  python3 scripts/gerar-partilha.py

Precisa de Python com playwright e de um Chrome instalado
(caminho em CHROME, por omissão /usr/bin/google-chrome).
Lê scripts/partilha.html e escreve public/assets/img/partilha.png.
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

raiz = Path(__file__).resolve().parent.parent
modelo = raiz / "scripts" / "partilha.html"
saida = raiz / "public" / "assets" / "img" / "partilha.png"

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"),
        args=["--no-sandbox", "--allow-file-access-from-files"],
    )
    page = browser.new_context(viewport={"width": 1200, "height": 630}).new_page()
    page.goto(modelo.as_uri())
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(500)
    page.screenshot(path=str(saida), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
    browser.close()

print(saida, saida.stat().st_size, "bytes")
