# Biblioteca molderto.py – 04/12/2026 rodada 00h17

## 1. Legenda do PDF em cor de referência (pendência nº 1 da banca de corte, E0095)
- Antes: amostras "Corte", "Picote", "Vinco", "Vinco reverso" e "Meio-corte V" da legenda desenhadas em 0/100/100/0, 100/0/0/0 e 0/50/100/0 (cores de produção) na camada Textos → CAM/plotter que separa por cor poderia cortar/vincar a legenda.
- Agora: CUT_L 0/70/70/12, FOLD_L 70/0/0/12, VCUT_L 0/35/70/12 (só na legenda). Rodapé: "Amostras da legenda em cor de referencia; faca = so camadas Corte e Vinco".
- Regressão: 95 estruturas × P/M/G → 281 JSON e 281 SVG idênticos à biblioteca anterior; PDF varrido por camada (OCG): 0 ocorrências de cor técnica fora de Corte/Vinco/VincoReverso/Picote/MeioCorteV (biblioteca anterior: 550, todas em Textos).

## 2. buf_in – buffer negativo robusto (achado na regressão)
- shapely 2.0.6 (wheel, GEOS 3.11.4): Polygon do fundo triangular da E0053 (ponta truncada de 2 mm) com buffer(-3) → vazio (também com join round/mitre e com orient). buffer(-1) funciona. E0053 quebrava ao gerar o PDF (area_segura vazia → IndexError) nos 3 tamanhos.
- buf_in(g, d, join_style): faz o buffer normal; só se sair vazio, refaz em n passos de d/n (n = 2, 4, 5, 6, 8, 10, 12). Usado no teste 6 (arte dentro da faca), em _secao6_arte e em _art_faces (área segura e "visivel").
- Resultado: E0053 P/M/G e n=5/6/8 teste OK; área segura do fundo = igual ao exemplo aprovado de 28/11 (exemplos\E0053_piramide_poligonal_60x60x70.json). Demais estruturas idênticas (o caminho novo só roda quando o buffer sai vazio).
- Mudança não estrutural (não mexe em corte/vinco/montagem) → sem banca; regressão automática completa.
