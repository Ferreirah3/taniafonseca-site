"""Testes do envio do formulário para o serviço de email.
Uso: python3 testar_envio.py <url base de um build com ENVIO_FORMULARIO=https://submit-form.com/teste-local> <pasta de capturas>
Os pedidos a submit-form.com são intercetados: nada sai para a internet.
"""
import json, sys
from playwright.sync_api import sync_playwright
BASE, SHOTS = sys.argv[1].rstrip("/"), sys.argv[2]
ok = True
def check(c, m):
    global ok; ok = ok and bool(c); print(("  OK   " if c else "  FALHA ") + m)
def preencher(pg):
    pg.fill("#nome", "Maria Teste"); pg.fill("#email", "maria@example.com"); pg.fill("#telemovel", "910000000")
    pg.check('input[name="para-quem"][value="menor"]'); pg.select_option("#relacao", "Pai"); pg.fill("#idade", "9")
    pg.check('input[name="modalidade"][value="presencial"]'); pg.check('input[name="horario"][value="sabado"]')
    pg.fill("#mensagem", "Pedido de teste"); pg.check('input[name="consentimento"]')
ENVIAR = '#formulario-pedido button[type="submit"]'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    # --- envio com sucesso ---
    pg = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pedidos = []
    def aceitar(route):
        pedidos.append(route.request); route.fulfill(status=200, content_type="application/json", body="{}")
    pg.route("https://submit-form.com/**", aceitar)
    pg.goto(BASE + "/contactos.html"); pg.wait_for_load_state("networkidle")
    check(pg.locator(".formulario-teste").count() == 0, "com envio ligado, o aviso de modo de teste desaparece")
    preencher(pg); pg.click(ENVIAR); pg.wait_for_selector("#confirmacao-pedido:not([hidden])")
    check(len(pedidos) == 1 and pedidos[0].method == "POST" and pedidos[0].url == "https://submit-form.com/teste-local", "um único pedido POST para o endereço configurado")
    corpo = json.loads(pedidos[0].post_data)
    print("       corpo enviado:", json.dumps(corpo, ensure_ascii=False))
    check(corpo.get("Nome") == "Maria Teste" and corpo.get("Email") == "maria@example.com" and corpo.get("Idade") == "9", "dados do pedido no corpo")
    check(corpo["_email"] == {"subject": "Pedido de consulta pelo site", "from": "Maria Teste", "replyto": "maria@example.com"}, "assunto e endereço de resposta definidos")
    check("website" not in corpo and "consentimento" not in corpo, "campo-armadilha fora do corpo")
    check(pedidos[0].headers.get("content-type") == "application/json", "enviado como JSON")
    check(pg.locator("#confirmacao-pedido h3").inner_text() == "Pedido enviado" and pg.locator("#formulario-pedido").is_hidden(), "confirmação 'Pedido enviado' e formulário escondido")
    check("Maria Teste" in pg.locator("#resumo-pedido").inner_text(), "resumo do pedido na confirmação")
    pg.screenshot(path=SHOTS + "/form-enviado.png")
    # --- falha do serviço ---
    pg2 = b.new_context(viewport={"width": 1440, "height": 900}).new_page()
    pg2.route("https://submit-form.com/**", lambda r: r.fulfill(status=500, body="erro"))
    pg2.goto(BASE + "/contactos.html"); pg2.wait_for_load_state("networkidle")
    preencher(pg2); pg2.click(ENVIAR); pg2.wait_for_selector("#erro-envio:not([hidden])")
    check(pg2.locator("#formulario-pedido").is_visible() and pg2.locator("#confirmacao-pedido").is_hidden(), "se o serviço falhar: mensagem de erro, formulário mantém-se, sem confirmação falsa")
    check(pg2.input_value("#nome") == "Maria Teste" and not pg2.locator(ENVIAR).is_disabled(), "dados preservados e botão reativado para nova tentativa")
    pg2.screenshot(path=SHOTS + "/form-erro-envio.png")
    # --- sem rede ---
    pg5 = b.new_context().new_page()
    pg5.route("https://submit-form.com/**", lambda r: r.abort())
    pg5.goto(BASE + "/contactos.html"); pg5.wait_for_load_state("networkidle")
    preencher(pg5); pg5.click(ENVIAR); pg5.wait_for_selector("#erro-envio:not([hidden])")
    check(pg5.locator("#confirmacao-pedido").is_hidden(), "sem ligação: mensagem de erro, sem confirmação falsa")
    # --- robô: campo-armadilha preenchido ---
    pg3 = b.new_context().new_page(); n = []
    pg3.route("https://submit-form.com/**", lambda r: (n.append(1), r.fulfill(status=200, body="{}")))
    pg3.goto(BASE + "/contactos.html"); pg3.wait_for_load_state("networkidle")
    preencher(pg3); pg3.evaluate("document.getElementById('website').value = 'spam'")
    pg3.click(ENVIAR); pg3.wait_for_timeout(600)
    check(len(n) == 0, "campo-armadilha preenchido: nada é enviado")
    # --- validação continua a travar pedidos incompletos ---
    pg4 = b.new_context().new_page(); n4 = []
    pg4.route("https://submit-form.com/**", lambda r: (n4.append(1), r.fulfill(status=200, body="{}")))
    pg4.goto(BASE + "/contactos.html"); pg4.wait_for_load_state("networkidle")
    pg4.click(ENVIAR); pg4.wait_for_timeout(500)
    check(len(n4) == 0, "formulário vazio: nada é enviado")
    b.close()
print("RESULTADO:", "TUDO OK" if ok else "HÁ FALHAS")
sys.exit(0 if ok else 1)
