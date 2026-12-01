// Artigos do site.
// Todos os textos são rascunhos até a Tânia os rever e assinar: enquanto
// "revisto" estiver a false, a página mostra o aviso de rascunho.
// "emocao" escolhe a figura animada do artigo: ansiedade, tristeza ou calma.
// Cada bloco é um parágrafo (p), um subtítulo (h) ou uma lista (lista).
export const artigos = [
  {
    slug: 'ansiedade-nas-criancas',
    titulo: 'Ansiedade nas crianças: quando procurar ajuda',
    resumo: 'Ter medo faz parte de crescer. Os sinais que mostram que a preocupação está a ocupar demasiado espaço, e o que pode fazer em casa.',
    emocao: 'ansiedade',
    revisto: false,
    blocos: [
      { p: 'Ter medo e preocupar-se faz parte de crescer. O escuro, uma escola nova ou a separação dos pais ao início do dia assustam muitas crianças, e na maior parte das vezes esses medos passam com o tempo e com o apoio de quem cuida delas.' },
      { p: 'A pergunta útil não é se a criança tem medos, mas se esses medos estão a ocupar demasiado espaço na vida dela.' },
      { h: 'Sinais a que vale a pena estar atento' },
      { lista: [
        'Dores de barriga ou de cabeça frequentes, sobretudo antes da escola, depois de o médico ter afastado outras causas.',
        'Recusa em ir à escola, a festas ou a atividades de que antes gostava.',
        'Dificuldade em adormecer ou em dormir sozinha.',
        'Preocupações que voltam sempre, mesmo depois de ser tranquilizada.',
        'Mais choro, irritação ou birras do que é habitual.',
      ] },
      { h: 'O que pode fazer em casa' },
      { lista: [
        'Ouvir sem desvalorizar. "Não é nada" costuma fechar a conversa; "conta-me o que te preocupa" abre-a.',
        'Manter rotinas previsíveis, sobretudo ao deitar.',
        'Ajudar a enfrentar o que assusta em passos pequenos, em vez de evitar tudo ou de forçar.',
        'Mostrar como lida com as suas próprias preocupações.',
      ] },
      { h: 'Quando procurar ajuda' },
      { p: 'Vale a pena falar com um psicólogo quando a preocupação dura há várias semanas, interfere com a escola, o sono ou as amizades, ou quando a família sente que já não sabe como ajudar. Pedir ajuda cedo não significa que haja um problema grave: significa não esperar que o mal-estar cresça.' },
    ],
  },
  {
    slug: 'adolescente-fechou-se',
    titulo: 'O meu filho adolescente fechou‑se: o que posso fazer?',
    resumo: 'Mais tempo no quarto e menos conversa fazem parte da adolescência. Como distinguir a privacidade normal de uma mudança que merece atenção.',
    emocao: 'tristeza',
    revisto: false,
    blocos: [
      { p: 'A adolescência traz uma necessidade nova de privacidade. Passar mais tempo no quarto, contar menos e preferir os amigos aos pais é, muitas vezes, parte de crescer.' },
      { p: 'O que merece atenção é uma mudança marcada em relação ao que era habitual.' },
      { h: 'Mudanças que merecem atenção' },
      { lista: [
        'Afastar-se também dos amigos, e não só da família.',
        'Queda nas notas ou faltas à escola.',
        'Alterações no sono ou no apetite.',
        'Perda de interesse por coisas de que gostava.',
        'Irritação ou tristeza que se prolongam por semanas.',
      ] },
      { h: 'Como se aproximar' },
      { lista: [
        'Criar momentos sem interrogatório: uma viagem de carro ou uma refeição a dois ajudam mais do que "temos de falar".',
        'Ouvir mais do que aconselhar.',
        'Manter rotinas e limites, mesmo quando há resistência.',
        'Dizer com clareza que está disponível, sem exigir resposta imediata.',
      ] },
      { h: 'Quando procurar ajuda' },
      { p: 'Se as mudanças se mantêm, se o seu filho pede ajuda ou se os pais se sentem sem saída, uma consulta pode ajudar a perceber o que se passa. Com adolescentes, a primeira conversa combina-se de forma a que ele ou ela se sinta parte da decisão.' },
      { p: 'Se estiver preocupado com a segurança do seu filho, não espere pela consulta: ligue SNS 24 (808 24 24 24) ou, em caso de emergência, 112.' },
    ],
  },
  {
    slug: 'primeira-consulta-de-psicologia',
    titulo: 'Primeira consulta de psicologia: o que esperar',
    resumo: 'Não é preciso trazer nada preparado. Como decorre a primeira conversa, o que é confidencial e como se decide o que vem a seguir.',
    emocao: 'calma',
    revisto: false,
    blocos: [
      { p: 'É comum chegar à primeira consulta com dúvidas: o que vou dizer, por onde começo, e se não souber explicar. Não é preciso trazer nada preparado.' },
      { h: 'Como decorre' },
      { lista: [
        'Começamos por conversar sobre o que o traz e há quanto tempo.',
        'Faço algumas perguntas para perceber o contexto: família, trabalho ou escola, saúde e sono.',
        'Pode perguntar o que quiser sobre a forma como trabalho.',
        'Não tem de contar tudo no primeiro dia. Cada pessoa tem o seu ritmo.',
      ] },
      { h: 'Confidencialidade' },
      { p: 'O que se conversa em consulta é confidencial. Os limites legais dessa confidencialidade são explicados logo na primeira consulta.' },
      { h: 'No fim da consulta' },
      { p: 'Conversamos sobre o que faz sentido a seguir: continuar ou não, com que regularidade e com que objetivos. A decisão é sua.' },
      { h: 'Se a consulta é para uma criança' },
      { p: 'A primeira conversa é, em regra, com os pais ou com quem cuida da criança, para perceber a preocupação e combinar os passos seguintes.' },
    ],
  },
];

export const enderecoDoArtigo = (artigo) => `artigo-${artigo.slug}`;
