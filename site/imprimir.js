// Etiquetas e cartão para imprimir (/cartoes-etiquetas-amigo-secreto-imprimir/, 29 nov 2026).
// Põe o nome escrito em todas as etiquetas e no cartão (só no navegador: não é enviado a lado nenhum)
// e imprime só a folha escolhida. Ficheiro próprio do site, sem nada inline (CSP em site/_headers).
(function () {
  var input = document.getElementById('para-nome');
  function fill() {
    var v = input ? input.value.replace(/\s+/g, ' ').trim().slice(0, 40) : '';
    var els = document.querySelectorAll('[data-para]');
    for (var i = 0; i < els.length; i++) els[i].textContent = v;
    // nome médio/comprido: no ecrã estreito a letra encolhe para caber na pré-visualização (a impressão não muda)
    document.body.classList.toggle('nome-medio', v.length > 6);
    document.body.classList.toggle('nome-longo', v.length > 16);
  }
  if (input) { input.addEventListener('input', fill); fill(); }

  function reset() { document.body.classList.remove('so-etiquetas', 'so-cartao'); }
  var btns = document.querySelectorAll('[data-imprimir]');
  for (var i = 0; i < btns.length; i++) {
    btns[i].addEventListener('click', function (e) {
      var which = e.currentTarget.getAttribute('data-imprimir');
      reset();
      if (which === 'etiquetas' || which === 'cartao') document.body.classList.add('so-' + which);
      window.print();
    });
  }
  window.addEventListener('afterprint', reset);
})();
