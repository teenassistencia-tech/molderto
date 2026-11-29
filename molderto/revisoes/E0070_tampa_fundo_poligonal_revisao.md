# E0070 Caixa tampa e fundo poligonal (sextavada / oitavada) – banca 28/11/2026 19h17

Exemplos: 80x80x40, 120x120x50, 180x180x70 (n=6 e n=8). Teste automático OK em todos (montagem por planos3d, erro 0,40 mm = aba a t por dentro da vizinha; tol 0,90).

## Rodada 1
- VINCO: REPROVO. (1) dobra da aba no vértice exato: sem recuo d = t/sen(360/n) a aba força o canto, estufa ~0,5 mm e come a folga da tampa → recuar a parede k na ponta da aba; (2) aba da tampa pequena com tampa de 18 mm → hmin 20 (n=6) / 26 (n=8); (3) aviso de fibra: até 350 g ou contra-vinco.
- CORTE: APROVO. Contorno fechado, V de refugo 60°/45°, canal 3 mm, cola recuada 2 mm, ponta da aba ≥ 6 mm, aproveitamento 71–81%. Sugestões: arcos R1,5 com mais segmentos/arco verdadeiro (pendência de biblioteca); vinco da base para 0,5 mm antes do vértice; nesting intercalado.
- ARTE: APROVO. para_cima certo em todas as faces (fundo visto por baixo, nomes esq./dir. trocados), sangria/margem 3 mm, faixa visível do fundo sob a tampa, area_logo dentro da área segura. Ressalvas: 'visivel' não sai no JSON (biblioteca); 80x80x40 n=8 faixa do fundo estreita.
- INVESTIGADOR: IGUAL (Pacdora "Polygonal box with lid" / "Hexagon box with lid"; estrutura comum ECMA, pode fazer igual). FALTA: n=3 e n=4, tampa em cone (ideias).

## Correções aplicadas
1. Recuo d = t/sen(360/n) (0,46 mm n=6 / 0,57 mm n=8) na ponta da aba de cada parede; parede vizinha inteira; check novo.
2. hmin da tampa 20 / 26 mm.
3. Material 300–350 g (acima disso, contra-vinco).
4. Vinco da base das paredes para 0,5 mm antes dos vértices.
5. Nota na montagem: degrau de d mm pode ser curva fechada na faca de aço (corte r2).

## Rodada 2
- VINCO: APROVO (muda de opinião). CORTE: APROVO (o degrau d já separa os vincos; recuo de 0,5 inofensivo). ARTE: APROVO (reconferidos os 7 JSON).
- RESULTADO: APROVADO 4/4. 24 modelos (MD-1590 a MD-1613).

## Ideias anotadas
n=3 (triangular) e n=4; tampa em cone poligonal; visor no topo da tampa; arco verdadeiro/DXF; nesting intercalado; aviso no site quando a faixa visível do fundo < 15 mm.

# Variação n=3 (triangular) – mesma rodada 28/11 19h17
- Rodada 1: VINCO APROVO (recuo d = t/sen120 vale; aba lisa no canto de 60°; ressalvas: folga 1,5 mm, pré-dobra 120°, aviso de espaço morto). CORTE APROVO (canal 3,2 mm que abre 21°, aproveitamento 60–66%) mas pediu C <= 150 para n=3. ARTE APROVO (para_cima, area_logo centrada no triângulo, faixa do fundo). INVESTIGADOR IGUAL/MELHOR (Pacdora só tem triangular de 1 peça tuck 114070 e "Triangle box"; estrutura comum).
- Correções: C <= 150 (n=3); folga total 1,5 mm (n=3); passos de montagem (pré-dobra; C = círculo interno, lado = 1,732 C).
- Rodada 2: vinco, corte e arte mantêm APROVO. 8 modelos MD-1622 a MD-1629.
- Ideias: triangular 1 peça com tampa encaixada; nesting em pares girados 180°; area_logo mais larga deslocada para a frente.
