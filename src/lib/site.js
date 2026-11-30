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
};

export const menu = [
  { slug: 'acompanhamento', rotulo: 'Acompanhamento' },
  { slug: 'sobre-mim', rotulo: 'Sobre mim' },
  { slug: 'emdr', rotulo: 'EMDR' },
  { slug: 'perguntas-frequentes', rotulo: 'Perguntas frequentes' },
  { slug: 'contactos', rotulo: 'Contactos' },
];

// Ligação relativa para uma página ("inicio" é a página inicial).
export function ligacao(slug, ancora) {
  const base = slug === 'inicio' ? './' : `${slug}.html`;
  return ancora ? `${base}#${ancora}` : base;
}

export const marcar = ligacao('contactos', 'pedido');
