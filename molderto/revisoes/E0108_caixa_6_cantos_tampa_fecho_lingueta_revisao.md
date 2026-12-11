# E0108 – Caixa de 6 cantos com tampa articulada – variação fecho=lingueta – revisão da banca

Data: 11/12/2026 05h17 (noite 10–11/12). Status: **APROVADA 4/4** (vinco, corte, arte, investigador) na rodada 2.

## Variação
- fecho=nao|lingueta (padrão nao). Lingueta LT na borda livre da saia da frente: largura wt = clamp(0,35 × largura da tampa; 20; 50), limitada a passar >= 6 mm das abas de canto (mín. 16); comprimento 12 mm (cartão) / max(15; 10 + 3t) (t >= 1); chanfro de entrada, cantos R4; raiz com ombros R1 côncavos (vinco wt + 2, estreita para wt 1 mm acima, a parte larga fica no vão f + t/2 antes da parede).
- Dobra 90° para DENTRO e entra numa fenda horizontal da Parede frente, centrada na altura da borda da saia (h abaixo do topo): fenda wt + 2 × max(3,5; t + 2), pontas totalmente redondas. Trava por geometria (lingueta atrás da parede impede a tampa de subir); abre puxando a saia para fora.
- Com o fecho: dedo = nao (a lingueta ocupa o centro); saia auto limitada a parede − 12; tampa=total recusada com mensagem clara; A mínimo 24.
- Arte: LT só cor (cor de SF sólida até o corte) com poligono_sangria próprio; fenda = furo da PF + área proibida (cor de fundo passa por cima = sangria).
- 3D: plano extra 'lingueta' (z = −Hw + h; o modelo monta de cabeça para baixo), LT em fora_ok.

## Teste automático
P 100x100x40, M 150x120x50, G 220x180x70, 300x250x100 t1,5, 100x100x24, 60x60x30, 62x62x30, 400x400x200 t1,5, visor retangular/redondo, tampa 30: todos OK (erro 0,4 mm cartão; 1,5 mm t1,5 / tol 2,0). Conferência extra: lingueta no plano da borda da saia, dentro do x da fenda; entra 10,2 mm (cartão) / 10,0 (t1,5). Pontes da fenda: topo 14,25/18,25/26,25; vinco da base 22,45/28,45/40,45. Sem fecho o gerador é idêntico ao aprovado.

## Rodada 1
- VINCO: APROVO c/ ressalvas (frestas de 1 mm da dobradiça; aba de trás a 3,0 mm da saia lateral; chanfro real 1,44).
- CORTE: REPROVO – cunhas de 1,5 mm nas abas de cola (base), picotes de 1 mm na dobradiça (base), fenda 3,0 no limite → 3,5, canto vivo côncavo na raiz da lingueta → R0,5–1.
- ARTE: APROVO c/ ressalvas – fenda sem sangria; lingueta sem polígono de sangria; rótulos do PNG sobrepostos.
- INVESTIGADOR: APROVO – tipo comum (diecuttemplates becf 11a0e / 21712 / 2170a: tampa articulada com lingueta em fenda da parede da frente); Pacdora tem "box with lid" e FEFCO 0427, sem igual a esta; não é desenho exclusivo; variação futura com ombros de trava.

## Aplicado
1. Ombros R1 côncavos na raiz da lingueta (vinco wt + 2).
2. Fenda 3,5 mm (t + 2 em ondulado), pontas R1,75.
3. LT com poligono_sangria + regra de cor; nota de sangria na fenda.
4. Itens da BASE (cunhas das abas de cola ECMA B, frestas de 1 mm da dobradiça, aba de trás a 3,0) → pendência de biblioteca para toda a família (E0012/E0021/E0056/E0108), aceita por corte, vinco e investigador.

## Rodada 2
Vinco APROVO, Corte APROVO (com a pendência de biblioteca registrada), Arte APROVO, Investigador APROVO.

## Pendências
- BIBLIOTECA (bandeja ECMA B): aba de cola com trecho reto >= 3 mm antes do chanfro; fresta da dobradiça com ponta R0,5 ou furo 1 mm; aba de trás a 4 mm da saia lateral.
- PNG: rótulo "LOGO (principal)" sobre o nome da Tampa; rótulos sobre as setas; nome PAREDE FRENTE encostando na fenda.
- Fila: fecho=lingueta+ombro (retenção em ondulado), lingueta dupla em tampas largas.

## Modelos
MD-3211…MD-3235 (25, todos teste OK, sem C;L;A;variação repetidos). Nomes de busca: caixa com tampa e trava, tampa articulada com lingueta, caixa de 6 cantos com fecho.
