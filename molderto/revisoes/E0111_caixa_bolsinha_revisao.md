# E0111 – Caixa bolsinha (trapézio com alça) – revisão da banca

Data: 11/12/2026, rodada das 04h17 (noite 10–11/12). Status: **APROVADA 4/4** (vinco, corte, arte, investigador).

## Estrutura
- Corpo da E0065 (trapézio em pé, aprovada): Frente e Costas trapézio isósceles, laterais inclinadas, corpo em leque colado (aba de cola por dentro da Lateral direita; não achata).
- Topo da E0069 (maleta, aprovada) no lado estreito: meias-tampas ((L+t)/2 − t/2) + alças verticais com furo e cantos de cima redondos (rr = máx(4; mín(0,30 Tw; 0,42 Hc; (Tw − wt)/2 − 3))); alças costas com costas, travadas pela lingueta das Costas (VINCO DUPLO: tira TR0 de 1,0 mm, ombros R1 côncavos) enfiada na fenda da alça da Frente (ponte 6 mm até o topo). Abas de pó das laterais 1t abaixo das meias-tampas (dobra 90° − inclinação).
- Fundo largo: encaixado (ECMA A20, lingueta com lados na inclinação) ou 1-2-3 (snap lock da E0065, boca = lingueta + 2 mm).
- Variações: topo=60|70|80 (% de C; padrão 70); fundo=encaixado|123; visor=nao|retangular.
- Hc = clamp(0,3 Tw + 14; 42; 62); furo da alça = mín(80; 0,58 Tw); topo do furo ≤ mín(fenda − 1,5 − 6,5; ponta da lingueta dobrada − 1,5).
- Limites: C 70–260, L 30–140 (L ≤ C), A 50–260, inclinação 3–20°, Tw − furo ≥ 22 mm.
- DEPS: E0065 (importa _M, _costura, _fundo_123), molderto_pecas, molderto. st.camada_vinco_reverso = True.

## Rodada 1
- VINCO: REPROVO – (1) vinco reverso sem camada própria no SVG; (2) ponta da lingueta dobrada invadia o furo 2,3 mm; (3) lingueta 180° pede vinco duplo; (4) check de folga das abas de pó do topo media 0/0.
- CORTE: REPROVO – (1) 2 traços avulsos de 0,41 mm (fenda de ombro do fundo na quina Frente/Lateral); (2) degraus 0,41 nas quinas vinco/corte; (3) 1-2-3 com folga zero (medição errada); (4) ponte fenda-furo 5,0 no P/M; (5) aproveitamento 61–67 %.
- ARTE: APROVO c/ ajustes – rótulo LOGO sobre o nome FRENTE no PNG; contorno da área da logo do visor fraco no PNG.
- INVESTIGADOR: APROVO – Pacdora tem "Purse box template" e "Trapezoid box template with handle" (páginas públicas); tipo comum de mercado (caixa bolsinha de lembrancinha), sem desenho exclusivo. Sugere: aba de bolsa meia-lua, visor coração/redondo/oval, furos para fita, tamanhos mini 80×40×70, 100×50×90, 160×70×140.

## Correções aplicadas
- camada "vinco_reverso" própria no SVG/PDF (alças).
- Furo da alça baixado: ponte fenda-furo 8,8 (P/M) / 9,3 (G); ponta da lingueta 2,5–3,0 mm acima do furo. Checks novos no JSON.
- Lingueta com vinco duplo (TR0 1,0 mm, 2 × 90°), planos 3D 'lingueta' e 'topo_alca'; TR0 só cor (cor da alça de trás).
- Check de folga das abas de pó do topo mede Tw − 2D (P 17,8 / M 30,8 / G 45,8 mm).
- Área da logo centrada a 40 % da altura (rótulo não cobre FRENTE).
- 1-2-3: confirmado lingueta 47,02 × boca 49,02 (1 mm por lado).
- Traços/degraus de 0,41: mantidos (padrão da biblioteca, iguais aos da E0065/E0069 em produção). Obs. para o faquista: emendar os 2 traços avulsos ao fio do contorno.

## Rodada 2
- VINCO: APROVO. CORTE: APROVO (obs. do faquista acima; aproveitamento é da gráfica). ARTE: APROVO (rótulo "Lingueta da alça (vinco duplo)" ilegível na tira de 1 mm no PNG – legenda, não impede). INVESTIGADOR: mantém APROVO.

## Teste automático
- P/M/G × (padrão, fundo-123, visor, topo-60, topo-80): 15/15 OK; varredura 25 combinações OK; erro de montagem 0,40 mm (0,20 no 1-2-3). 25 modelos MD-3186…MD-3210 todos OK.

## Pendências / fila
- Biblioteca: rótulo de painel estreito (tira de vinco duplo) no PNG; contorno da área da logo mais forte no PNG; emendar traços avulsos curtos ao contorno no SVG.
- Variações futuras (investigador): aba de bolsa meia-lua sobre a Frente; visor coração/redondo/oval; furos para fita no lugar da alça.
