"""Auditoria do tratamento (tu ou você) nos textos do site construído.
Uso: auditar_tratamento.py <pasta dist>
Procura marcas de «tu» (pronomes e formas verbais frequentes) e mostra onde aparecem, por página."""
import re, sys, html
from pathlib import Path
from html.parser import HTMLParser

class Texto(HTMLParser):
    SALTAR = {"script", "style", "svg", "head"}
    def __init__(self):
        super().__init__(convert_charrefs=True); self.n = 0; self.out = []
    def handle_starttag(self, t, a):
        if t in self.SALTAR: self.n += 1
        if t in ("p", "li", "h1", "h2", "h3", "summary", "label", "legend", "button", "dd", "dt", "a", "option", "figcaption"): self.out.append("\n")
    def handle_endtag(self, t):
        if t in self.SALTAR: self.n -= 1
    def handle_data(self, d):
        if not self.n: self.out.append(d)

PRON = r"\b(tu|te|ti|teu|teus|tua|tuas|contigo)\b"
VERBOS = r"\b(escolhe|toca|conta|respira|repara|lembra-te|faz|diz|põe|fica|mostra|afasta-te|tira|espalha|marca-a|desenha|estás|tens|podes|queres|quiseres|sentires|sabes|pergunta-te|inspira|deita|carrega|explica|bebe|estica|descansa|começa|aperta|larga|procura|vais|precisas)\b"
dist = Path(sys.argv[1])
total = {}
for f in sorted(dist.glob("*.html")):
    if f.name.startswith(("imprimir-", "catalogo")): continue
    p = Texto(); p.feed(f.read_text(encoding="utf8"))
    linhas = [" ".join(l.split()) for l in "".join(p.out).split("\n")]
    linhas = [l for l in linhas if l]
    achados = []
    for l in linhas:
        pr = re.findall(PRON, l, flags=re.I); vb = re.findall(VERBOS, l, flags=re.I)
        if pr or (vb and re.search(r"\b(escolhe|toca|respira|repara|põe|estás|tens|podes|queres|quiseres|sentires|vais|precisas|inspira|carrega)\b", l, flags=re.I)):
            achados.append(l)
    voce = sum(len(re.findall(r"\b(seu|sua|seus|suas|consigo|si|o traz|lhe|envie|ligue|preencha|escolha|precisa|pode|vai encontrar)\b", l, flags=re.I)) for l in linhas)
    total[f.name] = (len(achados), voce, achados)
for nome, (n, v, ach) in total.items():
    print(f"{nome}: {n} linha(s) com marcas de «tu»; {v} marcas de «você»")
    if nome not in ("folhas.html",):
        for a in ach: print("    ·", a[:230])
print("\nfolhas.html, só a parte para adultos e o que não é o jogo:")
for a in total["folhas.html"][2]:
    if re.search(r"\b(você|seu|sua)\b", a, flags=re.I): print("    ·", a[:230])
