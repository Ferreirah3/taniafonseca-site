"""Gera a papelaria da marca a partir das páginas imprimir-cartao.html e imprimir-folheto.html do site construído.
Uso: python3 ferramentas/gerar_papelaria.py <pasta dist> <pasta de saída>
Saída: cartao-de-visita.pdf e cartao-de-marcacao.pdf (85 x 55 mm, com 3 mm de sangria), folheto-triptico.pdf
(A4 ao baixo, duas faces) e as imagens de pré-visualização. Nada disto é publicado no site.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

dist, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
saida.mkdir(parents=True, exist_ok=True)

def juntar(origem, paginas, destino, titulo):
    w = PdfWriter()
    r = PdfReader(str(origem))
    for i in paginas:
        w.add_page(r.pages[i])
    w.add_metadata({"/Title": titulo, "/Author": "Tânia Fonseca, Psicóloga"})
    w.write(str(destino))

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for pagina, seletor, escala, nomes in [
        ("imprimir-cartao.html", ".lado", 4, ["cartao-frente", "cartao-verso", "cartao-marcacao"]),
        ("imprimir-folheto.html", ".face", 2, ["folheto-fora", "folheto-dentro"]),
    ]:
        ctx = browser.new_context(viewport={"width": 1200, "height": 900}, device_scale_factor=escala)
        page = ctx.new_page()
        page.goto(f"file://{dist / pagina}")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(400)
        for i, nome in enumerate(nomes):
            page.locator(seletor).nth(i).screenshot(path=str(saida / f"{nome}.png"))
        page.pdf(path=str(saida / f"_{pagina}.pdf"), print_background=True, prefer_css_page_size=True)
        ctx.close()
    browser.close()

cartao, folheto = saida / "_imprimir-cartao.html.pdf", saida / "_imprimir-folheto.html.pdf"
juntar(cartao, [0, 1], saida / "cartao-de-visita.pdf", "Cartão de visita")
juntar(cartao, [0, 2], saida / "cartao-de-marcacao.pdf", "Cartão de marcação")
juntar(folheto, [0, 1], saida / "folheto-triptico.pdf", "Folheto")
for f in (cartao, folheto):
    f.unlink()
for f in sorted(saida.glob("*.pdf")):
    r = PdfReader(str(f)); b = r.pages[0].mediabox
    print(f"{f.name}: {len(r.pages)} páginas, {float(b.width) / 72 * 25.4:.1f} x {float(b.height) / 72 * 25.4:.1f} mm")
