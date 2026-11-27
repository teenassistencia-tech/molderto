/* MOLDERTO – configuração única do site.
   Para ligar o pagamento: cole o link do plano de assinatura (Asaas ou Mercado Pago) em PAGAMENTO_URL.
   Enquanto estiver vazio, o botão "Assinar" leva para a lista de assinantes fundadores (e-mail). */
window.MOLDERTO = {
  VERSAO: '2026-11-27h',
  EMAIL: 'contato@molderto.com',
  PRECO_MES: 'R$ 29,90',
  PAGAMENTO_URL: '',            // ex.: 'https://www.asaas.com/c/xxxxxxxx'  ou  'https://mpago.la/xxxxxx'
  PRECO_SOB_MEDIDA_ASSINANTE: 'R$ 5,00',
  PRECO_SOB_MEDIDA_AVULSO: 'R$ 14,99',
  PRECO_PRIVADO: 'R$ 49,90',
  PYODIDE_URL: 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/'
};
