# E0095 – Caixa caixão + VISOR na tampa – revisão da banca

Data: 04/12/2026 (rodada 5h17, noite 03–04/12). Status: **APROVADO** (vinco, corte, arte e investigador: APROVO, 2 voltas).

## Variação
- `visor=nao|caixao|cruz` (janela no topo da tampa, painel B da peça "tampa"). visor=nao = JSON/SVG IDÊNTICOS ao aprovado (P/M/G).
- caixao: contorno da tampa recuado de moldura m = max(10; 0,07 C), só na parte da cabeceira (base da janela a 42% do comprimento, a partir dos pés), cantos R3.
- cruz: cruz latina na mesma zona; barras max(16; 0,20 C); braço a 30% do topo (lado da cabeceira), ≤ 0,75 do comprimento da cruz e ≤ 0,70 C; cantos de dentro e de fora R3; reamostrada (menor segmento 0,84 mm).
- Plaquinha da logo (area_logo) 4 mm abaixo da janela (lado dos pés), altura max(20; 0,12 L); erro explicado se < 40 mm de largura (C pequeno).
- Acetato PET 0,15–0,2, 6 mm maior que a janela, colado por DENTRO depois de montar a tampa (por cima dos dentes), `parametros.visor.acetato_poligono` no referencial da faca. Material com visor: 350 g.
- Checks novos no teste: moldura, acetato ≥ 3 do vinco, janela ↔ plaquinha ≥ 4, menor segmento ≥ 0,3, plaquinha na área segura, nenhum trecho < 16 mm.
- Exemplos 70x140x35, 100x200x45, 150x300x60 (caixao e cruz). Varredura 354 combinações sem falha. 25 modelos testados em t 0,4/0,45 (50/50 OK).

## Rodada 1 (todos APROVO com ressalvas)
- VINCO: acetato passa ~4 mm sobre o verso dos dentes (aceito, como E0093; montagem já diz); cola do dente até a ponta (2 mm da janela) → parar 1 mm antes (BIBLIOTECA).
- CORTE: micro-segmentos 0,33–0,40 na cruz → reamostrar ≥ 0,8; path da janela sem id (BIBLIOTECA).
- ARTE: nota "cor pode passar 1 mm" incoerente com sangria = janela → tirar; seta "para cima" dentro da janela (BIBLIOTECA).
- INVESTIGADOR: Pacdora "coffin box template" tem 7 caixões, nenhum com janela; cruz = diferencial nosso. Estrutura comum.

## Correções aplicadas
1. Cruz reamostrada (_limpa dmin 0,8): menor segmento 0,84 mm.
2. Nota da face B: "sem tinta na janela (a sangria para na borda da janela)".
3. m = 10 mantido (igual E0093).

## Rodada 2
- VINCO, CORTE, ARTE, INVESTIGADOR: APROVO.

## Pendências de BIBLIOTECA (todas as facas com dentes/visor)
cola do dente parar 1 mm antes da ponta; id do visor no SVG; seta "para cima" fora do furo; visor caixão com menor segmento 0,58 (reamostrar como a cruz, opcional).

## Fila (investigador)
janela coração / lápide (arco) / oval; berço para doces; exportar DXF.
