# Lote 27/11 4h17 – 2 estruturas para a banca

## E0051 – Caixa milk (caixa de leite de festa / gable top). Cartão 300–350 g, t = 0,4.
Arquivos: exemplos/E0051_caixa_milk_{50x50x80, 65x65x110, 80x80x160, 70x50x110_fundo-automatico}.{png,svg,json,pdf}
- Corpo colado (aba de cola no Verso -> por dentro da Lateral direita). Vinco de OMBRO reto em volta, em A + 3t.
- Acima do ombro: Frente e Verso viram TELHADOS (45° no auto; vinco a vinco = raiz((L+t)²/4 + h²) − t/2) e em cima a CRISTA (aleta) de f = max(18; min(24; 0,1(C+t)+14)) mm.
- Laterais acima do ombro = oitão REBAIXADO de caixa de leite: triângulo central (OT, base = L+t, altura = telhado) dobra para dentro e o ápice vai à cumeeira recuado (L+t)/2;
  os 2 triângulos de canto (CA/CB) deitam por baixo dos telhados (vincos diagonais; a diagonal para 2 mm antes do vértice de 5 vincos do canto);
  em cima de cada triângulo de canto, meia crista (KA/KB) – a crista da lateral dobra ao meio (vinco vertical no meio) e fica entre as cristas da Frente e do Verso (4 camadas nas pontas).
  L <= C obrigatório (com C = L os ápices dos dois oitões se encontram no meio, igual à caixa de leite real).
- Fechamento SEM cola no topo: 2 furos Ø5 alinhados nas 4 camadas (no centro de cada meia crista), ponte 8 mm até o vinco da cumeeira; fita/laço, cordão ou ilhós/colchete.
- Fundo: encaixado (ECMA A20, tampa + lingueta + abas de pó) ou automático (crash lock, A >= 0,75L + 10) – mesmo código da E0038 aprovada.
- Ângulos do topo calculados pela geometria final (busca numérica); teste 3D por planos (telhados, oitões rebaixados como planos internos, crista fora do corpo).
- Arte: Frente principal (area_logo no corpo), Verso, laterais (corpo), 2 telhados, 2 oitões (triângulo inclinado visível), 2 cristas (com furos = proibido). Cantos e meias cristas = escondido.
- Uso: festa (lembrancinha), doces, kits; tamanhos P 50x50x80, M 65x65x110, G 80x80x160.

## E0052 – Forminha de doces 4 pétalas (forminha para doces finos). Papel 150–180 g ou cartão 240–250 g, t = 0,25. SEM cola.
Arquivos: exemplos/E0052_forminha_petalas_{25x25x16, 32x32x20, 45x45x24, 32x32x20_borda-reta, 40x25x18_inclinacao-10}.{png,svg,json,pdf}
- Fundo C+t x L+t; 4 paredes abrem para fora com inclinação φ (padrão 20°, 5–30); parede na faca = A/cos φ; os lados das paredes são cortados na linha do canto 3D
  (do pé até o topo, abrindo A·tan φ para cada lado), então paredes vizinhas se encostam quando abertas (canto do topo coincide no 3D).
- Borda: pétala (arco com flecha 0,22 da largura do topo, pontas R1) ou reta.
- Canto do fundo: alívio em arco R0,75 (O1,5) – sem V vivo no pé; fresta no pé do canto = 1,06 mm, some no topo.
- Arte por fora, "para cima" = boca da forminha; parede da frente = principal.
- Uso: brigadeiro/doce fino (25x25x16), doce fino maior/trufa (32x32x20), bombom grande/camafeu (45x45x24).
