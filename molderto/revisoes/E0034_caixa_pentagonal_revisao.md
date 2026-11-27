# E0034 Caixa pentagonal (5 lados) de tampa encaixada - APROVADO (26/11/2026, rodada 5h17)
Gerador: estruturas/E0034_caixa_pentagonal.py (usa molderto_prisma.prisma, o mesmo da E0031/E0033). C = diametro do circulo interno (2 x apotema), L = C, A.
Tampa na Parede 1, lingueta por dentro da Frente (aresta 2), 3 abas de po. fecho = reta | reversa; visor = nao | retangular | redondo (variacao nova, tambem na E0031 e E0033).
Teste automatico: OK em P/M/G, reversa e visores; varredura C 40-300 x A 30-200 (reta/reversa) e 754 combinacoes com visor sem falha.

## Volta 1
- VINCO: APROVO. Medidas conferidas (lado (C+t)tan36, A+2t, recuos e=0,7 / t / e+t=1,1 na emenda, Tk 20, abas de po 22/37/58,8 mm). Melhorias: texto da fibra contraditorio;
  passo 3 "parede indicada"; PNG reversa com cotas antigas. Visor: APROVO; acetato de 8 mm subia 5 mm na zona da lingueta; sobra lateral perto do vinco; passo do acetato fora de ordem;
  redondo baixo na reversa; janela estreita no oct 90.
- CORTE: APROVO. Sem canto vivo agudo; folgas no padrao; aproveitamento 47-49%. Melhorias: 90x90x80 (347,9 x 305,1) nao cabe em A3/plotter 12" -> aviso no site;
  degrau de 1,4 mm com canto convexo na reversa -> R1 (ideia). Visor: APROVO; recorte fechado, pontes >= 10 mm, R4; acetato x lingueta; arcos em vez de 48 lados; logo p/ tampa se faixa < 20.
- ARTE: APROVO. para_cima da tampa -126 graus (correto: le de pe pela Frente), fundo reta -54 / reversa 90; Frente = face inteira e limpa. Melhorias: editor girar a tampa pelo para_cima;
  sem_arte sem id de painel. Visor: APROVO; "LOGO AQUI" caia na faixa lateral em 3 de 8 -> area_logo; sangria dentro da janela; nome FRENTE dentro do furo; esconder visor quando o gerador recusa.
- INVESTIGADOR (pacdora.com publico; listas por JavaScript, facas nao visiveis): Pacdora tem poligonais de 3 a 8 lados (tampa encaixada, flip-top, saquinho, topo cone, tampa separada),
  medida diametro x altura (igual a nossa), previa 3D e DXF; nao separa reta/reversa. E0034 = IGUAL (estrutura comum de mercado); nossa documentacao (cotas, folha minima, regra 300 g) melhor.
  Visor = MELHOR (deles: janela livre em tampa encaixada; sem visor em poligonal nem regra de acetato).

## Correcoes aplicadas (todas acordadas)
1. Janela a Tk + 6 mm (era Tk + 3) da ponta onde entra lingueta; acetato: sobra lateral floor(min(8; m - 3)) mm, 3 mm em cima/embaixo (texto com os mm na montagem, passo 2).
2. m = max(8; 0,18 x largura) (oct 90: janela 17,4 -> 21,4 mm).
3. Redondo centrado em A/2 quando cabe; 72 lados.
4. area_logo no JSON (maior faixa segura fora da janela); < 20 mm -> logo principal na tampa. PNG poe "LOGO AQUI" na area_logo (biblioteca: area_logo acompanha o translate).
5. Fibra "na horizontal (perpendicular aos vincos entre paredes)" na E0031-E0034; passo 3 da E0034 nomeia a parede; cotas com 1 casa nas prismas.
6. Depois da banca (sem mudar geometria): robustez numerica em molderto_prisma._fecho (tolerancia 1e-3 e set_precision no recorte da lingueta) - a pentagonal reversa
   dava tampa vazia em alguns tamanhos (ex. 110x110x140). Saidas dos tamanhos que ja funcionavam ficaram identicas (JSON comparado).

## Volta 2
VINCO, CORTE e ARTE conferiram as correcoes nos exemplos regerados: APROVO / APROVO (E0034 e VISOR). Investigador: E0034 IGUAL, VISOR MELHOR.
Discordancia unica: corte pedia sobra de acetato <= 2 mm na ponta da lingueta; vinco mostrou que com a janela a Tk + 6 os 3 mm ficam 3 mm abaixo da ponta da lingueta -> corte aceitou.
Prioridades do investigador p/ proxima noite: fundo colado/travado nas poligonais; travesseiro; prisma triangular e poligonal com tampa separada; janela movel no site; visor na tampa.
Ideias anotadas: R1 no degrau da reversa, arcos verdadeiros no SVG, sangria para dentro da janela, nome do painel fora do furo, id do painel no sem_arte, aviso de folha A3/A4.

DECISAO: APROVADO. Modelos MD-0733 a MD-0766 (24 da E0034 + 6 visor E0031 + 4 visor E0033), todos gerados e testados um a um.
