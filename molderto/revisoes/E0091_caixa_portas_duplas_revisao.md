# E0091 – Caixa de portas duplas (tampa de 2 portas) – revisão da banca (02/12/2026 04h17)

Estrutura: bandeja colada de 4 cantos (ECMA B) + 2 portas articuladas no topo das paredes da frente e de trás, que se encontram no meio (folga 0,8 mm); cada porta tem 2 abas de ponta por dentro das laterais. Fecho: lingueta (raiz sem vinco R1 + meio vinco sobre a fenda + ponta 6 mm) em fenda 2 mm da porta de trás, ou fita por 1 furo Ø5 em cada porta. C 60–350, L 65–300, A 25–150, cartão 300–400 g.

## Rodada 1
- VINCO: REPROVO – aba de ponta sem folga (vinco em x=t); porta sem apoio na borda das laterais; lingueta sem vinco bate no conteúdo.
- CORTE: APROVO c/ ajustes – raiz da lingueta 90° sem raio; fenda 1,5 mm no limite; degrau de t da bandeja; folha do G.
- ARTE: REPROVO – area_logo da DF na fita deslocada; faixa da fita não marcada; LG sem sangria/para_cima; composição do topo.
- INVESTIGADOR PACDORA: APROVO – Pacdora só tem MOCKUP de caixa rígida "double door" (pacdora.com/resource/rigid-box-packaging); nenhuma faca de cartão com 2 portas no topo. Estrutura comum de mercado (uso livre), desenho próprio. Pede depois: visor, ímã, alça, berço, proporções quadrada/alta.

## Correções
- Vinco da aba de ponta em xi = 1,5t + 0,5; porta passa sobre a borda das laterais (x = 0/Bx) fora das abas; passagem porta → aba em DIAGONAL de 1,5 mm (corte rodada 2: V de 21,8° do degrau reto eliminado; menor quina agora 73,7°).
- Lingueta: raiz sem vinco com raio interno R1; MEIO VINCO a 0,8 + 12 mm (sobre a fenda); ponta LP 6 mm R2,5; montagem avisa ~8 mm livres sob a fenda. Fenda 2 mm, pontas R1.
- Biblioteca molderto.py (só ACRÉSCIMO): painel com `meio_vinco` → tracejado curto 1/1 + rótulo "MEIO VINCO" no PDF, path id `meiovinco_…` com dasharray 1 1 no SVG, flag `meio_vinco` no JSON (vincos). Regressão: E0012 e E0077 JSON/SVG idênticos.
- Arte: fita → area_logo explícita da DF e faixas evitar_texto de 13 mm da fita; LG com so_cor_info (cor_de DF, para_cima, poligono_sangria); params.composicao_topo; PF com area_logo (2ª logo, prateleira).
- ficha_faca: meio vinco, degrau de t da bandeja, furador tubular. Chanfro das abas de ponta reduz em caixa pequena (mín. 2 mm).

## Rodada 2
- VINCO: APROVO (ajustes de texto/traço do meio vinco aplicados depois).
- CORTE: REPROVO (V 21,8° no degrau) → corrigido com diagonal → APROVO final.
- ARTE: APROVO (sugestão area_logo PF aplicada).
- INVESTIGADOR: APROVO.

Teste automático: OK nos 6 exemplos (P/M/G × lingueta/fita) e nos 26 modelos; erro de montagem 0,45 mm (tol 0,95).
**STATUS: APROVADO (4/4).**
