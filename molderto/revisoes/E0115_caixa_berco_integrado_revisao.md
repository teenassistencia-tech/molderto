# E0115 – Caixa de tampa encaixada com berço integrado – REVISÃO (banca 12/12/2026 02h17)

**Status: APROVADO 4/4 (vinco, corte, arte, investigador) – rodada 2.**

## Estrutura
Corpo da E0002 (tampa encaixada reta ECMA A20.20.03.01; Tampa e Fundo saem do Verso; abas de pó; fendas de trava). No FUNDO a lingueta vira um calço em laço na mesma peça: Fundo (L) → Parede do berço (h, sobe rente por dentro da Frente e trava nas fendas como a lingueta) → Plataforma (L − t − 0,5, 1 a 3 furos redondos/quadrados, lado impresso PARA CIMA) → Perna (h − t/2, largura do berço − t, rampa de 2 mm a partir do vinco, raio 3 mm na ponta; encosta por dentro do Verso e apoia no Fundo). Todas as dobras do laço +90° no mesmo sentido. Largura do berço = C + t − 2e.
Parâmetros: C 30–250, L 30–150, A 60–300, t ≤ 0,7 (cartão). h auto = 30% de A (15–60), 12 ≤ h ≤ A/2. d = medida do produto (+1 mm de folga no furo). Furo: margem ≥ 8 mm até os vincos da plataforma; 2–3 furos: ≥ 6 mm na lateral e ≥ 12 mm entre furos (regra prática: C/L ≥ d + 19 com 1 furo).
Variações: furo=redondo|quadrado|nao; furos=1|2|3; d=auto|mm; h=auto|mm; visor=nao|retangular|redondo; trava=sim|nao (trava = fendas na lingueta da Tampa e na Parede do berço; a Perna só apoia).

## Teste automático
OK em P/M/G (50x50x100, 60x60x140, 90x90x180) e variações (furos 2/3, quadrado, nao, visor ret/redondo, trava nao, d=30, h=25): contorno fechado, sem sobreposição, vincos na divisa, medidas, montagem virtual 0,40 mm (tol 0,90; planos extras: plataforma y=h, parede z=−L, perna z=−(Wl−t−Lp)), furos como furos do painel BL, area_logo dentro da área segura.

## Banca
- Rodada 1: VINCO APROVO c/ 1 obrigatório (sequência de montagem não servia para caixa alta/estreita: laço armado não passa pela boca e gira em raio √(L²+h²) > L) + perna t mais estreita (aba de cola dentro da LD: folga 0,3) + perna h − t/2. CORTE APROVO c/ ressalvas (raio fixo 3; furo quadrado com d informado r ≤ 1; checks gravam margem medida; degraus de 0,4 herdados da E0002; folha A2 no limite no 90x90x180; aproveitamento 51–59%). ARTE REPROVO só na variação visor (area_logo da Frente descentrada 3,6 mm – polo de inacessibilidade do "U"). INVESTIGADOR APROVO (Pacdora sem equivalente público: "neck lock"/"inner locking perfume box" seguram pelo topo; tipo comum "integrated insert / inner platform"; pediu explicar "trava").
- Correções: montagem nova (laço em U inclinado em paralelogramo, entra pela boca de baixo girando o Fundo; "abertura do fundo virada para cima"); perna Wb − t com rampa 2 mm, h − t/2, raio 3; furo quadrado d informado r 1; checks com valor medido; area_logo explícita na faixa abaixo do visor, centrada; docstring da trava.
- Rodada 2: VINCO APROVO, CORTE APROVO, ARTE APROVO, INVESTIGADOR APROVO.

## Fila
- Investigador: furo estrela/dedos (tolerância de diâmetro); plataforma de gargalo no topo (neck lock); recorte de dedo na Tampa/Frente e fecho invertido; furos de diâmetros diferentes/deslocados (kits).
- Corte: folha mínima com pinça ≥ 10 mm (biblioteca: 90x90x180 cai no A2 sem pinça); estudo de 2 cópias por folha giradas 180°; degraus de 0,4 das abas de pó (herança do fecho; "continuação de lâmina").
- Arte: seta "para cima" do PNG da Plataforma desenhada sobre o furo (só conferência).

## Modelos
MD-3311…MD-3335 (25; testados em t 0,4 e no t do material, export completo OK).
