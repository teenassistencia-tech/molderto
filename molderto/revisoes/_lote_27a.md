# Lote 27/11 rodada 1 (20h48) – 6 estruturas novas

Arquivos em /home/claude/Molderto/exemplos/ (PNG de conferência, SVG, PDF, JSON) e geradores em /home/claude/Molderto/estruturas/.
Todas passaram no teste automático (contorno, sobreposição, vincos, medidas, montagem 3D virtual, arte).
Teste automático extra que você pode rodar: `cd /home/claude/Molderto/estruturas && python3 E00NN_nome.py C L A [t] --var chave=valor --out /tmp/claude-0/banca_<seu_nome>`
(escreva só nessa pasta de saída; não altere os arquivos do projeto).

## LOTE A
### E0035 – Caixa de papelão com fundo automático (FEFCO 0711 / 0713)
- Arquivos: E0035_papelao_fundo_automatico_{150x100x100, 220x160x150, 300x200x200}.* (topo=abas → 0711) e _220x160x150_topo-encaixada.* (0713).
- Micro-ondulado onda E, t = 1,5 mm (onda B: t = 3). Emenda 30–40 mm colada por dentro da Lateral direita, cola recuada t+1.
- Fundo automático = mesma lógica da E0005 (cartão, aprovada): abas grandes 1t acima das laterais; folga no meio t/2 de cada lado; recuo das abas nas quinas t/2; abinhas de cola pelas diagonais (cola no verso), 0° armada / 180° achatada.
- Topo 0711: abas estilo 0201, fenda 2t (mín. 4 mm) de fundo reto; maiores com vão de 1,5 mm (onda E). Topo 0713: tampa encaixada (tampa + lingueta + abas de pó) da biblioteca de cartão.
- Altura vinco a vinco Verso/Frente = A + 2t.

### E0036 – Caixa de papelão de tampa encaixada (FEFCO 0215)
- Arquivos: E0036_papelao_tampa_encaixada_{150x80x100, 220x120x160, 300x150x250}.* (fecho=reta) e _220x120x160_fecho-reversa.*.
- Onda E t = 1,5. Corpo colado (emenda 30–40 mm). Tampa + lingueta + 2 abas de pó em cima e embaixo (peça de tampa encaixada da biblioteca, aprovada em cartão), altura vinco a vinco A + 3t; laterais vincam 1t abaixo nas 2 pontas.
- Atenção a avaliar: lingueta (Tk = 10–20 mm), chanfro de entrada 3 mm e folga e = t/2 + 0,5 vêm da versão de cartão: servem em ondulado?

### E0037 – Caixa pirâmide (4 faces) com fundo de tampa encaixada
- Arquivos: E0037_caixa_piramide_{60x60x60, 80x80x90, 110x110x120}.* (C × L = base interna; A = altura do vértice). Também aceita base retangular (C ≠ L).
- Cartão 300–350 g, t = 0,4. 4 triângulos em leque a partir do vértice (Verso, Lateral esquerda, Frente, Lateral direita), aba de cola na aresta da Lateral direita (gruda por dentro do Verso, começa a 22% da aresta a partir do vértice).
- Fundo = tampa articulada na base do Verso (profundidade L, folga e = t/2+0,5 nas pontas), lingueta que encosta por dentro da Frente inclinada (lados estreitam acompanhando a Frente), 2 abas de pó nas bases das laterais (lados a 45°, topo ≥ 8 mm).
- Ângulos de dobra calculados pelas normais da pirâmide ideal; teste 3D por planos (5 planos).

## LOTE B
### E0038 – Caixa com alça (gable / casinha)
- Arquivos: E0038_caixa_gable_alca_{80x50x80, 120x70x110, 180x90x150}.* (fundo=encaixado) e _120x70x110_fundo-automatico.*.
- Cartão t = 0,4. Corpo colado; laterais terminam em triângulo (oitão) 1t abaixo do telhado; Frente e Verso continuam em telhado (45° no auto; altura = (L+t)/2) e em alça vertical (32–55 mm) com furo oval (até 90 × 20 mm, raio total).
- As 2 alças ficam costas com costas (telhado para t/2 antes da cumeeira) e travam com lingueta (10–14 mm) no topo da alça do Verso dobrada 180° sobre a alça da Frente e enfiada numa fenda (largura lingueta + 2 mm, 1,5 mm de altura, Tt − 3 abaixo do topo).
- Abas dos oitões: nos 2 lados inclinados de cada triângulo, dobram 90° para baixo do telhado; pontas perpendiculares à aresta, afastadas 2 mm do telhado na faca e 1,5 mm de cada lado do vértice.
- Fundo encaixado (ECMA A20) ou automático (lógica da E0005).

### E0039 – Bandeja de paredes inclinadas (barca / delivery)
- Arquivos: E0039_bandeja_inclinada_{100x70x35, 150x100x45, 200x140x55}.* (inclinação 15°) e _150x100x45_inclinacao-25.*.
- Cartão t = 0,4. Fundo C+3t × L+t (como a bandeja colada E0012 aprovada); paredes inclinadas δ para fora (5–30°), altura vertical A + t/2.
- Abas de cola nas pontas da frente/verso, desenhadas pelo POUSO na lateral vizinha (recuo 5 mm da borda, cortadas a 2 mm de qualquer outra peça na faca, lascas < 3 mm removidas); ângulo de dobra da aba = acos(sen²δ). Cantos da borda R3.

### E0040 – Caixa de hambúrguer (concha / clamshell)
- Arquivos: E0040_caixa_hamburguer_{90x90x40, 110x110x45, 130x130x55}.* e _110x110x45_tampa-30.*.
- Cartão t = 0,4. Fundo = bandeja inclinada (15°) igual à E0039; tampa = outra bandeja inclinada (altura = A no auto) cuja borda é igual à borda do fundo; as duas Paredes verso ligadas pela borda (dobradiça 2δ).
- Fecha com lingueta (12–18 mm, largura min(40; 0,3 C)) na borda da Parede frente da tampa, que deita por fora da Parede frente do fundo e entra na fenda (Tl − 3 abaixo da borda).
- Face principal da logo = topo da tampa.
