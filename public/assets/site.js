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

  // ---------- mapa da página de contactos ----------
  // O mapa só é pedido ao OpenStreetMap quando a pessoa carrega no botão.
  var mapa = document.getElementById('mapa');
  var botaoMapa = document.getElementById('mostrar-mapa');
  if (mapa && botaoMapa) {
    botaoMapa.addEventListener('click', function () {
      var moldura = document.createElement('iframe');
      moldura.src = mapa.getAttribute('data-src');
      moldura.title = 'Mapa com a localização do consultório';
      moldura.loading = 'lazy';
      moldura.referrerPolicy = 'no-referrer';
      mapa.insertBefore(moldura, mapa.firstChild);
      botaoMapa.hidden = true;
    });
  }

  // ---------- formulário de marcação ----------
  // O pedido é validado no browser. Se o formulário tiver o atributo data-envio
  // (definido em src/lib/site.js, envioFormulario), os dados seguem para esse
  // endereço, que os envia por email à Tânia. Sem esse atributo fica em modo
  // de teste: valida, mostra a confirmação e nada sai da página.
  var formulario = document.getElementById('formulario-pedido');
  if (!formulario) return;

  var confirmacao = document.getElementById('confirmacao-pedido');
  var resumo = document.getElementById('resumo-pedido');
  var campoIdade = document.getElementById('campo-idade');
  var erroEnvio = document.getElementById('erro-envio');
  var botaoEnviar = formulario.querySelector('button[type="submit"]');

  var rotulos = {
    proprio: 'Para mim',
    menor: 'Para o meu filho ou a minha filha',
    presencial: 'Presencial, em Aveiro',
    online: 'Online',
    indiferente: 'Sem preferência',
    manha: 'Manhã',
    tarde: 'Tarde',
    'fim-do-dia': 'Fim do dia',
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
    if (valor('para-quem') === 'menor') campos.push(['Idade', valor('idade')]);
    campos.push(['Modalidade', rotulos[valor('modalidade')]]);
    campos.push(['Disponibilidade', horarios]);
    campos.push(['Mensagem', valor('mensagem')]);
    return campos;
  }

  function mostrarConfirmacao(campos) {
    resumo.textContent = '';
    campos.forEach(function (campo) { linhaResumo(campo[0], campo[1]); });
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
      campoIdade.hidden = evento.target.value !== 'menor';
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
    erroEnvio.hidden = true;
    confirmacao.hidden = true;
    formulario.hidden = false;
    formulario.elements.nome.focus();
  });
})();
