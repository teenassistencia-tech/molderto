# E0007 – Caixa tampa e fundo (cantos colados) – revisão da banca
Data: 25/11/2026 (rodada das 22h17). Tamanhos avaliados (C×L×A internos, mm): 100×100×40, 150×100×50, 220×160×60. Material: cartão 300–350 g, t = 0,4 mm.
Banca: Vinco, Corte, Arte e Investigador do Pacdora (4 agentes separados, 2 rodadas de conversa).

## Rodada 1
- **Vinco: APROVO** – melhorias: vinco das abas de cola colinear com o das paredes (estufa o canto) → recuar 1t; tampa mínima segura pouco → padrão 0,5·A; com cartão 400 g (0,55 mm) a folga cai – informar t real.
- **Corte: APROVO** – melhorias: corte da aba de cola corria a 1,0–1,5 mm da parede vizinha por 13 mm (ruim para faca de aço) → cunha contínua; arcos em polilinha.
- **Arte: APROVO** – melhorias fortes: nas peças vistas por baixo, "Parede esquerda/direita" ficavam trocadas em relação à caixa montada; "Fundo" é a face de baixo; nota do topo da tampa copiada do fundo.
- **Investigador: IGUAL** (estrutura comum de mercado) / FALTA variações: parede dupla dobrada sem cola, altura da tampa na tela (rasa/meia/total), visor na tampa, meia-lua de dedo.  as páginas públicas abriram só em texto (a galeria/editor carrega por script; páginas de detalhe bloqueadas por robots.txt), então a comparação foi com o que o Pacdora descreve (categorias, medidas/material/espessura editáveis, prévia 3D, exportação PDF/AI/DXF) e com o padrão de mercado (ECMA, fabricantes). Nada foi baixado.

## Correções aplicadas
1. Vinco das abas de cola recuado 1t (paredes frente/verso 1t mais curtas em cada ponta).
2. Alívio da aba em cunha contínua (~8°, 0 no canto → 2,4 mm na ponta).
3. Nomes esquerda/direita corrigidos nas peças vistas por baixo; "Fundo (por baixo)".
4. Arte: sangria por face, cola recuada 2 mm, SVG corrigido (como nas outras).
5. Tampa padrão 0,5·A (variação `tampa=total` ou altura em mm); folga 0,5 mm/lado (0,75 quando C > 200, contra efeito pistão).
Teste automático: OK nos 3 tamanhos.

## Rodada 2 (conversa)
Vinco: APROVO. Corte: APROVO. Arte: APROVO. Investigador: concorda em publicar. Sem discordância.

## Decisão: APROVADO
Ideias anotadas: tampa e fundo de parede dupla sem cola, meia-lua nas paredes da tampa total, visor na tampa, `coberta_pela_tampa` no JSON, TrimBox/BleedBox, espessura selecionável (o gerador já aceita t).


## Revisão geral 26/11/2026 (6h17)
Arte reprovou a ficha de arte (partes escondidas tratadas como faces cheias). Corrigido (ver _revisao_geral_2026-11-26.md). Volta 2: arte APROVO; vinco e corte sem bloqueio. Status continua aprovado.
