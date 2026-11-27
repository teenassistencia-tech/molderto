# Revisão geral de fechamento – 26/11/2026 (6h17)
Banca: vinco, corte, arte, investigador do Pacdora (agentes novos, amostragem de 14-18 estruturas cada; scripts sobre os 102 JSON).
Antes da banca: as 34 estruturas foram regeneradas do zero (3 tamanhos cada) – teste automático OK em todas.

## Pareceres (volta 1)
- VINCO: nenhuma reprovação. (a) o "erro de montagem" 0,8 mm (E0004/E0017) e 1,5-3,0 (ondulado) é exatamente o escalonamento proposital de espessura por camada; NÃO mexer na faca – o teste deve descontar camada×t e aplicar a meta <0,5 mm ao resto. (b) legenda das prismas com nº fixo de abas de pó (E0031 60 tem 3, legenda diz 4; E0033 70/100 tem 5, diz 6) -> gerar texto pela contagem. (c) direção da fibra só nas prismas -> seta + campo "fibra" em todas; E0028 aviso "≤300 g ou vinco mais largo".
- CORTE: nenhuma reprovação. Degrau de 0,4 mm com volta de 158° na raiz das tampas (E0002-05, 14, 20, 29) -> chanfro 45° ou R1 (vale p/ prismas reversa); alívio Ø2 na E0028 útil (opção); nós < 0,05 mm (E0014/E0021) limpar; furo euro R ≥ 1 mm; E0022 ponte de 0,9 mm entre cortes -> ≥1,5; SVG em polilinha ok p/ plotter (arcos/DXF = melhoria); folha mínima: arredondar p/ cima, somar marcas de registro, folha do jogo completo nas multipeças, comparação A3 estrita (E0020).
- ARTE: camada "Arte" existe nos 102 PDF/SVG. REPROVOU a ficha de arte de E0007 (paredes do fundo cobertas pela tampa como faces cheias) e E0006 (fundo/laterais da gaveta dentro da luva). Erros de biblioteca: regra do "para_cima" do fundo diferente entre famílias; furos/fendas como "proibido" com sangria entrando (filete branco) -> tipo "vazado" + anel evitar_texto 3 mm; área segura multipedaço (E0023 148); visivel_so_cor sem polígono de sangria; sem_arte sem id do painel; nome de painel sobre furo; seta sobre o nome.
- INVESTIGADOR: pacdora.com abriu (/dielines, /dielines/tuck-end-box-dielines, /tools/fefco-0713). Faltam (comuns, livres): travesseiro, gable com alça, FEFCO 0215/0216, 0701/0713, 0420/0421/0429, 0302, pipoca/balde, flip-top, blind box, cartonagem rígida, berço genérico, comida p/ viagem e hambúrguer concha, pouch. Exclusivos deles (não copiar): esfera e modelos com estilo de marca. Apresentação deles: página por código FEFCO, 3D compartilhável, escolha de material, PDF/AI/DXF grátis, mockup.

## Correções aplicadas
- E0007: regra da E0018 (faixa visível + evitar_texto "coberta pela tampa"; tampa total -> parede escondido_aceita_sangria).
- E0006: só as pontas PE/PD da gaveta (visíveis pelas bocas da luva) têm arte; PF/PV só cor; fundo evitar_texto; meia-lua da luva em sem_arte.
- MODELOS.csv: 5 linhas com variação composta sem aspas (MD-0733..0766) quebravam as colunas -> corrigidas (766 linhas, 10 colunas).

## Volta 2
- ARTE: E0006 APROVO, E0007 APROVO (conferiu áreas seguras e coberturas nos 3 tamanhos e na tampa total). Concorda que "fundo único" e "vazado+anel" não reprovam hoje, com 2 condições: entram como TRAVA antes do site ir ao ar e a biblioteca toda é regerada com teste automático (sangria 3 mm no vazado, anel 3 mm, área segura sem tocar o anel). Junto: itens 4, 5, 6.
- Vinco/corte não tinham bloqueio; as melhorias ficaram na fila.

## Decisão
34 estruturas continuam aprovadas. Pendências de biblioteca (próxima noite, ANTES de estruturas novas): regra única do fundo (para_cima aponta para a aresta da Frente), tipo "vazado"+anel, MultiPolygon, sangria no so_cor, id do painel em sem_arte, teste de montagem descontando camadas, legenda das prismas pela contagem, fibra, chanfro/R1 no degrau, folha mínima.
Fila de estruturas: travesseiro, gable com alça, FEFCO 0215, 0713, 0421/0429, 0302, hambúrguer concha, pipoca, flip-top, garrafa.
