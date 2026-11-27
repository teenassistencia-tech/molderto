/* MOLDERTO – comum a todas as páginas */
window.MT_LANG = window.MT_LANG || 'pt';
window.mtT = window.mtT || (s => s);
window.mtRota = window.mtRota || (p => p);
window.mtNome = window.mtNome || (x => x.pt);
window.mtCatNome = window.mtCatNome || (c => c);
window.mtMat = window.mtMat || (s => s);
(function () {
  const C = window.MOLDERTO || {};
  const b = document.querySelector('.burguer'), m = document.querySelector('.menu');
  if (b && m) b.addEventListener('click', () => { const a = m.classList.toggle('aberto'); b.setAttribute('aria-expanded', a); });
  // botão Assinar: vai para o pagamento quando existir; senão, lista de fundadores
  document.querySelectorAll('[data-assinar]').forEach(a => {
    if (C.PAGAMENTO_URL) { a.href = C.PAGAMENTO_URL; a.target = '_blank'; a.rel = 'noopener'; }
    else {
      a.href = mtRota('/assinar');
      if (a.hasAttribute('data-assinar-longo')) a.textContent = mtT('Quero ser fundador (R$ 29,90/mês para sempre) – entrar na lista');
      else if (a.classList.contains('cta')) a.textContent = mtT('Assinar');
      else if (a.textContent.trim() === mtT('Assinar')) a.textContent = mtT('Entrar na lista de assinantes');
    }
  });
  document.querySelectorAll('[data-email]').forEach(a => { a.href = 'mailto:' + C.EMAIL; if (!a.textContent.trim()) a.textContent = C.EMAIL; });
  const ano = document.getElementById('ano'); if (ano) ano.textContent = new Date().getFullYear();
})();

window.mtMailto = function (assunto, corpo) {
  const C = window.MOLDERTO;
  return 'mailto:' + C.EMAIL + '?subject=' + encodeURIComponent(assunto) + '&body=' + encodeURIComponent(corpo);
};
window.mtNorm = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
window.mtFmt = n => { const s = String(Math.round(n * 100) / 100); return MT_LANG === 'en' ? s : s.replace('.', ','); };
window.mtNum = v => Number(String(v).trim().replace(/\s/g, '').replace(',', '.'));
// os textos do motor Python vem sem acento: corrige as palavras comuns para exibir
window.mtAcentos = (function () {
  const D = { minimos: 'mínimos', minimo: 'mínimo', maximo: 'máximo', nao: 'não', so: 'só', ate: 'até', po: 'pó', tambem: 'também', util: 'útil', papelao: 'papelão',
    cartao: 'cartão', grafica: 'gráfica', grade: 'grade', celula: 'célula', camadas: 'camadas', altura: 'altura', area: 'área', areas: 'áreas', ja: 'já', voce: 'você',
    e_: 'e', dobravel: 'dobrável', lingueta: 'lingueta', pecas: 'peças', peca: 'peça', tres: 'três', angulo: 'ângulo', espaco: 'espaço', diametro: 'diâmetro',
    vao: 'vão', mao: 'mão', alca: 'alça', alcas: 'alças', reforco: 'reforço', emenda: 'emenda', posicao: 'posição', direcao: 'direção', variacao: 'variação',
    fundo: 'fundo', obrigatorio: 'obrigatório', proxima: 'próxima', proximo: 'próximo', unica: 'única', unico: 'único', ultima: 'última', ultimo: 'último', facil: 'fácil',
    necessario: 'necessário', cola: 'cola', apos: 'após', tambem_: 'também', medio: 'médio', minima: 'mínima', maxima: 'máxima', triangulo: 'triângulo' };
  return s => String(s || '').replace(/[A-Za-z]+/g, w => { const r = D[w.toLowerCase()]; if (!r || w.toLowerCase() === r) return w; return w[0] === w[0].toUpperCase() ? r[0].toUpperCase() + r.slice(1) : r; });
})();
window.mtCatalogo = (function () {
  let p = null;
  return () => p || (p = fetch('/catalogo.json?v=' + window.MOLDERTO.VERSAO).then(r => r.json()).then(d => { window.MT_CATS = d.catn || {}; return d; }));
})();
window.mtUrlModelo = m => MT_LANG !== 'pt' ? (m['s' + MT_LANG] ? (MT_LANG === 'en' ? '/en/dieline/' : '/es/troquel/') + m['s' + MT_LANG] : mtRota('/modelo') + '?id=' + m.id) : '/faca/' + m.id.toLowerCase() + (m.s ? '-' + m.s : '');
window.mtUrlEst = e => MT_LANG !== 'pt' ? (e['s' + MT_LANG] ? (MT_LANG === 'en' ? '/en/structure/' : '/es/estructura/') + e['s' + MT_LANG] : mtRota('/modelo') + '?e=' + e.c) : '/estrutura/' + e.c.toLowerCase() + (e.s ? '-' + e.s : '');
