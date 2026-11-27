# E0038 – Caixa com alça (gable / casinha) – revisão 27/11/2026 (rodada 20h48)
## Volta 1
- VINCO: REPROVO – ponte furo↔fenda 1,97 mm e furo↔vinco 4,28 mm no 80x50x80 (rasga). Melhorias: topo da alça da Frente 1 mm abaixo; fenda a Tt − 5; fundo automático padrão em caixas grandes.
- CORTE: REPROVO – mesma ponte; fenda fechada de 1,5 mm R0,75 não sai em faca de aço (3 mm R1,5). Melhorias: V de 12° FV × abinha; lasca 22° T2 × aba de pó; R1 na base da lingueta; aviso de plotter 12".
- ARTE: APROVO – melhoria: sombra da lingueta dobrada sobre a alça da Frente fora da área segura; lingueta só cor.
- INVESTIGADOR: IGUAL – faltam janela, fundo 1-2-3, preset cupcake; melhor: alça reforçada (dobra dupla), aba de conforto, trava de gancho.
## Correções
- Hc = máx(42; mín(60; 0,3C+12)); furo com altura calculada: ponte ≥ 5 mm até a fenda e ≥ 8 mm até o vinco (assert no gerador).
- Fenda 3 mm R1,5 a Tt − 5 abaixo do topo da alça da Frente; topo da alça da Frente 1 mm abaixo (volta da lingueta em 2 camadas).
- Sombra da lingueta = evitar_texto na alça da Frente; fundo automático: aba grande recua 2 mm do lado da abinha.
## Volta 2
- VINCO APROVO (pontes 8,5/5,5 – 10,75/7,75 – 15,75/12,75 mm; lingueta entra ≥ 5,5 mm). CORTE APROVO (fenda 3,0 R1,5; canal do fundo automático sumiu). ARTE APROVO. INVESTIGADOR: IGUAL, mais confiável no plotter.
## Decisão: APROVADO. Ideias: 4 → 5 mm entre fenda e topo no 80x50x80, lasca 22° na aba de pó, R1 na base da lingueta, lingueta em visivel_so_cor, fundo automático padrão em C ≥ 120, janela, fundo 1-2-3, alça reforçada, aba de conforto, preset cupcake com berço.
