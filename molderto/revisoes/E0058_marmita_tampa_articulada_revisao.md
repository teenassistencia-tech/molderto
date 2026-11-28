# E0058 Marmita / caixa delivery estanque com tampa articulada – banca 28/11/2026 11h17
Base: bandeja de cantos em fole E0045 (aprovada) + tampa articulada com lingueta. Exemplos 140x110x45, 180x130x50, 220x160x55 (+ sem respiro/sem dedo). Teste automático OK.

## Rodada 1
- VINCO: APROVO c/ ressalvas – cola PE x PE na 2a cola da orelha (hot-melt comum não pega); canto vivo no encontro tampa/orelha/parede de trás (rasgo com o abre-e-fecha); nível de líquido (lingueta 22 mm, dedo); tampa C+t ~1,5 mm mais estreita que as orelhas (estético).
- CORTE: APROVO c/ 3 correções – degrau de 0,725 mm na raiz da lingueta (chanfro 45); respiro R1,9 -> 5x22 R2,5; r_dedo <= Tk - 6.
- ARTE: REPROVO – orelhas com cor_de trocado (copiavam a parede oposta): bug de Piece.swap_ids (troca as chaves de so_cor_info mas não o valor cor_de) – afeta também E0045.
- INVESTIGADOR: IGUAL/MELHOR (canto em fole é melhor para líquido). Falta (variante): abas laterais na tampa, trava diagonal/aperto de mão, janela na tampa.

## Correções
Alívio O3 (R1,5, mínimo de faca de aço – pedido do corte na rodada 2) no encontro tampa/orelha/parede de trás, vincos terminam no alívio; lingueta com chanfro 45 e vinco recuado 1 mm; respiro 5x22 R2,5; r_dedo <= Tk - 6; montagem: encher até A - 25, caldo dedo=nao, hot-melt para poliolefina/selagem. Biblioteca: swap_ids troca também cor_de (E0045 regenerada, geometria igual).

## Rodada 2
VINCO APROVO, CORTE APROVO (recomendou R1,5 – aplicado), ARTE APROVO, INVESTIGADOR de acordo. **APROVADO.**
Ideias: abas laterais na tampa (resolve também a diferença tampa x orelhas), trava sem etiqueta, janela na tampa; sufixos E/D dos ids das orelhas (nota).
