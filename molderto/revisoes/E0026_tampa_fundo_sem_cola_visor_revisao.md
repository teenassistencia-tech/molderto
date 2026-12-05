# E0026 + VISOR – Caixa tampa e fundo sem cola com janela na tampa (05/12/2026 01h17)

Variação: `visor=nao|retangular|redondo` (combina com `tampa=auto|total|altura`). Janela no TOPO da tampa, filme PET/acetato 0,2–0,25 mm colado por dentro (janela + 8 mm por lado), faixa da logo junto à FRENTE da tampa. `visor=nao` IDÊNTICO ao aprovado (JSON + SVG conferidos byte a byte). Biblioteca molderto.py SEM mudança.

Testes automáticos: 10 facas (150x150x60, 250x180x80, 350x250x100 em onda E t 1,5; 120x90x40 e 200x150x60 tampa total em cartão t 0,6; retangular e redondo) – todos OK, erro de montagem 0,00 mm, janela = furo do painel B (3D), area_logo dentro da área segura. 25 modelos MD-2711…MD-2735 gerados e testados (25/25 OK).

## Banca – rodada 1
- VINCO: REPROVO – a borda das paredes do fundo (deslocado ao máximo dentro da folga) apoiava sobre a beira do filme no 150x150 retangular (filme a 10,5 mm, borda até 12,75) e no limite no 120x90; janela 48% do topo no 150x150 ondulado; tira do Verso fina em vão longo (350: 21,5 para janela de 256,5); hot-melt calça a borda.
- CORTE: APROVO – contorno limpo (R4 ondulado / R3 cartão, flecha ≤ 0,009, segmentos múltiplos de 4), pontes ≥ 2x o mínimo, refugo grande. Recomendou: emenda no meio de lado reto; cortes internos antes do contorno no plotter; id do visor no SVG.
- ARTE: APROVO – area_logo, furo do painel, sangria 3 mm para dentro, para-cima, seta/nome fora da janela. Sugeriu: "proibido para conteúdo", evitar texto fino 3–8 mm em volta da janela, aviso de faixa curta (120x90).
- PACDORA: APROVO – Pacdora não tem tampa e fundo com janela (só window box em tuck end/flip-top/gable etc.); estrutura comum (FEFCO 0422 + telescópica + janela PET), uso livre; nosso igual/melhor (sem cola, filme especificado).

## Correções aplicadas
- Margem lateral Mx inclui a borda do fundo: xbf = (3t+0,5) + folga + (3,5t+0,5); filme ≥ 2 mm além (teste novo). 150x150 ret: janela 128 x 98 (era 140,5).
- Limite de 45% da área do topo SEMPRE no ondulado (t ≥ 1), não só em tampa > 200.
- Tira do Verso ≥ largura da janela / 10 (350 ret: 25,65).
- Retangular começa no meio do lado reto do Verso (emenda da lâmina em reta).
- Montagem: fita dupla face ≤ 0,15 mm; hot-melt só filete ≤ 0,5 mm dentro da sobra de 8 mm.
- Nota de arte: visor proibido para conteúdo (cor entra 3 mm); evitar texto fino 3–8 mm da janela; aviso de faixa da logo curta (< 25 mm).

## Rodada 2
VINCO APROVO, CORTE APROVO, ARTE APROVO, PACDORA APROVO → **APROVADA 4/4**.
Observações não bloqueantes: no redondo a regra da tira do Verso usa a largura do retângulo (conservador; poderia usar diâmetro/10); folga real de 1 mm no pior caso (150/120 ret) com colagem ±1 mm.

## Pendências de BIBLIOTECA (molderto.py, todas as facas)
- Ordem de corte para plotter: cortes internos (visor, fendas) antes do contorno externo.
- id no caminho do visor/fendas no SVG (já listado).

## Fila (investigador)
Meia-lua no fundo para abrir a tampa com o dedo; janela na lateral/frente da tampa e formatos oval/quadrado.
