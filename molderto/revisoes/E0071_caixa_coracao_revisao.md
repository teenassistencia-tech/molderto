# E0071 Caixa coração (tampa e fundo) – banca 28/11/2026 21h17

Resultado: **APROVADA** (vinco APROVO volta 2; corte APROVO volta 3; arte APROVO volta 2; investigador IGUAL/MELHOR).
25 modelos MD-1630 a MD-1654.

## Estrutura
2 peças (tampa e fundo). Base coração + faixa de parede presa por vinco no lado reto direito (W0); faixa contorna o coração (curvas SEM vinco, facetas ≤ 10 mm só para 3D/JSON = `macio`), vinco real na ponta P e VINCO REVERSO na reentrância Q; dentes dobrados para dentro colados sobre a base; aba de emenda por dentro da W0. Lóbulos r = C/3,2, centros ±0,6 r; vértices do arco no raio circunscrito (interno 0 a +0,8 mm maior que C/L).

## Volta 1
- VINCO (REPROVO): Q sem vinco reverso; aba de emenda batia na base; dente cola SOBRE a base → pé/vinco do dente das facetas W1+ sobe t; fibra não informada. Sugere triplex 350 g em C≥150 ou A≥80.
- CORTE (REPROVO): V de refugo 12° em Q e ~20° em C250 → chanfro max(ext/2+6°; 12°), 15° em Q, + checagem; aproveitamento ruim (M 425 mm não cabe em A3) → encaixar fundo girado 180°.
- ARTE (REPROVO): 3D no referencial da faca girada e fundo só vira em torno do eixo de simetria → exportar giro/eixo; esquerda/direita do fundo; aviso de faixa contínua; exportar 'visivel'.
- INVESTIGADOR: IGUAL/MELHOR; estrutura comum (templatemaker.nl, vectordad); Pacdora só tem caixas "temáticas" de coração. Falta: fundo duplo, faixa separada p/ G, tampa articulada, visor, shape/tilt, berço.

## Correções aplicadas
Q reverso; aba de emenda com raiz em t → rampa 45° até 1,5 mm → borda 12° (topo nasce em Hw); facetas W1+ com pé em v = t (rampa (P,0)→(P+1,t) na ponta P, sem degrau sobre o vinco); fibra paralela à altura da parede; triplex 350 g liberado em C≥150/A≥80; chanfros dos dentes (V ≥ 24°, 30° em Q; check com valor real); fundo gerado girado 180° e encaixado sob os dentes da tampa (M 425×191, SRA3); parametros giro_3d_z_graus / para_cima_3d / nota_3d; notas esquerda/direita do fundo; faixa visível com desconto de t nas paredes de pé levantado; biblioteca exporta 'visivel'; frase do vinco reverso na montagem.

## Volta 2/3
Vinco APROVO (detalhes: rampa em P e frase do reverso – aplicados). Arte APROVO (detalhe vis − t – aplicado). Corte REPROVO por microdegraus sobre o vinco (P e aba E) → rampas aplicadas → APROVO.

## Ideias (fila)
Fundo duplo (esconde os dentes), faixa separada da base para G, tampa articulada (1 peça), visor na tampa, ajuste de formato (lóbulo/inclinação), berço de bombons, GAP 1,25 se a gráfica pedir, cotas do fundo sobrepostas à tampa no PDF (cosmético).

## Biblioteca (molderto.py)
Panel.macio (dobra só no 3D, não desenhada; JSON vincos 'macio': true), Panel.sem_nome (sem nome na faca), _art_faces exporta 'visivel'. Regressão: E0002, E0042, E0043, E0047, E0063, E0070 OK.
