# E0080 – Porta-garrafas com alça central (basket carrier) – banca 29/11/2026 12h17

Tamanhos de exemplo: 192x128x90 (6 long necks), 128x128x90 (4 long necks), 210x140x70 (6 latas 350 ml) em micro-ondulado E (t 1,5); 118x118x65 (4 latinhas) em cartão 400 g (t 0,6).
Estrutura (kit de 4 peças): bandeja ECMA B colada nos 4 cantos; alça central de parede dupla (2 lâminas, vinco largo de 180° no topo, coladas pelo verso) com furo de mão nas 2 lâminas e abas coladas no meio das paredes E/D; 1 ou 2 divisórias encaixadas por fendas.

## Rodada 1
- VINCO: REPROVO.
  - (1) Aba da alça a 2 mm da parede: no meio de PE/PD o vão é C+2t → Wc = C−1.
  - (2) Vinco duplo de 1,5 mm racha em onda E → 2t ou um vinco largo de canal ~4 mm.
  - (3) Ponte de 15 mm sobre o furo é fraca → 22 mm, furo 100x30 R15.
  - Nota: long neck pede alça de ~210.
- CORTE: REPROVO.
  - (1) Alça curta, igual ao vinco.
  - (2) Canto vivo aba/corpo → alívio, vinco 2 mm antes, pé com chanfro.
  - (3) d_top ≥ 20.
  - (4) Fendas t+1,0 (mínimo 1,6) / 2t+1,0, boca com chanfro de 2 mm.
  - (5) Cartão só para D ≤ 58; exemplo de 128 em onda E.
- ARTE: REPROVO.
  - (1) Furo de mão fora do no_art: a logo cobria o furo.
  - (2) Alvos das abas trocados (na bandeja vista por baixo, PD = parede esquerda).
  - (3) Nota de P2: "girada 180°, não espelhada".
- INVESTIGADOR: estrutura COMUM de mercado.
  - O Pacdora tem: 6-pack com alça, porta 4 FEFCO 0717/0723/0724, bandeja com alça, cesta.
  - Falta: basket peça única com fundo automático, lingueta de conforto, divisória presa, parede alta, 2/12 unidades.
## Correções aplicadas
- Wc = C−1, com folga aba-parede de 0,5 (check novo). Células = (C−1−(nc−1)t)/nc.
- Topo: UM vinco largo de 180° (JSON vincos[].largo).
- Furo 100x30 R15 a 22 mm (cartão 18).
- Alça auto = max(2,35A; A+85), limitada a A+160.
- Aba: chanfro de 45° no encontro com o corpo, pé sobe t+1 com chanfro, vinco para 2 mm antes nas 2 pontas, canto externo R3.
- Fendas 2,5 / 4,0 (cartão 1,6 / 2,2), boca de 2 mm.
- Cartão só com D ≤ 58.
- Arte:
  - furo de mão proibido, com sangria_entra (a sangria entra 3 mm no refugo);
  - area_logo manual na faixa entre a parede e o furo;
  - alvos E→PD, D→PE;
  - nota de P2.
- D máx sem o desconto −t quando a garrafa não toca a aba de canto (pedido do vinco na r2).
- Linha na montagem para o plotter (roda de vinco 2x).
- posicao_pecas no JSON.
## Rodada 2 e volta final
- Vinco: APROVO. Aceitou o chanfro e o vinco largo.
- Corte: APROVO. O chanfro é o alívio certo; vinco 2 mm antes.
- Arte: APROVO, após area_logo manual e sangria no furo.
- Investigador: concorda em deixar como ideia o que é de outra família. Achou IGUAL, e MELHOR em pontos (parede dupla colada nas 2 pontas, folga controlada, D calculado, cartão restrito).
**Resultado: APROVADO 4/4.** 22 modelos MD-1921 a MD-1942. Retirados por peso (> 4 kg): 6 x 600 ml e 6 x 500 ml de vidro.

## Ideias (não aplicadas)
- Basket carrier PEÇA ÚNICA com fundo automático e divisórias da própria alça (estrutura nova).
- Lingueta de conforto no furo de mão.
- Divisória presa à parede.
- Versões 2 e 12 unidades; parede alta (até o ombro).
- Ficha do site: "montagem manual / kit de 4 peças".
