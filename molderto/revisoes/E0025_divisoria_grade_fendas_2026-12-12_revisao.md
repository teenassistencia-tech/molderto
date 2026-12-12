# E0025 Divisória em grade – REVISÃO fendas/ondulado (12/12/2026 03h17) – APROVADA (vinco, corte, arte)
Motivo (fila desde 09/12, lição da E0105): fendas H/2 ± 0,5 somavam H; os fundos redondos (R = w/2) se batem 2d, d = R − sqrt(R² − t²/4): 0,09 mm em cartão 0,5, 0,50 mm em micro-ondulado 1,5 → uma tira subia do fundo da caixa.
## Mudanças (gerador E0025_divisoria_grade.py)
- Cada fenda = H/2 + e, e = 0,5 (cartão t < 1) ou 1,0 (ondulado t ≥ 1): soma H+1 / H+2; folga no cruzamento 0,91 / 1,50 mm; tops nivelam pelo fundo da caixa (tiras de mesma altura H). Ponte sem corte ≈ 49 % de H.
- Comprimento: folga 0,5 mm por lado no cartão (C−1, L−1, como antes) e 1,0 mm no ondulado (C−2, L−2) (banca vinco r1).
- Nomes "Tira longa/curta - CORTAR N" (+ " - onda na vertical" no ondulado); parametros.copias, fenda (com nota de faca de aço: fenda 1,5 mm = 2 lâminas + fundo de fechamento, ou plotter), folga_comprimento, onda_divisoria.
- Montagem: passo 2 reescrito (tira longa fendas para cima, curtas descem, folga proposital); passo da onda no ondulado; grade de 1 linha (ex.: 2x1) = tiras retas sem fendas com montagem própria.
- Material sem repetição na legenda.
- Nome na faca: maior vão entre fendas, na altura da ponte, sem girar; curto se não couber, mantendo "onda vert." no ondulado.
## Biblioteca molderto.py
- Painel aceita label_rel (ponto do nome medido do canto do painel), label_w (largura livre) e label_norot. Opcionais: nenhuma outra estrutura muda.
## Testes
- 3 exemplos (t 0,5) + 300x200x120 t 1,5; 22 modelos do catálogo × t 0,5 e 1,5 = 44/44 teste OK; 94 rótulos dentro da faca −1 mm e ≥ 1,4 mm do corte.
## Banca
- r1: vinco REPROVO (folga de comprimento no ondulado; texto passo 2; seta de onda; nome sobre fenda), corte APROVO c/ ressalvas (rótulo fora da faca; nota faca de aço), arte REPROVO (12 rótulos fora/sobre fenda; legenda do material).
- r2: vinco APROVO, corte APROVO, arte APROVO (ressalvas aplicadas depois: "onda vert." mantida no rótulo curto; grade 1 linha sem texto de fenda).
## Fila
- Seta de onda desenhada na faca (biblioteca; vale E0105); arcos nativos no SVG/DXF; MD-0549 "2 vinhos" 2x1 = tira única solta (avaliar trocar o modelo).
