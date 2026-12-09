# E0105 – Caixa organizadora com divisórias e tampa (sem cola) – revisão da banca (09/12/2026, rodada 05h17)

Categoria: Papelão ondulado. Corpo + tampa = E0104 (aprovada); NOVO = divisória em grade (colmeia) de tiras encaixadas (desenho da E0025) no mesmo ondulado.
Exemplos: P 300x220x180 (grade 3x2), M 390x300x260 (4x3), G 460x330x250 (4x3); variações testadas: grade=3x2, grade=2x2, alca=nao. Teste automático: todos OK (erro de montagem 0,00).

## Rodada 1
- VINCO: APROVO com ajustes – (1) falta indicação da onda nas tiras (onda na VERTICAL); (2) "10 mm abaixo da alça" ignorava o fundo (tira apoia em z = t) e o furo interno 94x34.
- CORTE: REPROVO – (1) fendas somavam exatamente H com fundo redondo R2 → interferência ~1,3 mm no cruzamento (topo desnivelado): cada fenda H/2 + 1; (2) seta de onda; (3) tiras repetidas aparecem 1 vez: dizer quantidades; (4) faca plana numa fila de 2946 mm: empilhar/separar as tiras.
- ARTE: APROVO – face principal continua a Frente do corpo; fendas das tiras como evitar_texto; tiras só cor. Obs.: poligono_sangria das tiras (não bloqueia).
- INVESTIGADOR: APROVO – tipo comum de mercado (organizadoras e caixas de garrafa com colmeia; Pacdora tem storage/archive box e inserts, não exclusivo); nosso conjunto igual/melhor (alça nas 2 camadas, tampa sem cola, grade dimensionada pela alça). Sugestões: grade assimétrica, kit de colmeia para garrafas, tiras baixas.

## Correções aplicadas
- Fendas = H/2 + 1 cada (soma H + 2). M: tira 141,5, fendas 71,75 + 71,75.
- Altura da tira = centro da alça − 17 − 10 − t (topo 10 mm abaixo do furo INTERNO). P 73,5 / M 141,5 / G 133,5; sem alça A − 5. Mínimo 70 mm (caixas baixas: alca=nao).
- Nomes na faca "Divisória longa - CORTAR N - onda na vertical" / "Divisória curta - CORTAR N - onda na vertical"; JSON parametros.copias e parametros.onda_divisoria; montagem cita as quantidades e a onda.
- Layout: tiras empilhadas junto da tampa (faca M 2905 x 835 no total; corpo sozinho 1479 x 835).
- Nome curto: "Caixa organizadora com divisórias e tampa (sem cola)".

## Rodada 2
- VINCO: APROVO. CORTE: APROVO (fendas 71,75 + 71,75 = H + 2 conferido no JSON). ARTE: APROVO. INVESTIGADOR: APROVO.
- Resultado: APROVADA 4/4.

## Pendências (biblioteca, não geram faca errada)
- Seta de onda desenhada na faca (a biblioteca não tem); poligono_sangria das tiras em visivel_so_cor; legenda/título largo cortado no PNG (igual E0104).
- 3D: a grade não entra na montagem virtual do corpo (posição só em parametros.posicao_uso).
- Ideias: grade assimétrica; tiras baixas; kit só de colmeia para garrafas.
