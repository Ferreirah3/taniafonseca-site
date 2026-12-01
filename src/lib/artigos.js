// Os artigos estão em src/conteudo/artigos, um ficheiro Markdown por artigo, e são editados
// pela Tânia no painel (ver .pages.yml). O cabeçalho de cada ficheiro tem o título, o resumo,
// a folha (emoção), a data e "revisto": só os artigos com revisto: true aparecem nas listas
// e no sitemap; os outros abrem apenas pelo endereço direto.
const ficheiros = import.meta.glob('../conteudo/artigos/*.md', { eager: true });

// O endereço vem do nome do ficheiro, sem data à frente, sem acentos e em minúsculas.
const endereco = (caminho) => caminho.split('/').pop().replace(/\.md$/, '')
  .replace(/^\d{4}-\d{2}-\d{2}-/, '')
  .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
  .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');

const comoData = (valor) => (valor instanceof Date ? valor.toISOString().slice(0, 10) : String(valor ?? ''));

export const artigos = Object.entries(ficheiros)
  .map(([caminho, modulo]) => {
    const f = modulo.frontmatter ?? {};
    return {
      slug: endereco(caminho),
      titulo: f.titulo ?? '',
      resumo: f.resumo ?? '',
      emocao: f.emocao ?? 'calma',
      revisto: f.revisto === true,
      data: comoData(f.data),
      ordem: Number(f.ordem ?? 0),
      fontes: Array.isArray(f.fontes) && f.fontes.length ? f.fontes : null,
      Content: modulo.Content,
    };
  })
  // mais recentes primeiro; com a mesma data, pela ordem indicada
  .sort((a, b) => b.data.localeCompare(a.data) || a.ordem - b.ordem || a.titulo.localeCompare(b.titulo));

export const enderecoDoArtigo = (artigo) => `artigo-${artigo.slug}`;
