# Correções de biblioteca – 28/11/2026 (rodada 09h17, modo fim de semana)
Prioridade 1 da revisão geral de 27/11 (a rodada da noite 27-28 não rodou). Todas as 53 estruturas regeneradas (P/M/G = 159 arquivos), teste automático OK em todas.

## O que mudou
1. Aba de pó de tampa encaixada (molderto_pecas): do lado da tampa com painel vizinho, a aba começa 1,5 mm depois da quina (vinco junto). Fim da lasca de 21,8° x 0,4 mm. Afeta E0002, E0003, E0014, E0020, E0036, E0038, E0046, E0048, E0050, E0051...
2. Tampa encaixada em ONDULADO (E0035, E0036): profundidade = L + min(t/2; 1 mm) (antes L). Cartão continua L.
3. E0046 fecho flor: pétala da Lateral direita vai até o centro real ((C+t)/2 de altura, ponta a (L+t)/2 do canto da Frente). Antes 0,225 mm curta.
4. E0004: Fundo 2 termina 1,5 mm antes da quina da Frente. E0021: abas de cola da Parede verso param 1,5 mm abaixo da dobradiça da tampa.
5. Fundo automático (E0005, E0029, E0035, E0038, E0050, E0051): borda da abinha de cola a >= 20° da aba grande (antes V de refugo de 6-17°).
6. JSON corte: 'contorno_fechado', 'trajetos_faca' (rede unida; trechos < 2 mm emendados no vizinho), 'microcortes_soltos'.
7. Arte: face principal sem area_logo ganha 'area_logo' automática (retângulo deitado 1:1 a 3:1, centrado, alinhado ao para_cima; 'area_logo_auto'); sangria recorta áreas proibidas + 'poligono_sangria_furos'; E0043 face sem a faixa de sobreposição (art['poligono']); E0039/E0045 ids PE/PD batendo com os nomes (Piece.swap_ids).
8. E0037 pirâmide: vincos do leque param 2 mm antes do vértice.
9. Teste automático novo: reprova microcorte solto < 1 mm, V de refugo < 20° no contorno, area_logo da face principal nula ou fora da área segura.

## Banca (3 especialistas; investigador não se aplica a correção interna)
- VINCO, volta 1: APROVO tudo. Melhorias: tampa ondulado L + min(t/2; 1) por causa da onda B (APLICADA); recuar também a aba de pó da LD na ponta livre (não aplicada: ponta livre sem vizinho).
- CORTE, volta 1: aprovou 1, 4, 5 mas REPROVOU pela varredura: V de refugo de 6-17° no fundo automático (E0005/E0029/E0050). Corrigido (item 5) -> volta 2: APROVO (V agora 22-23°, varredura limpa, 1442 -> 1271 trajetos). Obs.: 25° seria mais confortável (anotado).
- ARTE, volta 1: REPROVOU a logo automática (quadrado encostado no canto). Corrigido (retângulo até 3:1 centrado) -> volta 2: APROVO (153 faces principais, todas dentro da área segura, centradas). Melhorias anotadas: retângulo em pé nas faces altas (garrafa); furo da tag E0024 em 'poligono_sangria_furos'.
- Decisão: tolerância do teste 3D continua t + 0,5 (erros de 2t em E0004/E0017/E0044 são escalonamento proposital de camadas); E0051 está em 0,40 mm.
