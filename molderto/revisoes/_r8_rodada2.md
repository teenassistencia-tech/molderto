# Rodada 8 - volta 2 (conversa). Pareceres da volta 1 (resumo):
- VINCO: E0034 APROVO (fibra: texto contraditório -> "horizontal"; passo 3 "parede indicada" -> nomear; PNG reversa com cotas antigas). VISOR APROVO
  (acetato 8 mm sobe 5 mm na zona da lingueta -> janela a Tk+6 e sobra 5 mm na ponta; sobra lateral min(8; m-3); passo do acetato como passo 2; redondo na reversa baixo -> centrar em A/2; oct 90 janela 17,4 -> m=8).
- CORTE: E0034 APROVO (90x90x80 não cabe em A3/plotter 12" -> aviso no site; reversa degrau 1,4 mm canto 90° convexo -> R1 = ideia). VISOR APROVO
  (acetato x lingueta idem -> sobra <= 2 mm na ponta da lingueta; sobra lateral m-4; janela mín. 25 mm ou m=8; redondo como arcos em vez de 48 lados; logo para a tampa se faixa < 20 mm).
- ARTE: E0034 APROVO (editor deve girar a tampa pelo para_cima; sem_arte sem id de painel). VISOR APROVO (LOGO AQUI caía na faixa lateral em 3 de 8 -> area_logo = maior faixa,
  < 20 mm -> logo na tampa; acetato x lingueta idem; sangria 3 mm dentro da janela; nome "FRENTE" dentro do furo; redondo reversa centrar na parede; site esconder visor quando o gerador recusa).
- INVESTIGADOR: E0034 IGUAL (Pacdora tem poligonais 3-8 lados, medida diâmetro x altura como a nossa, prévia 3D e DXF; não separa reta/reversa). VISOR MELHOR (eles: janela livre em tampa encaixada,
  sem visor em poligonal nem regra de acetato). Falta: mover/redimensionar janela no site, visor na tampa, fundo colado/travado nas poligonais, travesseiro, gable com alça, poligonal com tampa separada/topo cone, blind box.

# Correções aplicadas (molderto_prisma.visor_prisma + E0031/E0033/E0034; teste automático OK em tudo, exemplos regerados)
1. Janela a Tk + 6 mm de cada ponta onde entra lingueta (era Tk + 3). Acetato: sobra lateral = floor(min(8; m − 3)) mm e 3 mm em cima/embaixo (texto com os mm na montagem).
2. m = max(8; 0,18 × largura) (era 10) -> janelas mais largas nas paredes estreitas (oct 90 ~21 mm).
3. Redondo: centrado na parede em A/2 quando cabe; polígono de 72 lados (arco verdadeiro no SVG = ideia para a biblioteca toda).
4. Logo: area_logo no JSON = maior faixa segura (cima/baixo) da Frente; se < 20 mm, logo principal vai para a TAMPA (hex 90 e oct 90 retangular, pent 90/140 retangular e pent 140 reversa redondo -> tampa;
   hex 140 rev. redondo 23,8 mm, oct 140 rev. redondo 25,4 mm, pent 70x70x90 redondo 22,6 mm -> Frente). PNG coloca "LOGO AQUI" no centro da area_logo.
5. Passo do acetato virou passo 2 (antes de fechar o corpo). Fibra "na horizontal (perpendicular aos vincos entre paredes)" em E0031-E0034. Passo 3 da E0034 nomeia a parede (Frente/Parede 1).
6. Cotas com 1 casa em todas as prismas (exemplos regerados).
Ficam como ideia: R1 no degrau da reversa, arcos verdadeiros no SVG, sangria 3 mm para dentro da janela, nome do painel fora do furo, id do painel no sem_arte, aviso de folha A3/A4 no site, janela móvel no site,
visor na tampa, fundo colado nas poligonais.
