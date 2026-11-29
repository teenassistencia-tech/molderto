# E0008 Caixa correio – variação fecho=fita (fita autoadesiva + fita de abrir) – banca 29/11/2026 11h17

## Rodada 1
- VINCO: REPROVO. Dobras e lado da fita adesiva certos (lado impresso da lingueta encosta na face impressa da frente interna); tampa fecha com as abas encurtadas; rasgo atravessa a onda (reto). Problemas: língua rente à borda não se pega e pode enganchar → prolongar 4 mm além da borda, R3, nick 1 mm; folga de 4 mm entre aba lateral e fita → 6 mm; picote 4/1,5 tira 73% (tampa pode dobrar no picote) → zíper ou 3/1,5; zona sem verniz na frente interna onde a fita gruda.
- CORTE: APROVO com ajustes (1ªs pontes 1,0 mm; sobrecorte 1 mm; ficha da régua de zíper com V para o sentido do puxe; 4/1,5 aceitável em onda E).
- ARTE: REPROVO. "PUXE" caía dentro do evitar_texto e só existia na nota → elemento estruturado seta_puxe e língua fora do evitar_texto; espelho da fita na frente interna como proibido; fita adesiva +2 mm; faixa da frente da tampa só cor.
- INVESTIGADOR: IGUAL ao mercado (Rush Custom Boxes "double adhesive mailer", Saxoprint "mailer with strip and tear thread"); a página pública de mailer do Pacdora não tem essa variação. Estrutura comum. Falta: 2ª fita para devolução; fita de abrir na frente; fio de rasgo.

## Rodada 2 – solução final (os 3 APROVAM)
a) Língua: 18 mm de corte inteiro + 4 mm além da borda (painel LP 'macio', fora_ok), ponta R3, cantos R1 na borda, 1 nick de 1 mm no meio de cada corte.
b) Picote 3/1,5; 1ª ponte depois da língua 1,0 mm; ponte 1,5 na borda oposta; ficha: régua de zíper com V para longe da língua.
c) Faixas/abas laterais da tampa terminam 6 mm antes da fita.
d) Fita adesiva 14 mm: proibido +2 mm; espelho na frente interna (largura + 5 mm por lado, 20 mm de altura) proibido (sem verniz/laminação/chapado).
e) parametros.seta_puxe (polígono da língua inteira, direção do rasgo (-1,0), para_cima (0,-1), PUXE ≤ 4 mm, área segura 1,5 mm); face de arte da tampa inclui a língua (poligono + paineis T, LP); faixa da fita evitar_texto subtipo fita_abrir; faixa da frente da tampa evitar_texto subtipo visivel_so_cor.
f) Ideias: 2ª fita adesiva para devolução (fecho=fita_devolucao), fita de abrir na frente, fio de rasgo.
- Biblioteca: fora_ok passou a valer também no teste por caixa (bbox). Regressão E0008/9/12/75/76/77/78 OK.
- Teste automático: 3 tamanhos OK (erro 1,5 mm, tol 2,0) + 12 modelos OK.
