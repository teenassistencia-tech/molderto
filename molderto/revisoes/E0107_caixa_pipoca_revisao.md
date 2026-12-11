# E0107 Caixa de pipoca (fundo automático, boca em pontas / ondas / reta) – banca 11/12/2026 0h17

Estrutura: corpo colado de 4 painéis + fundo automático ECMA A60 (cópia exata da E0029/E0005 aprovadas, importado do gerador E0029) + topo aberto com borda decorada. A = altura útil até o VALE da borda; pontas hp = clamp(0,12A; 10; 22); ondas = 0,75 hp.
Tamanhos de exemplo: 70x45x120, 90x60x150, 110x75x190 (t 0,4) nas 3 bocas. Teste automático OK nos 9 (erro de montagem 0,40 mm, tol 0,90).

## Rodada 1
- VINCO: REPROVO – ondas com crista 10,8 contra 18 declarados; vale R1,5 subindo acima da linha de A; ângulo das pontas variando por parede (61–75°); altura desigual entre paredes; texto de montagem igual nas 3 bocas.
- CORTE: REPROVO – pontas a 61° com R1,5 (pouca lâmina), pedir 66–70° e R2; vale subindo 1,5 mm; vinco terminando no início do corte da boca (sugere parar 0,5–1 mm antes); fundo com cantos agudos (herdado).
- ARTE: REPROVO – altura declarada ≠ real; pontas irregulares; evitar_texto curta (não cobre a sangria das pontas); fundo/abas escondidas fora de sem_arte; sangria de 2 mm junto à aba de cola.
- INVESTIGADOR: APROVO – tipo comum de mercado (pacdora.com/tools/custom-popcorn-boxes lista popcorn box, square, with handle, round…); fica igual/melhor (fundo automático, 3 bocas). Fila: alça, tampa, fundo 1-2-3, redonda.

## Correções
1. Pontas IGUAIS em todas as paredes: 68° fixos, ponta R2 com o vértice subido para a ponta arredondada ficar exatamente em hp; vales RETOS no nível exato de A (>= 3 mm; a sobra da largura vai para os vales), pés R1,5; patamar >= 2,7 mm de cada lado de cada vinco.
2. Ondas: arcos iguais (flecha/corda 0,38, saída 74,5°), vales retos >= 3 mm, pés R1,5; altura declarada = real (0,75 hp).
3. Teste novo: "altura real da borda = declarada" (tol 0,05); vale reto >= 3 mm; ângulo 68.
4. evitar_texto da faixa decorada até hp + 4 (cobre a sangria).
5. Montagem: não vincar/dobrar/colar a borda; altura total = A + hp; reforçar os 4 vincos ao abrir.
Não mudado (aceito pela banca na r2): vinco vertical até a borda (padrão da biblioteca; nenhum corte nasce no vinco); fundo A60 idêntico ao aprovado; fundo em visivel_so_cor e sangria 2 mm na aba de cola = padrão das caixas coladas.

## Rodada 2
- VINCO: APROVO (alturas reais = declaradas; vales no nível de A; pontas iguais; montagem ok). Obs.: vale reto central das ondas 90x60 = 2,4–3 mm, acima do patamar mínimo.
- CORTE: APROVO (68°, R2, hp exato, vales retos, corte a 2,7 mm do vinco). Pendência de biblioteca: abinhas ~20° e degrau da aba grande do fundo A60 (família toda).
- ARTE: APROVO (sangria válida, área segura/logo ok, evitar_texto cobre a sangria). Pendências de biblioteca: fundo fora de sem_arte, escondido_aceita_sangria, sangria 2 mm junto à aba de cola.
- INVESTIGADOR: APROVO. Fila: alça, tampa, fundo 1-2-3, redonda.

RESULTADO: APROVADA 4/4 (2 voltas). Popularidade 4. Modelos MD-3086…MD-3110 (25, todos com teste OK).
