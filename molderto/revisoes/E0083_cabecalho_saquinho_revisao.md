# E0083 Cabeçalho para saquinho (header card / bag topper) – banca 29/11/2026 17h17 (2 voltas)

Estrutura: cartão dobrado que abraça a boca do saquinho e é grampeado (faixa de 12 mm) ou preso com fita dupla face; furo de pendurar atravessando as 2 folhas (espelhado no eixo da dobra). C largura, A altura de cada folha, L fole do topo (0 = dobra simples; >0 = topo reto L+t). Variações: furo=euro|redondo|nao, cantos=arredondados|retos. Exemplos 80x0x40, 120x0x45, 160x15x55 (euro), 120x0x45 redondo, 100x0x40 sem furo/retos. Teste automático OK em todos + extremos (55x0x36, 50x40x36, 300x5x120 t0,5).

## Rodada 1
- VINCO – APROVO c/ ressalvas: 180° num vinco só racha em 350 g → vinco duplo 2t; checagem de altura comparava A com A; ponte 7–9 com euro A 36–38; zíper pede L>=3; PNG mostra vinco cinza sob a guia de arte.
- CORTE – APROVO c/ ressalvas: furo com 254 nós → simplificar/arcos; junção R0,6 → R1; início do contorno na ponta da dobra; 'retos' R1 → R0 (corte comum); checks gravavam valores fixos.
- ARTE – REPROVO: sangria cruzando o vinco; area_segura_furos vazio no P; anel em volta do furo; logo pequena no P; EAN não cabe no P.
- INVESTIGADOR – IGUAL/MELHOR: Pacdora não tem header card próprio em página pública (só hang tags); mercado (UPrinting, Pixartprinting) = "half fold" sem fole. Estrutura COMUM. Falta (ideias): verso mais curto, furo delta/slot longo, sem dobra, fita adesiva, topo recortado, picote.

## Correções aplicadas
Vinco duplo 2t quando L=0 e t>=0,35 (painel Lombada só cor); alturas reais medidas; checks com valor real (ponte 10, folga ao grampo); furo simplify 0,02 + R1; fenda euro 25 mm para C<100 (logo do P 15→18 mm); retos = R0; montagem cita zíper (L>=3); nota do Verso: EAN só a partir de C 100.
Não aplicado (acordo dos 4): arte 1–3 conferidos com shapely = falso alarme (sangria fora da faca só em x<0/x>C; margem do furo é entalhe da área segura; fundo passa sobre o furo); arcos reais no SVG, ponto de partida do contorno, vinco por cima da guia no PNG, nome de poligono_sangria_furos = itens da BIBLIOTECA; ponte mínima 7 mm mantida (igual E0014).

## Rodada 2
VINCO APROVO; CORTE APROVO; ARTE APROVO (retirou itens 1–3); INVESTIGADOR IGUAL/MELHOR.
ACORDO: APROVADO (4/4). 24 modelos MD-2016 a MD-2039.
Ideias (prioridade do investigador): 1) verso mais curto (A_tras < A_frente); 2) furo delta / slot longo; depois sem dobra, faixa de fita adesiva, topo recortado, picote.
