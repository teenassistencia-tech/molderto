# E0103 – Porta-revista / porta-arquivo (magazine file) – REVISÃO DA BANCA
Rodada 09/12/2026 03h17 (noite 08–09/12). Gerador: estruturas\E0103_porta_revista.py (usa molderto_pecas.bandeja, mesma construção da E0076; biblioteca SEM mudança).

## Estrutura
Bandeja colada de 4 cantos EM PÉ (família ECMA B / FEFCO 0422 colada): lombada alta (A) com furo de dedo (oval 24x54 ou redondo Ø28, ponte 15 mm até o topo) e campo de etiqueta (area_etiqueta) abaixo; frente baixa = max(60; 25/35/50% de A) + t/2; laterais em rampa reta (patamar na lombada max(g+10; 0,22 L), quina R15, topo R3); 4 abas de cola por dentro das laterais (2 mm abaixo das bordas). C = largura da lombada, L = profundidade, A = altura (internas).
Material: t automático = 1,5 (onda E) até A 320; 3,0 (onda B) acima (assert A > 320 exige t ≥ 2,5); cartão (t < 1) só até A 250. Onda paralela aos vincos da lombada e da frente (vertical nas laterais).
Variações: frente=35|25|50; furo=oval|redondo|nao. Limites: C 60–160, L 150–340, A 150–360, A ≥ 0,6 L; oval exige lombada com 8 mm de cada lado.

## Rodada 1
- VINCO: REPROVO – G 120x300x330 gerado com t 1,5 mas o texto manda onda B acima de 300; abas da lombada rentes ao topo (vinco terminando na borda livre perto da quina R3) → baixar 2 mm.
- CORTE: REPROVO – mesmo item do G (ponta da fenda 2,5 mm < t 3). Sugestões: ponta da fenda em meia-lua; ficha citar aproveitamento cabeça-com-pé.
- ARTE: APROVO – para_cima certos (caixa em pé), furo em furos_painel da lombada, etiqueta dentro da área segura, sangria fora da cola, area_logo da lateral (PE) ~36%. Ajustes: desenhar area_etiqueta no PNG/SVG; seta da PD sem ponta; logo opcional na lombada.
- INVESTIGADOR: APROVO – Pacdora não tem porta-revista público (só archive/storage/document box fechadas); tipo comum de mercado (Bankers Box, Leitz, Uline). Falta: versão SEM COLA de borda dobrada (Bankers/Leitz), rampa curva, kit. A4 pede A ≥ 310; ofício ~340.

## Aplicado
t automático 1,5/3,0 com corte em A 320 + assert; textos de material/aviso; abas CVE/CVD até Hw − 2; exemplo M passou a 95x250x310 (A4). Teste OK em todos (erro de montagem = t, recuo das paredes frente/lombada aceito na biblioteca).

## Rodada 2
VINCO APROVO, CORTE APROVO (G t 3: ponta da fenda 4 x 3 mm), ARTE APROVO (sangria × cola 0,000 mm²), INVESTIGADOR APROVO. → **APROVADA 4/4.**

## Pendências (biblioteca, não bloqueiam; valem para E0076 também)
- Ponta da fenda aba de cola × lateral: degrau reto 2,5x1,5 → meia-lua.
- Desenhar area_etiqueta na camada Arte do PNG/SVG; ponta da seta "para cima" da PD.
- Site: logo opcional também na lombada (abaixo da etiqueta).
- Fila: E0103 versão sem cola de borda dobrada (lateral de parede dupla + travas no fundo); rampa curva.

## Modelos
MD-2988…MD-3012 (25), todos testados com t padrão e com 1,5/2,0 (A ≤ 320) ou 3,0 (A > 320): 75/75 OK.
