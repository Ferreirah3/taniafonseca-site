"""Testes de fumo do site: páginas, ligações, menu e formulário.
Uso: python3 testar_site.py <url base do site multi-página> <url base da pré-visualização> <pasta de capturas>
"""
import sys
from playwright.sync_api import sync_playwright

BASE, PREVIEW, SHOTS = sys.argv[1].rstrip("/"), sys.argv[2].rstrip("/"), sys.argv[3]
PAGINAS = ["index.html", "acompanhamento.html", "sobre-mim.html", "emdr.html",
           "perguntas-frequentes.html", "contactos.html", "politica-de-privacidade.html",
           "folhas.html", "linhas-de-apoio.html"]
ok = True

def check(cond, msg):
    global ok
    print(("  OK   " if cond else "  FALHA ") + msg)
    ok = ok and bool(cond)

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])

    # ---------- 1. site multi-página, desktop ----------
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    erros = []
    page.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: erros.append(str(e)))
    falhas_rede = []
    page.on("response", lambda r: falhas_rede.append(f"{r.status} {r.url}") if r.status >= 400 else None)

    print("1. Páginas e ligações internas (desktop)")
    internas = set()
    for nome in PAGINAS:
        r = page.goto(f"{BASE}/{nome}")
        check(r.status == 200, f"{nome} abre (HTTP {r.status})")
        check(page.locator("h1").count() == 1, f"{nome} tem um único h1: «{page.locator('h1').first.inner_text()}»")
        check(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"{nome} sem deslocamento horizontal")
        for h in page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)"):
            if h.startswith(BASE):
                internas.add(h.split("#")[0])
        page.screenshot(path=f"{SHOTS}/desktop-{nome.replace('.html','')}.png", full_page=True)
    for h in sorted(internas):
        r = page.request.get(h)
        check(r.status == 200, f"ligação {h.replace(BASE, '')} → HTTP {r.status}")

    print("2. Menu principal: cada separador leva à página certa")
    page.goto(f"{BASE}/index.html")
    for rotulo, destino in [("Acompanhamento", "acompanhamento.html"), ("Sobre mim", "sobre-mim.html"), ("EMDR", "emdr.html"),
                            ("Perguntas frequentes", "perguntas-frequentes.html"), ("Contactos", "contactos.html")]:
        page.locator(".menu li a", has_text=rotulo).first.click()
        page.wait_for_load_state()
        atual = page.locator('.menu li a[aria-current="page"]').inner_text()
        check(page.url.endswith(destino) and atual == rotulo, f"«{rotulo}» → {page.url.replace(BASE,'')} (separador ativo: {atual})")
    page.locator(".marca").click(); page.wait_for_load_state()
    check(page.url.rstrip("/") == BASE or page.url.endswith("/"), f"logótipo volta ao início ({page.url.replace(BASE,'') or '/'})")
    page.locator(".topo .botao", has_text="Marcar consulta").click(); page.wait_for_load_state()
    check(page.url.endswith("contactos.html#pedido"), f"botão «Marcar consulta» → {page.url.replace(BASE,'')}")
    page.goto(f"{BASE}/index.html")
    page.locator(".cartao", has_text="Adolescentes").click(); page.wait_for_load_state()
    check(page.url.endswith("acompanhamento.html#adolescentes"), f"cartão «Adolescentes» → {page.url.replace(BASE,'')}")

    print("3. Perguntas frequentes")
    page.goto(f"{BASE}/perguntas-frequentes.html")
    n = page.locator("details").count()
    page.locator("summary").first.click()
    check(page.locator("details[open]").count() == 1, f"{n} perguntas; a primeira abre ao clicar")

    print("4. Formulário de marcação")
    page.goto(f"{BASE}/contactos.html")
    pedidos = []
    page.on("request", lambda rq: pedidos.append(rq.url) if rq.method != "GET" else None)
    page.locator("#formulario-pedido button[type=submit]").click()
    visiveis = page.eval_on_selector_all(".erro", "els => els.filter(e => !e.hidden).map(e => e.id)")
    check(visiveis == ["erro-nome", "erro-email", "erro-para-quem", "erro-consentimento"], f"envio vazio mostra os 4 erros: {visiveis}")
    check(page.evaluate("document.activeElement.id") == "nome", "o foco vai para o primeiro campo com erro")
    page.screenshot(path=f"{SHOTS}/form-erros.png", full_page=True)
    page.fill("#nome", "Maria Teste"); page.fill("#email", "maria@"); 
    page.locator("#formulario-pedido button[type=submit]").click()
    check(not page.locator("#erro-email").is_hidden() and page.locator("#erro-nome").is_hidden(), "email inválido é recusado; nome já aceite")
    page.fill("#email", "maria@exemplo.pt"); page.fill("#telemovel", "910000000")
    check(page.locator("#campo-idade").is_hidden(), "campo da idade escondido por omissão")
    page.check("input[name='para-quem'][value='menor']"); page.select_option("#relacao", "Mãe")
    check(page.locator("#campo-idade").is_visible() and page.locator("#rotulo-idade").inner_text() == "Idade da criança ou do adolescente", "campo da idade aparece para «menor de 18 anos»")
    page.fill("#idade", "9"); page.check("input[name='modalidade'][value='online']")
    page.check("input[name='horario'][value='sabado']"); page.fill("#mensagem", "Mensagem de teste.")
    page.check("input[name='consentimento']")
    page.locator("#formulario-pedido button[type=submit]").click()
    check(page.locator("#confirmacao-pedido").is_visible() and page.locator("#formulario-pedido").is_hidden(), "pedido válido mostra a confirmação")
    resumo = page.locator("#resumo-pedido").inner_text().replace("\n", " | ")
    check("Maria Teste" in resumo and "Online" in resumo and "9" in resumo, f"resumo: {resumo}")
    check(pedidos == [], f"nenhum dado saiu do browser (pedidos de envio: {len(pedidos)})")
    email, whats = page.get_attribute("#enviar-email", "href"), page.get_attribute("#enviar-whatsapp", "href")
    check(email.startswith("mailto:psi.tfonseca@gmail.com?subject=Pedido") and "Maria%20Teste" in email and "S%C3%A1bado" in email, "«Enviar por email» leva o pedido já escrito")
    check(whats.startswith("https://wa.me/351923171571?text=") and "Maria%20Teste" in whats, "«Enviar por WhatsApp» leva o pedido já escrito")
    page.screenshot(path=f"{SHOTS}/form-confirmacao.png", full_page=True)
    page.click("#novo-pedido")
    check(page.locator("#formulario-pedido").is_visible() and page.input_value("#nome") == "", "«Preencher outro pedido» repõe o formulário vazio")
    ctx.close()

    # ---------- 2. telemóvel ----------
    print("5. Telemóvel (390 px)")
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    for nome in PAGINAS:
        page.goto(f"{BASE}/{nome}")
        check(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"{nome} cabe no ecrã sem deslocamento horizontal")
    page.goto(f"{BASE}/index.html")
    check(page.locator(".menu").is_hidden(), "menu começa fechado")
    page.click(".menu-botao")
    check(page.locator(".menu").is_visible() and page.get_attribute(".menu-botao", "aria-expanded") == "true", "botão «Menu» abre o menu")
    page.screenshot(path=f"{SHOTS}/mobile-menu.png")
    page.locator(".menu li a", has_text="EMDR").click(); page.wait_for_load_state()
    check(page.url.endswith("emdr.html"), f"ligação do menu no telemóvel → {page.url.replace(BASE,'')}")
    page.goto(f"{BASE}/contactos.html")
    page.screenshot(path=f"{SHOTS}/mobile-contactos.png", full_page=True)
    ctx.close()

    # ---------- 3. pré-visualização numa só página (já não é gerada; passar "-" para saltar) ----------
    if PREVIEW != "-":
        print("6. Pré-visualização (uma página, vistas por #)")
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        perros = []
        page.on("pageerror", lambda e: perros.append(str(e)))
        page.goto(f"{PREVIEW}/index.html")
        check(page.locator(".vista:not([hidden])").count() == 1 and page.locator("h1:visible").inner_text().startswith("Acompanhamento psicológico"), "abre na página inicial")
        for rotulo, vista in [("Acompanhamento", "acompanhamento"), ("Sobre mim", "sobre-mim"), ("EMDR", "emdr"),
                              ("Perguntas frequentes", "perguntas-frequentes"), ("Contactos", "contactos")]:
            page.locator(".menu li a", has_text=rotulo).first.click()
            page.wait_for_timeout(150)
            visivel = page.eval_on_selector_all(".vista", "els => els.filter(e => !e.hidden).map(e => e.dataset.vista)")
            check(visivel == [vista], f"«{rotulo}» mostra a vista {visivel}")
        page.locator(".topo .botao", has_text="Marcar consulta").click(); page.wait_for_timeout(300)
        check(page.url.endswith("#contactos--pedido") and page.locator("#formulario-pedido").is_visible(), "«Marcar consulta» abre o formulário")
        page.locator(".marca").click(); page.wait_for_timeout(150)
        page.locator(".cartao", has_text="Crianças").click(); page.wait_for_timeout(300)
        check(page.url.endswith("#acompanhamento--criancas"), f"cartão «Crianças» → {page.url.split('/')[-1]}")
        restantes = page.eval_on_selector_all("a[href]", "els => els.map(e => e.getAttribute('href')).filter(h => /\\.html/.test(h) || h === './')")
        check(restantes == [], f"sem ligações a ficheiros .html por converter: {restantes}")
        ids = page.evaluate("(() => { const s = {}; document.querySelectorAll('[id]').forEach(e => s[e.id] = (s[e.id]||0)+1); return Object.keys(s).filter(k => s[k] > 1); })()")
        check(ids == [], f"sem ids repetidos: {ids}")
        check(perros == [], f"sem erros de script: {perros}")
        ctx.close()

    print("Erros de consola no site:", erros or "nenhum")
    print("Respostas com erro:", falhas_rede or "nenhuma")
    browser.close()

print("\nRESULTADO:", "TUDO OK" if ok and not erros and not falhas_rede else "HÁ FALHAS")
