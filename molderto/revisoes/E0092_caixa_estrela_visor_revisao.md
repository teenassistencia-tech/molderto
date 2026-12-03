# E0092 – Caixa estrela + VISOR na tampa – revisão da banca

Data: 03/12/2026 (rodada 2h17, noite 02–03/12). Status: **APROVADO** (vinco, corte, arte e investigador: APROVO nas 2 voltas).

## Variação
- `visor=nao|estrela|redondo` (janela no topo da tampa, painel B da peça "tampa"). visor=nao = JSON/SVG IDÊNTICOS ao aprovado (conferido nos 4 exemplos).
- Faixa da logo (area_logo explícita) EMBAIXO: altura max(20; 0,13 C), a faixa mais baixa com largura ≥ max(50; 0,40 C) (5 pontas: entre as pernas, acima da reentrância de baixo; 6 pontas: atravessando as 2 pontas de baixo dos lados; sobe até 3 mm se alarga). Aviso "marca curta / 1 linha" quando < 60 mm.
- estrela: topo recuado com moldura uniforme m = max(11; 0,07 C) (zona com m+0,05), cortado 4 mm acima da faixa da logo, cantos R3 → janela pega a ponta de cima e os 2 braços. Gargalo mínimo 16 mm.
- redondo: maior círculo da mesma zona, r ≤ 0,30 C (96 segmentos).
- Mínimos: estrela C ≥ 120; redondo C ≥ 150 (5 pontas) / 140 (6 pontas).
- Acetato PET 0,15–0,2, 6 mm maior que a janela, colado por DENTRO depois de montar a tampa (receita da E0093 visor). `parametros.visor.acetato_poligono` no referencial da faca. Material 350 g.
- Exemplos: 120/160/200 estrela, 160/200 redondo (5 pontas); 160 estrela e 140 redondo (6 pontas). Teste automático OK em t 0,4 / 0,45 / 0,5.

## Rodada 1 (todos APROVO com ressalvas)
- VINCO: t 0,4 x 350 g; só 1,6 mm de cartão livre entre ponta do dente (8,4 mm do vinco) e janela em C ≤ 142 → moldura mín 11; citar acetato ~2 mm atrás da faixa da logo.
- CORTE: faltava borracha de expulsão dentro da janela; menor segmento 0,300 (no limite) → dmin 0,5; moldura medida 9,98 < 10 → zona com m+0,05.
- ARTE: nota "cor passa 1 mm no refugo" contradizia a sangria (= janela) → tirar; logo da 120 (53,8 mm) → aviso de marca curta. W1/W2 ambas "FRENTE" (estrutura base, sem bloqueio).
- INVESTIGADOR: Pacdora não tem estrela com janela (só janela retangular em caixas comuns); mercado tem, sem regra publicada; nossa receita é própria e mais completa.

## Correções aplicadas
1. Moldura m = max(11; 0,07 C); zona com m + 0,05 (moldura medida 11,03–14,03).
2. _limpa(dmin=0,5) + check do menor segmento ≥ 0,5 (medido ≥ 0,579).
3. Nota de arte "a sangria para exatamente na borda da janela" + aviso de logo curta.
4. Montagem: acetato ~2 mm atrás da faixa da logo; C < 150 cola de acetato em volta toda; faca com borracha/espuma DENTRO da janela (refugo inteiro, sem microponte); gerar com o t real do cartão 350 g (0,45–0,5).

## Rodada 2
- VINCO, CORTE, ARTE, INVESTIGADOR: APROVO.

## Fila (investigador)
tampa toda transparente; estrela pequena no centro da tampa; janela coração (Dia das Mães/Namorados); janela na parede lateral; acetato colado com a peça aberta (industrial); pontas 4 e 8.
