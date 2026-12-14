# E0124 – Aviso de porta (door hanger, maçaneta) – revisão da banca (14/12/2026 02h17)

**Status: APROVADO 4/4** (vinco/uso, corte, arte, investigador) em 2 rodadas.

Gerador: `estruturas\E0124_aviso_porta.py` (só molderto.py; geometria na linha da E0084; sem DEPS de outra estrutura).
Parâmetros: C largura (70–160), L diâmetro do furo (30–75; padrão 38), A altura (150–400), t 0,25–0,6 (cartão 300–350 g).
Variações: furo=fenda|liso; topo=reto|arco; cupom=nao|sim. Impressão frente e verso (2 faces de arte no painel F: frente principal + verso).
Tamanhos de exemplo: P 90x38x220 (3,5x8,5"), M 100x38x230 (4x9"), G 110x45x280 (4,25x11") + furo-liso, topo-arco, cupom-sim, 90x38x220 arco+cupom, 110x60x280 liso+cupom, 160x75x400 arco+cupom.

## Rodada 1
- CORTE – REPROVO: (1) fenda a 30° fixos: orelha acima da fenda de 7 mm no M e fenda saindo pelo topo em C ≥ 120 (check falhava, gerador gravava); (2) entalhe duplo R3 tangente = ponta 0° (fio não dobra, ponte real ~2,5 mm). Menores: picote com cor própria (biblioteca), picote 3x1 para 350 g/laminado.
- VINCO/USO – REPROVO: (1) mesma fenda; (2) C x distância da broca da fechadura (aviso bate no batente); (3) texto do furo liso invertido (alavanca x bola). Menores: ponte max(18; 0,4L); laminação x picote; cupom com C < 96 não cabe cartão 90x50.
- ARTE – APROVO c/ ressalvas: ilha do cupom não desenhada no SVG e nota de sangria_entra na observação (biblioteca); nomes das 2 "ilhas".
- INVESTIGADOR – APROVO: Pacdora sem página pública de door hanger (só hanging box / tag); peça comum de mercado (4over4, M13, Staples, Sinalite, Vistaprint); M para 4x9"; opcionais: lado da fenda, fenda vertical, raio configurável, 3,5x11" com cupom.

## Aplicado
- Fenda (topo reto) com ângulo calculado: chega à borda direita 12 mm abaixo do topo, 15–35° (assert abaixo de 15°; checks "orelha >= 10 mm" e "ângulo 15–35"); topo arco: radial 30° (90° na meia-lua). 3 mm finais perpendiculares, sobrepasso 0,5 mm, início 0,3 mm no refugo do furo.
- Entalhe do cupom: meia-lua R2,5 centrada na borda; picote 2 pt ~3,9/1 de x=3,5 a C−3,5, ponte 1 mm nas pontas.
- Ponte = max(18; 0,4L); lados >= max(15; 0,35L); área de logo abaixo do furo >= 60 mm.
- Furo, fenda e picote como áreas `proibido` + `sangria_entra` (área segura a 3 mm nas DUAS faces; tinta entra 3 mm no refugo do furo; cor passa por fenda e picote).
- Montagem: texto do furo liso corrigido; regra C <= 2 x (broca − 5) (broca 40 → 70; 55 → 100; hotel 60/70 → 110/130). Ficha: laminado = sem laminação na faixa do picote ou picote 3x1. Cupom C < 96 rotulado cupom/QR.

## Rodada 2
- CORTE APROVO (ressalva: R0,5 na boca da meia-lua deixaria a borda mais limpa – fila).
- VINCO/USO APROVO (P 90 / M 100 passam do limite de porta interna com broca 40: fica como aviso na montagem).
- ARTE APROVO (15 variações conferidas: área segura 3,0 mm de borda/furo/fenda/picote, área de logo >= 84 mm, ilha do cupom, furos_painel ok).
- INVESTIGADOR APROVO.

## Fila
- E0124: R0,5 na boca do entalhe; lado da fenda (esquerda/direita); fenda vertical para o topo; raio de canto configurável; 3,5x11" com cupom.
- Biblioteca: picote em cor/camada de cor própria no PDF/SVG (todas as estruturas); desenhar area_segura_ilhas no SVG; observação do JSON explicar sangria_entra. E0084 tem o mesmo entalhe duplo R3 tangente (rever com a meia-lua R2,5).
- Investigador (lacunas a conferir): luva/cinta já existe (E0013); display de balcão com testeira já existe (E0030) – sem lacuna nova confirmada nesta rodada.
