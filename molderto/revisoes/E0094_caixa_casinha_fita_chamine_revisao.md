# E0094 – Caixa casinha + FITA + CHAMINÉ – revisão da banca (03/12/2026 04h17)

Variações novas: fita=nao|sim (2 furos Ø4,5 no telhado de trás, abaixo da cumeeira, 3 mm das pontas da fenda; nó em cada ponta; até 150 g) e chamine=nao|sim (2ª peça: tubo de 4 paredes, base na inclinação do telhado, 4 abinhas de 5 mm com CONTRA-VINCO coladas no telhado de trás; passa ~8 mm acima da cumeeira; lado 0,14 C entre 14 e 28, afina até 14 se o telhado for curto).
fita=nao e chamine=nao: JSON+SVG IDÊNTICOS ao aprovado (9 casos conferidos).
Exemplos: 70x50x60 fita; 100x70x90 fita+chaminé; 150x100x120 chaminé+fita+janelas+porta; 120x80x100 chaminé+fundo automático.
Teste automático: OK em todos (peça chaminé erro 0,0 por planos). Teste extra: chaminé dobrada pelo JSON + posicao_pecas.chamine.translacao cai no plano do telhado de trás da casinha dobrada (desvio 0,000) sobre as 4 marcas, em 20 combinações (telhado 0,35–0,9 L, 3 fundos); topo 7,6–9,7 mm acima da cumeeira. 25 modelos testados no t do material (0,40 e 0,45).

## Rodada 1
- VINCO: REPROVO leve – abinhas dobram para o lado impresso → contra-vinco + ficha; colar a chaminé com a casinha aberta na mesa.
- CORTE: APROVO – ficha: vazador tubular Ø4,5 com saída de refugo; um nó em cada ponta (fita não cruza sobre a fenda); ponte de 3 mm é o mínimo.
- ARTE: REPROVO – área proibida retangular deixava cantos brancos; posicao_pecas sem âncora; "área marcada" não existia.
- INVESTIGADOR: APROVO – Pacdora não mostra casinha com chaminé nem furo de fita; desenho comum de mercado; futuro: chaminé que trava sem cola, reforço do furo, tampa da chaminé.

## Correções
- Abinhas = painéis reverso → camada "Vinco reverso" + ficha (pré-dobrar a de cima a 90+α).
- Montagem: chaminé no passo 2, casinha aberta na mesa; fita: nó em cada ponta, fita 3–6 mm.
- Ficha: vazador tubular nos furos da fita.
- Arte: proibido = 4 trapézios reais recuados 0,75 mm (params.chamine.area_cola = 4 polígonos); pegada = evitar_texto; marca tracejada não impressa (camada cola, flag marca) no TEV.
- posicao_pecas.chamine: ancora_na_faca_chamine + origem_na_caixa + translacao (referencial do 3D da peça caixa, pós-layout).

## Rodada 2
- VINCO: APROVO (sugestão: DPORTA da porta também na camada vinco_reverso – pendência de biblioteca).
- CORTE: APROVO.
- ARTE: APROVO após corrigir 2 textos (nota CL1/CA = lado + t; referencia reescrita) – aplicado.
- INVESTIGADOR: APROVO.

## Depois da banca (sem mudar os exemplos – conferidos IDÊNTICOS)
- Tolerância de arredondamento 0,01 na busca da posição (antes 140x90 e 180x120 davam "não cabe" por 1e-4 mm).
- Lado da chaminé afina de 1 em 1 mm até 14 quando o telhado é curto (L ~70 com C grande).

## Resultado: APROVADA (vinco, corte, arte e investigador). Modelos MD-2461…MD-2485.
