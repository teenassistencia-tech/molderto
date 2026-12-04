# E0095 – Caixa caixão (tampa e fundo) – revisão da banca (noite 03–04/12/2026, rodada 23h17)

Construção: 2 peças; base hexagonal alongada convexa (pés 0,42C, ombros C a 27% de L da cabeceira, cabeceira 0,56C; formato=largo 0,54/0,66/30%) + faixa de parede presa nos pés, vinco normal nos 6 cantos, dentes colados sobre a base + aba de emenda por dentro da W0 (construção E0071/E0092/E0093). Variações: tampa=auto|total|mm; formato=classico|largo. Limites C 60–200, A 25–120, L 1,5C–2,6C, faixa ≤ 875 mm.
Teste automático: OK em P/M/G e 5 extras (t 0,3 a 0,5), erro de montagem 0,00 mm. 25 modelos testados em t 0,4/0,45/0,5.

## Rodada 1
- VINCO: APROVO. Ressalvas: tampa auto arredonda (20 e não 20,25) → documentar; folga 0,5 no trecho da emenda da tampa com t 0,5 (aceito); cota sobre o desenho.
- CORTE: APROVO. Ajustes de biblioteca: amostras da legenda do PDF em cor de produção (CAM pode cortar); cota sobre o desenho; micro-segmento de 1 mm (degrau t) junto do pé; raios em polilinha; nós colineares.
- ARTE: REPROVO. (1) faixa visível do fundo < 12 mm sumia da arte (60x156x30, 60x90x25); (2) notas W1/W5 "FRENTE"; (3) frase da 66x96 em folha SRA3; (4) "Cola no verso" na legenda.
- INVESTIGADOR: APROVO. Pacdora tem 5 facas de caixão (tampa e fundo hexagonal = equivalente; dobrável; tampa articulada; bandeja). Tipo comum, uso livre.

## Correções
- Fundo com faixa visível 0 < vis < 12 → visivel_so_cor com polígono 'visivel' (parte coberta = escondido_aceita_sangria); some só com tampa total.
- Notas das paredes por posição: FRENTE (pés ~6 h), ATRÁS (cabeceira ~12 h), laterais longas (~4/~8 h), chanfros da cabeceira (~1/~11 h).
- Folha < 66x96: frase da fibra "faixa no lado MAIOR (fibra curta)".
- parametros.altura_tampa_regra = "auto = max(18; 0,45 A) arredondada ao mm".

## Rodada 2
- VINCO APROVO · CORTE APROVO · ARTE APROVO · INVESTIGADOR APROVO. → APROVADA.

## Pendências de BIBLIOTECA (vale para todas as facas; corrigir com regressão geral)
1. (PRIORIDADE, produção) amostras "Corte"/"Vinco" da legenda no PDF estão em 0/100/100/0 e 100/0/0/0 → usar cor não técnica. Até lá, mandar ao faqueiro/plotter só as camadas Corte e Vinco.
2. Cota "Fundo – total" passa por cima da faca nas peças encaixadas → levar para fora.
3. Raios por polilinha (exportar arco), nós colineares, item "Cola no verso" fixo na legenda.
4. Degrau t de 1 mm na rampa da parede junto do pé (geometria da E0092) → avaliar unir num vértice.

## Fila do investigador
1. Caixão com tampa articulada em peça única (aba de fecho). 2. Visor na tampa (janela + acetato), cruz recortada, berço. 3. Bandeja de caixão. 4. Mini (C 40–50).

## Correção do aviso do site (mesma rodada)
- molderto.py: nova função circulo_inscrito(g, tol) → usa maximum_inscribed_circle se existir; no shapely 2.0.6 (Pyodide) usa polylabel + distância ao contorno. _area_logo_auto, E0092 e E0093 (visor redondo) passaram a usar. Testado com shapely 2.0.6 + numpy 2.0.2: E0092/E0093/E0071 visor redondo, E0094, E0002, E0091 geram com teste OK.
