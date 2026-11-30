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

  // ---------- formulário de marcação (modo de teste) ----------
  // Nesta versão o pedido é validado no browser e não sai da página.
  // Para ligar o envio real: enviar os dados para o serviço escolhido
  // dentro de enviarPedido() e só então mostrar a confirmação.
  var formulario = document.getElementById('formulario-pedido');
  if (!formulario) return;

  var confirmacao = document.getElementById('confirmacao-pedido');
  var resumo = document.getElementById('resumo-pedido');
  var campoIdade = document.getElementById('campo-idade');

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

  function enviarPedido() {
    var horarios = Array.prototype.slice
      .call(formulario.querySelectorAll('[name="horario"]:checked'))
      .map(function (c) { return rotulos[c.value]; })
      .join(', ');

    resumo.textContent = '';
    linhaResumo('Nome', valor('nome'));
    linhaResumo('Email', valor('email'));
    linhaResumo('Telemóvel', valor('telemovel'));
    linhaResumo('A consulta é', rotulos[valor('para-quem')]);
    if (valor('para-quem') === 'menor') linhaResumo('Idade', valor('idade'));
    linhaResumo('Modalidade', rotulos[valor('modalidade')]);
    linhaResumo('Disponibilidade', horarios);
    linhaResumo('Mensagem', valor('mensagem'));

    formulario.hidden = true;
    confirmacao.hidden = false;
    confirmacao.focus();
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
    confirmacao.hidden = true;
    formulario.hidden = false;
    formulario.elements.nome.focus();
  });
})();
