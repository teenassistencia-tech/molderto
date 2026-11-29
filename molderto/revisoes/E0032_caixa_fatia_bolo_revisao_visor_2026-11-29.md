# E0032 Caixa fatia de bolo - VARIACAO visor=retangular|redondo - banca 29/11/2026 04h17
Janela na Lateral direita (parede onde entram as linguetas), via molderto_prisma.visor_prisma: margens Tk+6 onde entra lingueta (reta: em cima e embaixo; reversa: so em cima, embaixo m),
max(8; 0,18 x largura) nas laterais, R4; acetato PET 0,2 mm por dentro (sobra lateral floor(min(8; m-3)), 3 mm em cima/embaixo). Janela < 15x25 -> erro explicado (ex.: 110x80x70 com reta).
Exemplos: 110x80x80, 125x100x80 (retangular e redondo), 150x120x90, 110x80x80 reversa. Teste automatico OK em todos.
## Rodada 1
- VINCO: APROVO (lingueta 20 mm e janela a 26 mm: 6 mm livres; faixa de 26 mm rigida com acetato; vincos intactos). Ajuste: texto do fundo na reversa.
- CORTE: APROVO (janela >= 21 mm de qualquer vinco/borda; R4 ok em plotter e aco; contorno externo igual, aproveitamento igual).
- ARTE: APROVO (furo do visor = corte = sem_arte proibido; faixa fora da janela 19,6 < 20 -> P2 principal False e logo principal na TAMPA TC, area_logo dentro da area segura; para_cima ok).
  Ressalvas (biblioteca/site): area_logo secundaria na faixa lateral do visor redondo; 'furos' no painel do JSON; furo do visor na sangria do SVG.
- INVESTIGADOR: IGUAL/MELHOR (pacdora.com/tools/cake-slice-template e afins; paginas de detalhe bloqueadas por robots). Falta: fundo auto-lock/mortise, versao deitada com janela no topo, fatia de fundo curvo. Estrutura comum.
## Correcao
Montagem: passo do fundo diz "Lateral direita" (reta) / "tampa de baixo presa na Lateral direita, lingueta por dentro da Lateral esquerda" (reversa). Janela da reversa nao centralizada (aceito: margem sem lingueta).
## Rodada 2
VINCO, CORTE e ARTE mantem APROVO. Resultado: APROVADO (4/4). 9 modelos MD-1744 a MD-1752.

# E0063 trava=sim (trava de friccao por ombros) - RASCUNHO (nao gravado no gerador)
- VINCO REPROVO: os ombros nao prendem em nada (lado das Costas = emenda sem aba de po; lado da Frente a aba de po nao cobre o ombro, folga ~0,95 mm na quina de 45).
- CORTE REPROVO: o corte do ombro encontra o arco concavo R1 da raiz em tangente -> chifre de ~1 mm com largura < t na lingueta.
- ARTE APROVO (arte identica); INVESTIGADOR: trava/picote sao estruturas comuns; picote de abrir e padrao em wedge de varejo.
- Para refazer: vinco do lado das Costas INTEIRO; ombro so na ponta da Frente com sl 3-4 mm e contra-peca real (A: aba de po da Frente com trecho paralelo a Base cobrindo o ombro, slit lock; ou B: lingueta 0,3-0,5 mm justa na quina da Frente com R1-1,5); sem arcos concavos quando houver ombro (canto convexo R0,5-1 e corte reto unico);
  teste automatico novo: angulo interno >= 60 graus onde corte interno encontra o contorno; checar contra-peca a <= 0,3 mm de cada ombro.
