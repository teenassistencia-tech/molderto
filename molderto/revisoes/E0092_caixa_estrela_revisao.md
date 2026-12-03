# E0092 – Caixa estrela (tampa e fundo) – revisão da banca (03/12/2026, rodada 23h17 de 02/12)
Resultado: **APROVADA** (vinco, corte, arte = APROVO na volta 2; investigador = APROVO, igual/melhor, estrutura comum e livre).

## Estrutura
2 peças (tampa e fundo), cartão duplex/triplex 250–350 g. Base em estrela (5 pontas, raio da reentrância = 0,50 do raio da ponta; 6 pontas, 0,58) + faixa de parede presa por vinco na aresta ponta→reentrância de baixo; faixa contorna a estrela com vinco em todos os cantos (pontas = normal, reentrâncias + aba de emenda = REVERSO), dentes colados sobre a base (cola no lado impresso), aba de emenda por dentro da 1a parede. Construção da E0071 (coração) com facetas retas; `peca_faixa` = cópia da `peca_coracao` com o lado de fora pela orientação do polígono (a estrela tem V[2] fora da 1a aresta). Importa `_teste`, `_St`, `_ext`, `_gira` da E0071.
C = diâmetro interno nas pontas (L = C), A = altura do fundo. Base deslocada t/2 (fundo) / t + folga + t/2 (tampa; folga 1,0 até C 160, 1,5 acima), cantos em mitra. Ponta 52,5° (5) / 60,5° (6); reentrância 235,5°. Variações: pontas=5|6, tampa=auto|total|altura em mm. Limites: C 100–200 (6 pontas 110–200), A 25–120.

## Volta 1
- VINCO: REPROVO – SVG sem identificação do vinco reverso; rótulo "VINCO REVERSO" na camada Vinco em cor de vinco; emenda sem desconto de espessura (última faceta curta t/sen 55,5° ≈ 0,49 mm); instrução 1 contava errado; alternativa p/ plotter.
- CORTE: REPROVO – SVG sem reverso; C até 300 passava de 72x102; fibra × folha sem indicação; C100 com folga zero no SRA3; borracha de expulsão. Geometria (contorno, V ≥ 30°, rampas, 8,4 mm entre peças) aprovada.
- ARTE: REPROVO – notas do topo/fundo copiadas da E0071 ("reentrância do coração"); giro 239,77 não normalizado; paredes sem posição na caixa montada. Vetores, sangria/margem, cola, dentes, faixa visível e 3D corretos.
- INVESTIGADOR: APROVO – Pacdora tem página "star box" (8 modelos, maioria estrela 3D facetada); caixa estrela tampa e fundo é comum (Packmage K034, Silhouette, Splitcoast). Faltam (não bloqueiam): visor na tampa, pontas 4 e 8, razão ajustável, berço, estrela 3D facetada como estrutura irmã.

## Aplicado
- Biblioteca molderto.py (só acréscimo, ligado pela flag `st.camada_vinco_reverso`): vinco reverso em camada própria no SVG (`<g id="vinco_reverso">`, paths `vincorev_…`, dasharray "2 1 0.5 1") e no PDF (camada "VincoReverso"); rótulo na camada Textos em cinza; item na legenda. `_art_faces` exporta `posicao_relogio_h` quando a face tem. Regressão: E0071 JSON e SVG idênticos.
- Emenda: última faceta + t/sen|ângulo externo da reentrância| (0,49 / 0,46 mm); teste mostra 0,49 (espessura zero; tol 0,9).
- C 100–200; folha mínima +26 mm (marcas); `fibra_na_folha` (faixa no lado de 66 cm da 66x96 fibra longa até ~640 mm; acima, fibra curta); borracha de expulsão (n−1 lascas por peça).
- Instrução 1 com contagem certa (5 pontas: 10 verticais = 5 normais + 5 reversos, 9 dentes) e alternativa contra-faca invertida / plotter pelo verso.
- Arte: notas "para cima = ponta de cima da estrela"; giro normalizado (−80,27 / 99,73; 6 pontas −120,23 / 59,77); cada parede com `posicao_relogio_h` e nota FRENTE / ~N h (12 h = atrás, 6 h = frente; fundo espelhado).

## Volta 2
VINCO APROVO (camada, rótulo, emenda +0,485, contagem; aparar 0,3 mm na W0 não é obrigatório). CORTE APROVO (C 210 recusado; C200 A120 cabe em 66x96; fibra; folha). ARTE APROVO (104/104 faces; ressalva `posicao_relogio_h` → aplicada). INVESTIGADOR APROVO.

## Fila (ideias)
1) visor na tampa (estrela/círculo, ≥ 10 mm do vinco, furo no JSON) – prioridade do investigador; 2) pontas 4 e 8; 3) razão da reentrância ajustável (limitada por V ≥ 24°); 4) berço circular; 5) estrela 3D facetada (estrutura nova); 6) faixa dividida para C > 200; arcos nos raios dos dentes no DXF; ligar a camada de vinco reverso também nas estruturas antigas (E0071 etc.).
Modelos: 26 (MD-2334 a MD-2359).
