# E0011 – variação alca=vazada (alça vazada nas Laterais) – banca 29/11/2026 05h17

Variação: furo oblongo 90 x 30 (R15) no centro das 2 Laterais (topo a 30 mm do vinco em onda B, 35 mm com t >= 3,5) + furo espelho na aba menor do TOPO, que dobra 180° para dentro (2 camadas na mão). Teste automático OK (300x200x200, 400x300x250 t=3/t=4, 500x350x300, 300x150x120, 0203; 10 modelos em t=3 e t=4).

## Volta 1
- VINCO: REPROVO – espelho puro ignora a dobra de 180° (aba gasta ~t): borda de carga da aba ficava 4,5 mm acima da Lateral (só 1 camada na mão). Aba menor (L+t)/2 pendurada pode bater no fundo; avisar largura útil.
- CORTE: REPROVO – mesmo erro do espelho (+t; folga assimétrica, sem folga na borda de carga); abas por dentro tiram 2t do interior; L >= 150 por causa da onda C. Furo R15, pontes e refugo OK. Ideia: push-in flap (alca=aba).
- ARTE: REPROVO – TLE/TLD saíam a 90° no JSON (3D com aba fechando o topo); motivo do no_art errado ("escondida sob as maiores"); furo espelho sem no_art. Recomendação: tipo 'furo' na biblioteca (sangria por cima do furo).
- INVESTIGADOR: Pacdora NÃO tem 0201/FEFCO com furo de mão (nosso MELHOR). Falta: aba de empurrar (push-in); topo do furo de mercado 35–50 mm; deixar explícito que a aba menor dobra para baixo; aviso de carga. Estrutura comum.

## Correções aplicadas
1. Espelho: m0 = Hh + dt + t (borda de carga alinhada; check), m1 = Hh + dt + ha + t + fo; laterais ±fo; fo = max(1,5; t/2).
2. dt = 30 (onda B) / 35 (t >= 3,5).
3. Aba menor do topo encurtada: hfl = dt + ha + t + fo + 25 (B 89,5; C 96), check hfl <= A − 2t − 10 (erro explicado), dobra 180° no JSON.
4. Wc = C + 3t com alça (as abas menores ficam nas Laterais: quem perde 2t é o C – vinco concordou na volta 2).
5. L >= 150, A >= 120.
6. no_art 'proibido' no furo espelho; motivo da aba corrigido.
7. Montagem: pré-dobrar 180° as abas menores do topo; produto abaixo delas; topo só com as maiores + fita OBRIGATÓRIA; ~8 kg B / ~12 kg C, acima parede dupla; onda vertical nas Laterais.
8. (após volta 2, cosmético) cota da aba do topo usa max(maior, hfl).

## Volta 2
- VINCO: APROVO (mudou de opinião sobre o eixo C). Ressalvas: vinco 3t / pré-dobra na aba de 180° (nota aplicada na montagem); cota hfl (aplicada).
- CORTE: APROVO. Obs.: borracha de expulsão no miolo; cortar furos antes do contorno na mesa; push-in recomendada como próxima.
- ARTE: APROVO. Tipo 'furo' fica ideia; avisar cliente para não pôr fundo escuro colado no furo.
- INVESTIGADOR: concorda, MELHOR. Ideias: nota quando a aba menor do topo passa da maior; margem lateral mínima 25–30 mm (L >= 150 já garante).

## Resultado: APROVADO (4/4). Modelos MD-1753 a MD-1761.
Ideias: alca=aba (push-in flap) – prioridade; tipo 'furo' na biblioteca (sangria sobre o furo); vinco 3t desenhado para dobra de 180°.
