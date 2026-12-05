# Correção – fendas das laterais roladas (biblioteca molderto_ondulado.py) – 05/12/2026 03h17

Achado pela banca da E0097 (vinco e corte, independentes): em caixa_parede_dupla as fendas das LATERAIS estavam espelhadas no vinco Fundo/Lateral – 5,25 mm na parede e só 1 mm no fundo (t 1,5). Montada, a lingueta da lateral interna desce em x = wE (3,5 mm para dentro do fundo) e batia no fundo, sem entrar. A fenda da FRENTE sempre esteve certa.
Conferido em 3D (fold3d) na E0010 300x300x45: pontas das linguetas em x = 3,5; fenda de −5,25 a +1,0.

Correção: a0 = xb + sg·1,0; a1 = xb − sg·(wE + t/2 + 1,0) → fenda 1 mm na parede e wE + t/2 + 1 no fundo (igual à frente).
Teste automático NOVO (confere_linguetas): todas as pontas de lingueta que passam por baixo do fundo caem dentro de uma fenda (margem 0,3 mm). Com a biblioteca antiga o teste falha (ex.: E0010 350: 36 de 54 pontas fora; E0026 350: 24 de 24).

Afeta: E0008, E0009, E0010, E0026, E0027 (estruturas que usam caixa_parede_dupla com laterais roladas).
Regressão: 220 modelos do MODELOS.csv dessas 5 estruturas: 220/220 teste OK com a biblioteca nova (com o teste das linguetas); geometria de painéis e de todos os outros cortes IGUAL nos 220; só as fendas mudaram (220/220). 61 exemplos regerados em exemplos\.
Banca: a correção é a proposta numérica idêntica de vinco e corte na rodada 1 da E0097 e foi conferida por ambos na rodada 2 (fendas 98,0–104,75, lingueta em ~103).
Também mudou molderto.py (aditivo): JSON traz 'furos' em cada painel (fendas, respiro, dedo, visor) – inclusive camadas internas sem arte – para o 3D furar todas as camadas.
