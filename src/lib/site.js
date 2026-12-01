// Dados partilhados por todas as páginas.
// O que estiver a null ainda não foi confirmado pela Tânia e aparece no site
// assinalado como "por confirmar".
export const site = {
  nome: 'Tânia Fonseca',
  designacao: 'Psicóloga',
  cedula: '27788',
  local: 'Centro de Psicologia do Marquês',
  cidade: 'Aveiro',
  morada: null,
  telefone: null,
  email: null,
  registoErs: null,

  // Endereço público onde este build é servido, com barra no fim.
  // Domínio registado a 1 de dezembro de 2026 (PTServidor). O ficheiro public/CNAME
  // diz ao GitHub Pages para servir o site neste domínio.
  url: 'https://taniafonseca.pt/',

  // Endereço do serviço que recebe os pedidos do formulário e os envia por email
  // à Tânia (Formspark: 'https://submit-form.com/ID-DO-FORMULARIO').
  // Enquanto estiver a null, o formulário fica em modo de teste e não envia nada.
  envioFormulario: process.env.ENVIO_FORMULARIO || null,

  // Modo de teste: mostra o aviso no topo e pede aos motores de pesquisa para
  // não indexarem. Passar a false no dia da publicação.
  emTeste: true,
};

export const menu = [
  { slug: 'acompanhamento', rotulo: 'Acompanhamento' },
  { slug: 'sobre-mim', rotulo: 'Sobre mim' },
  { slug: 'emdr', rotulo: 'EMDR' },
  { slug: 'perguntas-frequentes', rotulo: 'Perguntas frequentes' },
  { slug: 'contactos', rotulo: 'Contactos' },
];

// Todas as páginas públicas, pela ordem em que entram no sitemap.
export const paginas = ['inicio', ...menu.map((item) => item.slug), 'politica-de-privacidade'];

// Ligação relativa para uma página ("inicio" é a página inicial).
export function ligacao(slug, ancora) {
  const base = slug === 'inicio' ? './' : `${slug}.html`;
  return ancora ? `${base}#${ancora}` : base;
}

// Endereço completo de uma página ou de um ficheiro, para motores de pesquisa
// e pré-visualizações de partilha.
export function absoluta(caminho = '') {
  return new URL(caminho, site.url).href;
}

export function enderecoDaPagina(slug) {
  return absoluta(slug === 'inicio' ? '' : `${slug}.html`);
}

export const marcar = ligacao('contactos', 'pedido');
