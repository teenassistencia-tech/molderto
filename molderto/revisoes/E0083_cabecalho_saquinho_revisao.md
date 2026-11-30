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


## 29/11/2026 19h17 – variação nova verso=curto
Proposta (prioridade do investigador): Verso só até cobrir o furo + 5 mm + faixa de grampo 12 mm: Av = max(dobra até base do furo + 17; 25; 0,5A), exige Av <= A−8. Grampo nos 12 mm de baixo do Verso (mesma altura na Frente).
Rodada 1: VINCO aprovou (vinco igual; espelho dos furos ok; obs.: Frente fica solta abaixo dos grampos). CORTE aprovou. ARTE reprovou (a faixa de grampo corta a Frente: area_segura só com um pedaço e às vezes a logo ia para o pé do cartão). INVESTIGADOR: IGUAL/MELHOR (mercado faz folhas iguais); faltas apontadas já existem (furo redondo, sem furo).
Correções: Frente com ilhas_seguras + area_logo calculada sempre no pedaço de CIMA (entre a faixa de grampo e a dobra, fora do furo +5,5); nota da Frente com a parte solta. Biblioteca (acréscimo): com ilhas_seguras + area_logo dada, a parte que contém a logo vira a area_segura principal.
Rodada 2: VINCO, CORTE e ARTE aprovaram.
RESULTADO: APROVADA. Modelos MD-2050 a MD-2058. Obs. antiga (investigador): rótulo "Lombada (vinco duplo)" sobre o vinco no PNG (cosmético, item da biblioteca).

## 29/11/2026 21h17 – AJUSTE furo=nao + verso=curto (obs. do site: MD-2058 logo minúscula) – APROVADO (2 voltas)
- A area_logo da Frente vai para a parte de BAIXO (solta, à vista) quando ela é maior que a faixa de cima (120x0x45: 42x14 mm em vez de ~7 mm de altura; 160x15x55: 63x21). Notas da Frente e do Verso reescritas para o caso sem furo (Verso: só validade/contato, EAN não cabe); passo de montagem "conferir furos" vira "sem furo: não pendura". Geometria da faca igual.
- Volta 1 e 2: VINCO, CORTE, ARTE: APROVO. Investigador: estrutura genérica de mercado.
- Pendências de BIBLIOTECA (afetam modelos já aprovados, não bloqueiam): vinco duplo 0,8 mm no L=0 apertado para fio 2 pt (alinhar com E0084: vinco simples canal = fio + 1,5t ou fios ≥ 1,1 mm); path do contorno começa na ponta do vinco (começar no meio da base); nós colineares; rótulo "Lombada" sobre o vinco no PNG. Site: no P (80x0x40) avisar "logo pequena (27x9 mm); para logo maior use verso=igual".
