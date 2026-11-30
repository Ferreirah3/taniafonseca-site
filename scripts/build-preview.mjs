// Junta as páginas de dist/ num único index.html com vistas trocadas pelo #,
// para ambientes de pré-visualização que só servem uma página.
// O site verdadeiro é o de dist/ (uma página por ficheiro).
//
// Uso: npm run build && npm run preview:bundle  →  preview/

import { cp, mkdir, readFile, rm, writeFile } from 'node:fs/promises';

const paginas = [
  ['inicio', 'index.html'],
  ['acompanhamento', 'acompanhamento.html'],
  ['sobre-mim', 'sobre-mim.html'],
  ['emdr', 'emdr.html'],
  ['perguntas-frequentes', 'perguntas-frequentes.html'],
  ['contactos', 'contactos.html'],
  ['politica-de-privacidade', 'politica-de-privacidade.html'],
];

const entre = (html, inicio, fim) => {
  const a = html.indexOf(inicio);
  const b = html.indexOf(fim, a + inicio.length);
  if (a < 0 || b < 0) throw new Error(`Não encontrei ${inicio} … ${fim}`);
  return html.slice(a + inicio.length, b);
};

const ABRE_MAIN = '<main id="conteudo">';
const FECHA_MAIN = '</main>';

const base = await readFile('dist/index.html', 'utf8');
const antes = base.slice(0, base.indexOf(ABRE_MAIN));
const depois = base.slice(base.indexOf(FECHA_MAIN) + FECHA_MAIN.length);

let vistas = '';
for (const [slug, ficheiro] of paginas) {
  const html = await readFile(`dist/${ficheiro}`, 'utf8');
  const titulo = entre(html, '<title>', '</title>');
  const corpo = entre(html, ABRE_MAIN, FECHA_MAIN);
  // cada âncora interna passa a ser única no documento: "pedido" → "contactos--pedido"
  const comIds = corpo.replace(/ id="([a-z0-9-]+)"/g, (tudo, id) =>
    id.startsWith('erro-') || /^(nome|email|telemovel|idade|mensagem|website|formulario-pedido|confirmacao-pedido|resumo-pedido|campo-idade|novo-pedido)$/.test(id)
      ? tudo
      : ` id="${slug}--${id}"`,
  );
  const comAncoras = comIds.replace(/href="#([a-z0-9-]+)"/g, `href="#${slug}--$1"`);
  vistas += `<div class="vista" data-vista="${slug}" data-titulo="${titulo.replace(/"/g, '&quot;')}" hidden>${comAncoras}</div>\n`;
}

const router = `
<script>
(function () {
  var vistas = Array.prototype.slice.call(document.querySelectorAll('.vista'));
  function mostrar() {
    var partes = location.hash.replace('#', '').split('--');
    var alvo = vistas.filter(function (v) { return v.dataset.vista === partes[0]; })[0];
    if (!alvo) {
      if (document.querySelector('.vista:not([hidden])')) return; // âncora fora das vistas
      alvo = vistas[0];
      partes = ['inicio'];
    }
    vistas.forEach(function (v) { v.hidden = v !== alvo; });
    document.title = alvo.dataset.titulo;
    document.body.dataset.pagina = alvo.dataset.vista;
    Array.prototype.forEach.call(document.querySelectorAll('.menu li a'), function (a) {
      if (a.getAttribute('href') === '#' + alvo.dataset.vista) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
    var ancora = partes[1] && document.getElementById(partes.join('--'));
    if (ancora) ancora.scrollIntoView();
    else window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', mostrar);
  mostrar();
})();
</script>`;

let saida = `${antes}${ABRE_MAIN}\n${vistas}${FECHA_MAIN}${depois}`.replace('</body>', `${router}\n</body>`);

// ligações entre páginas → vistas
saida = saida
  .replace(/href="\.\/#([a-z0-9-]+)"/g, 'href="#inicio--$1"')
  .replace(/href="\.\/"/g, 'href="#inicio"')
  .replace(/href="([a-z0-9-]+)\.html#([a-z0-9-]+)"/g, 'href="#$1--$2"')
  .replace(/href="([a-z0-9-]+)\.html"/g, 'href="#$1"')
  .replace(/ aria-current="page"/g, '');

await rm('preview', { recursive: true, force: true });
await mkdir('preview', { recursive: true });
await cp('dist/assets', 'preview/assets', { recursive: true });
await writeFile('preview/index.html', saida, 'utf8');
console.log(`preview/index.html: ${paginas.length} vistas, ${(saida.length / 1024).toFixed(0)} KB`);
