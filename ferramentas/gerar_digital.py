"""Gera as capas e a imagem de perfil (PNG), o símbolo da assinatura de email, o cartaz A4 e o cartão das linhas de apoio (PDF).
Uso: python3 ferramentas/gerar_digital.py <pasta dist> <pasta de saída>
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

dist, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
saida.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    def abrir(pagina, escala=1, largura=1700):
        ctx = browser.new_context(viewport={"width": largura, "height": 1000}, device_scale_factor=escala)
        pg = ctx.new_page(); pg.goto(f"file://{dist / pagina}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        return ctx, pg
    ctx, pg = abrir("imprimir-capas.html")
    for i, nome in [("capa-linkedin", "capa-linkedin-1584x396"), ("capa-facebook", "capa-facebook-1640x624"), ("capa-google", "capa-google-1024x576"), ("perfil", "imagem-de-perfil-800x800")]:
        pg.locator(f"#{i}").screenshot(path=str(saida / f"{nome}.png"))
    pg.evaluate("document.body.style.background = 'transparent'")
    pg.locator("#simbolo-assinatura").screenshot(path=str(saida / "simbolo-assinatura.png"), omit_background=True)
    ctx.close()
    for pagina, nome, seletor in [("imprimir-cartaz.html", "cartaz-sala-de-espera-A4", ".folha"), ("imprimir-apoio.html", "cartao-linhas-de-apoio", ".lado")]:
        ctx, pg = abrir(pagina, escala=3 if "apoio" in pagina else 2, largura=1200)
        for n in range(pg.locator(seletor).count()):
            pg.locator(seletor).nth(n).screenshot(path=str(saida / f"{nome}-{n + 1}.png"))
        pg.pdf(path=str(saida / f"{nome}.pdf"), print_background=True, prefer_css_page_size=True)
        ctx.close()
    browser.close()
print("gerado em", saida)
