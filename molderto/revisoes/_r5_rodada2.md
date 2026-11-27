# Rodada 5 – volta 2 da banca (pareceres da volta 1 + correções já aplicadas e testadas)
Arquivos regenerados em /home/claude/Molderto/exemplos/ (mesmos nomes) e geradores em /home/claude/Molderto/estruturas/. Teste automático OK em todos.

## LOTE A
### Pareceres volta 1 (resumo)
- VINCO: E0020 **REPROVO** [BLOQUEIA] abas de pó de cima tapam a fenda (vão de 2,4 mm; 29,6 de 32 mm bloqueados) → entalhe nas abas; melhorias: aviso de peso/capacidade,
  fibra. E0021 APROVO (tampa 0,6 mm comprida → Dl = L; lingueta só por atrito; conflito lingueta × berço). E0022 APROVO (interferência com lingueta: A_berço ≤ A_caixa − Tk − 3; vinco encostado no canto → recuar 1 mm).
- CORTE: E0020 **REPROVO** [BLOQUEIA] mesmo defeito da fenda tapada; fenda de moeda 5 mm (R2,5) para a faca; folha SRA3. E0021 APROVO (ponta da dobradiça: vinco da tampa 1 mm antes do corte;
  Dl = L + 0,5t; Tk × berço; folha). E0022 APROVO (alívio no canto da perna; furo quadrado: ponte 8 e borda 7; folga com lingueta).
- ARTE: E0020 APROVO (regra única do "para cima" do fundo no catálogo → revisão geral; nome sobre a fenda no PNG). E0021 APROVO (com visor a logo vai para faixa/PF; moldura ≥ 21 mm;
  ids PE/PD x nomes vêm da peça bandeja() comum → revisão geral). E0022 **REPROVO** [BLOQUEIA] plataforma marcada como face principal sem área útil para logo (Ø5–17 mm) →
  só cor/padrão; [BLOQUEIA código comum] _art_faces exporta só o maior pedaço da área segura → revisão geral (com o berço como só cor, deixa de afetar esta rodada).
- INVESTIGADOR: E0020 MELHOR (Pacdora não tem cofrinho de cartão com fenda; ideias: fundo automático/1-2-3/picote, fenda na frente, fenda em X, aba de pendurar).
  E0021 FALTA detalhe: abas laterais na tampa (acima de ~150 mm), versão sem cola (roll end tuck front), visor oval/hexagonal; ligar ao berço. E0022 MELHOR (ideias: furo com fendas
  radiais/estrela, presets 4/6/9/12/16/20/25). Faltam no catálogo: travesseiro, gable com alça, display de balcão, hexagonal, flip-top premium/caixa livro.
### Correções aplicadas
1. E0020: degrau/entalhe na ponta das 2 abas de pó de cima: tudo do lado da tampa até 4,5 mm além da fenda sai numa profundidade = Dd − (Wc/2 − fw/2 − 2)
   (libera a fenda inteira + 2 mm de cada ponta; largura além da fenda +2 mm de cada lado; cantos R2; sem lasca fina). Fenda de moeda 32 × 5 (R2,5). Texto de capacidade (~1 kg; colar a lingueta do fundo
   para mais peso; triplex 350–400 g quando A ≥ 120) e fibra no material.
2. E0021: Dl = L; vinco da tampa de t+1 até Bx−t−1 (alívio de 1 mm nas pontas da dobradiça); visor com moldura ≥ 21 mm e, com visor, logo principal passa para a parede da frente;
   montagem avisa a altura máxima do berço (A_caixa − lingueta − 3).
3. E0022: plataforma vira "visível só cor/padrão" (sem logo, sem direção); vincos das 4 pernas param 1 mm antes das pontas; furo quadrado com ponte 8 mm e borda 7 mm;
   aviso de altura máxima com caixa de lingueta e de tinta/verniz para alimento.
### Fica como ideia (não aplicado): travas de ombro na lingueta da E0021, abas laterais na tampa, versão sem cola; fundo automático/picote e fenda na frente no cofrinho;
   furo em estrela; presets de quantidade; teste automático "projeção da fenda livre das abas" (checagem numérica do entalhe entrou nas medidas).

## LOTE B
### Pareceres volta 1 (resumo)
- VINCO: E0023 **REPROVO** [BLOQUEIA] cortes do cartão passam exatamente pelo canto (cartão cai) → corte a 45° com catetos de 7 mm + 2 mm; [BLOQUEIA] vão do bolso = C sem folga →
  abas de 8 mm, vão C + 4; melhorias: laminação × cola, bolso-dois só 47% colado na lombada, bolso plano com L ≥ 6. E0024 APROVO (fibra; ilhós ≥ 8 mm do topo). E0025 APROVO
  (fenda t + 0,6 frouxa → t + 0,3; fundo da fenda R = w/2; micro-ondulado para A > 80 ou C > 250).
- CORTE: E0023 **REPROVO** [BLOQUEIA] mesmos 2 defeitos (cartão e folga); melhorias: refugo de 1,3 mm entre aba e capa → 3 mm; bolso-dois; 148 sem cortes; folha 76 × 112.
  E0024 APROVO (vinco 1 mm antes do vértice do chanfro; ilhós; folha N-up; furo Ø5 no plotter). E0025 **REPROVO** [BLOQUEIA] fenda de 1,1 mm inviável em faca de aço/plotter →
  max(1,5; t + 1,0) com fundo R = w/2.
- ARTE: E0023 APROVO (cor da lombada fina = cor da capa; dobra do bolso; laminação; "contracapa" no texto; 148 sem cortes). E0024 **REPROVO** [BLOQUEIA] anel de 2,5 mm em volta do furo como
  "proibido" (rosquinha branca) → "evitar_texto"; melhorias: tag dobrada abrir como livro (Verso | Frente). E0025 APROVO (tira não deve ser logo principal → só cor; faixa das fendas evitar_texto).
- INVESTIGADOR: E0023 FALTA variações (bolso sem cola com travas, boca recortada, lombada larga/sanfona, aba de fechamento, presets em polegada). E0024 FALTA formatos (redonda/oval,
  coração próprio, bandeira, quadrada; furo de canto; picote; N-up). E0025 IGUAL/MELHOR (ideias: recorte de dedo, alturas diferentes, gerar junto com a caixa). Todas estruturas comuns de mercado.
### Correções aplicadas
4. E0023: cortes do cartão corrigidos (45°, catetos 7 mm + 2 mm de cada lado, cada canto entra ~5 mm atrás do bolso); abas de 8 mm e capa C + 2·8 + 8 → vão livre do bolso = C + 4 (A4 continua 234 × 305);
   aba começa 3 mm abaixo do vinco do bolso; bolso-dois: abas INTEIRAS dos 2 lados da lombada (o bolso recua sc = máx(3; (2g + 4 − (L+t))/2) do vinco e a capa cresce o mesmo, canal de 4 mm);
   bolso ≥ 66 mm quando cartao=sim; textos: contracapa, fita dupla face/hot-melt com laminação, aviso do bolso plano; lombada fina = cor contínua da capa.
5. E0024: anel do furo vira evitar_texto; tag dobrada agora Verso | Frente (abre como livro); vinco para 1 mm antes do vértice do chanfro; ilhós com centro ≥ 8 mm do topo; fibra no sentido de A.
6. E0025: fenda = máx(1,5; t + 1,0) com fundo semicircular R = w/2 (t 0,5 → 1,5 mm; t 1,5 → 2,5 mm); tiras viram "só cor/padrão" (sem logo principal); faixa das fendas evitar_texto;
   aviso automático de micro-ondulado quando A > 80 ou C > 250 com cartão.
### Ponto em discussão: largura da fenda da E0025 — VINCO pediu t + 0,3 (mais firme), CORTE exigiu ≥ 1,5 mm (fabricação). Aplicado o do corte; digam se aceitam
   (alternativa para firmeza: entrada da fenda com 2 "dentes" de 0,3 mm? ou só aceitar a folga de 1 mm em cartão).
