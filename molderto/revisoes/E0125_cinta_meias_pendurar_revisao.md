# E0125 – Cinta para meias com cabeçalho de pendurar (sock wrap) – revisão da banca (14/12/2026 03h17)

**Status: APROVADO 4/4** (vinco/uso, corte, arte, investigador) em 2 rodadas.

Gerador: `estruturas\E0125_cinta_meias_pendurar.py` (molderto.py + molderto_pecas.cola_recuada; tubo/aba de cola na linha da E0013, furo da E0083/E0014 copiado no arquivo; sem DEPS de outra estrutura).
Parâmetros: C largura do maço (50–200), L espessura do maço (5–60), A altura da cinta (30–120), t 0,25–0,6.
Variações: furo=euro|redondo; cabecalho=duplo|simples. Exemplos: P 70x12x40, M 95x15x50, G 110x30x60 (+ redondo e simples em P/M/G, M simples+redondo, kit 100x45x70, bebê 60x8x30 redondo). Teste automático OK em todos (erro de montagem 0,00).

## Rodada 1
- VINCO – APROVO c/ ajustes: vão +1 deixa o maço escorregar pendurado; 180° em 0,4 mm (canal largo/vinco duplo; furo da 2ª camada +0,5 mm); cola só abaixo do furo (gancho entra entre camadas); Ø6 justo; recuo só à direita (furo 1 mm fora do centro); microsegmento 0,01.
- CORTE – APROVO c/ ajustes: microsegmento 0,01 no fim do arco R2; arcos verdadeiros (biblioteca); R1 da junção do euro no limite. Encaixe girado 180° na folha: −32%.
- ARTE – APROVO c/ ressalvas: proibido do furo 2,5 → 3 mm; campo de EAN no Verso; aviso de costas cruas no cabeçalho simples; logo secundária no cabeçalho; rótulos do PNG sobre furo/seta.
- INVESTIGADOR – APROVO: Pacdora (tools/sock-packaging) não tem cinta com cabeçalho (só tag e caixas com aba de pendurar); desenho comum de mercado (sock sleeve com furo euro/redondo). Falta: furo borboleta, top wrap (dobra no punho), janela, kit 3–6 pares.

## Aplicado
- Vão C−1 x L (meia comprime) + cola/fita OBRIGATÓRIA na montagem para kit (L >= 25) ou meia lisa.
- 2ª camada espelhada em yF + 0,25 (furo +0,5 mm longe da dobra); ficha: vinco 180° canal largo ou vinco duplo 0,6, pré-dobrar (só no duplo).
- Cola do cabeçalho em U (lados e abaixo do furo, 3 mm de folga; check lados >= 5 mm).
- Redondo Ø8; cabeçalho recuado 2 mm dos 2 lados com côncavo R2 tangente (fim no fim do vinco); furo no centro da Frente (check); sem microsegmento (menor segmento 0,34 mm).
- Proibido do furo 3 mm; campo do EAN 40 x 23,5 no canto de baixo do Verso (area_etiqueta, dentro da área segura); params.costas_cabecalho no simples; nota de logo secundária; ficha: vazador euro pronto ou R1,5.

## Rodada 2
- VINCO APROVO (detalhe: ficha do simples citava o vinco de 180° – corrigido).
- CORTE APROVO. ARTE APROVO (EAN no 60x8x30 invadia 0,5 mm a margem – corrigido para 23,5). INVESTIGADOR APROVO (EAN só no JSON, não desenhado no SVG – fila biblioteca).

## Fila
- Biblioteca: arcos verdadeiros no PDF/SVG (todas as estruturas); desenhar area_etiqueta/EAN no SVG; rótulos do PNG fora de furos/setas.
- E0125: furo borboleta; janela na Frente; variação top wrap (dobra no punho + tag pin) = estrutura nova candidata.
- Lacunas do investigador a conferir: prisma triangular (E0100 existe), gable com alça (E0038 existe), fundo automático + janela + aba de pendurar (variação da E0014).
