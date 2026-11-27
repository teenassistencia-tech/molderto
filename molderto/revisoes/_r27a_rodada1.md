# Banca 27/11 rodada 1 – pareceres (volta 1) e correções aplicadas

## LOTE A
### E0035 papelão fundo automático (0711/0713)
- VINCO: REPROVO – [BLOQUEIA] abas grandes FV/FF sem recuo junto à dobra (221,5 mm num vão de 220): recuar t/2+0,5. [MELHORIA] chanfro 1,25 na abinha; vinco duplo nas diagonais em onda B; topo 0713 = itens da E0036.
- CORTE: REPROVO – [BLOQUEIA] entalhe de largura zero (8°) entre aba grande e abinha diagonal: fenda 2t de fundo reto, aba grande em x = vinco − 2t em toda a altura, R1 na ponta. [MELHORIA] microentalhe 21,8° na raiz da aba de pó (0713); aviso de chapa ≥ 1,1 m no 300.
- ARTE: APROVO – [MELHORIA] abinhas FCLE/FCLD aparecem por baixo: lado impresso "só cor" em vez de proibido; margem 5 mm junto a vinco no ondulado.
- INVESTIGADOR: IGUAL (estrutura) – falta 3D/mockup, seletor de onda, medida interna/externa, presets; ideia 0712.
- APLICADO: aba grande recua t/2+0,5 do lado livre e 2t (fenda de fundo reto que começa no vinco da aba) do lado da abinha, vertical em toda a altura, R1 na quina da fenda; eixo do vinco da aba = trecho entre os recuos. FCLE/FCLD em visivel_so_cor (só o "recebe cola" continua proibido). Topo 0713 com tampa de ondulado (itens da E0036).

### E0036 papelão tampa encaixada (0215)
- VINCO: APROVO – [MELHORIA] passagem da lingueta nt = 1,5t+1; folga e = t/2+1; Tk = máx(15; mín(30; 0,2L+6)); recuar aba de pó t/2 dos 2 lados. (Considera certa a tampa com profundidade L.)
- CORTE: APROVO – [MELHORIA] tampa com profundidade L+t (hoje L); recuo t/2 da aba de pó do lado da Frente; microentalhe 21,8° na raiz da aba de pó; lingueta 25 mm em C ≥ 250 ou onda B.
- ARTE: APROVO – [MELHORIA] margem 5 mm junto a vinco no ondulado; tampa T1 como opção de face da logo.
- INVESTIGADOR: IGUAL – faltam fendas de trava em ondulado (já existem: cortes de 6 mm nas pontas do vinco da lingueta), 0216, seletor de onda.
- APLICADO: tampa de ondulado na biblioteca (opção ondulado=True; cartão sem mudança): e = t/2+1, Tk = máx(15; mín(30; 0,2L+6)), nt = 1,5t+1.
- EM DISCUSSÃO: profundidade da tampa L (vinco) × L+t (corte).

### E0037 pirâmide
- VINCO: APROVO – [MELHORIA] vértice (vincos param 2 mm antes ou furo Ø1,5); cola começa em s0 = G(1/sen θv − 0,9)+2; subir 1t o vinco das abas de pó.
- CORTE: APROVO – [MELHORIA] girar o leque para caber em folha menor (110 → A3; 80 → quase A4); furo 3 mm no vértice; cola a 12–15%.
- ARTE: REPROVO – [BLOQUEIA] para_cima do Fundo invertido. [MELHORIA] area_logo na Frente.
- INVESTIGADOR: IGUAL/MELHOR (fundo que reabre) – faltam 3/6/8 faces, tronco, fecho de pétalas, furo para pendurar.
- APLICADO: para_cima do Fundo invertido (topo do texto para a Frente); cola começa em mín(0,22e; G(1/sen θv − 0,9)+2) (testado: aba inteira dentro do Verso em 8 medidas).

## LOTE B
### E0038 caixa com alça
- VINCO: REPROVO – [BLOQUEIA] ponte furo↔fenda 1,97 mm e furo↔vinco 4,28 no 80x50x80: Hc mín 42 ou hh = mín(20; Hc − Tt − 12), ponte ≥ 5 e ≥ 8. [MELHORIA] topo da alça da Frente 1 mm abaixo; fenda a Tt − 5; fundo automático como padrão em caixas grandes.
- CORTE: REPROVO – [BLOQUEIA] mesma ponte (≥ 5 mm, Hc ≥ 38); [BLOQUEIA] fenda 1,5 mm R0,75 não sai em faca: 3 mm R1,5 ou corte simples. [MELHORIA] V de 12° FV × abinha (recuar 2 mm); lasca 22° T2 × aba de pó; R1 na base da lingueta; aviso plotter 12".
- ARTE: APROVO – [MELHORIA] sombra da lingueta dobrada sobre a alça da Frente fora da área segura; lingueta só cor; alça só cor quando a faixa < 8 mm.
- INVESTIGADOR: IGUAL – faltam janela, fundo 1-2-3, preset cupcake; melhor: alça reforçada, aba de conforto, trava de gancho.
- APLICADO: Hc = máx(42; mín(60; 0,3C+12)); fenda 3 mm R1,5 a Tt − 5 abaixo do topo da alça da Frente; topo da alça da Frente 1 mm abaixo; furo com altura calculada (ponte ≥ 5 até a fenda, ≥ 8 até o vinco; assert no gerador); sombra da lingueta = evitar_texto na alça da Frente; fundo automático: aba grande recua 2 mm do lado da abinha.

### E0039 bandeja inclinada
- VINCO: APROVO – [MELHORIA] pouso da aba 3 mm abaixo da borda (hoje 5); alívio Ø1 no pé.
- CORTE: APROVO – [MELHORIA] canal aba × parede de 2,0 mm: 0 ou ≥ 3; lascas 0,15 mm² a 25°; alívio R0,5 no fim do vinco da aba.
- ARTE: REPROVO – [BLOQUEIA] nenhuma face principal_logo: Parede frente.
- INVESTIGADOR: IGUAL – faltam cantos sem cola (gusset), borda dobrada, divisória, respiro, presets.
- APLICADO: principal_logo = Parede frente; canal aba × parede 3 mm.
- EM DISCUSSÃO: pouso 3 mm (vinco) × 5 mm (hoje): com 3 mm o vinco da aba cai dentro do raio R3 da borda (tangente ~3,9 mm) e o teste reprova.

### E0040 hambúrguer concha
- VINCO: APROVO – [MELHORIA] tampa 2t maior para assentar por fora; lingueta a 2δ − 2°; vinco largo na dobradiça; pouso 3 mm.
- CORTE: REPROVO – [BLOQUEIA] fenda 1,5 mm R0,75: 3 mm R1,5. [MELHORIA] canal 2 mm → 0 ou ≥ 3; R1,5 na base da lingueta; 130 não cabe em SRA3.
- ARTE: REPROVO – [BLOQUEIA] sombra da lingueta (≈ 33 × 14 mm) sobre a Parede frente do fundo marcada como segura.
- INVESTIGADOR: IGUAL – faltam cantos sem cola, respiro, trava dupla, trava diagonal genérica, tampa chanfrada/janela.
- APLICADO: fenda 3 mm R1,5; sombra da lingueta + 1 mm = evitar_texto na Parede frente do fundo (a área segura desconta +3 mm); canal 3 mm.
- EM DISCUSSÃO: tampa 2t maior (vinco) – borda deixa de bater com a do fundo na dobradiça.

Novos arquivos regenerados em /home/claude/Molderto/exemplos/ (mesmos nomes); todos passaram no teste automático.
