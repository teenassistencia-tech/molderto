# Lote 27/11 rodada 23h17 – 2 estruturas novas

Arquivos em /home/claude/Molderto/exemplos/ (PNG de conferência, SVG, PDF, JSON); geradores em /home/claude/Molderto/estruturas/.
Ambas passaram no teste automático. Rodar: `cd /home/claude/Molderto/estruturas && python3 E00NN_nome.py C L A [t] --var chave=valor --out /tmp/claude-0/banca_<seu_nome>`
(escreva só nessa pasta; não altere os arquivos do projeto).

### E0041 – Copo de batata frita / pipoca (paredes inclinadas, 4 cantos colados)
- Arquivos: E0041_copo_batata_pipoca_{70x35x90, 90x45x110, 110x55x130}.* (frente=recortada, inclinação 10°), _90x45x110_frente-reta.*,
  _150x80x200_inclinacao-15.*, _60x30x60.*
- Mesma biblioteca da bandeja inclinada E0039 (aprovada): fundo C+3t × L+t, paredes abertas δ (5–15°), altura A + t/2, abas de cola pelo pouso
  (recuo 5 mm da borda, 3 mm das outras peças), borda R3. Cartão 300–350 g para alimentos, t = 0,4.
- frente=recortada: arco côncavo na borda da Parede frente, corda = min(0,62 boca; boca − 2·max(14; aba+6)), profundidade = min(0,28 h; 0,45 corda; 40),
  quinas onde o arco encontra a borda com R3. A parede da frente continua inteira até os cantos (abas de cola intactas).
- Logo: Parede frente (abaixo do arco). Verso inteiro para cardápio/QR.

### E0042 – Caixa travesseiro (pillow box)
- Arquivos: E0042_caixa_travesseiro_{100x60x20, 160x90x30, 220x120x40}.* e _160x90x30_janela-sim.*
- C = comprimento nas pontas (dobras laterais), L = largura (corda), A = espessura máx. no meio. Corte transversal = lente de 2 arcos (cada lado sobe A/2):
  ρ = (L²/4 + (A/2)²)/A, φ = asen(L/2ρ), painel planificado Wp = 2ρφ + t.
- Vinco das pontas = curva exata x = x0 ∓ ρ(cos θ − cos φ) (flecha A/2), que cai num plano a 45° com a caixa armada; contorno da lente = espelho do vinco
  em relação à linha da ponta (lente de profundidade A). Alívio redondo R1,5 no encontro das 2 lentes (ponta da dobra lateral Frente|Verso).
- Aba de cola (10–15 mm, cantos 45° + R2) no Verso, gruda por dentro da borda livre da Frente; termina 2 mm antes do início das lentes.
- Teste 3D NOVO (curvo): leva os pontos ao cilindro da lente e confere vinco curvo no plano de 45°, corda/altura da lente e bordas que se encontram (erro ≤ 0,01 mm).
  As 2 lentes de cada ponta se cruzam no meio (é assim que a travesseiro fecha: uma por cima da outra).
- Lentes = evitar_texto (curvas e sobrepostas). Logo na Frente. Janela opcional (visor com acetato).
