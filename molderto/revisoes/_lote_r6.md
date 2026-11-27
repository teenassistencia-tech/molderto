# Lote da rodada 6 (26/11, 3h17)
Leia antes: /home/claude/Molderto/revisoes/_brief_banca.md (padrão, formato da resposta). Código comum: /home/claude/Molderto/estruturas/molderto.py,
molderto_pecas.py e molderto_ondulado.py (caixa_parede_dupla = mesma peça das E0008/E0009/E0010 já aprovadas).
Arquivos: /home/claude/Molderto/exemplos/<codigo>_<nome>_<CxLxA>[_variacao].png/.svg/.json ; geradores em /home/claude/Molderto/estruturas/.
Teste automático (contorno, sobreposição, medidas, montagem 3D de espessura zero, cola no alvo, arte dentro) já passou em todos.

## Lote A – sem cola / gaveta (micro-ondulado E t = 1,5; cartão 450 g t = 0,6)
- E0026 Caixa tampa e fundo SEM COLA: fundo = bandeja de laterais duplas (caixa_parede_dupla, rolar E/D, como E0009 aprovada);
  tampa = a mesma bandeja, vão interno = fundo por fora (Bx + t, By + t) + folga 2 mm (cartão 1 mm), altura auto max(20; 0,45A) | total | mm.
  Na tampa os nomes esquerda/direita são os da caixa montada (vista de cima); logo principal no topo da tampa; paredes do fundo com arte só na faixa
  visível abaixo da tampa (resto evitar_texto). Exemplos: E0026_tampa_fundo_sem_cola_150x150x60, _250x180x80, _350x250x100, _200x150x60_tampa-total.
- E0027 Caixa gaveta de laterais duplas: gaveta sem cola (caixa_parede_dupla rolar E/D/F, frente dupla com recorte de dedo elíptico que atravessa as
  3 camadas, como E0008/E0010) + luva colada (tubo ao longo da profundidade; vão = gaveta por fora + folga 2 mm; aba de cola por dentro do lado esquerdo,
  cola recuada t + 1; meia-lua R2 nas 2 pontas do topo, opcional). Arte: logo no topo da luva; frente da gaveta com arte; laterais/verso da gaveta só cor;
  fundo da gaveta evitar_texto. Exemplos: E0027_gaveta_parede_dupla_120x120x40, _200x150x60, _300x220x80, _200x150x60_dedo-nao_recorte-nao.

## Lote B – cartão t = 0,4 (presente/festa)
- E0028 Caixa explosão (caixa surpresa): cruz de 5 painéis (fundo C+t × L+t, paredes A + t/2; frente/verso recuam 1t nas pontas, como a bandeja aprovada),
  SEM cola, paredes caem abertas ao tirar a tampa. camadas=1|2|3 (cada camada interna: C − 2(2t + 3) e A − 6; fundo colado com dupla face no meio).
  Tampa = bandeja de cantos colados (bandeja() aprovada), vão = cruz por fora (C + 2t) + 1 mm, altura auto max(15; 0,3A). Arte das paredes da camada de
  fora só na faixa abaixo da tampa; fotos internas pedem impressão frente e verso (anotado).
  Exemplos: E0028_caixa_explosao_80x80x80, _100x100x100, _150x150x120, _100x100x100_camadas-3.
- E0029 Cachepô / caixa aberta de fundo automático: corpo colado + fundo automático IDÊNTICO à E0005 aprovada; topo aberto (vinco a vinco A + t).
  borda=nao|dobrada (faixa de max(12; min(25; 0,15A)) dobrada 180° para dentro em cada parede, pontas recuadas t + 0,5 com chanfro 1,5).
  Exemplos: E0029_cachepo_fundo_automatico_70x70x70, _100x100x100, _140x120x130, _100x100x100_borda-dobrada.

## Lote C – display (micro-ondulado E t = 1,5)
- E0030 Display de balcão: fundo Bx = C + 3t × By = L + 2t + 0,5; frente baixa auto max(20; 0,35A); laterais inclinadas (altura da frente → A + t/2 atrás);
  painel de trás = lateral + testeira (auto max(50; min(150; 0,45C))). Abas de cola nas pontas da frente e de trás (1,5 mm/t+1 acima do vinco, cunha 15°,
  topo acompanhando a inclinação) coladas por dentro das laterais. Testeira DUPLA: o painel de trás sobe, faixa (vinco duplo t + 0,5) e a camada interna
  desce por dentro com 2-3 linguetas nas fendas do fundo (fendas atravessam o vinco fundo/trás) — o lado impresso da camada interna fica virado para o cliente
  (logo principal). O teste 3D cobre fundo e trás (laterais/frente não são retângulos inteiros).
  Exemplos: E0030_display_balcao_150x100x60, _220x150x80, _300x200x100, _220x150x80_testeira-120.
