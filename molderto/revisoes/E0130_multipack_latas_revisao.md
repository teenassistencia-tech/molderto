# E0130 – Caixa multipack para latas – revisão da banca (15/12/2026 03h17)

**Status: APROVADO 4/4** (vinco, corte, arte, investigador) em 2 rodadas. Análise geométrica e estimativa de carga, sem protótipo físico: a banca recomenda montar 1 carregado antes de tiragem, principalmente 6 latões 473 ml (3,0 kg nos furos).

Gerador: `estruturas\E0130_multipack_latas.py` (molderto.py + cola_recuada). C 98–420, L 50–280 (L <= C), A 80–260, t 0,4–0,8 (padrão 0,5). Variação: alca=dedos|nao (dedos só 3 x 2 latas, até 3,2 kg; acima de 2,5 kg t >= 0,6).
Exemplos: 176x118x124, 200x134x124, 200x134x159 (t 0,6), 266x134x124 alca=nao (t 0,6). Teste automático OK; varredura de 2.184 combinações aceitas, 0 falhas.

## Rodada 1
- VINCO – APROVO: camadas 0/1t/2t, tubo achata, emenda em cisalhamento; pediu passos 2, 3 e 6 mais claros e desconto na lata máxima.
- CORTE – APROVO: tiras de refugo de 1,5 mm junto das abas de pó (pediu >= 3); degrau de 1t no vinco Topo/Verso.
- ARTE – APROVO: rótulo da aba do meio cruzava a área segura; cotas arredondadas.
- INVESTIGADOR – REPROVO: lata de 269 ml tem 122,2 mm de altura (Crown, CCU), não 115. Pacdora tem página pública de six-pack (carrier com alça, 6 compartimentos, bandejas); não achou caixa fechada com furos de dedo (não afirmar que não existe). Patentes achadas de abertura de dedo são antigas ou expiradas (busca rápida; INPI não pesquisado).

## Aplicado
A = 124 no 269 ml; abas de pó recuadas 3 mm; passos reescritos; lata_maxima_mm com desconto; rótulos e cotas; 4 colunas de 66 mm com C = 266.

## Rodada 2
- VINCO, CORTE, ARTE e INVESTIGADOR: APROVO, nada obrigatório. (C 268 -> 266 foi sugestão do investigador na r2, aplicada depois e testada no automático.)

## Latas usadas (corpo x altura, mm)
220 ml 58 x 104,4 (ficha de 222 ml: medir uma real) | 269 ml 58 x 122,2 | 310 sleek 58 x 138,2 | 350 66 x 122,2 | 350 sleek 58 x 156,6 | 473 66 x 157,2 | 250 slim 53 x 133.

## Fila
- Alça de mão/fita para 8 e 12 latas, abertura picotada, 250 slim com furos, long neck com divisória; degrau 1t em diagonal; furo como círculo no SVG; biblioteca: legenda "Cola no verso da aba" só quando existir, nome sobre o verde mais escuro.
