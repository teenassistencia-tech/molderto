# E0099 – Caixa blind box com fita de rasgar (zíper) – revisão da banca
Data: 08/12/2026, rodada 01h17 (noite 07–08/12). Categoria: Caixa surpresa. Status: **APROVADA 4/4** (2 voltas + confirmação do vinco).

## Estrutura
Corpo colado de 4 painéis (Verso | Lat. esq. | Frente | Lat. dir. + aba de cola) com fecho `colado` (seal end ECMA A40 nas 2 pontas, igual E0017 – caixa lacrada) ou `encaixado` (tampa encaixada reta ECMA A20, igual E0002 – recomenda selo adesivo). Fita de rasgar horizontal em volta do corpo: 2 linhas de picote 3×1 (régua por painel, traço de 3 mm centrado em cada vinco cruzado), faixa de 5 mm, centro a `ziper` = auto max(14; 0,25A) (12 a 0,6A) do vinco do topo da Frente. Lingueta de puxar na borda livre da Lat. dir.: micro-ponte 0,5 + 11,5 de corte nas 2 linhas; a aba de cola fica sem cola na faixa ±3 mm (cola em 2 áreas). A fita sai pela aba de cola (ponte 1 mm na ponta). Rasgando, o topo sai inteiro e a caixa vira potinho.
Exemplos: 50x50x70, 60x40x90, 80x60x120 (colado) + 60x40x90 encaixado. Teste automático OK nos 4 (montagem 0,8 mm colado = escalonamento 2t do seal end, igual E0017; 0,4 encaixado).

## Rodada 1
- **Vinco – REPROVO**: interrupção de 9 mm nos vincos cruzados (folga calculada com metade do traço) → parar a 1,0 mm de cada linha + vinco curto de 3 mm dentro da fita; pontes PZ apareciam como vinco no JSON → ponte:true; montagem: pré-dobrar cantos com polegar na fita; comentário de meia-lua não desenhada. Cola do anel de cima no P ~103 mm² basta (não reduzir reservas).
- **Corte – APROVO**: lingueta solta pode levantar na dobradeira-coladeira → micro-ponte 0,5 na borda; anotar picote por painel (corte 2,8–3,3 / ponte 1,0), borracha macia entre as linhas, fibra horizontal.
- **Arte – REPROVO leve**: zona PUXE como evitar_texto contradiz o texto obrigatório → tipo `aviso_obrigatorio`; faltavam faces acima da fita em V/LE/LD; campo `sai_ao_abrir`; lote/dados legais no fundo, não no topo; altura útil curta no P; nota "fita destruída ao abrir"; PNG/SVG não desenham a faixa evitar/PUXE.
- **Investigador – APROVO**: tipo comum de mercado (tuck/seal end com tear strip, uso livre); Pacdora lista "tuck end with side zippers"/"carton with tear lines" só por nome; o nosso é igual/melhor (fita contínua, cantos, cola em 2 áreas, 2 fechos, altura ajustável). Não usar marcas (Labubu, Pop Mart, Sanrio) nos nomes.

## Rodada 2 (solução fechada) – todos APROVO
a) vinco a 1,0 mm das linhas + vinco de 3 mm dentro da fita (2 lacunas de 2 mm por canto); eixo 3D termina em y_lo−1; `ponte:true` na lista `vincos` (biblioteca, aditivo);
b) lingueta: micro-ponte 0,5 + 11,5 de corte, sem orelha e sem entalhe (unha entra pelo canto);
c) notas de faca na norma/legenda (picote por painel, borracha, fibra);
d) arte: `aviso_obrigatorio` PUXE (poly só da lingueta, texto, altura_max_texto 3, seta [-1,0]); faces de baixo/cima em V, LE, LD, F com `visivel`, `sai_ao_abrir` e `altura_util_mm` (biblioteca passa os 2 campos, aditivo); AE1/T1 sai ao abrir, AE2/T2 com lote/dados legais;
e) montagem com pré-dobra dos cantos.
Pendência de BIBLIOTECA (arte item 4, não bloqueia): desenhar faixas `evitar_texto` e `aviso_obrigatorio` na camada Arte do PNG/SVG (vale para E0048 também). O cliente precisa saber que deve imprimir "PUXE": está no JSON (aviso_obrigatorio), na montagem e na norma.

## Conferência depois de aplicar
4 JSON: menor trecho de vinco 3,0 mm; vinco→picote 1,0 mm; pontes do picote 1,0 (mín.), micro-ponte 0,5; lingueta 11,5 nas 2 linhas; 10 faces de arte, aviso PUXE 1; teste 6 (arte dentro da faca) OK; altura útil da faixa de cima no P = 5,7–6,5 mm (nota "só nome curto"). Vinco CONFIRMOU no zoom. Regressão da biblioteca: SVG de E0002/E0014/E0017/E0048/E0098 byte a byte iguais; JSON só ganhou `ponte:true` nas pontes.

## Modelos
MD-2836…MD-2860 (25): 25/25 com teste OK em t 0,4 e 0,5 + export com area_logo OK.

## Fila (investigador)
Aba de pendurar no topo (euro), visor abaixo da fita, display de balcão para 6/12 blind boxes, zíper vertical (abre em concha).
