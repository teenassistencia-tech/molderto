# E0097 – Caixa de pizza oitavada (cantos chanfrados, sem cola) – APROVADA 4/4 (05/12/2026 03h17)

Construção da E0010 (FEFCO 0427 pizza) com fundo oitavado: as 4 paredes diagonais nascem das pontas da Frente e do Verso (vinco vertical, 45°) e terminam numa orelha (vinco, mais 45°) presa entre as 2 camadas da lateral rolada. Diagonal sem vinco com o fundo, começa t acima da base e assenta sobre o chanfro cortado. Tampa oitavada; faixas e abas só nos trechos retos. Onda E 1,5 mm (testado também 1,2). Variações: respiro=sim|nao, dedo=sim|nao, chanfro=auto (octógono interno regular, trecho reto ≥ 90)|mm (12% do menor lado até o regular). C e L 150 a 460.

Exemplos: exemplos\E0097_caixa_pizza_oitavada_250x250x40 / 300x300x45 / 350x350x45 / 300x300x45_chanfro-45_respiro-nao (.pdf/.svg/.png/.json). Teste automático OK (erro de montagem 1,5 mm, tol 2,0; novo teste 3D: as linguetas caem nas fendas).

## Rodada 1
- VINCO – REPROVO: (1) fendas das laterais espelhadas (5,25 mm na parede e 1 mm no fundo; a lingueta em x = wE não entrava); (2) diagonal invadia a espessura do fundo; (3) aba lateral da tampa apertada no canto (0,4 mm por ponta); (4) faixa rolada 3,5 → 4,0; (5) vincos paralelos à onda → régua reforçada (canal ~t+1); (6) vincos param 1,5 mm antes do canto.
- CORTE – REPROVO: (1) mesmas fendas; (2) pernas de 0,5 mm a 45° nas faixas estreitas; (3) canto fundo/frente/diagonal: alívio Ø3; (4) cortes picados no SVG (exportação, todas as facas).
- ARTE – REPROVO: (1) furo do dedo também em SF e PFI; (2) respiro também em PEI/PDI; (3) TSF/TSE/TSD com lado impresso para dentro → sem tinta.
- INVESTIGADOR – APROVO: Pacdora tem "Polygonal pizza box" e "Hexagon pizza box" só no catálogo (páginas públicas /tools/polygonal-box-template, /tools/pizza-box-template); a nossa é igual/melhor; estrutura de mercado, uso livre. Pediu modelos pelo tamanho da pizza (+5 a 10 mm), 20 a 45 cm, aviso acima de 40 cm; fila: chanfro só na frente, trava extra da tampa, hexagonal, visor.

## Aplicado
- Fendas das laterais: 1 mm na parede + wE + t/2 + 1 no fundo. ERA DEFEITO DA BIBLIOTECA (molderto_ondulado.caixa_parede_dupla) → corrigido também em E0008/E0009/E0010/E0026/E0027 (ver revisoes\fendas_laterais_2026-12-05_revisao.md).
- Diagonal começa t acima da base (altura H − t, topo alinhado com a frente).
- Aba lateral da tampa 1 mm mais curta em cada ponta; faixa da lateral wE = 2t + 1,0.
- Montagem: régua de vinco reforçada nos vincos verticais (paralelos à onda).
- Faixas estreitas (w − chanfro < 2,5) em trapézio (chanfro = largura); eixo do vinco = borda real da faixa.
- Vincos Fundo/Frente, Fundo/Verso e Frente/Diagonal param 1,5 mm antes dos cantos (sem furo de alívio: canto de 135°, igual FEFCO 0427 – corte e vinco aceitaram na r2).
- JSON: 'furos' em todo painel (biblioteca molderto.py, aditivo); SF com furo do dedo em visivel_so_cor; TSF/TSE/TSD proibido (sem tinta).
- Aviso para 40 cm ou mais (papel mais pesado; onda B = variação futura).

## Rodada 2
- VINCO – APROVO (fendas 98,0–104,75 com vinco em 99, lingueta em ~103; diagonal 45,5 assentando no chanfro; aba com ~1,4 mm por ponta; sem furo de alívio ok).
- CORTE – APROVO (sem pontas de 0,5 mm; canto aceito sem Ø3; menor V 45°; folha 512 x 805, 58%).
- ARTE – APROVO (furos por painel, SF, faixas proibidas; para cima, área segura, logo e sangria ok).
- INVESTIGADOR – APROVO (lista de 25 modelos).

Modelos: MD-2736 a MD-2760 (25), testados em t 1,5 e 1,2.
Fila: chanfro só na frente; trava extra da tampa; caixa de pizza hexagonal; visor na E0097; cortes picados no SVG (exportação).
