# E0123 – Caixa fatia de pizza (triangular, tampa articulada) – revisão da banca (14/12/2026 01h17)

Escolha: lacuna do investigador (Pacdora mostra "pizza slice box" em /tools/pizza-slice-boxes; tipo comum de mercado – pizza slice clamshell – sem desenho exclusivo; nossa E0032 fatia de bolo fica em pé e é tuck end).

## Construção
- Fundo: trapézio isósceles = interno (C x L, ponta auto max(22; 0,15 L)) + e = 1,5t + 1 (cartão 1,5t + 0,5), mitra.
- Paredes A + t/2. Laterais recuadas t/sen(canto); abas de cola nas 2 pontas das Laterais dobram 180 − canto (M: 109,1° Costas / 70,9° Ponta) e colam por DENTRO das Costas e da Ponta; vinco da aba começa t + 1 acima da base; aparo por reta a partir do canto (V 25° Costas / 30° Ponta).
- Tampa = espelho do fundo presa no topo das Costas (vinco recuado 1 mm), recuada dl nas Laterais, avança t/2 na Ponta (assenta no topo da Ponta); 2 abas de encaixe (0,6 da parede, máx. 22) por dentro das Laterais, recuadas para não cruzar a dobradiça nem bater nas abas de cola (>= 2t + 1).
- dedo=sim: lingua semicircular R = min(10; ponta/2 − 3,5). respiro=sim: 2 fendas 28 x 5 (R2,5) a 18 mm da dobradiça, em ±¼ da largura (furos da Tampa no JSON).
- Teste: montagem por planos3d (erro = t, abas de cola a t da parede alvo); cobertura do topo = tampa + borda das Laterais (cover). Biblioteca: sem mudança (função _weld local no gerador insere as pontas dos vincos nos 2 polígonos – arestas inclinadas arredondadas deixavam fresta de 1e-5 e a união da faca saía MultiPolygon).

## Rodada 1
- VINCO: REPROVO – folga da aba de encaixe só 0,3 mm (dl = t + 0,3) → t + 1 ondulado / t + 0,5 cartão. Demais OK (ângulos 180 − canto, alturas, sem colisão 3D, onda paralela às Costas).
- CORTE: APROVO c/ ajustes – ombro da lingua de dedo 0,8–1,2 mm (→ rd = ponta/2 − 3,5); V do canto da Ponta 25° com gargalo 2,7 mm (→ 30°); ficha citava pontes inexistentes.
- ARTE: APROVO – Tampa principal, para cima = Costas, paredes de pé, esquerda/direita corretas, cola/abas escondidas.
- INVESTIGADOR: APROVO c/ ressalvas – rotular tamanhos pela fatia (P 165x130x30 = 1/8 de 30 cm, M 190x155x35 = 1/8 de 35 cm, G 270x200x40 = 1/8 de 40–46 cm); variação respiro; trava fraca (aba frontal).
## Aplicado
dl = t + 1 / t + 0,5; rd = min(10; ponta/2 − 3,5); aba da Ponta gap − 30; ficha: pontes 0,5–0,8 mm a definir pela faquearia; respiro=sim; SIZES novos. Trava frontal NÃO (Ponta 22–30 mm já recebe as 2 abas de cola) → fila.
## Rodada 2
VINCO APROVO; CORTE APROVO (respiro fechado, 15,5 mm da dobradiça; refugo da fenda pede borracha/punção); ARTE APROVO (logo auto acima das fendas); INVESTIGADOR APROVO (trava pode ficar na fila). **APROVADA 4/4.**

## Fila
lingueta de trava 10–12 mm na lingua de dedo; paredes inclinadas 5–8° para empilhar (cartão); arte por cima da fenda de respiro (anel branco ±1 mm).
Modelos: MD-3561…MD-3585 (25, export_all OK, sem nomes repetidos).
