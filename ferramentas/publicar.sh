#!/bin/bash
# Publica o site em taniafonseca.pt a partir da raiz do repositório.
# Uso: ferramentas/publicar.sh "mensagem da publicação"
# O GitHub Pages serve o ramo gh-pages. Este script constrói o site, tira as páginas que só
# servem para trabalho (catálogo e folhas de imprimir) e envia o resultado para esse ramo.
set -e
MSG="${1:?indicar a mensagem da publicação}"
RAIZ="$(git rev-parse --show-toplevel)"; cd "$RAIZ"
npm run build
test "$(cat dist/CNAME)" = "taniafonseca.pt"
TMP="$(mktemp -d)"
git worktree add -f "$TMP" gh-pages 2>/dev/null || git worktree add -f "$TMP" origin/gh-pages
cd "$TMP"
git pull -q origin gh-pages || true
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .nojekyll -exec rm -rf {} +
cp -r "$RAIZ/dist/." .
rm -f catalogo-folhas.html imprimir-*.html
touch .nojekyll
git add -A
git commit -q -m "$MSG" || echo "sem alterações"
git push -q origin HEAD:gh-pages
cd "$RAIZ"; git worktree remove --force "$TMP"
echo "Publicado. Confirmar em https://taniafonseca.pt/ num browser."
