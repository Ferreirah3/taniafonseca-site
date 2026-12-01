# Site de Tânia Fonseca, Psicóloga

Site estático de apresentação e marcação de consulta. Versão 0 (teste para revisão).

A fonte da verdade do projeto (briefing, identidade, decisões, textos por confirmar) é a pasta
"14. Site TFonseca" na Google Drive. Este repositório guarda só o código.

## Estado

| Peça | Estado |
|---|---|
| Páginas: Início, Acompanhamento, Sobre mim, EMDR, Perguntas frequentes, Contactos, Política de privacidade | Feitas, com textos por confirmar assinalados |
| Identidade: símbolo vetorizado, paleta, tipografia | Feita a partir do pacote aprovado |
| Fotografia da Tânia | Lugar reservado animado; falta fotografia real |
| Imagem do consultório | Recorte do mockup aprovado; trocar por fotografia real |
| Formulário de marcação | Valida no browser; não envia nada (modo de teste) |
| Domínio, email, alojamento definitivo | Por decidir |

## Como correr

```
npm install
npm run dev              # desenvolvimento, em http://localhost:4321
npm run build            # site final em dist/
npm run preview:bundle   # versão de uma só página em preview/, para pré-visualizações
```

Precisa de Node 22 ou superior.

## Estrutura

- `src/pages/`: uma página por ficheiro.
- `src/layouts/Base.astro`: cabeçalho, rodapé, aviso de versão de teste.
- `src/lib/site.js`: nome, cédula, local, menu. Os dados a `null` estão por confirmar.
- `public/assets/site.css` e `site.js`: estilos e comportamento (menu, formulário).
- `public/assets/img/`: símbolo, favicon e imagem principal.
- `scripts/prepare-assets.py`: gera o símbolo em SVG e a imagem principal a partir do pacote de identidade.
- `scripts/build-preview.mjs`: junta as páginas numa só para pré-visualização.

## Textos por confirmar

Tudo o que não foi validado pela Tânia está dentro de `<span class="pc">…</span>` e aparece sublinhado a
tracejado no site. Para confirmar um texto: corrigir o conteúdo e retirar o `span`.
Procurar `class="pc"` e `confirmado: false` para ver o que falta.

## Antes de publicar

1. Em `src/lib/site.js`: pôr o domínio definitivo em `url` e passar `emTeste` a `false`. Isto retira o
   aviso de versão de teste e o `noindex`, liga o endereço canónico e abre o `robots.txt`.
2. Confirmar todos os textos `pc` e preencher os dados em `src/lib/site.js` (morada, telefone e email
   entram sozinhos nos dados estruturados).
3. Ligar o envio do formulário: pôr em `envioFormulario` (`src/lib/site.js`) o endereço do formulário no
   Formspark (`https://submit-form.com/ID`). Cada pedido passa a chegar por email à Tânia. Enquanto
   estiver a `null`, o formulário fica em modo de teste. Nomear o serviço na política de privacidade.
4. Fechar a política de privacidade, o número de registo na ERS e a ligação ao Livro de Reclamações.
5. Trocar o lugar reservado do retrato e a imagem do consultório por fotografias reais.
6. Registar o site no Google Search Console e enviar `sitemap.xml`.

## Pesquisa e partilha

- Título e descrição de cada página: atributos `titulo` e `descricao` no topo de cada ficheiro em `src/pages/`.
- Dados estruturados (schema.org): `src/components/DadosEstruturados.astro`.
- `sitemap.xml` e `robots.txt`: gerados por `src/pages/sitemap.xml.js` e `src/pages/robots.txt.js`.
- Imagem de partilha (1200 x 630): editar `scripts/partilha.html` e correr `python3 scripts/gerar-partilha.py`.
- Página de erro: `src/pages/404.astro`. Usa o caminho de `url` para funcionar em qualquer endereço.

## Regras

- Não publicar testemunhos de clientes nem promessas de resultados.
- Não anunciar avaliação neuropsicológica.
- Não guardar aqui palavras-passe, chaves nem dados de clientes.

## Folhas das emoções

- `src/pages/folhas.astro`: jogo «Como está a tua folha hoje?», respiração guiada e ligações para os materiais de imprimir. Os textos estão em `src/lib/folhas.js` e as figuras em `src/components/Emocao.astro`. A página não guarda nem envia nada.
- `src/pages/linhas-de-apoio.astro`: linhas que atendem a qualquer hora. Só entram linhas confirmadas em fontes oficiais; ao alterar, confirmar na fonte e atualizar a data.
- `src/pages/imprimir-*.astro`: folhas A4 das cartas, da roda e da capa da amostra. Não são publicadas. Para gerar os PDF de `public/assets/materiais/`:

  ```
  npm run build
  python3 ferramentas/gerar_materiais.py dist public/assets/materiais
  npm run build
  ```

- Testes: `testes/testar_folhas.py <url> <pasta de capturas>`. Em `testes/testar_site.py`, o segundo argumento é `-` (a pré-visualização numa só página já não é gerada).

## Fotografias

O retrato em `public/assets/img/tania-fonseca.*` é a fotografia que a Tânia enviou, sem edição, só com o enquadramento ajustado. Qualquer edição de fotografias dela é mostrada primeiro em prova e só entra no site depois de ela aprovar.

## Publicar e gerir o que aparece

- `ferramentas/publicar.sh "mensagem"` constrói o site e envia-o para o ramo `gh-pages`, que o GitHub Pages serve em taniafonseca.pt.
- O que a Tânia ainda não aprovou fica escondido: não entra no menu, nas listas nem no sitemap, e não é indexado, mas abre pelo endereço direto para ela rever. Um artigo aparece quando `revisto` passa a `true` no cabeçalho do seu ficheiro; a página das folhas aparece quando `mostrarFolhas` passa a `true` em `src/conteudo/geral.json`. As duas coisas fazem-se no painel.
- O bloqueio geral aos motores de pesquisa é `emTeste`, em `src/lib/site.js`. Passa a `false` no dia do lançamento.
- Onde está cada informação: contactos, nota do horário e tempo de resposta em `src/conteudo/geral.json`; perguntas frequentes em `src/conteudo/perguntas.json`; artigos em `src/conteudo/artigos/`, um ficheiro Markdown por artigo. O resto dos textos está nas páginas, em `src/pages/`.
- Painel de edição: o ficheiro `.pages.yml` descreve estes três conteúdos para o Pages CMS (https://pagescms.org). A Tânia edita-os num formulário e cada gravação é um commit no ramo `main`.
- Publicação automática: `.github/workflows/publicar.yml` constrói e publica o site a cada alteração no ramo `main`. `ferramentas/publicar.sh` fica como alternativa manual.
