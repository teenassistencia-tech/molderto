# E0050 Caixa para garrafa com calço de gargalo: revisão da banca (27/11/2026, rodada das 3h17)

Exemplos: 62x62x230 (long neck), 80x80x305 (vinho 750), 94x94x315 (espumante), 80x80x305 com visor redondo. O corpo é a faca aprovada da E0005 (fundo automático). O calço é a peça nova. Teste automático OK (erro 0,40, tolerância 0,90).

## Rodada 1
- **VINCO: REPROVO.**
  - 4 alívios não abrem o furo: no long neck, d=26 abre cerca de 26,9 mm, menos que a tampinha de 32.
  - Ombro em 0,65A deixa as pernas soltas de 20 a 25 mm.
  - A garrafa cheia (1,3 a 1,8 kg) passa do limite do cartão 350 g.
- **CORTE: REPROVO.**
  - O furo de 26 não passa a tampinha; sobrava uma aba de 0,4 mm que rasga.
  - Pediu furo automático >= 33 ou 8 alívios.
  - Pernas em 0,74A.
  - Aviso de folha SRA2 ou plotter de 24".
  - Espumante pede micro-ondulado.
- **ARTE: APROVO.** Melhorias:
  - sangria nas bordas livres da plataforma;
  - tipo "furo", com a cor entrando 3 mm;
  - area_logo na frente.
- **INVESTIGADOR: IGUAL no corpo / MELHOR no calço.** O Pacdora não mostra calço de gargalo. É estrutura livre. Faltam:
  - presets por garrafa;
  - janela;
  - alça;
  - versão de 2 garrafas;
  - hexagonal.
- **Ajuste anterior à rodada 1:** a 1ª versão tinha 4 pernas em cruz (474 x 474 mm). Virou 2 pernas por aproveitamento de folha.

## Correções aplicadas
- Furo automático >= 33 mm (33 / 33,6 / 38).
- 8 alívios a cada 45°, de até 5 mm. Checagem nova: abertura 2(d/2+sl)cos22,5 >= 33. No 62 dá 39,9 mm.
- Ombro automático 0,74A, com a instrução "meça onde o gargalo tem d mm".
- Material: para A >= 300, triplex 400-450 g ou micro-ondulado E.
- Aviso de folha.
- Texto das pernas corrigido.

## Rodada 2
- Vinco, corte e arte: APROVO. Investigador: MELHOR no calço / IGUAL no corpo.
- **Fórmula da checagem:** corte e investigador apontaram que ela mostrava o limite (33) e não o valor real, e que misturava raio com diâmetro. O cálculo já era 2(...), e o texto agora mostra a abertura real.
- **Furo de 38 no espumante:** dá até cerca de 4 mm de jogo. Aceito.

## Decisão
APROVADO.
- **Discordância:** nenhuma depois das correções.
- **Pendências de biblioteca:** sangria da plataforma e tipo "furo" na arte.
- **Presets por garrafa:** vinho, espumante, cachaça, azeite, long neck, gin, whisky, licor, 102x102x381 e versões com visor. Entraram no MODELOS.csv.

## Ideias
- Recorte de dedo na tampa.
- Alça.
- Versão de 2 garrafas.
- Hexagonal.
- Fundo encaixado para pouca quantidade.
- Pernas cruzadas.
- Parâmetro "tipo de tampa" (coroa, rolha, rosca).

## Teste físico
- O calço passa pela tampinha?
- As pernas ficam no fundo?
- A caixa de 400 g aguenta o vinho cheio?
