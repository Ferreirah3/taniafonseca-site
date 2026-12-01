"""Gera o PDF das Missões do recreio e do Detetive das estrelas e as pré-visualizações.
Uso: python3 ferramentas/gerar_missoes.py <pasta dist> <pasta de saída>
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

dist, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
saida.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1000, "height": 1200})
    pg.goto(f"file://{dist / 'imprimir-missoes.html'}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
    print("estrelas por missão:", pg.evaluate("[...document.querySelectorAll('.grelha')].map(g => [Number(g.dataset.estrelas), g.querySelectorAll('[data-f=estrela]').length, g.querySelectorAll('[data-f]').length])"))
    print("mm livres no fundo de cada folha:", pg.evaluate("[...document.querySelectorAll('.folha')].map(f => { const r = f.getBoundingClientRect(); const u = [...f.querySelectorAll('*')].reduce((m, x) => Math.max(m, x.getBoundingClientRect().bottom), 0); return Math.round((r.bottom - u) / 3.78); })"))
    for n in range(pg.locator(".folha").count()):
        pg.locator(".folha").nth(n).screenshot(path=str(saida / f"missoes-{n + 1}.png"))
    pg.pdf(path=str(saida / "Missoes_do_recreio_e_Detetive_das_estrelas.pdf"), print_background=True, prefer_css_page_size=True)
    b.close()
