# Correção de biblioteca – molderto_prisma, aba de cola (28/11/2026 14h17)
Pedido: banca de CORTE na E0064 (aba de cola a 1 mm do vinco da aba de pó da parede alvo, cola a 1,53 mm, chanfro ~15°).
Mudança: yb/yt = 2,0 mm das pontas (antes 1,0); chanfro = min(G·tan35°; (yt-yb)/4) (antes min(4; 0,3G)). Nada mais.
Regeneradas: E0031, E0032, E0033, E0034, E0063 (30 exemplos, teste automático OK, erro 0,40); 121 modelos do catálogo testados, 0 falhas. E0064 já tinha (JSON idêntico).
Banca: CORTE APROVO (2,0 mm / 35,0° em todos; cola 3,4 mm dos vincos das abas de pó; nenhum ângulo < 90°), VINCO APROVO (dobra/encosto iguais; área de cola caiu 10–15%, sobra para 300–350 g; conferir chanfro se parede < 45 mm), ARTE APROVO (sem_arte cola = polígono da cola; sangria/área segura intactas).
SITE: sincronizar estruturas/molderto_prisma.py (a faca da aba de cola muda nessas 5 estruturas).
