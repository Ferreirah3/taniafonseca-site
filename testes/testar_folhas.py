"""Capturas e verificações da página das folhas. Uso: ver_folhas.py <url base> <pasta de capturas>"""
import sys
from playwright.sync_api import sync_playwright
BASE, SHOTS = sys.argv[1].rstrip("/"), sys.argv[2]
ok = True
def check(c, m):
    global ok
    print(("  OK   " if c else "  FALHA ") + m); ok = ok and bool(c)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for nome, vp in [("desktop", {"width": 1440, "height": 900}), ("tablet", {"width": 820, "height": 1180}), ("telemovel", {"width": 375, "height": 760})]:
        ctx = b.new_context(viewport=vp, device_scale_factor=1)
        page = ctx.new_page()
        erros = []
        page.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: erros.append(str(e)))
        maus = []
        page.on("response", lambda r: maus.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        r = page.goto(f"{BASE}/folhas.html")
        check(r.status == 200, f"[{nome}] folhas.html abre")
        check(page.locator(".folha-botao").count() == 12, f"[{nome}] 12 folhas para escolher")
        check(page.locator(".folha-ficha:visible").count() == 0, f"[{nome}] nenhuma ficha aberta ao entrar")
        check(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"[{nome}] sem deslocamento horizontal")
        page.screenshot(path=f"{SHOTS}/folhas-{nome}-1-entrada.png", full_page=True)
        page.locator('.folha-botao[data-folha="medo"]').click()
        page.wait_for_timeout(600)
        check(page.locator(".folha-ficha:visible").count() == 1 and page.locator("#folha-medo").is_visible(), f"[{nome}] escolher Medo abre só a ficha do Medo")
        check(page.locator('.folha-botao[aria-current="true"]').count() == 1, f"[{nome}] a folha escolhida fica marcada")
        check(page.evaluate("document.activeElement && document.activeElement.textContent") == "Medo", f"[{nome}] o foco passa para o título da ficha")
        check(page.locator(".folhas-dica").is_hidden(), f"[{nome}] a dica desaparece depois de escolher")
        page.screenshot(path=f"{SHOTS}/folhas-{nome}-2-medo.png", full_page=False)
        page.locator('.folha-botao[data-folha="alegria"]').click()
        page.wait_for_timeout(400)
        check(page.locator(".folha-ficha:visible").count() == 1 and page.locator("#folha-alegria").is_visible(), f"[{nome}] trocar para Alegria fecha a anterior")
        # respiração: começar, ver as fases, parar
        page.locator(".respirar-botao").scroll_into_view_if_needed()
        page.locator(".respirar-botao").click()
        check(page.locator(".respirar-passo").inner_text() == "Inspira pelo nariz", f"[{nome}] respiração começa a inspirar")
        check(page.locator(".respirar-botao").inner_text() == "Parar", f"[{nome}] o botão passa a Parar")
        page.wait_for_timeout(2600)
        page.screenshot(path=f"{SHOTS}/folhas-{nome}-3-respirar.png", full_page=False)
        page.wait_for_timeout(1900)
        check(page.locator(".respirar-passo").inner_text() == "Deita o ar fora devagar", f"[{nome}] ao fim de 4 s passa a expirar")
        check("volta 1 de 6" in page.locator(".respirar-conta").inner_text(), f"[{nome}] mostra a volta: «{page.locator('.respirar-conta').inner_text()}»")
        page.locator(".respirar-botao").click()
        check(page.locator(".respirar-botao").inner_text() == "Começar", f"[{nome}] parar repõe o botão")
        guardado = page.evaluate("(() => { try { return localStorage.length + sessionStorage.length + document.cookie.length; } catch (e) { return -1; } })()")
        check(guardado == 0, f"[{nome}] nada guardado no browser ({guardado})")
        check(not erros, f"[{nome}] sem erros na consola {erros[:2]}")
        check(not maus, f"[{nome}] sem pedidos falhados {maus[:2]}")
        ctx.close()
    # ligações diretas e materiais
    ctx = b.new_context(viewport={"width": 1440, "height": 900}); page = ctx.new_page()
    page.goto(f"{BASE}/folhas.html#folha-raiva"); page.wait_for_timeout(300)
    check(page.locator("#folha-raiva").is_visible() and page.locator(".folha-ficha:visible").count() == 1, "endereço com #folha-raiva abre a ficha da Raiva")
    for f in ["assets/materiais/cartas-das-emocoes.pdf", "assets/materiais/roda-das-emocoes.pdf", "assets/materiais/cartas-das-emocoes.png", "assets/materiais/roda-das-emocoes.png"]:
        r = page.request.get(f"{BASE}/{f}"); check(r.status == 200, f"{f} → HTTP {r.status}, {len(r.body())//1024} KB")
    page.goto(f"{BASE}/folhas.html")
    aprovada = "noindex" not in (page.locator('meta[name="robots"]').get_attribute("content") if page.locator('meta[name="robots"]').count() else "") or page.locator(".folhas-estado").count() == 0
    for pag, alvo in [("index.html", "folhas.html"), ("artigos.html", "folhas.html")]:
        page.goto(f"{BASE}/{pag}")
        n = page.locator(f'a[href="{alvo}"]').count()
        if aprovada:
            check(n >= 2, f"{pag} liga à página das folhas (no texto e no rodapé)")
        else:
            check(n == 0, f"{pag}: página das folhas por aprovar, sem ligações ({n})")
    if not aprovada:
        mapa = page.request.get(f"{BASE}/sitemap.xml").text()
        check("folhas.html" not in mapa, "página das folhas por aprovar fica fora do sitemap")
    page.goto(f"{BASE}/pagina-que-nao-existe.html"); 
    page.goto(f"{BASE}/404.html"); page.screenshot(path=f"{SHOTS}/erro-404.png")
    # sem JavaScript: as fichas ficam todas visíveis
    ctx2 = b.new_context(viewport={"width": 1280, "height": 900}, java_script_enabled=False); p2 = ctx2.new_page()
    p2.goto(f"{BASE}/folhas.html")
    check(p2.locator(".folha-ficha:visible").count() == 12, "sem JavaScript: as 12 fichas ficam visíveis")
    check(p2.locator(".respirar-botao").is_hidden(), "sem JavaScript: o botão da respiração não aparece")
    # menos movimento
    ctx3 = b.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce"); p3 = ctx3.new_page()
    p3.goto(f"{BASE}/folhas.html"); p3.locator(".respirar-botao").click(); p3.wait_for_timeout(1200)
    t = p3.evaluate("getComputedStyle(document.querySelector('.respirar-folha .emocao')).transform")
    check(t == "none", f"com movimento reduzido a folha não muda de tamanho ({t})")
    check(p3.locator(".respirar-passo").inner_text() == "Inspira pelo nariz", "com movimento reduzido o texto continua a guiar")
    b.close()
print("TUDO OK" if ok else "HÁ FALHAS"); sys.exit(0 if ok else 1)
