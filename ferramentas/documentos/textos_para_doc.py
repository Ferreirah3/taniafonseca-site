"""Extrai os textos do site construído (dist/) para um HTML simples, pronto a converter em Google Doc.
Uso: python3 textos_para_doc.py <pasta dist> <ficheiro de saída .html>
"""
import sys, html
from html.parser import HTMLParser
from pathlib import Path

dist, out = Path(sys.argv[1]), Path(sys.argv[2])
PAGINAS = [("Início", "index.html"), ("Acompanhamento", "acompanhamento.html"), ("Sobre mim", "sobre-mim.html"),
           ("EMDR", "emdr.html"), ("Artigos", "artigos.html"), ("Artigo: ansiedade nas crianças", "artigo-ansiedade-nas-criancas.html"), ("Artigo: adolescente fechou-se", "artigo-adolescente-fechou-se.html"), ("Artigo: primeira consulta", "artigo-primeira-consulta-de-psicologia.html"), ("Artigo: birras e raiva", "artigo-birras-e-raiva-nas-criancas.html"), ("Artigo: medo de falhar", "artigo-medo-de-falhar-nos-testes.html"), ("Artigo: cansaço que não passa", "artigo-cansaco-que-nao-passa.html"), ("Artigo: psicologia ou coaching", "artigo-psicologia-ou-coaching.html"), ("Artigo: saúde mental e esperança de vida", "artigo-saude-mental-e-esperanca-de-vida.html"), ("Artigo: retrato da saúde mental no mundo", "artigo-retrato-da-saude-mental-no-mundo.html"), ("Folhas das emoções: jogo, respiração e materiais", "folhas.html"), ("Linhas de apoio", "linhas-de-apoio.html"), ("Perguntas frequentes", "perguntas-frequentes.html"),
           ("Contactos", "contactos.html"), ("Política de privacidade", "politica-de-privacidade.html"),
           ("Cabeçalho e rodapé (iguais em todas as páginas)", None)]
BLOCO = {"h1": "h2", "h2": "h3", "h3": "h4", "p": "p", "li": "li", "summary": "p", "figcaption": "p",
         "label": "p", "legend": "p", "dt": "p", "dd": "p", "button": "p"}
PREFIXO = {"h1": "", "summary": "Pergunta: ", "label": "Campo: ", "legend": "Grupo de opções: ", "button": "Botão: ",
           "dt": "", "figcaption": "Legenda da imagem: "}
SALTAR = {"svg", "script", "style", "textarea"}

class Extrator(HTMLParser):
    def __init__(self, dentro_de):
        super().__init__(convert_charrefs=True)
        self.alvo, self.ativo, self.prof = dentro_de, 0, 0
        self.saltar, self.bloco, self.buf, self.partes, self.pc = 0, None, [], [], 0
    def fechar_bloco(self):
        texto = " ".join("".join(self.buf).split())
        if self.bloco and texto:
            tag = BLOCO[self.bloco]
            self.partes.append(f"<{tag}>{html.escape(PREFIXO.get(self.bloco, ''))}{texto}</{tag}>")
        self.bloco, self.buf = None, []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if not self.ativo:
            if tag == self.alvo[0] and all(a.get(k) == v for k, v in self.alvo[1].items()):
                self.ativo, self.prof = 1, 1
            return
        if tag == self.alvo[0]: self.prof += 1
        if tag in SALTAR: self.saltar += 1; return
        if self.saltar or "hidden" in a or a.get("class") == "armadilha" or a.get("aria-hidden") == "true":
            if tag not in ("br", "img", "input", "source", "meta", "link"): self.saltar += 1
            return
        if tag == "img" and a.get("alt"):
            self.fechar_bloco(); self.partes.append(f"<p>Imagem (texto alternativo): {html.escape(a['alt'])}</p>"); return
        if tag in BLOCO:
            self.fechar_bloco(); self.bloco = tag
        if tag == "span" and a.get("class") == "pc":
            self.pc += 1; self.buf.append('<span style="background-color:#fff2cc"><b>[POR CONFIRMAR]</b> ')
        if tag in ("br", "a"): self.buf.append(" ")
    def handle_endtag(self, tag):
        if not self.ativo: return
        if self.saltar:
            self.saltar -= 1; return
        if tag == "span" and self.pc:
            self.pc -= 1; self.buf.append("</span>")
        if tag in BLOCO and tag == self.bloco: self.fechar_bloco()
        if tag == self.alvo[0]:
            self.prof -= 1
            if self.prof == 0: self.fechar_bloco(); self.ativo = 0
    def handle_data(self, data):
        if self.ativo and not self.saltar and self.bloco: self.buf.append(html.escape(data))

def extrair(ficheiro, alvo):
    e = Extrator(alvo); e.feed((dist / ficheiro).read_text(encoding="utf-8")); return e.partes

corpo, total_pc = [], 0
for nome, ficheiro in PAGINAS:
    if ficheiro:
        partes = extrair(ficheiro, ("main", {"id": "conteudo"}))
    else:
        partes = extrair("index.html", ("header", {"class": "topo"})) + extrair("index.html", ("footer", {"class": "rodape"}))
    n = sum(p.count("[POR CONFIRMAR]") for p in partes); total_pc += n
    corpo.append(f"<h1>{html.escape(nome)}</h1><p><i>{n} texto(s) por confirmar nesta parte.</i></p>" + "".join(partes))

doc = f"""<html><head><meta charset="utf-8"><title>06_Textos_do_site_v0</title></head><body>
<p><b>Textos do site, versão 0</b></p>
<p>Este documento tem todos os textos que estão no site de teste, página a página. Serve para a Tânia rever, corrigir e
escrever o que falta. Os textos com fundo amarelo e a marca [POR CONFIRMAR] foram escritos como proposta ou estão em
falta: no total são {total_pc}. Para alterar um texto, basta editá-lo aqui e retirar a marca; o site é atualizado a
partir deste documento.</p>
{''.join(corpo)}
</body></html>"""
out.write_text(doc, encoding="utf-8")
print(out, len(doc), "bytes;", total_pc, "por confirmar")
