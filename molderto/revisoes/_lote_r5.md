# Lote da rodada 5 (26/11, 2h17)
Leia antes: /home/claude/Molderto/revisoes/_brief_banca.md (padrão, formato da resposta). Código comum: /home/claude/Molderto/estruturas/molderto.py e molderto_pecas.py.
Arquivos: /home/claude/Molderto/exemplos/<codigo>_<nome>_<CxLxA>[ _variacao].png/.svg/.json ; geradores em /home/claude/Molderto/estruturas/.
Teste automático (contorno, sobreposição, medidas, montagem 3D de espessura zero, cola no alvo, arte dentro) já passou em todos.

## Lote A (cartão t = 0,4) – família doces/presente
- E0020 Caixa cofrinho: corpo colado de 4 painéis + tampa encaixada em cima e embaixo (mesma peça das tampas encaixadas E0002 já aprovadas: tampa
  com chanfro de entrada, lingueta, abas de pó, trava de fenda). Na tampa de cima, fenda centrada no sentido de C: moeda 32 × 4 mm ou nota 75 × 5 mm
  (cantos redondos). O fundo abre para tirar o dinheiro. Material sugerido 350 g. Gerador E0020_caixa_cofrinho.py.
  Exemplos: E0020_caixa_cofrinho_60x60x80, _80x60x120, _100x80x150, _100x80x150_fenda-nota.
- E0021 Caixa de doces com tampa articulada: bandeja de 4 cantos colados (mesma peça bandeja() das E0007/E0012 aprovadas: base C+3t × L+t, parede A+t/2,
  abas de cola 1,5 mm acima do vinco com cunha de 15°) + tampa presa no topo da parede de trás (vinco só no trecho t…Bx−t), tampa Bx × (L+1,5t),
  lingueta (10–20 mm, largura C − 1, raio nos cantos) que entra por dentro da parede da frente. Recorte de dedo em meia-lua (R ≤ 0,4 parede) no topo da parede da frente (dedo=sim|nao).
  Visor na tampa (visor=nao|retangular|redondo). Gerador E0021_caixa_doces_tampa_articulada.py.
  Exemplos: E0021_caixa_doces_tampa_articulada_80x80x35, _120x120x35, _200x150x45, _120x120x35_visor-retangular.
- E0022 Berço (calço) com furos para doces, sem cola: plataforma (C − 1 − t) × (L − 1 − t) com grade de furos (auto: passo mínimo 36 mm → furo ~30–33 mm para
  brigadeiro na forminha nº 4; ou grade=NxM, d=diâmetro), ponte mínima 6 mm entre furos e 5 mm até o vinco; 4 pernas de altura A − t/2 dobram para baixo,
  laterais recuadas t + 0,5 em cada ponta (não colidem), cantos livres R2. Entra solto na caixa (C × L = interna da caixa onde ele vai, ex.: E0021/E0012).
  furo=redondo|quadrado. Gerador E0022_berco_doces.py. Exemplos: E0022_berco_doces_80x80x20, _120x120x20, _200x150x25, _120x120x20_furo-quadrado, _160x120x40_d-50_grade-2x2.

## Lote B (papelaria / acessórios)
- E0023 Pasta com bolso (folder): C × A = documento (A4 = 210 × 297), L = lombada (mín. 3). Capa = C + 2·10 + 4 (A4 → 234) × A + 8 (305). Vista de fora:
  Contracapa | Lombada (L + t, 2 vincos) | Capa. Bolso (altura 0,30·altura, 60–110 mm) preso na borda de baixo da contracapa, dobra 180° para dentro; abas de cola de 10 mm
  nos 2 lados do bolso dobram 180° por baixo do bolso e colam no lado de dentro da capa (cola no lado impresso da aba). Vão livre do bolso entre as abas = C.
  Bolso 1 mm para dentro da borda de fora e 3 mm antes do vinco da lombada. 4 cortes diagonais de 8 mm para cartão de visita 90 × 50 (cartao=sim|nao).
  bolso=um|dois (dois: abas do lado da lombada mais estreitas, 3 + L mm, e escalonadas: uma na metade de cima, outra na de baixo). Gerador E0023_pasta_bolso.py.
  Exemplos: E0023_pasta_bolso_148x3x210, _210x3x297, _230x10x310, _210x3x297_bolso-dois.
- E0024 Tag de pendurar: C × A = tag pronta (L não usado = 0). formato=chanfrado (cantos de cima a 45°, c = min(0,22C; 14)) | arredondado | reto (R2);
  furo Ø5 (ou 4,5 para ilhos) centrado a max(7; 0,11A) do topo. dobra=sim: livrinho com vinco vertical, Frente | Verso, verso dobra 180° para trás, furos espelhados.
  Gerador E0024_tag.py. Exemplos: E0024_tag_40x0x70, _50x0x90, _70x0x110, _50x0x90_formato-arredondado, _50x0x90_dobra-sim, _50x0x90_dobra-sim_formato-arredondado.
- E0025 Divisória em grade (colmeia) sem cola: tiras longas (C − 1) com fendas por cima (H/2 + 0,5) e tiras curtas (L − 1) com fendas por baixo (H/2 − 0,5),
  H = A − 1, fenda = t + 0,6 (mín. 1 mm) com chanfro de entrada de 1 mm; quantidade de cada tira no nome da peça. grade=auto (≈55 mm por célula) ou NxM.
  t padrão 0,5 (cartão 400 g); micro-ondulado t = 1,5. Gerador E0025_divisoria_grade.py.
  Exemplos: E0025_divisoria_grade_120x80x50, _200x150x80, _300x200x120, _300x200x120_grade-3x2 (este com t = 1,5).
