# Lote 27/11 rodada 23h17 (parte 2) – E0043 Cone de papel
Arquivos: /home/claude/Molderto/exemplos/E0043_cone_{60x0x120, 80x0x150, 100x0x200}.* (boca reta) e _80x0x150_boca-inclinada.*; gerador estruturas/E0043_cone.py
(rodar com --out /tmp/claude-0/banca_<nome>; não alterar arquivos).
- C = diâmetro interno da boca, A = altura (ponta à boca), L não usado (0). Papel cartão 250–300 g, t = 0,35.
- Setor: raio s = √(A² + R²), R = (C+t)/2, ângulo 2πR/s; + sobreposição colada G = max(10; min(18; 0,12C+4)) mm na boca (sem vinco: cone enrolado).
- Cola no lado impresso da sobreposição (entra por dentro da borda da costura), recuada 2 mm da boca e 3 mm da borda livre, começa a 12 mm da ponta.
- boca=inclinada: a boca fica num plano inclinado, frente (lado oposto à costura) 0,30 A mais baixa (cone de crepe/sorvete). Cantos da boca com as bordas retas R2. Ponta viva (ângulo do setor).
- Teste 3D curvo: enrola o setor no cone e confere boca no plano previsto, diâmetro C+t e sobreposição coincidindo com o início (erro 0,00).
- Arte: 1 face (setor); para_cima = radial na frente (ψ = π); area_logo na frente entre 45% e 92% da altura; costura e 25 mm da ponta = evitar_texto; cola proibida.
