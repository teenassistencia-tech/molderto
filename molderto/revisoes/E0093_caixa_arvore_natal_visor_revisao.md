# E0093 – Caixa árvore de Natal + VISOR na tampa – revisão da banca

Data: 03/12/2026 (rodada 1h17, noite 02–03/12). Status: **APROVADO** (vinco, corte, arte e investigador: APROVO, 2 voltas + confirmação de vinco e corte do ajuste do dente da emenda).

## Variação
- `visor=nao|arvore|redondo` (janela no topo da tampa, painel B da peça "tampa"). visor=nao = JSON/SVG IDÊNTICOS ao aprovado (conferido nos 3 exemplos).
- arvore: contorno da árvore recuado com moldura uniforme m = max(10; 0,07 C) (recuo redondo: nas reentrâncias a moldura fica exatamente m), cantos convexos da janela R3, base da janela reta 4 mm acima da faixa da logo; erro explicado se o gargalo da janela entre andares < 16 mm.
- redondo: maior círculo da mesma zona, raio ≤ 0,30 C.
- Faixa da logo (area_logo explícita) no 1º andar junto do pé/tronco: altura max(24; 0,15 L), largura 94–141 mm nos exemplos.
- Acetato PET 0,15–0,2, 6 mm maior que a janela, colado por DENTRO depois de montar e secar a tampa (por cima dos dentes; fita na moldura e no verso dos dentes). `parametros.visor.acetato_poligono` no referencial da faca. Material com visor: 350 g.
- Exemplos: 140x175x35, 160x200x40, 180x225x50 (arvore e redondo) + 160x200x40 2 andares sem tronco (arvore) + 140x175x35 sem tronco (redondo). Teste automático OK em todos.

## Rodada 1
- VINCO: REPROVO – acetato colado antes da montagem cairia sobre a cola dos dentes da tampa (8 mm) → dente colando em PET; acetato_poligono em outro referencial (só girado, sem a translação do layout); checks gravavam min(valor; limite).
- CORTE: APROVO com correção – micro-segmentos (0,001 mm, falsos cantos de 91°) e vértices em pares na janela árvore (duplo buffer).
- ARTE: APROVO – janela em furos_painel, sangria não invade, area_logo dentro da área segura (4,0 mm da janela na árvore = mínimo), para_cima ok, 1 face principal. Sugestão: nota "cor pode passar até 1 mm no refugo".
- INVESTIGADOR: APROVO – Pacdora não tem caixa árvore nem janela em forma especial (só janela retangular ajustável; Natal: cubo, maçã, poligonal, travesseiro, alça, window box, bolo). Comum de mercado. Pedidos: linha de recorte do acetato; diâmetro do redondo configurável; visor estrela/coração; casinha de Natal; berço.

## Correções aplicadas
1. Acetato colado DEPOIS de montar a tampa (passo no fim da montagem + nota); m mantido.
2. acetato_poligono transladado junto com a faca (hook no layout).
3. Checks com o valor medido no texto (moldura, acetato→vinco, janela→logo, menor segmento ≥ 0,3).
4. Janela simplificada (0,02 mm) e sem vértices a < 0,3 mm.
5. Notas de arte com "sem tinta na janela (a cor pode passar até 1 mm para dentro do refugo)".

## Rodada 2
- VINCO, CORTE, ARTE, INVESTIGADOR: APROVO.

## Achado ao gerar os modelos (corrigido e confirmado por vinco e corte)
- Em cartão 350 g (t 0,45) a E0093 de 3 andares REPROVAVA no teste: "sai da base" herdado da E0071 é falso positivo nos dentes curtos dos degraus (faixa t/2 da raiz passa de 5%). A E0093 refaz a conta (zero fora da base REAL; fora da base recuada ≤ faixa t/2 da raiz) e recalcula `5_cola_encosta_no_alvo`. Os 26 modelos antigos MD-2360…MD-2385 passam agora no t do material.
- Defeito real em tronco=nao: o último dente (emenda no canto agudo de ~55°) tinha lado fixo de 12° e saía 8,6 mm² da base (encostava na parede vizinha). Agora usa a regra dos cantos (e/2 + 6°) quando o canto da emenda é agudo (flag `LADO_EMENDA_PELO_CANTO` em E0092_caixa_estrela.py, ligada só pela E0093; E0071/E0092 e E0093 tronco=sim idênticos). Cola desse dente 352 mm² (ok).
- Varredura: 60 combinações (C, L, andares, tronco, t 0,4/0,45/0,5) sem falha e sem dente fora da base.

## Fila
visor estrela/coração; diâmetro do redondo configurável; casinha de Natal (gingerbread) com janelinhas; berço para bombons na árvore; mini (~80 x 100).
