"""Gera dois modelos em branco a partir do Modelo_base_documentos.docx da Tânia: declaração de presença e consentimento informado.
Mantém cabeçalho, rodapé, estilos e cores do modelo base. Uso: python3 gerar_modelos.py <Modelo_base_documentos.docx> <pasta de saída>
"""
import shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

base_docx, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
saida.mkdir(parents=True, exist_ok=True)
# funções de formatação partilhadas com o modelo de relatório (linhas 16 a 41 de gerar_relatorio.py)
exec("\n".join(Path(__file__).with_name("gerar_relatorio.py").read_text(encoding="utf8").split("\n")[15:41]))

def rotulo(t): return f'<w:p><w:pPr><w:widowControl/><w:spacing w:before="40" w:after="120"/></w:pPr>{run(t, "<w:b/><w:i w:val=\"0\"/><w:caps/>", cor="7189A2", sz=17)}</w:p>'
LINHA = "______________________________________________"

declaracao = "".join([
    rotulo("Declaração"),
    h1("Declaração de presença"),
    p(f"Para os devidos efeitos, declaro que {LINHA} esteve presente numa consulta de psicologia no dia ____ de ______________ de 20____, das ____h____ às ____h____.", depois=200),
    p("A consulta decorreu [presencialmente, no Centro de Psicologia do Marquês, em Aveiro] [online, por videochamada].", depois=200),
    p(f"[Se a consulta for de um menor] Esteve acompanhado(a) por {LINHA}, na qualidade de [mãe] [pai] [representante legal].", depois=200),
    p("Esta declaração indica apenas a presença e é passada a pedido de quem a solicita.", depois=500),
    p("Aveiro, ____ de ______________ de 20____", depois=700),
    p("______________________________________", depois=60),
    p("Tânia Fonseca, psicóloga", depois=40),
    p("Cédula profissional n.º 27788 da Ordem dos Psicólogos Portugueses", depois=500),
    caixa("COMO USAR", [
        "A declaração só é passada a pedido da própria pessoa ou dos seus representantes legais.",
        "Indica apenas a presença: não refere o motivo da consulta nem qualquer informação clínica.",
        "Antes de entregar, escolher as opções entre parênteses retos e apagar esta caixa.",
    ]),
])

consentimento = "".join([
    rotulo("Consentimento informado"),
    h1("Consentimento informado para acompanhamento psicológico"),
    caixa("MODELO PARA REVER", [
        "Este texto é um ponto de partida, escrito a partir das respostas da Tânia ao formulário do site e do Código Deontológico da Ordem dos Psicólogos Portugueses. Rever cada ponto antes de usar. Não substitui aconselhamento jurídico. Apagar esta caixa na versão final.",
    ]),
    espaco(160),
    identificacao([("Nome", ""), ("Data de nascimento", ""), ("Contacto", ""), ("Representantes legais (menores)", "")]),
    espaco(160),
    h2("1. O acompanhamento"),
    p("O acompanhamento psicológico é feito por Tânia Fonseca, psicóloga, com a cédula profissional n.º 27788 da Ordem dos Psicólogos Portugueses. Começa por compreender o que se passa e por definir, em conjunto, os objetivos. Posso colocar dúvidas em qualquer momento."),
    h2("2. As consultas"),
    p("Cada consulta dura cerca de uma hora. A frequência é combinada entre nós e pode mudar ao longo do tempo. As consultas podem ser presenciais, no Centro de Psicologia do Marquês, em Aveiro, ou online, por videochamada."),
    h2("3. Confidencialidade"),
    p("A informação partilhada em consulta é confidencial. Essa confidencialidade tem limites éticos e legais, que me foram explicados: [descrever os limites, por exemplo situações de perigo para a própria pessoa ou para terceiros e obrigações impostas por lei]."),
    h2("4. Registos e dados pessoais"),
    p("São feitos registos do acompanhamento, guardados em segurança durante pelo menos cinco anos depois do fim da intervenção. Os meus dados são tratados de acordo com o Regulamento Geral sobre a Proteção de Dados, e posso pedir para os consultar ou corrigir."),
    h2("5. Valor e desmarcações"),
    p("O valor da consulta foi-me comunicado antes da primeira consulta. As desmarcações são feitas com pelo menos 24 horas de antecedência, por email ou por telefone. Sem esse aviso, e salvo motivo justificado por atestado médico ou documento semelhante, [o valor da consulta não é devolvido] [a consulta é cobrada]. Há uma tolerância de 15 minutos de atraso."),
    h2("6. Consultas online"),
    p("Nas consultas online, comprometo-me a estar num espaço onde possa falar com privacidade e a não gravar a consulta. A psicóloga assume o mesmo compromisso."),
    h2("7. Crianças e adolescentes"),
    p("O acompanhamento de menores requer o consentimento dos pais ou representantes legais. A criança ou o jovem é informado e envolvido de acordo com a sua idade. Quando os pais estão separados e ambos mantêm as responsabilidades parentais, é pedido o consentimento de ambos."),
    h2("8. Técnicas específicas"),
    p("Técnicas específicas, como a EMDR, são explicadas antes de serem usadas e dependem do meu acordo."),
    h2("9. Interromper o acompanhamento"),
    p("Posso interromper o acompanhamento em qualquer momento, sem ter de justificar."),
    h2("Declaração"),
    p("Declaro que li e compreendi esta informação, que as minhas dúvidas foram esclarecidas e que aceito iniciar o acompanhamento psicológico.", depois=300),
    p("Data: ____ / ____ / ________", depois=300),
    p("A própria pessoa: ______________________________________", depois=260),
    p("Representante legal: ______________________________________", depois=260),
    p("Representante legal: ______________________________________", depois=260),
    p("A psicóloga: ______________________________________", depois=300),
    caixa("ONDE GUARDAR", [
        "Depois de assinado, este documento tem dados pessoais: guarda-se no processo clínico, nunca na pasta partilhada da marca ou do site.",
    ]),
])

for nome, corpo, titulo in [("Modelo_declaracao_de_presenca", declaracao, "Declaração de presença"), ("Modelo_consentimento_informado", consentimento, "Consentimento informado")]:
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
