// Textos do jogo "Como está a tua folha hoje?" (src/pages/folhas.astro) e das cartas para imprimir.
// Falam com a criança, por "tu". Cada folha tem uma frase que explica a emoção e uma coisa
// simples para experimentar. São apoios para conversar: não avaliam nem diagnosticam.
// A página só aparece no site quando a Tânia a ligar no painel ("mostrarFolhas" em src/conteudo/geral.json).
import geral from '../conteudo/geral.json';
export const folhasRevistas = geral.mostrarFolhas === true;

export const folhas = [
  {
    tipo: 'alegria',
    frase: 'A alegria aparece quando algo corre bem ou quando estamos com quem gostamos. Vale a pena reparar nela.',
    experimenta: 'Conta a alguém o que te deixou assim. A alegria cresce quando é partilhada.',
  },
  {
    tipo: 'calma',
    frase: 'A calma é quando o corpo está solto e a cabeça sossegada. Às vezes passa sem darmos por ela.',
    experimenta: 'Repara no que te ajudou a ficar assim: o sítio, a pessoa, o que estavas a fazer. Podes voltar a isso noutro dia.',
  },
  {
    tipo: 'carinho',
    frase: 'O carinho é o que sentimos por quem gostamos e por quem cuida de nós. Faz bem dar e faz bem receber.',
    experimenta: 'Mostra a alguém que gostas dessa pessoa: um abraço, um desenho, uma mensagem.',
  },
  {
    tipo: 'curiosidade',
    frase: 'A curiosidade é a vontade de saber mais. É ela que nos faz perguntar, experimentar e aprender.',
    experimenta: 'Escolhe uma pergunta que tenhas hoje e procura a resposta com alguém: num livro, numa conversa, numa experiência.',
  },
  {
    tipo: 'surpresa',
    frase: 'A surpresa aparece quando acontece algo de que não estávamos à espera. Pode ser boa, má ou só estranha.',
    experimenta: 'Respira uma vez devagar e pergunta-te: isto é bom, é mau ou ainda não sei? Podes precisar de um bocadinho para perceber.',
  },
  {
    tipo: 'duvida',
    frase: 'A dúvida aparece quando não sabemos o que escolher ou o que vai acontecer. Não saber faz parte de aprender.',
    experimenta: 'Faz a tua pergunta a alguém que te possa ajudar. Não tens de decidir tudo de uma vez.',
  },
  {
    tipo: 'vergonha',
    frase: 'A vergonha aparece quando achamos que os outros vão pensar mal de nós. Quase toda a gente a sente, mesmo quem não mostra.',
    experimenta: 'Lembra-te de uma coisa que sabes fazer bem. Se quiseres, conta o que aconteceu a alguém que não se vai rir.',
  },
  {
    tipo: 'cansaco',
    frase: 'O cansaço é o corpo e a cabeça a pedirem uma pausa. Quando estamos cansados, tudo parece mais difícil.',
    experimenta: 'Faz uma pausa: bebe água, estica o corpo e descansa os olhos longe dos ecrãs.',
  },
  {
    tipo: 'ansiedade',
    frase: 'A ansiedade é o corpo a avisar que algo parece importante ou difícil. O coração bate mais depressa e a barriga aperta.',
    experimenta: 'Põe uma mão na barriga e respira devagar cinco vezes. Depois conta a alguém de confiança o que te está a preocupar.',
  },
  {
    tipo: 'medo',
    frase: 'O medo serve para nos proteger. Às vezes aparece mesmo quando não há perigo, e isso também acontece às pessoas crescidas.',
    experimenta: 'Diz o medo em voz alta a um adulto de confiança. Um medo dito costuma ficar mais pequeno.',
  },
  {
    tipo: 'tristeza',
    frase: 'A tristeza aparece quando perdemos alguma coisa, quando algo corre mal ou quando sentimos a falta de alguém. Chorar pode ajudar.',
    experimenta: 'Fica perto de alguém de quem gostas e conta o que aconteceu. Se não te apetecer falar, um abraço também conta.',
  },
  {
    tipo: 'raiva',
    frase: 'A raiva aparece quando algo nos parece injusto ou quando não conseguimos o que queríamos. Sentir raiva não é mau: o que conta é o que fazemos com ela.',
    experimenta: 'Afasta-te um pouco, aperta as mãos com força e larga, três vezes. Quando o corpo acalmar, explica o que te zangou.',
  },
];

// Perguntas das cartas de conversa e das formas de jogar (materiais para imprimir).
export const perguntasDasCartas = [
  'Quando foi a última vez que me senti assim?',
  'Em que parte do corpo sinto isto?',
  'O que me ajuda quando me sinto assim?',
];

// Respiração guiada: segundos a inspirar, segundos a expirar e número de voltas (um minuto).
export const respiracao = { inspirar: 4, expirar: 6, voltas: 6 };
