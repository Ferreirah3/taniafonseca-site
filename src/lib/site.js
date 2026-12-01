// Dados partilhados por todas as páginas.
// O que estiver a null ainda não foi confirmado pela Tânia e aparece no site
// assinalado como "por confirmar".
import { artigos, enderecoDoArtigo } from './artigos.js';
// Contactos e outros dados que a Tânia edita no painel (ver .pages.yml).
import geral from '../conteudo/geral.json';
import { folhasRevistas } from './folhas.js';

export const site = {
  nome: 'Tânia Fonseca',
  designacao: 'Psicóloga',
  cedula: '27788',
  local: 'Centro de Psicologia do Marquês',
  cidade: 'Aveiro',
  // Morada e registo confirmados no registo público da ERS a 1 de dezembro de 2026.
  morada: 'Rua dos Combatentes da Grande Guerra, 127',
  codigoPostal: '3810-087',
  // Telemóvel profissional, indicado pela Tânia no formulário a 1 de dezembro de 2026 (pergunta A1).
  telefone: geral.telefone || null,
  telefonePorConfirmar: null,
  // Número para o botão de WhatsApp, só com algarismos e indicativo (ex.: '351912345678').
  // A null, o botão não aparece.
  whatsapp: geral.whatsapp || null,
  // Email profissional da Tânia, confirmado a 1 de dezembro de 2026.
  email: geral.email,
  // Dois registos na ERS, indicados pela Tânia: consultas presenciais e consultas online.
  registoErs: '174966',
  registoErsOnline: '174967',
  // A Tânia não quer expor o horário (pergunta A6): há só esta nota, numa página, e as opções do formulário.
  notaHorario: geral.notaHorario || null,
  // Tempo de resposta a um pedido (pergunta B6).
  resposta: geral.resposta,
  // Localização do centro, para o mapa da página de contactos.
  mapa: { lat: 40.63879, lon: -8.65196, idGoogle: 'ChIJ7Xe1XxqZIw0RN6f7OzxuBTo' },

  // Endereço público onde este build é servido, com barra no fim.
  // Domínio registado a 1 de dezembro de 2026 (PTServidor). O ficheiro public/CNAME
  // diz ao GitHub Pages para servir o site neste domínio.
  // SITE_URL só é usado para gerar a versão de teste no endereço do GitHub.
  url: process.env.SITE_URL || 'https://taniafonseca.pt/',

  // Endereço do serviço que recebe os pedidos do formulário e os envia por email
  // à Tânia (Formspark: 'https://submit-form.com/ID-DO-FORMULARIO').
  // Enquanto estiver a null, o formulário fica em modo de teste e não envia nada.
  envioFormulario: process.env.ENVIO_FORMULARIO || null,

  // Modo de revisão: mostra a faixa "Versão de teste" no topo e realça os textos por confirmar.
  // Desligado a 1 de dezembro de 2026, a pedido do Henrique. O bloqueio aos motores de pesquisa
  // é independente e continua em "emTeste".
  mostrarRevisao: false,

  // Bloqueio geral aos motores de pesquisa. Desligado a 1 de dezembro de 2026, às 12h07,
  // por ordem do Henrique: o site está lançado. O que a Tânia ainda não aprovou continua
  // fora do sitemap e sem indexação (ver "paginas", mais abaixo).
  emTeste: false,
};

export const menu = [
  { slug: 'acompanhamento', rotulo: 'Acompanhamento' },
  { slug: 'sobre-mim', rotulo: 'Sobre mim' },
  { slug: 'emdr', rotulo: 'EMDR' },
  { slug: 'artigos', rotulo: 'Artigos' },
  { slug: 'perguntas-frequentes', rotulo: 'Perguntas frequentes' },
  { slug: 'contactos', rotulo: 'Contactos' },
];

// Todas as páginas públicas, pela ordem em que entram no sitemap.
// Lançamento em modo A (decisão do Henrique, 1 de dezembro de 2026): o que a Tânia ainda não aprovou
// fica fora do menu, das listas e do sitemap, e não é indexado. Continua a abrir pelo endereço direto,
// para ela poder rever. Entra no site quando "revisto" (artigos.js) ou "folhasRevistas" (folhas.js) passar a true.
export const paginas = [
  'inicio',
  ...menu.map((item) => item.slug),
  ...artigos.filter((artigo) => artigo.revisto).map(enderecoDoArtigo),
  ...(folhasRevistas ? ['folhas'] : []),
  'linhas-de-apoio',
  'politica-de-privacidade',
];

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
