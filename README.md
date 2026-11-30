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

1. Retirar o aviso de versão de teste e o `noindex` em `src/layouts/Base.astro`.
2. Confirmar todos os textos `pc` e preencher os dados em `src/lib/site.js`.
3. Ligar o formulário a um serviço de envio em `public/assets/site.js` (`enviarPedido`).
4. Fechar a política de privacidade, o número de registo na ERS e a ligação ao Livro de Reclamações.
5. Trocar o lugar reservado do retrato e a imagem do consultório por fotografias reais.

## Regras

- Não publicar testemunhos de clientes nem promessas de resultados.
- Não anunciar avaliação neuropsicológica.
- Não guardar aqui palavras-passe, chaves nem dados de clientes.
