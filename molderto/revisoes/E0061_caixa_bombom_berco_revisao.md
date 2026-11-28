# E0061 Caixa de bombom / trufa com berco (tampa e fundo) - banca 28/11/2026 12h17
Tampa e fundo E0007 + berco-guia furado E0022 (altura 12 mm).
## Rodada 1
- VINCO: APROVO - check "A - berco >= 20" nao media nada -> "doce mais alto = A - 3"; furo auto 30,5 so serve para forminha n. 4 (n. 5 fica presa ~4 mm acima do fundo: d >= 34 e passo >= 42).
- CORTE: APROVO - pernas R2, pontes 5/7 mm, plataforma entra com ~0,3 mm por lado.
- ARTE: APROVO com ressalva - furos do berco nao ligados ao painel P no JSON (3D teria que deduzir pelo corte); mesmo caso da E0059.
- INVESTIGADOR: IGUAL (estrutura comum). Falta: janela na tampa, luva+gaveta, tampa livro, divisorias cruzadas, poligonais.
## Correcoes
Check e params.altura_max_doce = A - 3; texto forminha n. 4 / n. 5 (d = 34, passo >= 42); arte.visivel_so_cor[P].furos no JSON (biblioteca: Piece.translate move 'furos'); mesmo campo na E0059 (so o JSON muda).
## Rodada 2
VINCO APROVO. CORTE APROVO. ARTE APROVO (ressalva resolvida, furos batem com corte.extras). INVESTIGADOR APROVO.
## Resultado: APROVADO (4/4). Fila: janela na tampa (prioridade 2 do investigador).

# VARIACAO visor=nao|retangular|redondo (janela no topo da tampa) - banca 28/11/2026 13h17
Janela no topo da tampa (B da peca tampa), margem max(10; 0,12 x menor lado), faixa da logo junto da frente = max(20; 0,3 By); acetato 6 mm maior.
## Rodada 1
- VINCO: APROVO - janela longe de vincos (>= 10 mm; acetato >= 4 mm do vinco); recomenda 350 g na janela grande (150x115: moldura ~14 mm).
- CORTE: APROVO - raios R4, redondo 72 lados, borda >= 10 mm, sem canto vivo.
- ARTE: APROVO - logo 72x21,7 / 107x32 / 142x32 mm dentro da area segura, 3 mm da janela; obs.: fileira da frente fica sob a faixa (escolha de produto).
- INVESTIGADOR: IGUAL/MELHOR (Pacdora lista window box, sleeve, flip-top livro/escada; nao cita tampa e fundo com janela). Falta: flip-top livro/escada, coracao, trapezio, divisorias.
## Correcoes
Material 350 g quando ha janela e max(C,L) >= 140.
## Rodada 2
VINCO APROVO. CORTE APROVO. ARTE APROVO. INVESTIGADOR de acordo (estrutura comum).
## Resultado: VARIACAO APROVADA (4/4). 8 modelos (MD-1414 a MD-1421).
