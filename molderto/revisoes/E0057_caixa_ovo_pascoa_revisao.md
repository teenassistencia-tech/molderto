# E0057 Caixa para ovo de Páscoa com visor e berço – banca 28/11/2026 11h17
Tamanhos de exemplo: 110x110x160, 140x140x200 (em pé), 210x140x140 (deitado). Teste automático OK.

## Rodada 1
- VINCO: REPROVO – berço (Hb ~0,18A, furo 0,55 min) levantava o ovo; o ovo afunda só ~10-12 mm no furo e a tampa esmagava a ponta 9-14 mm. Furo não dependia do ovo. Fundo encaixado com ovo de 500 g força a abertura.
- CORTE: REPROVO – mesma interferência (medida: 8,9 / 13,6 / 10,4 mm). Propôs berço-guia: Hb 15, d = 0,65 min(C,L); oval 0,65C x 0,70L; regra Hb <= afundamento + 2. Folha 48x66 na lista (nota).
- ARTE: APROVO – visor como furo da Frente, logo na faixa de baixo dentro da área segura nos 3 tamanhos. Obs.: furo do berço só em extras (padrão E0022); para_cima do fundo; visor deitado 2:1.
- INVESTIGADOR: IGUAL/MELHOR – Pacdora não tem caixa de ovo; estrutura comum (tuck end + janela + berço). Falta (variante): cabide, alça.

## Correções
Berço GUIA: Hb = max(10; min(15; afundamento + 2)); em pé d = 0,65 min(C,L); deitado oval 0,65C x 0,70L. Check: o maior ovo (min(C,L) - 8) apoia a <= 2 mm do fundo (altura útil = A - 10). Assert: A >= 180 (~500 g) exige trava=sim; material 400 g.

## Rodada 2
VINCO APROVO, CORTE APROVO (berço cabe em A4), ARTE APROVO, INVESTIGADOR de acordo. **APROVADO.**
Ideias: fundo automático para ovo grande; cabide/alça; furo do berço no visivel_so_cor (biblioteca); visor deitado menos achatado.
