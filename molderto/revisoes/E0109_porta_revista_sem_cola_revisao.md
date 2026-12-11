# E0109 – Porta-revista / porta-arquivo SEM COLA – REVISÃO DA BANCA
Rodada 11/12/2026 02h17 (noite 10–11/12). Gerador: estruturas\E0109_porta_revista_sem_cola.py (usa molderto_ondulado.caixa_parede_dupla + _strip_alivio/_tira da E0102 + _furo da E0103; biblioteca SEM mudança).

## Estrutura
FEFCO 0422 em pé: caixa_parede_dupla girada (eixo x = profundidade L, eixo y = largura da lombada C); 'E' = LOMBADA alta e 'D' = FRENTE baixa, as 2 de parede dupla rolada (vinco duplo, faixa 2t+0,5; interna = externa − t − 0,5; linguetas nas fendas do fundo, fenda +1 mm no fundo; 1 lingueta central quando o vão não comporta 2 com 12 mm entre fendas). Frente: externa = max(60; 25/35/50% A) + t + 0,5 (faixa SD e frente interna descem d = H − frente). Laterais simples em rampa reta (patamar max(30; 0,22 Bx), quina R15, frente R1) com 4 orelhas (alívio 8 mm junto ao fundo) presas entre as camadas. Furo de dedo oval 24x54 / redondo Ø28 nas 2 camadas (interna 2 mm maior por lado), ponte 15 mm ao vinco do topo; campo de etiqueta abaixo.
Material: t auto 1,5 (onda E) até A 320; 3,0 (onda B) acima (obrigatória). Limites C 75–160, L 150–340, A 150–360, A ≥ 0,6 L.

## Rodada 1
- VINCO: APROVO c/ ressalvas – folga da camada interna 0,5/lado apertada; vinco duplo pede canal único largo; lingueta 1,5t na onda B.
- CORTE: REPROVO – ponta em cunha ~2 mm no entalhe das orelhas da lombada (furo); microdegrau 0,5 mm na ponta da faixa do vinco duplo; lingueta curta; faca do G 1267x815 passa da chapa 1300x850 com margem; aproveitamento 32–36%.
- ARTE: APROVO – para_cima, face principal única (lateral), furos em furos_painel de PE/PEI alinhados, etiqueta dentro da área segura. Ajustes: nomes das laterais; area_etiqueta não desenhada no PNG/SVG (pendência de biblioteca).
- INVESTIGADOR: APROVO – Pacdora sem porta-revista público (só archive/storage/file pocket); tipo comum livre (Uline Magazine File Box sem cola, Bankers Box, Leitz); A4 e ofício cobertos.

## Aplicado
Orelhas da lombada terminam 4 mm abaixo do furo da camada interna (sem entalhe; check novo); faixa do vinco duplo com alívio = t + folga (rente à parede externa, sem microdegrau); folga 1,0 (E) / 1,5 (B) por lado; ficha: canal único com 2 réguas (~7 E / ~11 B); aviso automático quando a faca passa de 1250x800; laterais "Lateral A (logo)" / "Lateral B"; plano extra z = −frente para a faixa do topo da frente (erro de montagem 0,00 mm). Mantido: lingueta t + 1,5 (padrão da biblioteca E0008/E0009/E0102/E0104; mais longa sai por baixo do fundo).

## Rodada 2
VINCO APROVO, CORTE APROVO, ARTE APROVO, INVESTIGADOR APROVO → **APROVADA 4/4.**

## Pendências (não bloqueiam)
- Biblioteca: desenhar area_etiqueta no PNG/SVG (E0103/E0104/E0109).
- Ficha: casar a faca cabeça-com-pé (aproveitamento 32–36%). G (120x300x340 onda B) = faca 1268x816: máquina maior/plotter (aviso no JSON).
- Investigador: protótipo físico em onda E e onda B (trava das linguetas t+1,5).

## Modelos
MD-3136…MD-3160 (25), todos testados com t padrão e com 2,0 (A ≤ 320) ou 3,2 (A > 320): 50/50 OK; sem C;L;A;variação repetidos.
