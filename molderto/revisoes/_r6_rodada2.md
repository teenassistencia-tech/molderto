# Rodada 6 – volta 2 (pareceres da volta 1 resumidos + correções já aplicadas e testadas)
## Pareceres da volta 1
- VINCO: APROVO as 5. Melhorias: E0026 fendas no topo da tampa (avisar ou tampa=lisa) e tampa total sem pegada (meia-lua R12);
  E0027 luva em ondulado: aba de cola não cabe entre Base e Lado da emenda (Base = Ws + t, Lado = Hs); E0028 dA 6 cobre as fotos (15–20), quebrar vinco nos 2 sentidos, verso sem face de arte;
  E0029 borda solta abre (colar, recuo 2 mm), vinco largo na dobra 180; E0030 ordem do texto de montagem, onda vertical na testeira, frente auto sem t/2.
- CORTE: APROVO as 5. Melhorias: E0026 meia-lua na tampa total, aviso de chapa; E0027 sem pegada no modo dedo-nao/recorte-nao; E0028 alívio Ø2 na raiz das paredes, 100x100x100 passa 3,8 mm do A3, dA 0,15A;
  E0029 aba de cola sobe até 1 mm do vinco da borda (empilha) -> terminar em Hh − hb − 1; E0030 canto agudo 71° da lateral sem raio -> R3 atrás / R2 na frente, onda não indicada.
- ARTE: APROVO E0026, E0027, E0029, E0030; REPROVO E0028 [BLOQUEIA]: com a caixa aberta só aparece o verso do papel e ele não existe como face; camadas cobrem as de fora.
  Melhorias: interior misto (PEI/PDI) só cor; E0027 meia-lua nas 2 pontas deixa a gaveta entrar ao contrário; E0030 logo só na faixa de cima da testeira.
- INVESTIGADOR (Pacdora: páginas montadas em JavaScript; usou páginas públicas /tools/<tipo>-template): E0026 IGUAL/MELHOR, E0027 MELHOR, E0028 FALTA só variações (poligonais, C≠L), E0029 IGUAL (borda = melhor), E0030 IGUAL.
  Faltam no catálogo: travesseiro, gable com alça, poligonais com tampa, janela em gaveta/tampa e fundo, blind box.
## Correções aplicadas (teste automático OK em todos os exemplos regenerados)
- E0026: tampa=total ganha meia-lua de dedo (R 12–15, quinas R2) na Frente e no Verso da tampa; nota das 4 fendas no topo na face da logo; laterais internas da tampa = só cor; montagem "frente com frente".
- E0027: luva em ondulado (t ≥ 1): Base = Ws + t e Lado da emenda com altura cheia Hs; recorte=frente (padrão, só na ponta da frente) | ambas | nao; texto de montagem diz o lado da frente e, sem pegada, "empurrar pelo fundo / fita de puxar".
- E0028: dA = max(10; 0,15A); passo 1 "quebrar o vinco nos 2 sentidos"; NOVAS faces de arte do LADO DE DENTRO (lado='verso', polígono da parede, para_cima na faca com a caixa ABERTA = topo da imagem para o fundo,
  imagem espelhada em X no verso); camadas de fora: verso só na faixa que fica descoberta (Hw − (Hin − passo)); fundo interno da última camada também é face; faces de fora das camadas internas com nota
  "só aparece em pé durante a abertura". Biblioteca: _art_faces aceita para_cima_plano e lado; evitar_texto do lado impresso não corta o verso; PDF/SVG não desenham as faces de verso (só JSON).
- E0029 (borda=dobrada): aba de cola lateral termina em Hh − hb − 1; borda colada (cola no verso, recuada 2 mm do vinco), dobrar e colar antes de fechar o corpo.
- E0030: lateral com R3 no canto de cima/trás e R2 no de cima/frente (abas de cola de trás terminam 4,5 mm abaixo, as da frente 1,5); frente auto = mesma regra do manual (+ t/2);
  montagem reescrita (abas para dentro, cola, lateral por fora); "onda vertical na testeira"; logo da testeira só na faixa de cima (altura da testeira acima das laterais), parte de baixo evitar_texto.
## Anotado como ideia (não aplicado nesta rodada)
tampa=lisa sem fendas (E0026), janela em gaveta/tampa e fundo, luva + 2 gavetas, fita de puxar; alívio Ø2 na raiz das paredes da explosão; explosão poligonal e C≠L verificada; cachepô afunilado, furo de dreno, alça;
display com berço/furos e 2 degraus, testeira recortada; vinco largo na borda 180 (E0029); aviso de chapa grande no site.
