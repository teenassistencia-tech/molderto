# X0007 Caixa Empilha-Trava – banca completa (29/11/2026, 18h17)
Decisão: **aguardando teste do Paulo** (5/5 de acordo na volta 2).
Ideia do inventor (rodada do inventor de domingo 18h17): lingueta trapezoidal no topo das laterais + entalhe na borda de baixo; caixas de mesma base empilham e travam. Projetada sobre o corpo tipo correio sem cola (caixa_parede_dupla); lingueta cortada do papel da faixa do topo + lateral interna; entalhe na borda da tampa.
## Volta 1
- Vinco REPROVO: lingueta de 1 camada entorta numa freada -> lingueta DUPLA; profundidade 0,9 mm dos entalhes apertada -> 1,5-2; vinco do topo terminando no corte da lingueta racha -> parar 1 mm antes.
- Corte REPROVO: pontes de 3 mm entre a janela de empilhar e as fendas do fundo -> >= 6 mm; janela da tampa em canto vivo sobre o vinco da aba -> +1 mm e R1 nos 4 cantos; cantos vivos da janela de baixo -> R0,4.
- Arte REPROVO: logo principal na tampa (coberta na pilha) -> FRENTE; faixa lateral da tampa inteira no JSON.
- Inventor APROVO (lingueta >= 25, entalhe w+2). Investigador: princípio em patentes expiradas (US6247593, US6938820, US5549241, US9522761); execução nossa não achada -> pode seguir como Exclusiva; patente fraca.
## Correções
Lingueta dupla (LE/LD, 180°, desce 8 mm); vinco_recuo 1 mm nas faixas do topo e na lateral interna; linguetas das laterais internas a 1/4 e 3/4 (ponte 12,9 mm no P); w = mín(40; 0,2L; ponte >= 6), mínimo 25 (L >= 130); folga 1 mm por lado; janelas 1,8 mm; janela da tampa +1 mm na aba com R1; janela de baixo R1,5/R0,5; logo na Frente, tampa secundária (verniz). Faixa da tampa mantida como 1 painel (janela = corte fechado vira furo no 3D; dividir abriria ilha no contorno) – arte aceitou.
## Volta 2
Vinco APROVO (ressalva: metade de dentro fica no entalhe da lateral interna, rigidez ~2x; medir no teste; correções A/B anotadas; vinco duplo na ponta em produção). Corte APROVO. Arte APROVO (LE/LD -> só cor, aplicado). Investigador DE ACORDO. Inventor APROVO (sugere seta na tampa indicando o encaixe). Teste automático OK (erro 0,40) nos 3 tamanhos; pilha virtual: lingueta passa 8,0 mm da tampa, folga 1,5 mm no entalhe.
## Anotado
Teste físico: torre de 3 com 1 kg, 15°, empurrão ~5 N; 10 ciclos; faixa da tampa em 2 pedaços. Ideias: bases diferentes empilhando (P sobre G), seta de encaixe na arte. Biblioteca: vinco_extra sem recuo (2º trecho do vinco faixa/lateral interna).
