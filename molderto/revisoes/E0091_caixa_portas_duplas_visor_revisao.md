# E0091 Caixa de portas duplas – variação VISOR (02/12/2026, rodada 05h17)

Variação nova: `visor=nao|retangular|redondo` (janela na porta da frente DF, acetato PET colado por dentro, 8 mm de sobra).
Com visor a logo principal passa para a porta de trás (DV); DF vira moldura (só cor/padrão).
Regressão: visor=nao → JSON e SVG IDÊNTICOS ao aprovado (6 casos: P/M/G × lingueta/fita).
Teste automático: OK em todos os exemplos (erro de montagem 0,45 mm, tol 0,95) e nos 25 modelos novos.

## Rodada 1
- VINCO: APROVO c/ ajustes – colar acetato DEPOIS de pré-dobrar; acetato a 3 mm da dobradiça; janela larga com fita afunda (limitar largura ou PET 0,2); desenhar acetato na faca.
- CORTE: APROVO c/ ressalvas – janela 175 mm larga demais (margem lateral max(12; 0,15·Bx)); círculo 64 lados → arcos (cosmético).
- ARTE: REPROVO – area_logo automática da DV descentrada e perto do laço (fita+visor); notas DF/DV/PF.
- PACDORA: APROVO – Pacdora só tem porta dupla como mockup rígido; janela deles é genérica (tuck-end, flip-top…). Comum de mercado, nada exclusivo deles.

## Aplicado
- Acetato: 3 mm da dobradiça, ≥ 4 mm das abas de ponta (margem lateral max(12; 0,15·Bx)), 2 mm da borda livre / do furo da fita. Checks automáticos.
- Montagem: vincar e pré-dobrar, desdobrar, só então colar o acetato (PET 0,2 com fita).
- DV com fita+visor: area_logo largura toda, 19 mm da borda livre, 3 mm da dobradiça (espelho da regra da DF).
- Notas de arte DF/DV/PF; nota params.visor corrigida.
- Limites (erro explicado): janela mín. 25×20; redonda Ø25. L ≥ ~83 (lingueta) / ~112 (fita); redondo L ≥ ~93 / ~122.

## Rodada 2
- VINCO: APROVO final (acetato desenhado na faca fica para quando houver camada de montagem não impressa).
- CORTE: APROVO final.
- ARTE: APROVO final.
- PACDORA: mantém APROVO.

## Fila (pedidos da banca)
1. Tamanho da janela como parâmetro (largura, altura, raio, com margens mínimas).
2. Janela nas 2 portas (meia janela espelhada).
3. Oval/coração; visor na parede da frente; fecho ímã/adesivo; janela sem acetato.
4. Biblioteca: camada de montagem não impressa (contorno do acetato); círculos como arcos; zona evitar_texto do laço maior (±35 mm).

STATUS: APROVADO (variação). Modelos MD-2309…MD-2333 (25).
