# E0116 – Display de chão com prateleiras (expositor de papelão) – banca 12/12/2026 23h17

Estrutura: FDU de papelão ondulado. CORPO sem cola (costas + 2 laterais + 2 colunas de frente; costas sobem como testeira), TESTEIRA INTERNA separada em gancho (painel impresso para o cliente + faixa 2t + 0,5 + aba de 60 mm por fora das costas), N PRATELEIRAS sem cola (frente rolada travada no fundo; abas laterais/trás com linguetas de pendurar que dobram 90° para fora e entram em fendas das laterais/costas), RODAPÉ em tubo colado sob a prateleira de baixo. Exemplos P 300x250x1000 (3 prat.), M 400x300x1400 (4), G 500x350x1600 (5), t 3.

## Rodada 1
- VINCO – REPROVO: prateleira não monta com as linguetas já dobradas (largura 427 > 400); bate 0,5 mm atrás na prateleira de cima (gap_b); vinco perto da fenda da frente; Tl_s esquecia 1,5t; linguetas de trás com onda no sentido fraco (nb = 3 a partir de C 350).
- CORTE – REPROVO: raiz das linguetas sem raio (26–30 cantos vivos por prateleira); canto vivo topo da lateral x costas; folha do corpo G 1329 x 2393 → separar a camada interna; aproveitamento 75–79 %; fendas laterais wt + 4; folga vertical da fenda; trava da frente fraca (lingueta t + 1,5).
- ARTE – REPROVO: pontas da frente da prateleira e do rodapé atrás das colunas; pé da testeira coberto pela aba de trás; verso kraft visível não declarado; evitar texto em volta das fendas; AE/AD/AT só cor; TI com papel "reforco".
- INVESTIGADOR – APROVO: tipo comum de POP (uso livre); Pacdora só mostra displays de degrau/"multi-tier" (FEFCO 0840/0960), sem FDU paramétrico com testeira/rodapé; nosso igual ou melhor; mais pedido: testeira separada trocável, apoio sob prateleira, peg/gancho, cascata; mercado usa BC 6–7 mm para 1,4–1,8 m; 5–10 kg/prateleira.

## Aplicado após r1
Montagem reescrita; fendas za = zc − t/2 − 0,5 / zb = zc + t/2 + 4,5; gap_b = 2,5t + 1,5; Tl_s = 1,5t + 13; nb = 3 a partir de C 350, wt ≥ 30 em t ≥ 4; testeira interna em peça separada (corpo M 1105 x 1600, G 1329 x 1850, 91–92 %); raiz das linguetas com quarto de círculo R1; R2 no topo lateral x costas; frente rolada com lingueta t + 4 e fenda wtf + 2 até wV + t + 2; evitar_texto nas pontas atrás das colunas, no pé da testeira e 15 mm em volta das fendas; AE/AD/AT só cor; verso visível declarado.

## Rodada 2
- CORTE – APROVO (contornos válidos, pontes ≥ 2, sem canto vivo; G só em plotter/mesa).
- ARTE – APROVO (ajustes: verso visível estruturado; faixa das costas coberta pela aba TO) → aplicados (params.faces_verso_visivel; evitar_texto Ho + 3 no topo das costas).
- INVESTIGADOR – APROVO (material: B até 1 m, C até 1,2 m, BC acima; nomes de busca) → aviso_site e material dos modelos ajustados.
- VINCO – REPROVO: gancho com faixa t + 0,5 não abraça a costas (precisa 2t + 0,5); abas deitadas para fora não cabem (dobrar para DENTRO sobre o fundo e girar AT e depois AE/AD); costas/testeira zb + 5,5; AE/AD terminam em By − t/2 − 1; fendas da testeira descontando t/2; lingueta da frente apoiava no rodapé (Dr = By − 4).
- Aplicado tudo; conferência do vinco: APROVO. Ajustes finais do vinco (posição das fendas laterais com o novo yb; metadado z da testeira) aplicados.

## Resultado
APROVADO (vinco, corte, arte; investigador APROVO). Teste automático OK (P/M/G, t 3 / 5 / 6,5, 250x200x700 e 600x450x1700 com 5 prateleiras). 25 modelos MD-3336…MD-3360 testados em t 3 e na espessura do material.
Fila (variações futuras): apoio central sob a prateleira (vão > 400), prateleira em cascata/inclinada, painel com furos para gancho (peg), display 2 faces, carga 5–8 kg com parede dupla.
