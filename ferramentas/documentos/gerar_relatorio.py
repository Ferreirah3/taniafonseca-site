"""Gera o Modelo_relatorio_psicologico.docx a partir do Modelo_base_documentos.docx da Tânia.
Mantém cabeçalho, rodapé, estilos e cores do modelo base e substitui o corpo pelas secções do relatório.
Uso: python3 gerar_relatorio.py <pasta do modelo base desempacotado>
"""
import re, sys
from pathlib import Path
from xml.sax.saxutils import escape

base = Path(sys.argv[1])
doc = base / "word" / "document.xml"
xml = doc.read_text(encoding="utf8")
inicio = xml.index("<w:body>") + len("<w:body>")
fim = xml.index("<w:sectPr")
sect = xml[fim:xml.index("</w:body>")]

AR = '<w:rFonts w:ascii="Arial" w:hAnsi="Arial"/>'
def run(t, extra="", cor="28313A", sz=22, fonte=AR):
    return f'<w:r><w:rPr>{fonte}{extra}<w:color w:val="{cor}"/><w:sz w:val="{sz}"/></w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r>'
def p(t, depois=140, **k):
    return f'<w:p><w:pPr><w:widowControl/><w:spacing w:after="{depois}"/></w:pPr>{run(t, "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", **k)}</w:p>'
def h1(t): return f'<w:p><w:pPr><w:pStyle w:val="Heading1"/><w:widowControl/></w:pPr><w:r><w:t>{escape(t)}</w:t></w:r></w:p>'
def h2(t): return f'<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:widowControl/></w:pPr><w:r><w:t>{escape(t)}</w:t></w:r></w:p>'
def item(t): return f'<w:p><w:pPr><w:pStyle w:val="ListBullet"/><w:widowControl/><w:spacing w:after="80"/><w:ind w:left="403" w:hanging="216"/></w:pPr>{run(t, "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", sz=21)}</w:p>'
def caixa(rotulo, linhas):
    corpo = "".join(f'<w:p><w:pPr><w:spacing w:after="{60 if i < len(linhas) - 1 else 0}"/></w:pPr>{run(l, "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", sz=21)}</w:p>' for i, l in enumerate(linhas))
    return ('<w:tbl><w:tblPr><w:tblW w:type="auto" w:w="0"/><w:jc w:val="center"/><w:tblLayout w:type="fixed"/><w:tblLook w:firstColumn="1" w:firstRow="1" w:lastColumn="0" w:lastRow="0" w:noHBand="0" w:noVBand="1" w:val="04A0"/></w:tblPr>'
            '<w:tblGrid><w:gridCol w:w="9389"/></w:tblGrid><w:tr><w:tc><w:tcPr><w:tcW w:type="dxa" w:w="9389"/>'
            '<w:tcBorders><w:left w:val="single" w:sz="22" w:space="0" w:color="7189A2"/></w:tcBorders><w:shd w:val="clear" w:color="auto" w:fill="EAF0F5"/><w:tcMar><w:top w:w="160" w:type="dxa"/><w:start w:w="220" w:type="dxa"/><w:bottom w:w="160" w:type="dxa"/><w:end w:w="200" w:type="dxa"/></w:tcMar><w:vAlign w:val="center"/></w:tcPr>'
            f'<w:p><w:pPr><w:spacing w:after="60"/></w:pPr>{run(rotulo, "<w:b/><w:i w:val=\"0\"/>", cor="263B55", sz=18)}</w:p>{corpo}</w:tc></w:tr></w:tbl>')
def espaco(depois=120): return f'<w:p><w:pPr><w:widowControl/><w:spacing w:after="{depois}"/></w:pPr></w:p>'
def identificacao(linhas):
    borda = '<w:tcBorders><w:bottom w:val="single" w:sz="4" w:space="0" w:color="C9D3DC"/></w:tcBorders>'
    mar = '<w:tcMar><w:top w:w="90" w:type="dxa"/><w:start w:w="140" w:type="dxa"/><w:bottom w:w="90" w:type="dxa"/><w:end w:w="140" w:type="dxa"/></w:tcMar>'
    trs = ""
    for rot, val in linhas:
        trs += ('<w:tr><w:trPr><w:cantSplit/></w:trPr>'
                f'<w:tc><w:tcPr><w:tcW w:type="dxa" w:w="2900"/>{borda}<w:shd w:val="clear" w:color="auto" w:fill="EAF0F5"/>{mar}</w:tcPr><w:p><w:pPr><w:spacing w:after="0"/></w:pPr>{run(rot, "<w:b/><w:i w:val=\"0\"/>", cor="263B55", sz=19)}</w:p></w:tc>'
                f'<w:tc><w:tcPr><w:tcW w:type="dxa" w:w="6489"/>{borda}{mar}</w:tcPr><w:p><w:pPr><w:spacing w:after="0"/></w:pPr>{run(val, "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", sz=21)}</w:p></w:tc></w:tr>')
    return ('<w:tbl><w:tblPr><w:tblW w:type="dxa" w:w="9389"/><w:jc w:val="center"/><w:tblLayout w:type="fixed"/><w:tblLook w:firstColumn="1" w:firstRow="0" w:lastColumn="0" w:lastRow="0" w:noHBand="0" w:noVBand="1" w:val="0480"/></w:tblPr>'
            f'<w:tblGrid><w:gridCol w:w="2900"/><w:gridCol w:w="6489"/></w:tblGrid>{trs}</w:tbl>')
def quebra(): return '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'

corpo = "".join([
    f'<w:p><w:pPr><w:widowControl/><w:spacing w:before="40" w:after="120"/></w:pPr>{run("Relatório psicológico", "<w:b/><w:i w:val=\"0\"/><w:caps/>", cor="7189A2", sz=17)}</w:p>',
    f'<w:p><w:pPr><w:keepNext/><w:widowControl/><w:spacing w:before="0" w:after="80"/></w:pPr>{run("[Relatório de acompanhamento psicológico]", "<w:b/><w:i w:val=\"0\"/>", cor="263B55", sz=44, fonte="<w:rFonts w:ascii=\"Georgia\" w:hAnsi=\"Georgia\"/>")}</w:p>',
    f'<w:p><w:pPr><w:keepNext/><w:widowControl/><w:spacing w:after="200"/></w:pPr>{run("Documento confidencial, emitido a pedido de [quem pediu] para [finalidade].", "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", cor="64717D", sz=24)}</w:p>',
    f'<w:p><w:pPr><w:widowControl/><w:spacing w:after="240"/></w:pPr>{run("Aveiro, [data de emissão]", "<w:b w:val=\"0\"/><w:i/>", cor="7189A2", sz=18)}</w:p>',
    h1("Identificação"),
    identificacao([
        ("Nome", "[Nome completo da pessoa a quem o relatório diz respeito]"),
        ("Data de nascimento", "[dd/mm/aaaa] ([idade] anos)"),
        ("Pedido feito por", "[A própria pessoa / pais ou representantes legais / entidade, com nome]"),
        ("Destinatário", "[A quem o relatório é entregue]"),
        ("Finalidade", "[Para que serve este relatório]"),
        ("Período", "[De mm/aaaa a mm/aaaa], [n.º] consultas"),
        ("Modalidade", "[Presencial / à distância / mista]"),
    ]),
    espaco(60),
    h1("Motivo do pedido"),
    p("[Em duas ou três frases: o que levou ao acompanhamento e porque foi pedido este relatório.]"),
    h1("Fontes de informação e procedimentos"),
    item("[Entrevistas: com quem, quantas e em que datas]"),
    item("[Observação em consulta]"),
    item("[Instrumentos usados, com o nome completo e a versão. Se algum procedimento foi diferente do que o manual indica, dizer qual e que efeito tem na interpretação]"),
    item("[Documentos consultados e informação dada por outros profissionais, com consentimento]"),
    p("[Indicar qualquer circunstância que possa ter influenciado a informação recolhida, por exemplo consultas à distância, interrupções ou faltas.]", depois=140),
    h1("Enquadramento"),
    p("[Só a história e o contexto necessários para responder ao pedido: desenvolvimento, família, escola ou trabalho, saúde, acompanhamentos anteriores.]"),
    h1("O que foi observado"),
    h2("[Área 1, por exemplo: emoções e bem-estar]"),
    p("[Descrever o que foi observado e relatado, em linguagem que o destinatário entenda. Separar factos de interpretação.]"),
    h2("[Área 2, por exemplo: comportamento e relações]"),
    p("[Idem.]"),
    h2("[Área 3, por exemplo: escola ou trabalho]"),
    p("[Idem. Apagar as áreas que não se aplicam.]"),
    h1("Síntese e conclusões"),
    p("[Responder ao pedido de forma direta. Dizer o que as conclusões permitem afirmar, o que não permitem e com que grau de certeza. Evitar rótulos que possam ser lidos como depreciativos.]"),
    caixa("LIMITES DESTE RELATÓRIO", [
        "As conclusões dizem respeito ao período e às fontes indicadas e respondem apenas ao pedido descrito. Este relatório não deve ser usado para outro fim.",
    ]),
    h1("Recomendações"),
    item("[Primeira recomendação, dirigida a quem a pode pôr em prática]"),
    item("[Segunda recomendação]"),
    item("[Seguimento proposto: continuidade, reavaliação ou encaminhamento]"),
    h1("Devolução da informação"),
    p("[Data e forma como o conteúdo deste relatório foi explicado à pessoa. No caso de crianças e adolescentes, indicar que foi explicado de forma adequada à idade e entregue a ambos os pais ou representantes legais.]", depois=320),
    f'<w:p><w:pPr><w:keepNext/><w:widowControl/><w:pBdr><w:top w:val="single" w:sz="6" w:space="6" w:color="7189A2"/></w:pBdr><w:spacing w:before="480" w:after="40"/><w:ind w:right="4800"/></w:pPr>{run("Tânia Fonseca", "<w:b/><w:i w:val=\"0\"/>", cor="263B55", sz=22)}</w:p>',
    f'<w:p><w:pPr><w:keepNext/><w:widowControl/><w:spacing w:after="40"/></w:pPr>{run("Psicóloga, Cédula Profissional n.º 27788 (Ordem dos Psicólogos Portugueses)", "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", cor="64717D", sz=19)}</w:p>',
    f'<w:p><w:pPr><w:widowControl/><w:spacing w:after="200"/></w:pPr>{run("Centro de Psicologia do Marquês, Aveiro  |  psi.tfonseca@gmail.com", "<w:b w:val=\"0\"/><w:i w:val=\"0\"/>", cor="64717D", sz=19)}</w:p>',
    f'<w:p><w:pPr><w:widowControl/><w:spacing w:after="0"/></w:pPr>{run("Documento confidencial, emitido para o fim indicado. A sua divulgação a outras pessoas ou entidades depende do consentimento da pessoa a quem diz respeito ou dos seus representantes legais.", "<w:b w:val=\"0\"/><w:i/>", cor="7189A2", sz=17)}</w:p>',
    quebra(),
    f'<w:p><w:pPr><w:widowControl/><w:spacing w:before="40" w:after="120"/></w:pPr>{run("Apagar esta página antes de emitir", "<w:b/><w:i w:val=\"0\"/><w:caps/>", cor="7189A2", sz=17)}</w:p>',
    h1("Lista de verificação antes de emitir"),
    p("Pontos tirados do Código Deontológico da Ordem dos Psicólogos Portugueses (Regulamento n.º 898/2024). É uma leitura de apoio: em caso de dúvida, vale o texto do Código.", cor="64717D", sz=20),
    item("O pedido, quem o fez e a finalidade estão escritos no relatório."),
    item("O consentimento informado está registado no processo."),
    item("O relatório só tem a informação necessária para responder ao pedido."),
    item("A linguagem é objetiva, rigorosa e compreensível para quem o vai ler."),
    item("As conclusões dizem o seu alcance, os seus limites e o grau de certeza, sem rótulos que possam ser depreciativos."),
    item("Está indicado se a avaliação foi presencial ou à distância e o que possa ter influenciado os resultados."),
    item("Alterações aos procedimentos normalizados de um instrumento estão declaradas e o seu efeito está explicado."),
    item("A pessoa conhece o conteúdo do relatório. Sendo menor, o relatório é entregue a ambos os pais ou representantes legais, salvo impedimento legal."),
    item("O relatório segue no prazo combinado."),
    item("Só a psicóloga que avaliou e redigiu assina, altera ou anula o relatório."),
    item("Fica uma cópia no processo, guardado em segurança durante pelo menos cinco anos depois do fim da intervenção."),
    caixa("ONDE GUARDAR", [
        "Este modelo vive na pasta de modelos. Os relatórios preenchidos têm dados de saúde: guardam-se só no arquivo clínico da psicóloga, nunca na pasta partilhada da marca ou do site.",
    ]),
])
doc.write_text(xml[:inicio] + corpo + sect + "</w:body></w:document>", encoding="utf8")

# língua de revisão: português de Portugal
est = base / "word" / "styles.xml"
s = est.read_text(encoding="utf8")
s2 = s.replace('<w:lang w:val="en-US" w:eastAsia="en-US" w:bidi="ar-SA"/>', '<w:lang w:val="pt-PT" w:eastAsia="en-US" w:bidi="ar-SA"/>', 1)
est.write_text(s2, encoding="utf8")
print("corpo escrito:", len(corpo), "caracteres; língua alterada:", s != s2)
