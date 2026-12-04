# E0019 Envelope + VISOR (janela) – banca 04/12/2026 01h17

Variação: visor=nao|endereco|retangular|redondo (janela na Frente; filme acetato/PET/glassine colado por dentro com 8 mm de sobra).
- endereco: janela padrão 90x45 a 20 mm da esquerda e 15 mm de baixo (fixo); encolhe só em envelope pequeno (largura ≤ 0,45 W; altura ≤ H − 45).
- retangular / redondo: janela central para mostrar convite/foto; faixa de logo acima da janela.
- Recusa envelope pequeno demais (janela < 30 x 25 mm). visor=nao: JSON/SVG/PDF IDÊNTICOS ao aprovado (aba reta e bico, 3 tamanhos).
- Testes: teste automático OK em P/M/G × 3 visores + 220x1x110 bico + 297x5x297 + 100x0x62/110x0x60/120x1x80; 25 modelos × t 0,12/0,15/0,2 = 75/75 OK.

## Rodada 1
- VINCO: APROVO – recuo de baixo 15 fixo (filme estava a 4,5 mm do vinco da aba de baixo); círculo com mais lados; rótulo fora da janela.
- CORTE: REPROVO – (P1) abas laterais dobradas tapariam o visor; (P2) círculo com 72 lados fixo; (P3) id do visor no SVG, rótulo/seta no furo; (P4) borracha de expulsão e emenda da lâmina.
- ARTE: APROVO – sangria 3 mm para dentro do furo (biblioteca); nota com posição da janela no cartão; rótulo/seta fora do furo.
- INVESTIGADOR: APROVO – estrutura comum de mercado (Pacdora só cita "window envelope" e tamanhos DL/C5/C6/#10; não publica faca); nosso é mais completo. Fila: presets DL/C5/C6/#10, janela americana, janela à direita/dupla/livre, marca da cola do filme.

## Correções aplicadas
- y0 = 15 fixo e 90x45 a 20 mm sempre que cabe (filme a 7 mm do vinco).
- P1 respondido: abas LE/LD dobram para trás e colam na aba de baixo; o cartão entra ENTRE a Frente e esse conjunto → atrás da janela fica o cartão (como envelope comercial). Passo de montagem: "cartão encostado na Frente, na frente das abas laterais".
- Círculo com nº de lados pela flecha ≤ 0,01 mm, múltiplo de 4 (pontos 0/90/180/270).
- Montagem: borracha de expulsão/pino no visor; emenda da lâmina em trecho reto (redondo: 0/90/180/270).
- Nome "FRENTE" movido para a faixa da logo (label_dy); nota da Frente com a posição da janela medida no cartão e folga 3+L (deixar 5 mm para dentro).

## Rodada 2
- CORTE: APROVO (retirou P1). VINCO: APROVO. ARTE: APROVO. INVESTIGADOR: APROVO. → APROVADA 4/4.

## Pendências de BIBLIOTECA (todas as facas com visor; regressão geral)
1. Sangria 3 mm para DENTRO dos furos de visor (poligono_sangria_furos = janela encolhida 3 mm).
2. Seta "para cima" fora do furo (centroide da área segura com furos).
3. id do caminho do visor no SVG (ex.: visor_<peça>).
4. Marca "cola no verso" (verde tracejado) da sobra do filme.

## Fila
Presets DL/C5/C6/#10 com janela americana (~29x114 a 22/13); janela à direita; janela dupla; janela de posição livre (x, y, largura, altura).
Modelos: MD-2536…MD-2560 (25).
