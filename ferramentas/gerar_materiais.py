"""Gera os PDF dos materiais para imprimir a partir das páginas imprimir-*.html do site construído.
Uso: python3 ferramentas/gerar_materiais.py <pasta dist> <pasta de saída dos PDF e miniaturas> [<ficheiro da amostra.pdf>]
As páginas imprimir-*.html não são publicadas; os PDF ficam em public/assets/materiais/.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

dist, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
amostra = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else None
saida.mkdir(parents=True, exist_ok=True)
MATERIAIS = [("imprimir-cartas.html", "cartas-das-emocoes", 2), ("imprimir-roda.html", "roda-das-emocoes", 1)]

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 794, "height": 1123})

    def pdf(origem, destino):
        page.goto(f"file://{dist / origem}")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        page.pdf(path=str(destino), format="A4", print_background=True, prefer_css_page_size=True)
        return len(PdfReader(str(destino)).pages)

    for origem, nome, folha_da_miniatura in MATERIAIS:
        n = pdf(origem, saida / f"{nome}.pdf")
        # miniatura: a folha mais representativa, a 420 px de largura
        page.set_viewport_size({"width": 794, "height": 1123})
        page.locator(".folha").nth(folha_da_miniatura - 1).screenshot(path=str(saida / f"{nome}.png"), scale="css")
        print(f"{nome}.pdf: {n} páginas")

    if amostra:
        capa = amostra.with_name("capa_amostra.pdf")
        pdf("imprimir-amostra.html", capa)
        w = PdfWriter()
        for f in [capa, saida / "cartas-das-emocoes.pdf", saida / "roda-das-emocoes.pdf"]:
            for pg in PdfReader(str(f)).pages:
                w.add_page(pg)
        w.add_metadata({"/Title": "Folhas das emoções: amostra", "/Author": "Tânia Fonseca, Psicóloga"})
        w.write(str(amostra))
        capa.unlink()
        print(f"{amostra.name}: {len(PdfReader(str(amostra)).pages)} páginas")
    browser.close()
