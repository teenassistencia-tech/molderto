# E0101 – Caixa de cachorro-quente (concha alongada / hot dog clamshell) – revisão da banca

Data: 08/12/2026, rodada das 03h17. Status: **APROVADA 4/4** (vinco, corte, arte, investigador) em 2 voltas.

## Estrutura
- Concha de 2 bandejas inclinadas (12°, 5–20°) numa peça só, articuladas no lado comprido de trás (mesma construção da E0040, biblioteca molderto_inclinada); cantos colados com abas por dentro das laterais.
- Trava: 1 ou 2 linguetas (auto: 2 se C ≥ 150) na parede frente da tampa, em fendas da parede frente do fundo.
- Respiro opcional: 2–3 fendas de vapor 4 × ≤14 mm (R 2) no topo da tampa, 7 mm da dobradiça.
- Limites: C 120–320, L 50–120, C ≥ 1,8 L (mais curta → E0040), A 38–0,75 L, tampa 15–0,75 L. t padrão 0,4 (cartão 300–350 g).
- Variações: travas=auto|1|2; respiro=nao|sim; tampa=auto|mm; inclinacao=12|graus.

## Rodada 1
- VINCO: REPROVO – fenda a 15 mm da borda (só ~3 mm da lingueta entravam), fenda larga demais (wt+2), vinco da lingueta sem alívio; (menor) vinco 0,5 mm para fora.
- CORTE: REPROVO – mesma profundidade de encaixe; nits: degrau 0,4 mm nos 8 cantos, R 1,49 da fenda (ambos da biblioteca).
- ARTE: REPROVO – com respiro a area_logo saía pequena e descentrada.
- INVESTIGADOR: APROVO – tipo comum de mercado (uso livre); Pacdora só tem concha genérica (clamshell / burger box), sem hot dog próprio; E0101 igual ou melhor; vale como estrutura própria.

## Correções
1. Fenda com centro a 9 mm da borda (DS = 9): lingueta de 18 mm entra ~7,5 mm além da fenda.
2. Fenda = largura da lingueta nessa altura + 1 mm (30 mm com 2 travas / 38 mm com 1).
3. Vinco da lingueta encurtado 1 mm em cada ponta (alívio = corte).
4. Respiro: area_logo explícita na largura toda da área segura do topo, de 3 mm além dos respiros até a margem da frente.
5. (corte r2) A mínimo 38 mm (garante Tl = 18 e a trava funda).
Não aplicado: vinco deslocado 0,5 mm (tampa encosta borda com borda, igual E0040 aprovada).

## Rodada 2
- VINCO: APROVO. CORTE: APROVO (pediu A ≥ 38 → aplicado). ARTE: APROVO. INVESTIGADOR: APROVO.

## Teste automático
P 160x60x40, M 200x70x45, G 260x80x50, M respiro, M 1 trava, extremos 120x65x40 (antes do A≥38) e 320x120x90 incl. 20, t 0,5: todos OK, erro de montagem 0,38–0,50 mm. 26 modelos (MD-2887…MD-2912) OK.

## Pendências (não bloqueiam)
- Biblioteca molderto_inclinada: degrau de 0,4 mm nos cantos e R 1,49 das fendas (mudar com regressão de E0039/E0040/E0101).
- PNG: rótulo "LOGO" de cabeça para baixo sobre o nome do painel (só prévia).
- Fila (investigador): berço em V, meia-lua de dedo, fecho snap-lock, bandeja aberta de cachorro-quente.
