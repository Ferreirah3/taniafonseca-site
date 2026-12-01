"""Gera dois modelos em branco a partir do Modelo_base_documentos.docx: guião de consulta de evolução e carta para professores.
Uso: python3 gerar_modelos2.py <Modelo_base_documentos.docx> <pasta de saída>
"""
import subprocess, sys, tempfile, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

base_docx, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
saida.mkdir(parents=True, exist_ok=True)
exec("\n".join(Path(__file__).with_name("gerar_relatorio.py").read_text(encoding="utf8").split("\n")[15:41]))
def rotulo(t): return f'<w:p><w:pPr><w:widowControl/><w:spacing w:before="40" w:after="120"/></w:pPr>{run(t, "<w:b/><w:i w:val=\"0\"/><w:caps/>", cor="7189A2", sz=17)}</w:p>'
def linhas(n): return "".join(p("_" * 84, depois=110, cor="C9D3DC") for _ in range(n))
def tabela(cabeca, n): return identificacao([cabeca] + [("", "")] * n) + espaco(160)

guiao = "".join([
    rotulo("Guião de consulta"),
    h1("Consulta de evolução"),
    identificacao([("Para quem", "[adolescente e pais] [criança e pais] [adulto]"), ("Idade", ""), ("Data", ""), ("Início do acompanhamento", "")]),
    espaco(160),
    h2("01 História e evolução"),
    p("Cronologia, do início até agora."), linhas(4),
    h2("Hipótese de conceptualização"), linhas(3),
    tabela(("Dimensão", "Manifestação"), 3),
    caixa("ESTRUTURA SUGERIDA, 60 MINUTOS", ["20 min: a própria pessoa", "15 min: perspetiva dos pais", "15 min: devolução conjunta", "10 min: plano e encerramento"]),
    espaco(160),
    h2("02 Intervenção e evolução"),
    tabela(("Área", "Trabalho realizado"), 5),
    h2("Indicadores de evolução"),
    tabela(("Indicador", "Estado atual"), 5),
    h2("Observações clínicas adicionais"), linhas(3),
    h2("03 Momento individual"),
    item("Como te sentiste antes? O que previa a tua mente?"),
    item("O que aconteceu efetivamente? Qual foi o momento mais desafiante?"),
    item("O que fizeste perante o desconforto?"),
    item("O que aprendeste sobre ti? O que farias de diferente?"),
    espaco(100), linhas(3),
    h2("Autoavaliação da evolução"),
    p("Escala subjetiva de 0 a 10, antes e agora. Não constitui medida psicométrica validada."),
    identificacao([("Dimensão", "Antes e agora")] + [("", "Antes: ____        Agora: ____")] * 4),
    espaco(160),
    h2("04 Perspetiva dos pais"), linhas(3),
    h2("05 Devolução conjunta"), linhas(3),
    h2("06 Plano e encerramento"),
    p("Próximos passos e tarefa para casa."), linhas(3),
    caixa("ONDE GUARDAR", ["Este modelo está em branco. Depois de preenchido tem dados de um utente: guarda-se só no processo clínico, nunca na pasta partilhada da marca nem num email pessoal."]),
])

carta = "".join([
    rotulo("Carta"),
    h1("Pedido de colaboração"),
    p("Aveiro, ____ de ______________ de 20____", depois=300),
    p("Exmo(a). Senhor(a) Professor(a),", depois=200),
    p("Sou psicóloga e acompanho, a pedido dos pais ou representantes legais e com o seu consentimento, [o aluno] [a aluna] ________________________________________, da turma ________.", depois=200),
    p("Para compreender melhor como [ele] [ela] está na escola, peço a sua colaboração no preenchimento do questionário que segue em anexo. Demora cerca de ____ minutos. Não há respostas certas nem erradas: interessa a sua observação do dia a dia.", depois=200),
    p("As respostas são confidenciais e servem apenas para o acompanhamento psicológico. Peço que devolva o questionário em envelope fechado, através dos pais, até ____ de ______________.", depois=200),
    p("Se tiver alguma dúvida, ou se preferir falar comigo, estou disponível pelo telefone 923 171 571 ou pelo email psi.tfonseca@gmail.com.", depois=200),
    p("Agradeço desde já a sua disponibilidade.", depois=200),
    p("Com os melhores cumprimentos,", depois=700),
    p("______________________________________", depois=60),
    p("Tânia Fonseca, psicóloga", depois=40),
    p("Cédula profissional n.º 27788 da Ordem dos Psicólogos Portugueses", depois=500),
    caixa("COMO USAR", [
        "Só enviar com o consentimento dos pais ou representantes legais.",
        "A carta não refere o motivo do acompanhamento nem qualquer informação clínica.",
        "O questionário segue no formato original da editora: não se reproduz neste modelo.",
        "Antes de imprimir, escolher as opções entre parênteses retos e apagar esta caixa.",
    ]),
])

for nome, corpo in [("Modelo_guiao_consulta_de_evolucao", guiao), ("Modelo_carta_para_professores", carta)]:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        zipfile.ZipFile(base_docx).extractall(tmp)
        doc = tmp / "word" / "document.xml"; xml = doc.read_text(encoding="utf8")
        inicio = xml.index("<w:body>") + len("<w:body>"); fim = xml.index("<w:sectPr")
        doc.write_text(xml[:inicio] + corpo + xml[fim:], encoding="utf8")
        est = tmp / "word" / "styles.xml"; s = est.read_text(encoding="utf8")
        est.write_text(s.replace('<w:lang w:val="en-US" w:eastAsia="en-US" w:bidi="ar-SA"/>', '<w:lang w:val="pt-PT" w:eastAsia="en-US" w:bidi="ar-SA"/>', 1), encoding="utf8")
        destino = saida / f"{nome}.docx"; destino.unlink(missing_ok=True)
        subprocess.run(["zip", "-XrDyq", str(destino), "."], cwd=tmp, check=True)
    print(destino.name, destino.stat().st_size, "bytes")
