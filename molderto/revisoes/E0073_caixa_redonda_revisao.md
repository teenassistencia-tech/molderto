# E0073 Caixa redonda (tampa e fundo) - banca 29/11/2026 01h17
2 pecas (tampa e fundo). Base circular (poligono circunscrito, cordas <= 12 mm; faceta da dobradica W0 com corda clamp(0,15C; 14; 20)) + faixa de parede presa por vinco na W0,
facetas 'macio' (sem vinco; so 3D), dentes colados sobre a base, aba de emenda por dentro da W0. Tecnica da E0071 (coracao). Variacao tampa=auto|total|mm.
## Rodada 1
- VINCO: REPROVO - folga na emenda da tampa 0,07/0,16/0,47 mm (parede dupla na corda W0); 24-36 mm de pe sem dente junto da dobradica; triplex 350 g com t 0,4; textos de montagem.
- CORTE: APROVO plotter / REPROVO faca de aco - lasca < 3 mm entre pe da faixa e disco (M/G); cantos vivos nas pontas do vinco W0 (alivio R1); pontes; folha do G (72x102 2 jogos); facetas sem dente.
- ARTE: REPROVO - parede sem face de arte utilizavel (W0 de 11 mm + so_cor) -> face unica FAIXA; sangria de B invadia W1; emenda na frente da logo; eixo de virar o fundo.
- INVESTIGADOR: IGUAL/MELHOR pelo que da para ver (paginas publicas nao mostram a faca redonda; destacam tubo rigido/lata). Estrutura comum. Faltam: tampa rasa com pescoco, tubo alto telescopico, faixa separada (G), visor na tampa.
## Correcoes
dT para folga na emenda >= 0,3 (t da aba + 0,05 cola; raio liso = perim/2pi); W0 com corda maior; dentes parciais (h >= 4, >= 3 mm do disco) + filete de cola no trecho sem dente;
material 250-300 g (350 g -> t 0,5); montagem (tubo/garrafa, colar a partir da dobradica, emenda antes dos 2-3 ultimos dentes); parede = UMA face de arte (painel W0 com poligono = faixa, 'paineis');
evitar_texto 3 mm na emenda; fundo: visivel = faixa inteira ate Hw - (Ht - t) - 0,5; para_cima do disco para a W0 (emenda atras); nota_3d com eixo; params.ficha_faca (pontes, vinco 2 pt, unir laminas ~10/14 mm em P); nota de folha do G.
BIBLIOTECA molderto.py: sangria das outras faces respeita o 'poligono' proprio de uma face; JSON exporta 'paineis' (regressao E0002/E0042/E0043/E0063/E0071/E0072: arte identica).
## Rodada 2
VINCO APROVO (pediu folga contra o pe poligonal com tampa alta e corda W0 = clamp(0,15C;14;20)). CORTE REPROVO so pela forma do alivio (furo O2 cruzando o contorno gerava confete) -> meia-lua integrada ao contorno.
ARTE APROVO (ressalva: editor desenhar a sangria de B por baixo da faixa). INVESTIGADOR APROVO; prioridade: tampa rasa com pescoco, tubo telescopico, faixa separada no G, visor.
## Rodada 3
Alivio R1 integrado (difference em B/W0/W1; eixo W0 X(1)..X(s0-1), vinco recua 0,5); dentes >= 3 mm; corda W0 clamp; folga com vertice do pe se tampa > 0,5 A.
CORTE APROVO (lasca em P coberta pela ficha: unir laminas). VINCO APROVO (folga minima medida 0,40/0,70 total/0,31/0,43).
## Resultado: APROVADO (4/4). 24 modelos (MD-1689 a MD-1712).
Ideias: faixa em 2 partes (G, folha), tampa rasa com pescoco (shoulder), tubo telescopico (A > 1,2 C), visor na tampa, folha_minima_conjunta do G dizer "72x102 2 jogos".

# VARIACAO pescoco=sim (caixa redonda com pescoco / shoulder box) - banca 29/11/2026 02h17
3 pecas: tampa (igual a aprovada) + fundo (offset exato do pescoco, mesmas tangentes; emenda DE TOPO sem aba; parede HwB = A + t/2 - At - 0,8) + pescoco (faixa sem base, aba de emenda por dentro, emenda oposta a do fundo, pe nos dentes, topo = piso da tampa). C = diametro interno do pescoco. Tampa pousa no pescoco; fresta 0,8 mm ate o fundo; degrau de raio ~1 mm.
## Rodada 1
- VINCO: APROVO c/ ajustes - cola ate perto da borda do fundo; pescoco SECO e cola no verso da parede do fundo (nao borra a junta); emenda de topo encurtar 0,2.
- CORTE: REPROVO - emenda de topo sem folga (corte +-0,3, umidade) -> max(0,3; 0,001 L); ficha_faca nao atualizada para 3 pecas (pontes fora das bordas a vista e da emenda).
- ARTE: REPROVO - sangria zero na linha do ombro do pescoco. Recomendou nota "arte nao continua da tampa para o fundo".
- INVESTIGADOR: APROVO - IGUAL/MELHOR; Pacdora publico so tem shoulder box retangular rigida (pescoco do proprio fundo); estrutura comum (neck paper tube). Faltas: nenhuma obrigatoria (ideias: janela, papelao rigido).
## Correcoes
fresta da emenda de topo max(0,3; 0,001 x perimetro) (corte venceu o 0,2 do vinco, com acordo); cola no VERSO da parede do fundo (zb+1 ate HwB-1), pescoco seco; montagem reescrita; ficha_faca de 3 pecas; nota_folha_offset; nota arte nao continua.
## Rodada 2
VINCO APROVO. CORTE APROVO (ressalva nota_folha do G -> "minimo 66x96 1 jogo; 72x102 2 jogos": aplicado). INVESTIGADOR APROVO.
ARTE REPROVO so pela faixa colada inteira liberada para tinta -> corrigido como pedido: 3 mm sob a linha visivel + coluna de 6 mm atras da emenda do fundo = escondido_aceita_sangria (so tinta, sem verniz); resto = proibido (superficie de colagem), voltou aos furos da sangria (coordenadas conferidas = as do parecer). Arte disse "feito assim, aprovado sem nova rodada".
## Resultado: APROVADO (4/4). 8 modelos (MD-1713 a MD-1720).
Ideias: FE 0,1 para tampa mais justa (opcional); limpar vertices extras da area_segura do pescoco; pescoco em folha/cor separada; janela; tubo telescopico alto; faixa em 2 partes no G.
