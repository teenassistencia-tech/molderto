# E0071 Caixa coração + berço – CONSERTO "berco: cordas do alto" (09/12/2026, rodada 08/12 23h17)

## Pedido (site, TRABALHO_DEZEMBRO_2.md, rodadas 18h15/20h15/22h15 de 08/12)
O gerador falhava com berço em tamanhos isolados: 100x85 t0,4; 100x92 t0,4 (MD-2914, ficou FORA do site); 190x162 t0,4/0,45; 190x175 t0,45; 240x204 t0,4.

## Causa
Ponto flutuante: um vértice do arco do lóbulo ficava a < 0,02 mm da corda horizontal do alto. Ele entrava como "chave" (não podia ser removido pela limpeza de segmentos < 1 mm), e o pedacinho de 0,04 mm entre ele e a ponta da corda contava como mais uma "corda" (3 ou 4 em vez de 2).

## Conserto (só em E0071_caixa_coracao.py, função _berco; biblioteca sem mudança)
Só quando a contagem dá ≠ 2: encosta na corda (y = yc) os vértices a < 0,02 mm dela, tira duplicados e junta os colineares (cada corda fica só com as 2 pontas). Medidas que já passavam seguem o caminho antigo → byte a byte iguais (regressão: 178/178 casos que passavam, SVG+JSON idênticos; modelos MD-2913…2937 com t 0,4/0,45/0,5).
Mudança geométrica nos casos consertados: ≤ 0,05 mm na ponta da corda (sem efeito na faca). Não é mudança estrutural (mesmo desenho aprovado 4/4 em 08/12 05h17) → sem nova banca.

## Teste
- Casos do site: 100x85 t0,4/0,45, 100x92 t0,4, 190x162 t0,4/0,45, 190x175 t0,45/0,5, 240x204 t0,4 → gera e teste automático OK (3/3/3/14/14/14/14/21 furos).
- Varredura C 85–245 passo 10 × L/C 0,85/0,88/0,95/1,0 × t 0,35/0,4/0,5 (204 casos): ZERO "cordas do alto".

## Pendências achadas (já existiam antes, NÃO são do conserto)
- "ponte furo-borda >= 5 mm (medido 4,98)" em 180x153 t0,45 e 235x207 t0,5 (círculo de 64 lados x buffer de 5,0): passar a 5,03 no buffer dos centros (muda bytes de todos os berços → fazer com regressão e banca de corte).
- C 80–85 com L/C ≥ 0,95 (e 80x74 t0,5): testes de medida da tampa/fundo falham (coração pequeno e alto) – limitar L ≤ 0,93 C quando C < 90 ou aviso na página.
