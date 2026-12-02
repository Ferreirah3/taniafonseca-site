(function () {
  'use strict';

  // ---------- menu em ecrãs pequenos ----------
  var topo = document.querySelector('.topo');
  var botaoMenu = document.querySelector('.menu-botao');

  function fecharMenu() {
    if (!topo || !botaoMenu) return;
    topo.removeAttribute('data-aberto');
    botaoMenu.setAttribute('aria-expanded', 'false');
  }

  if (topo && botaoMenu) {
    botaoMenu.addEventListener('click', function () {
      var aberto = topo.toggleAttribute('data-aberto');
      botaoMenu.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
    topo.addEventListener('click', function (evento) {
      if (evento.target.closest('.menu a')) fecharMenu();
    });
    document.addEventListener('keydown', function (evento) {
      if (evento.key === 'Escape') fecharMenu();
    });
  }

  // ---------- neve de inverno ----------
  // Só na página inicial, de 1 de dezembro a 6 de janeiro, e só para quem não
  // pediu ao sistema para reduzir animações. O botão "Parar a neve" desliga-a.
  var hero = document.querySelector('body[data-pagina="inicio"] .hero');
  var hoje = new Date();
  var epocaDeNeve = hoje.getMonth() === 11 || (hoje.getMonth() === 0 && hoje.getDate() <= 6);
  var semMovimento = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (hero && epocaDeNeve && !semMovimento) {
    var neveParada = false;
    try { neveParada = sessionStorage.getItem('neve') === 'parada'; } catch (erro) { /* sem armazenamento */ }

    var neve = document.createElement('div');
    neve.className = 'neve';
    neve.setAttribute('aria-hidden', 'true');
    for (var i = 0; i < 28; i += 1) {
      var floco = document.createElement('span');
      var tamanho = 9 + Math.random() * 15;
      floco.style.left = (Math.random() * 100) + '%';
      floco.style.width = tamanho + 'px';
      floco.style.height = tamanho + 'px';
      floco.style.opacity = (0.22 + Math.random() * 0.4).toFixed(2);
      floco.style.setProperty('--queda', (9 + Math.random() * 9).toFixed(1) + 's');
      floco.style.setProperty('--balanco', (3 + Math.random() * 4).toFixed(1) + 's');
      floco.style.setProperty('--giro', (6 + Math.random() * 10).toFixed(1) + 's');
      floco.style.setProperty('--atraso', (-Math.random() * 18).toFixed(1) + 's');
      floco.style.setProperty('--desvio', (10 + Math.random() * 26).toFixed(0) + 'px');
      neve.appendChild(floco);
    }

    var botaoNeve = document.createElement('button');
    botaoNeve.type = 'button';
    botaoNeve.className = 'neve-botao';
    var atualizarNeve = function () {
      neve.hidden = neveParada;
      botaoNeve.textContent = neveParada ? 'Mostrar a neve' : 'Parar a neve';
    };
    botaoNeve.addEventListener('click', function () {
      neveParada = !neveParada;
      try { sessionStorage.setItem('neve', neveParada ? 'parada' : 'ligada'); } catch (erro) { /* sem armazenamento */ }
      atualizarNeve();
    });
    hero.appendChild(neve);
    hero.appendChild(botaoNeve);
    atualizarNeve();

    // Um clique numa zona livre do topo faz cair uns flocos a partir desse ponto.
    hero.addEventListener('click', function (evento) {
      if (neveParada || evento.target.closest('a, button')) return;
      var caixa = hero.getBoundingClientRect();
      for (var n = 0; n < 10; n += 1) {
        var extra = document.createElement('span');
        var angulo = Math.random() * Math.PI * 2;
        var forca = 30 + Math.random() * 70;
        extra.className = 'neve-clique';
        extra.style.left = (evento.clientX - caixa.left - 8) + 'px';
        extra.style.top = (evento.clientY - caixa.top - 8) + 'px';
        extra.style.setProperty('--dx', (Math.cos(angulo) * forca).toFixed(0) + 'px');
        extra.style.setProperty('--dy', (Math.sin(angulo) * forca * 0.6 + 90).toFixed(0) + 'px');
        extra.style.animationDelay = (n * 40) + 'ms';
        extra.addEventListener('animationend', function (fim) { fim.target.remove(); });
        neve.appendChild(extra);
      }
    });
  }

  // ---------- símbolo do cabeçalho: abana e deixa cair folhas ----------
  var simbolo = document.querySelector('header.topo a img');
  if (simbolo && !semMovimento) {
    var ultimaQueda = 0;
    simbolo.parentElement.addEventListener('mouseenter', function () {
      var agora = Date.now();
      if (agora - ultimaQueda < 900) return;
      ultimaQueda = agora;
      simbolo.classList.remove('a-abanar');
      void simbolo.offsetWidth;
      simbolo.classList.add('a-abanar');
      var caixaSimbolo = simbolo.getBoundingClientRect();
      for (var f = 0; f < 5; f += 1) {
        var folha = document.createElement('span');
        folha.className = 'folha-cai';
        folha.setAttribute('aria-hidden', 'true');
        folha.style.left = (caixaSimbolo.left + caixaSimbolo.width * (0.35 + Math.random() * 0.6)) + 'px';
        folha.style.top = (caixaSimbolo.top + caixaSimbolo.height * (0.1 + Math.random() * 0.3)) + 'px';
        folha.style.setProperty('--dx', (Math.random() * 50 - 15).toFixed(0) + 'px');
        folha.style.setProperty('--giro', (120 + Math.random() * 240).toFixed(0) + 'deg');
        folha.style.animationDelay = (f * 90) + 'ms';
        folha.addEventListener('animationend', function (fim) { fim.target.remove(); });
        document.body.appendChild(folha);
      }
    });
  }

  // ---------- folhas das emoções: escolher uma folha ----------
  // Mostra a ficha da folha escolhida. Nada é guardado nem enviado: a escolha
  // vive só nesta página e desaparece quando ela é fechada.
  var jogo = document.querySelector('.folhas-jogo');
  if (jogo) {
    var botoesFolha = Array.prototype.slice.call(jogo.querySelectorAll('.folha-botao'));
    var fichas = Array.prototype.slice.call(jogo.querySelectorAll('.folha-ficha'));
    var dica = jogo.querySelector('.folhas-dica');

    var escolherFolha = function (tipo, focar) {
      var ativa = null;
      fichas.forEach(function (ficha) {
        var eEsta = ficha.id === 'folha-' + tipo;
        if (eEsta) { ficha.setAttribute('data-ativa', ''); ativa = ficha; } else { ficha.removeAttribute('data-ativa'); }
      });
      botoesFolha.forEach(function (botao) {
        if (ativa && botao.getAttribute('data-folha') === tipo) botao.setAttribute('aria-current', 'true');
        else botao.removeAttribute('aria-current');
      });
      if (dica) dica.hidden = !!ativa;
      if (ativa && focar) {
        ativa.querySelector('h2').focus({ preventScroll: true });
        ativa.scrollIntoView({ behavior: semMovimento ? 'auto' : 'smooth', block: 'nearest' });
      }
    };

    jogo.addEventListener('click', function (evento) {
      var botao = evento.target.closest('.folha-botao');
      if (!botao) return;
      evento.preventDefault();
      escolherFolha(botao.getAttribute('data-folha'), true);
    });

    if (window.location.hash.indexOf('#folha-') === 0) escolherFolha(window.location.hash.slice(7), false);
  }

  // ---------- folhas das emoções: respiração guiada ----------
  // A folha enche enquanto se inspira e esvazia enquanto se expira. Os tempos e
  // o número de voltas vêm da página (src/lib/folhas.js).
  var palco = document.querySelector('.respirar-palco');
  if (palco) {
    var folhaAr = palco.querySelector('.respirar-folha');
    var passo = palco.querySelector('.respirar-passo');
    var conta = palco.querySelector('.respirar-conta');
    var botaoRespirar = palco.querySelector('.respirar-botao');
    var tempoInspirar = Number(palco.getAttribute('data-inspirar'));
    var tempoExpirar = Number(palco.getAttribute('data-expirar'));
    var voltas = Number(palco.getAttribute('data-voltas'));
    var relogio = null;
    var volta = 0;
    var fase = '';
    var resta = 0;

    var mostrarConta = function () {
      conta.textContent = resta + ' s, volta ' + volta + ' de ' + voltas;
    };

    var mudarFase = function (nova) {
      fase = nova;
      resta = nova === 'inspirar' ? tempoInspirar : tempoExpirar;
      folhaAr.style.setProperty('--tempo', resta + 's');
      folhaAr.style.setProperty('--ar', nova === 'inspirar' ? '1.16' : '0.82');
      passo.textContent = nova === 'inspirar' ? 'Inspira pelo nariz' : 'Deita o ar fora devagar';
      mostrarConta();
    };

    var pararRespiracao = function (completa) {
      window.clearInterval(relogio);
      relogio = null;
      palco.removeAttribute('data-a-respirar');
      folhaAr.style.setProperty('--tempo', '0.8s');
      folhaAr.style.setProperty('--ar', '0.82');
      conta.textContent = '';
      passo.textContent = completa ? 'Feito. Repara como está o teu corpo agora.' : 'Quando quiseres, começa outra vez.';
      botaoRespirar.textContent = completa ? 'Respirar outra vez' : 'Começar';
    };

    var tique = function () {
      resta -= 1;
      if (resta > 0) { mostrarConta(); return; }
      if (fase === 'inspirar') { mudarFase('expirar'); return; }
      if (volta < voltas) { volta += 1; mudarFase('inspirar'); return; }
      pararRespiracao(true);
    };

    botaoRespirar.addEventListener('click', function () {
      if (relogio) { pararRespiracao(false); return; }
      volta = 1;
      palco.setAttribute('data-a-respirar', '');
      botaoRespirar.textContent = 'Parar';
      mudarFase('inspirar');
      relogio = window.setInterval(tique, 1000);
    });

    document.addEventListener('visibilitychange', function () {
      if (document.hidden && relogio) pararRespiracao(false);
    });
  }

  // ---------- mapa da página de contactos ----------
  // O mapa só é pedido ao OpenStreetMap quando a pessoa carrega no botão.
  // O mapa interativo do OpenStreetMap precisa de WebGL. Num navegador sem WebGL
  // (aceleração gráfica desligada, por exemplo) aparecia uma mensagem de erro no
  // lugar do mapa. Nesse caso monta-se um mapa fixo com imagens do OpenStreetMap.
  var mapa = document.getElementById('mapa');
  var botaoMapa = document.getElementById('mostrar-mapa');

  function temWebGL() {
    try {
      var tela = document.createElement('canvas');
      return !!(tela.getContext('webgl2') || tela.getContext('webgl'));
    } catch (erro) {
      return false;
    }
  }

  function mapaFixo(lat, lon) {
    var zoom = 16;
    var lado = 256;
    var colunas = 5;
    var linhas = 3;
    var n = Math.pow(2, zoom);
    var rad = (lat * Math.PI) / 180;
    var x = ((lon + 180) / 360) * n;
    var y = ((1 - Math.log(Math.tan(rad) + 1 / Math.cos(rad)) / Math.PI) / 2) * n;
    var x0 = Math.floor(x) - (colunas - 1) / 2;
    var y0 = Math.floor(y) - (linhas - 1) / 2;

    var fixo = document.createElement('div');
    fixo.className = 'mapa-fixo';
    fixo.setAttribute('role', 'img');
    fixo.setAttribute('aria-label', 'Mapa com a localização do consultório');

    // A grelha é deslocada para o ponto do consultório ficar ao centro da caixa.
    var grelha = document.createElement('div');
    grelha.className = 'mapa-fixo-grelha';
    grelha.style.width = colunas * lado + 'px';
    grelha.style.marginLeft = -Math.round((x - x0) * lado) + 'px';
    grelha.style.marginTop = -Math.round((y - y0) * lado) + 'px';
    for (var l = 0; l < linhas; l++) {
      for (var c = 0; c < colunas; c++) {
        var imagem = document.createElement('img');
        imagem.alt = '';
        imagem.width = lado;
        imagem.height = lado;
        // Se uma imagem falhar, sai o mapa todo e fica a ligação para o Google Maps.
        imagem.onerror = function () {
          if (fixo.parentNode) fixo.parentNode.removeChild(fixo);
        };
        imagem.src = 'https://tile.openstreetmap.org/' + zoom + '/' + (x0 + c) + '/' + (y0 + l) + '.png';
        grelha.appendChild(imagem);
      }
    }
    fixo.appendChild(grelha);

    var pino = document.createElement('span');
    pino.className = 'mapa-fixo-pino';
    fixo.appendChild(pino);

    var credito = document.createElement('a');
    credito.className = 'mapa-fixo-credito';
    credito.href = 'https://www.openstreetmap.org/copyright';
    credito.target = '_blank';
    credito.rel = 'noopener';
    credito.textContent = '© OpenStreetMap';
    fixo.appendChild(credito);
    return fixo;
  }

  if (mapa && botaoMapa) {
    botaoMapa.addEventListener('click', function () {
      var lat = parseFloat(mapa.getAttribute('data-lat'));
      var lon = parseFloat(mapa.getAttribute('data-lon'));
      if (temWebGL() || isNaN(lat) || isNaN(lon)) {
        var moldura = document.createElement('iframe');
        moldura.src = mapa.getAttribute('data-src');
        moldura.title = 'Mapa com a localização do consultório';
        moldura.loading = 'lazy';
        moldura.referrerPolicy = 'no-referrer';
        mapa.insertBefore(moldura, mapa.firstChild);
      } else {
        mapa.insertBefore(mapaFixo(lat, lon), mapa.firstChild);
      }
      botaoMapa.hidden = true;
    });
  }

  // ---------- formulário de marcação ----------
  // O pedido é validado no browser. Se o formulário tiver o atributo data-envio
  // (definido em src/lib/site.js, envioFormulario), os dados seguem para esse
  // endereço, que os envia por email à Tânia. Sem esse atributo, a pessoa escolhe
  // enviar o pedido por WhatsApp ou por email, a partir das suas aplicações.
  var formulario = document.getElementById('formulario-pedido');
  if (!formulario) return;

  var confirmacao = document.getElementById('confirmacao-pedido');
  var resumo = document.getElementById('resumo-pedido');
  var campoIdade = document.getElementById('campo-idade');
  var erroEnvio = document.getElementById('erro-envio');
  var botaoEnviar = formulario.querySelector('button[type="submit"]');

  var rotulos = {
    proprio: 'Para mim',
    menor: 'Para um menor de 18 anos',
    'dias-uteis': 'Dias úteis, ao fim do dia',
    sabado: 'Sábado à tarde',
    presencial: 'Presencial, em Aveiro',
    online: 'Online',
    indiferente: 'Sem preferência',
  };

  function valor(nome) {
    var campo = formulario.elements[nome];
    return campo && typeof campo.value === 'string' ? campo.value.trim() : '';
  }

  function marcarErro(idErro, campos, comErro) {
    var mensagem = document.getElementById(idErro);
    if (mensagem) mensagem.hidden = !comErro;
    campos.forEach(function (campo) {
      if (comErro) {
        campo.setAttribute('aria-invalid', 'true');
        campo.setAttribute('aria-describedby', idErro);
      } else {
        campo.removeAttribute('aria-invalid');
        campo.removeAttribute('aria-describedby');
      }
    });
  }

  function validar() {
    var primeiro = null;
    var nome = formulario.elements.nome;
    var email = formulario.elements.email;
    var paraQuem = Array.prototype.slice.call(formulario.querySelectorAll('[name="para-quem"]'));
    var consentimento = formulario.elements.consentimento;

    var semNome = nome.value.trim() === '';
    marcarErro('erro-nome', [nome], semNome);
    if (semNome) primeiro = primeiro || nome;

    var emailMau = email.value.trim() === '' || !email.checkValidity();
    marcarErro('erro-email', [email], emailMau);
    if (emailMau) primeiro = primeiro || email;

    var semParaQuem = !paraQuem.some(function (r) { return r.checked; });
    marcarErro('erro-para-quem', paraQuem, semParaQuem);
    if (semParaQuem) primeiro = primeiro || paraQuem[0];

    var relacao = formulario.elements.relacao;
    var semRelacao = valor('para-quem') === 'menor' && relacao.value === '';
    marcarErro('erro-relacao', [relacao], semRelacao);
    if (semRelacao) primeiro = primeiro || relacao;

    // Quem pede para si tem de ser maior de idade; para menores, pedem os pais.
    var idade = formulario.elements.idade;
    var menorPorSi = valor('para-quem') === 'proprio' && idade.value !== '' && Number(idade.value) < 18;
    marcarErro('erro-idade', [idade], menorPorSi);
    if (menorPorSi) primeiro = primeiro || idade;

    var semConsentimento = !consentimento.checked;
    marcarErro('erro-consentimento', [consentimento], semConsentimento);
    if (semConsentimento) primeiro = primeiro || consentimento;

    if (primeiro) primeiro.focus();
    return !primeiro;
  }

  function linhaResumo(termo, descricao) {
    if (!descricao) return;
    var linha = document.createElement('div');
    var dt = document.createElement('dt');
    var dd = document.createElement('dd');
    dt.textContent = termo;
    dd.textContent = descricao;
    linha.appendChild(dt);
    linha.appendChild(dd);
    resumo.appendChild(linha);
  }

  function camposDoPedido() {
    var horarios = Array.prototype.slice
      .call(formulario.querySelectorAll('[name="horario"]:checked'))
      .map(function (c) { return rotulos[c.value]; })
      .join(', ');

    var campos = [
      ['Nome', valor('nome')],
      ['Email', valor('email')],
      ['Telemóvel', valor('telemovel')],
      ['A consulta é', rotulos[valor('para-quem')]],
    ];
    if (valor('para-quem') === 'menor') campos.push(['Relação com o menor', valor('relacao')]);
    campos.push(['Idade', valor('idade')]);
    campos.push(['Modalidade', rotulos[valor('modalidade')]]);
    campos.push(['Disponibilidade', horarios]);
    campos.push(['Mensagem', valor('mensagem')]);
    return campos;
  }

  function mostrarConfirmacao(campos) {
    resumo.textContent = '';
    campos.forEach(function (campo) { linhaResumo(campo[0], campo[1]); });
    // Sem serviço de envio, é a própria pessoa que envia o pedido, por WhatsApp ou
    // por email: as ligações levam a mensagem já escrita com o que preencheu.
    var porEmail = document.getElementById('enviar-email');
    var porWhatsApp = document.getElementById('enviar-whatsapp');
    if (porEmail) {
      var assunto = 'Pedido de consulta pelo site';
      var texto = assunto + '\n\n' + campos
        .filter(function (campo) { return campo[1]; })
        .map(function (campo) { return campo[0] + ': ' + campo[1]; })
        .join('\n');
      porEmail.href = 'mailto:' + formulario.getAttribute('data-email') +
        '?subject=' + encodeURIComponent(assunto) + '&body=' + encodeURIComponent(texto);
      if (porWhatsApp) {
        porWhatsApp.href = 'https://wa.me/' + formulario.getAttribute('data-whatsapp') + '?text=' + encodeURIComponent(texto);
      }
    }
    formulario.hidden = true;
    confirmacao.hidden = false;
    confirmacao.focus();
  }

  function enviarPedido() {
    var campos = camposDoPedido();
    var destino = formulario.getAttribute('data-envio');
    if (!destino) { mostrarConfirmacao(campos); return; } // modo de teste

    // O assunto e o endereço de resposta fazem com que a Tânia possa
    // responder diretamente a quem fez o pedido.
    var corpo = {
      _email: {
        subject: 'Pedido de consulta pelo site',
        from: valor('nome'),
        replyto: valor('email'),
      },
    };
    campos.forEach(function (campo) { if (campo[1]) corpo[campo[0]] = campo[1]; });

    var textoBotao = botaoEnviar.textContent;
    botaoEnviar.disabled = true;
    botaoEnviar.textContent = 'A enviar o pedido';
    erroEnvio.hidden = true;

    fetch(destino, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(corpo),
    })
      .then(function (resposta) {
        if (!resposta.ok) throw new Error('Resposta ' + resposta.status);
        mostrarConfirmacao(campos);
      })
      .catch(function () {
        erroEnvio.hidden = false;
        erroEnvio.focus();
      })
      .then(function () {
        botaoEnviar.disabled = false;
        botaoEnviar.textContent = textoBotao;
      });
  }

  formulario.addEventListener('change', function (evento) {
    if (evento.target.name === 'para-quem') {
      // A idade é pedida nos dois casos; muda a pergunta e os limites.
      var paraMenor = evento.target.value === 'menor';
      campoIdade.hidden = false;
      document.getElementById('campo-relacao').hidden = !paraMenor;
      if (!paraMenor) formulario.elements.relacao.value = '';
      document.getElementById('rotulo-idade').textContent = paraMenor ? 'Idade da criança ou do adolescente' : 'A sua idade';
      document.getElementById('dica-idade').hidden = !paraMenor;
      formulario.elements.idade.max = paraMenor ? '17' : '120';
      marcarErro('erro-idade', [formulario.elements.idade], false);
    }
  });

  formulario.addEventListener('submit', function (evento) {
    evento.preventDefault();
    if (valor('website') !== '') return; // campo-armadilha preenchido: é um robô
    if (validar()) enviarPedido();
  });

  document.getElementById('novo-pedido').addEventListener('click', function () {
    formulario.reset();
    campoIdade.hidden = true;
    document.getElementById('campo-relacao').hidden = true;
    erroEnvio.hidden = true;
    confirmacao.hidden = true;
    formulario.hidden = false;
    formulario.elements.nome.focus();
  });
})();
