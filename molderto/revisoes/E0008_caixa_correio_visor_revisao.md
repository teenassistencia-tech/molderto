# Revisão E0008 + VISOR (Caixa correio com janela na tampa) – 04/12/2026 23h17

Variação nova: `visor=nao|retangular|redondo` – janela no topo da TAMPA (micro-ondulado E t 1,5; testado t 0,6/1,2/1,5/2,0). Filme acetato/PET 0,2–0,25 mm (janela + 8 mm, cantos chanfrados 2 mm, tolerância ±1 mm) colado por DENTRO da tampa antes de armar. Faixa da logo (area_logo ≥ 20 mm) na FRENTE da tampa, janela 4 mm atrás (para_cima = dobradiça). Combina com fecho=lingueta e fecho=fita (logo atrás da fita de abrir; filme ≥ 6 mm antes da fita). Canto R4 no ondulado (R3 no cartão), 13 pontos por canto; redondo com flecha ≤ 0,01 e pontos em 0/90/180/270°. visor=nao IDÊNTICO ao aprovado (JSON+SVG, 9 arquivos de cada).

Exemplos: exemplos\E0008_caixa_correio_{150x100x50,220x160x80,300x220x100}_visor-{retangular,redondo} e ..._fecho-fita_visor-{retangular,redondo} (.pdf/.svg/.png/.json). Teste automático OK em todos.

## Rodada 1
- VINCO: REPROVO – ponte da dobradiça 16,5 (transversal à onda) em tampa > 200; pontes laterais 19,25 e janela de 51–58% da tampa (cede no empilhamento); filme a 5,5 da aba TA sem folga de colagem.
- CORTE: REPROVO – mesma ponte < 20 em 220/300; nome "TAMPA" e seta dentro da janela.
- ARTE: APROVO – visor só em T (furos_painel, corte.extras, sem_arte proibido), logo de pé, area_logo ok; sugeriu sangria_entra e nota do filme.
- INVESTIGADOR: APROVO – comum de mercado (window mailer, FEFCO 0427 + PET); Pacdora tem mailer genérico e "window box" separada; nosso igual/melhor no técnico.

## Aplicado
- Tampa > 200: ponte da dobradiça 20 + t; pontes laterais ≥ 25; janela retangular ≤ 45% da tampa (alarga as laterais). Checks novos no teste automático.
- Filme ≥ 5 + t da aba lateral (Mx = wS + 13 + t) + tolerância de colagem ±1 mm na montagem.
- sangria_entra no visor (cor entra 3 mm no recorte); nota da Tampa (filme cobre ~4 mm da faixa por dentro).
- Nome "TAMPA" levado para a faixa da logo (r2: +6 mm para não cobrir "LOGO AQUI").

## Rodada 2
- VINCO: APROVO (dobradiça 21,5; laterais 25–46; janela 34–45%; filme 6,5 da TA). Ressalva: travas no limite – manter como mínimo quando o visor ficar livre.
- CORTE: APROVO (R4 flecha 0,0086; redondo ≤ 0,0100; visor=nao idêntico).
- ARTE: APROVO (sangria entra 3,0 mm; area_logo 4,0 do visor). Detalhe: area_logo do 300 sem fita podia ir até a área segura.
- INVESTIGADOR: APROVO.

RESULTADO: APROVADO (4/4, 2 voltas). Modelos MD-2661…MD-2685 (25, testados em t 1,5 e 1,2).

## Pendências de biblioteca
Seta "para cima" do painel cai dentro do visor (todas as facas com visor) → posicionar fora dos furos. Continuam as anteriores (id do visor no SVG, contorno/cola do filme etc.).
## Fila (investigador)
Tamanho/posição do visor livres (mantendo as travas), formatos oval/hexágono/coração, visor na frente/laterais, DXF (site).
