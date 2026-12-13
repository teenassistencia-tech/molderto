# E0117 – Display de balcão em degraus (escada, 2 a 4 níveis) – revisão da banca
Data: 13/12/2026 00h17 (noite 12–13/12). Status: **APROVADO** (vinco, corte e arte APROVO; investigador APROVO).

## Estrutura
Display da E0030 (bandeja colada de 4 cantos, frente baixa, laterais em rampa, testeira dupla travada por linguetas em fendas do fundo) + 1 a 3 DEGRAUS soltos, cada um bandeja colada de 4 cantos (molderto_pecas.bandeja, ECMA B) montada de boca para baixo (fundo = piso impresso, parede da frente = espelho). Nível 1 = fundo do display. Degrau k: largura por fora C − 4, profundidade L/n − 0,5, altura k·h; h auto = floor((altura da lateral na face da frente do degrau − t/2 − 3)/k). Variações: niveis=3|2|4; degrau=auto|mm; frente; testeira. Micro-ondulado E 1,5 (grande: onda B 3,0).
E0030 ganhou parâmetros opcionais _wV/_cs (padrão = aprovado; JSON da E0030 conferido idêntico nos 3 tamanhos). Na E0117: faixa do topo da testeira 2,5 mm (t + 1,0) sem chanfro (degrau reto 90°, vinco recua 1 mm).

## Rodada 1
- Vinco REPROVO: folga lateral 1 mm → 2 mm; degrau rente à rampa (descontar t/2 + 3); onda dos degraus; borda solta (fita dupla-face obrigatória).
- Corte REPROVO: V agudo 45° no chanfro da faixa da testeira; faixa de 2 mm p/ onda E; pontes; arcos; raio das linguetas; recuo da cola; folha; onda; cantos.
- Arte REPROVO: espelho do degrau 2 meio escondido (visivel + evitar_texto); posicao_pecas sem transformação explícita/sem display; nota do espelho; notas das laterais.
- Investigador APROVO c/ ressalvas: tipo comum (acrílico e PDV de papelão), Pacdora sem escada (só double-layer); pede tamanho maior, 4 níveis, aba de contenção, DXF, 3D.
## Aplicado
C − 4; h auto com margem; niveis 2–4; G 380x300x150; faixa 2,5 sem chanfro; visivel/evitar_texto nos espelhos k ≥ 2; transformações explícitas; notas; params.onda, nivel_1, carga (onda B no grande), ficha_faca (pontes/arcos pelo faquista); fita dupla-face obrigatória.
## Rodada 2
Vinco APROVO (corrigir texto da onda nas laterais – aplicado); Corte APROVO (fila da biblioteca obrigatória antes de faca de aço: pontes, arcos, raio de lingueta 1,5, recuo de cola, cantos de bandeja, disposição por chapa comercial / legenda sem A4–SRA3); Arte APROVO (z do display até a testeira – aplicado); Investigador APROVO (aba de contenção = 1ª variação futura; DXF; prévia 3D no site).
## Teste
5 exemplos + 25 modelos (MD-3361…MD-3385) OK (erro de montagem 1,5 < tol 2,0), sem repetidos.
