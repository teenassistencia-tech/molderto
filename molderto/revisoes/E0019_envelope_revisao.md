# E0019 Envelope de bolso (aba reta ou bico) – banca rodada 4 (26/11/2026, 1h17)
Decisão: **APROVADO** (volta 1: vinco e arte REPROVO; volta 2/3: todos APROVO; investigador FALTA presets).
## Volta 1
- Vinco REPROVO [BLOQUEIA]: espessura L não descontada nas abas (sobreposição real cai 2L). Melhorias: cola 3 mm da borda; alívio de 1 mm nos cantos.
- Corte APROVO: abas laterais menores para caber na folha (0,18W); fio do papel.
- Arte REPROVO [BLOQUEIA]: parte da área segura da aba de baixo ficava sob a aba de fechar.
- Investigador FALTA: presets DL/C6/C5/C4/quadrado, aba redonda/carteira, janela, trava sem cola, envelope-luva. Comum de mercado.
## Correções: hb, ht + L; ws + L (volta 3, pedido do vinco); assert hb + ht − H − 2L ≥ 4; ws = mín(0,18W; 0,4H; 40) na reta; bico exige cartão ≥ 120 e largura ≥ 1,3 × altura
  (o teste de cobertura reprovou bico quadrado/pequeno, então o gerador recusa); cola 3 mm da borda; alívio 1 mm nos cantos (teste de cobertura 100% fora dos furinhos de canto);
  área sob a aba de fechar = evitar_texto; mínimo cartão 80 × 50.
## Volta 2/3: vinco, corte e arte APROVO. Presets (investigador) entraram como modelos no MODELOS.csv (DL, C6, C5, C4, quadrado, A5).
## Ideias: aba redonda/carteira; janela; trava sem cola; envelope-luva; área dos Correios na frente; fita autoadesiva com liner; envelope com fole (> 3 mm).
