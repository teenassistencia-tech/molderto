# Lote da rodada 2 (25/11, 23h17) – E0008, E0009, E0010 (família "parede dupla sem cola", papelão microondulado onda E, t = 1,5 mm)
Código comum: /home/claude/Molderto/estruturas/molderto_ondulado.py (função caixa_parede_dupla). Geradores: E0008_caixa_correio.py, E0009_bandeja_parede_dupla.py, E0010_caixa_pizza.py.
Exemplos em /home/claude/Molderto/exemplos/ (PNG/SVG/PDF/JSON):
- E0008 Caixa correio / mailer (FEFCO 0427): 150x100x50, 220x160x80, 300x220x100. Variação dedo=sim|nao (recorte de dedo no topo da frente).
- E0009 Bandeja sem cola de laterais duplas (FEFCO 0422), aberta: 200x150x50, 300x200x60, 400x300x80. Variação frente=simples|dupla.
- E0010 Caixa de pizza (família 0427, baixa): 250x250x40, 300x300x45, 350x350x45. Variações respiro=sim|nao (furos Ø8 alinhados nas 2 camadas das laterais), dedo.
Regras de cálculo usadas (folga 0,5 mm por lado; pizza 1,0):
- Fundo Bx = C + (camadas lateral esq + dir)·t + 2·folga (lateral rolada = 3 camadas: externa + orelha + interna).
- By = L + (camadas da frente + verso)·t + 2·folga (correio: frente externa + interna + lingueta da tampa + verso = 4t).
- Parede externa H = A + t + 0,5; parede interna (rolada 180°) Hi = H − t − 0,5, com linguetas de travamento (comprimento t + 1,5) que entram em fendas no fundo
  (fenda da frente centrada a 1,5t do vinco, largura t + 2; fenda lateral centrada a 2t, largura t + 2,5; comprimento lingueta + 1,5).
- Orelhas nascem da Frente e do Verso (altura Hi − 1,5; largura ≤ By/2 − 2) e ficam presas entre as camadas das laterais.
- Correio/pizza: Verso Hv = H + t/2; Tampa Ty = By + t/2; lingueta da tampa (altura ≤ H − 2t − 2) entra por trás da frente dupla, entre as laterais internas;
  abas laterais da tampa descem por dentro das laterais.
- Faca vista por BAIXO (lado externo do fundo): lado x<0 da faca = lateral DIREITA da caixa montada.
- Pizza: faces internas das paredes roladas marcadas sem arte (contato com alimento).
- Teste automático: OK nos 9 tamanhos (modelo 3D de espessura zero, tolerância t + 0,5 = 2,0 mm).
