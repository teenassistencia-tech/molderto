# E0114 – Caixa torre com topo em pirâmide (fecho de fita) – REVISÃO (banca 12/12/2026 01h17)

**Status: APROVADA 4/4 (2ª volta).** Categoria: Formatos especiais. Cartão 300–350 g, t padrão 0,4.

## Estrutura
- Corpo colado de 4 painéis (corpo_tubo: Verso | Lat. esq. | Frente | Lat. dir. + aba de cola), Hh = A + 2t, topo das 4 paredes no mesmo nível.
- Telhado: 1 triângulo no topo de cada parede; vértice sobre o meio da parede VERDADEIRA (Lat. dir. tem t a menos = emenda); inclinação s = raiz(topo² + (lado oposto + t)²/4); ponta R1; dobra = ângulo entre a normal da parede e a do telhado.
- Fecho: 4 furos (Ø5 se min(C,L) < 60; Ø6 acima) na MESMA altura (queda hv = max(0,22 topo; 9 topo / meia-base mínima) abaixo do vértice; limite hv <= 0,45 topo); fita de cetim pelos 4 furos + laço.
- Fundo: automático (= E0005 aprovada; L <= C e A >= 0,75 L + 10) ou encaixado (= E0002, ECMA A20, trava).
- Variações: fundo=automatico|encaixado; topo=auto (0,6 x maior lado, 25 a 150)|mm; visor=nao|retangular|redondo (Frente); trava=sim|nao.
- Limites: C e L 40–200, proporção até 2:1; V entre triângulos >= 25°.

## Teste automático
Contorno fechado, sem sobreposição, montagem por planos 3D (telhado em 4 planos) erro 0,40 mm (tol 0,90) em P/M/G, 120x60, 60x120, visor, encaixado, 40x40x45, 200x200x200 topo 60; 25 modelos testados em t 0,4 e 0,5.

## Banca
- Volta 1: VINCO APROVO (obs.: raiz do V no cruzamento de vincos; abas de pó LE 1,5 x LD 0 = padrão); CORTE APROVO com ajustes (afastar raiz do V do cruzamento; ponta R1 como arco nativo; microcortes 0,4 do corpo_tubo = E0005); ARTE REPROVO (zona do laço dentro da área segura em vários tamanhos; logo pequena com visor); INVESTIGADOR APROVO (tipo comum de mercado; Pacdora tem "cone-top 188040" e "auto-lock-cap 180300", sem fita nas páginas públicas; nosso igual/melhor).
- Correções: (1) zona `evitar_texto` "laço e fita" do vértice até 5 mm abaixo do furo nas 4 faces do telhado (área segura termina 8 mm abaixo do furo); (2) com visor, area_logo da Frente na faixa abaixo do visor (aviso se < 8 mm); (3) vinco vertical de canto para 1 mm antes da raiz do V (vinco_recuo).
- Volta 2: VINCO APROVO, CORTE APROVO, ARTE APROVO (condição: regerar exemplos antigos – feito, só ficaram os novos), INVESTIGADOR APROVO.

## Fila (não bloqueia)
- Topo com linguetas/abas travantes SEM fita (concorrente: auto-lock-cap); alça/furo para pendurar na ponta; janela triangular no telhado; cone-top poligonal n = 3, 5, 6, 8.
- Biblioteca: exportar fillet/furos como arco/`<circle>` nativo no SVG (todas as estruturas).
- Protótipo: conferir se o trecho de 1 mm sem vinco na quina estufa e se a aresta do telhado abre (se abrir: recuar a borda dos triângulos 0,3 mm).

## Modelos
MD-3286 … MD-3310 (25).
