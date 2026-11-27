# Lote da rodada 4 (26/11, 1h17)
Leia antes: /home/claude/Molderto/revisoes/_brief_banca.md (padrão, formato da resposta). Código comum: /home/claude/Molderto/estruturas/molderto.py,
molderto_pecas.py e (novo) molderto_rsc.py.

## Lote A (papelão ondulado, onda B t = 3,0 mm)
- E0015 Caixa de papelão aberta / meia maleta (FEFCO 0200): só abas no fundo, topo aberto. Mesma geometria da caixa maleta 0201 já aprovada
  (fenda entre abas s = 2t com fundo reto; emenda 30–40 mm colada/grampeada por dentro da Lateral direita, recuada s/2 onde há fenda e 2 mm no topo aberto).
  Altura vinco a vinco = A + t (só 1 ponta com abas). Variação fundo=encontro|sobrepostas|centro.
  Gerador estruturas/E0015_caixa_papelao_aberta_0200.py. Exemplos: exemplos/E0015_caixa_papelao_aberta_0200_200x150x100, _300x200x150, _400x300x200, _300x200x150_fundo-centro.
- E0016 Caixa de papelão de abas centrais (FEFCO 0204): abas menores (laterais) com (C+t)/2 − 1 e maiores (frente/verso) com (L+t)/2 − 1: todas se encontram no meio
  com vão de 2 mm. Altura vinco a vinco A + 2t. Gerador estruturas/E0016_caixa_papelao_abas_centrais_0204.py. Exemplos: _200x150x100, _300x200x200, _400x300x250.
- E0018 Caixa de papelão tampa e fundo telescópica (FEFCO 0301): 2 bandejas de cantos colados (mesma peça bandeja() da E0007 aprovada em cartão), agora com t = 3
  e abas de canto maiores g = 25–45 mm (cola ou grampo). Base vinco a vinco C + 3t × L + t, parede A + t/2. Tampa: vão = fundo por fora (C+4t, L+2t) + folga total máx(2, t);
  altura da tampa auto = máx(40, A/2), ou total. Gerador estruturas/E0018_caixa_papelao_tampa_fundo_0301.py. Exemplos: _200x150x80, _300x220x100, _400x300x150, _300x220x100_tampa-total.

## Lote B (cartão t = 0,4)
- E0017 Caixa de abas coladas (tipo caixa de cereal / seal end, ECMA A40). Corpo colado de 4 painéis (mesma peça das tampas encaixadas aprovadas).
  Em cada ponta: 2 abas de pó nos laterais (vincam 2t para dentro, chanfradas, recuo de 1 mm de cada lado), aba interna no Verso (vinca 1t para dentro,
  recuo 1 mm de cada lado, comprimento L − t − 1... = (L+t) − 2t − 1) com área de cola (verde, no lado impresso, recuada 2+t do vinco e 3 mm das bordas),
  aba externa na Frente (largura cheia, comprimento (L+t) − 0,5, cantos livres R2) que gruda por cima. Altura da Frente vinco a vinco = A + 4t. Variação visor=nao|retangular|redondo.
  Gerador estruturas/E0017_caixa_abas_coladas.py. Exemplos: exemplos/E0017_caixa_abas_coladas_80x30x120, _150x50x200, _200x70x280, _80x30x120_visor-retangular.
Obs.: o teste automático (montagem 3D de espessura zero, tolerância t + 0,5) já passou em todos.

## Lote B (cont.)
- E0001 Sacola de papel – VERSÃO 2 (a v1 foi aprovada pelo dono em 25/11; aqui ela foi convertida para a biblioteca, mantendo as medidas):
  papel kraft 120–180 g (t = 0,2). Verso C+t | fole em 2 metades (L+t)/2 com vinco central | Frente | fole direito; aba de cola 20 mm (≤ L/2 − 3) por dentro da 2ª metade
  do fole direito. Reforço do topo T = 0,2A (30–50 mm) dobra 180° para dentro (divisas entre as faixas do reforço = vinco "de laço", JSON vincos_extra).
  Fundo: aba do Verso L/2 + 15 com cola nos 15 mm de sobreposição; aba da Frente L/2; abas dos foles L/2 (1 peça por fole) com diagonais de achatar a 45°
  do canto do fundo até o vinco central (só servem para a sacola dobrar achatada). Alça: alca=furos (4 furos Ø5 por face, parede + espelho no reforço) | vazada (oblongo
  ≤ 90 × 22 mm atravessando parede e reforço) | sem. Gerador estruturas/E0001_sacola_papel.py (a v1 está em E0001_sacola_papel_v1_original.py).
  Exemplos: exemplos/E0001_sacola_papel_100x50x200, _200x80x250, _320x110x400, _200x80x250_alca-vazada, _320x110x400_alca-sem.
- E0019 Envelope de bolso (papel 120–180 g, t = 0,15). C × A = cartão que vai dentro, L = espessura do conteúdo; envelope = cartão + 3 + L.
  Frente (endereço) no centro; abas laterais trapézio 45° (ws = mín(0,22W; 0,4H)); aba de baixo (0,62H; 0,70H no bico) colada sobre as laterais (cola nas faixas
  verdes do lado impresso das laterais); aba de fechar reta (0,48H) ou bico (ombros mais em pé + ponta). Todas dobram 180° para trás. Teste extra no gerador:
  costas fechadas cobrem 100% e o bolso (laterais + baixo) cobre até 60% da altura. Gerador estruturas/E0019_envelope.py.
  Exemplos: exemplos/E0019_envelope_150x1x100, _210x1x100, _220x2x155, _150x1x100_aba-bico.
