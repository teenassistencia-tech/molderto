# E0108 – Caixa de 6 cantos com tampa articulada (tampa com saia por fora) – revisão da banca

Data: 11/12/2026 01h17 (noite 10–11/12). Status: **APROVADA 4/4** (vinco, corte, arte, investigador) na rodada 2.

## Estrutura
- Bandeja colada de 4 cantos (ECMA B, `molderto_pecas.bandeja`, igual E0012/E0021) + Tampa presa no topo da parede Verso com SAIA de 3 lados (frente + 2 laterais); a saia da frente leva 2 abas de cola por dentro das saias laterais (cantos 5 e 6). A tampa veste a caixa por fora.
- Tampa vinco a vinco: largura C + 7t + 2f; profundidade (meio da parede de trás → vinco da saia da frente) L + 2t + f. f = 1 mm (cartão) / 2 mm (t >= 1). Folga real 1 mm por lado e na frente (descontando a aba de cola por dentro da saia).
- Saia: auto = round(clamp(0,4·(A + t/2); 15; 30)); total = parede − 1 mm (fica 1 mm acima da mesa); mm (limitada a parede − 1; mínimo 12).
- Vinco da saia lateral começa 1 mm depois da dobradiça (corte de alívio); abas de cola da parede verso param 3 mm abaixo da dobradiça.
- Variações: tampa=auto|total|mm; visor=nao|retangular|redondo (moldura >= 21 mm, logo na moldura da frente); dedo=sim|nao (meia-lua na borda da saia da frente, <= 45% da saia).
- Limites: C 50–400, L 50–400, A 20–200, t 0,25–1,6. Sem dependência nova (molderto + molderto_pecas).
- 3D: corpo = bandeja (bbox, faces 6); tampa/saias fora do corpo (fora_ok) em planos próprios (planos_extra saia_x0/x1/y0).

## Teste automático
P 100x100x40, M 150x120x50, G 220x180x70 + visor retangular/redondo, tampa total/25, dedo=nao, 300x250x100 t 1,5, 50x50x20 total: todos OK (erro de montagem 0,4 mm cartão; 1,5 mm em t 1,5, tolerância 2,0).

## Rodada 1
- VINCO: APROVO c/ ressalvas – (1) parede verso A + t/2 deixa a tampa t/2 abaixo do topo das outras paredes (em micro-ondulado 0,75 mm); (2) tampa total encostando na mesa → saia − 1 mm.
- CORTE: APROVO c/ ajuste – topo das abas de cola da parede verso a 1,5 mm (paralelo) do corte da base da saia lateral = ~0,8 mm de madeira entre facas de aço → 3 mm.
- ARTE: APROVO – 9 faces com orientação certa, só a Tampa principal, area_logo dentro da área segura, visor como furo da T, dedo proibido na SF; obs: na tampa total avisar que as paredes ficam escondidas.
- INVESTIGADOR: APROVO – tipo comum de mercado ("6-corner Beers tray" / six-point glued tray with hinged lid; datasheets de gráficas e manual "Forms, Folds and Sizes"); Pacdora não tem o nome em página pública (mais próximos: FEFCO 0426/0427, flip-top, tray box). Não é desenho exclusivo.

## Aplicado
1. tampa=total → saia = parede − 1 mm; toda saia limitada a parede − 1.
2. Abas de cola da parede verso param 3 mm abaixo da dobradiça (faixa de refugo de 3 mm).
3. Nota de arte PF/PE/PD na tampa total: "parede toda escondida pela saia com a tampa fechada; não pôr a mensagem principal aqui".

## Rodada 2
Vinco APROVO, Corte APROVO, Arte APROVO, Investigador APROVO.

## Pendências / fila
- Biblioteca (vinco): parede verso = A + t quando há tampa articulada apoiada (família E0021/E0056/E0108); corrigir antes de levar tamanhos G em micro-ondulado – hoje o ondulado absorve.
- Variações (investigador): fecho por lingueta/fendas na saia da frente (prioridade), versão colada de fábrica com vinco diagonal (fecha plana), respiro, berço/divisória, área de selo.
- Nomes de busca: caixa para 4 brigadeiros com tampa; caixa para doces finos com visor; caixa para fatia de bolo com tampa; caixa de brownie com tampa articulada; caixa para pão de mel com visor.

## Modelos
MD-3111…MD-3135 (25, todos com teste OK, sem C;L;A;variação repetidos).
