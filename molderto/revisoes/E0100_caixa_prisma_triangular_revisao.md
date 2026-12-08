# E0100 Caixa prisma triangular deitada (tubo triangular) – banca 08/12/2026 02h17
Estrutura NOVA (Formatos especiais). Prisma de base triângulo isósceles DEITADO: Base na mesa, Frente (logo) e Costas inclinadas até a cumeeira; pontas triangulares = tampas encaixadas presas na Base, lingueta por dentro das Costas, aba de pó na Frente. Biblioteca molderto_prisma (família E0032/E0064). C = Base interna, L = comprimento, A = altura; inclinação 45–75° (equilátero A = 0,866 C); L ≥ 1,2 C. Variação visor=nao|retangular. Exemplos 40x160x35, 55x220x48, 80x300x70 + visor 55x220x48 e 80x300x70.

## Rodada 1
- VINCO: REPROVO. (1) lingueta (16 mm) descia por dentro das Costas e batia na aba de cola (emenda no canto Base/Costas); (2) P sem aba de pó (≈190 mm² < Amin 300) mas o texto mandava dobrá-la; (3) trava de fricção não engata no triângulo (sem aba de pó junto aos ombros).
- CORTE: REPROVO. (1) aba de pó do P; (2) degraus < 1 mm (escalonamento 1t) e vértices colineares; (3) sugestão de imposição girada 180°.
- ARTE: APROVO (sugestões: faixa da logo do visor 0,36 w; filete branco no visor; buffer(0) na sangria da Base).
- INVESTIGADOR: APROVO. Páginas públicas do Pacdora (triangle-box-dielines, polygonal-box-dielines, triangle-box-mockup) não mostram tubo triangular deitado com tuck; estrutura comum de mercado, uso livre; sem "Toblerone" no nome/arte. Fila: furo de gancho euro, picote de abertura, visor curto, mini 30x120x26.

## Correções
1. Emenda no canto Base/Frente (k0=1): aba de cola na borda da Frente, colada por dentro da Base; Costas livres para a lingueta.
2. molderto_prisma: parâmetro opcional Amin (padrão 300 inalterado; regressão SVG byte a byte igual em E0031/E0032/E0034/E0064). E0100 usa 120 mm²: P tem aba de pó (38,5 x 10,5 mm).
3. Variação trava retirada (texto sem promessa de travamento; recomendação de lacre com etiqueta).
4. Visor: faixa da logo max(25; 0,36 w).
5. Degraus de 1t / colineares: padrão da biblioteca (aceito na E0064) → pendência de biblioteca.

## Rodada 2
- VINCO: APROVO (aba de cola 119,7–119,8°, 2 mm das pontas; lingueta livre; aba de pó do P como batente; dobras somam 360°).
- CORTE: APROVO (com pendência: degraus < 1 mm e colineares em todas as prismas; raiz da lingueta a 2,78 mm do canto das Costas – 0,22 abaixo dos 3 mm, refugo aberto, sem risco).
- ARTE: REPROVO – com k0=1 a raiz da faca virou a Frente; para_cima_3d [0,0,−1] e setas erradas. Correção: para cima / para a frente reais calculados pela transformação da biblioteca (para_cima_3d = [0,868; 0; 0,497]; Frente [1,0], Costas [−1,0], Base [1,0], pontas [0,±1]). Volta 3: APROVO.
- INVESTIGADOR: APROVO.

RESULTADO: APROVADO (4/4). 26 modelos MD-2861…MD-2886 (todos com teste OK).
Pendências de BIBLIOTECA: suavizar degraus < 1 mm e limpar vértices colineares em todas as prismas (com regressão); raiz da lingueta ≥ 3 mm do canto em canto agudo; buffer(0) no polígono de sangria; arte avançar 1–2 mm dentro do visor; nota de imposição girada 180°; teste automático checar cosseno(para_cima da face, para_cima_3d) > 0,4.
Fila: gancho euro, picote de abertura (zíper como E0099), visor curto/central, fundo colado numa ponta.
Lição: em prisma deitado, mudar k0 muda a raiz da faca – recalcular para_cima_3d pela transformação, nunca fixar [0,0,−1]. Nota: E0032 (prisma triangular em pé) diz "secar achatado" – tubo de 3 lados não achata (conferir texto).
