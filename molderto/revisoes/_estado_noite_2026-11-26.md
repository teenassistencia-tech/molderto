# Estado da noite 25->26/11/2026 (para as proximas rodadas e para o fechamento das 6h17)
## Rodada 0h17 (rodada 3) - feita
- Aprovadas: E0011 caixa de papelao maleta (FEFCO 0201/0203), E0012 bandeja aberta de cantos colados, E0013 luva/cinta, E0014 tampa encaixada com aba de pendurar.
- Modelos: MD-0209 a MD-0298 (90 novos). Total MODELOS.csv = 298.
- Mudanca em peca comum: bandeja() (aba de cola 1,5 mm acima do vinco, cunha 15 graus) -> E0006 e E0007 regenerados (testes OK, nao revisados pela banca de novo).
- Biblioteca: legenda (variacao em linha propria, quebra de linha, pagina min 175 mm), texto-guia LOGO fora de furo, teste de cola com area real, bbox_cobertura.
- INVENCOES do dia (inventor ja rodou nesta noite - NAO rodar de novo hoje): X0001 Caixa Vira-Pedestal, X0002 Caixa Presente Porta-Foto -> "aguardando teste do Paulo",
  vao no KIT DE TESTE FISICO (passo a passo em invencoes/*/IDEIA.txt).
- Investigador (2-3 linhas p/ resumo): Pacdora so mostra nomes/paginas de marketing (detalhes bloqueados); 0201/0203, bandeja, luva e pendurar ficaram IGUAIS ou MELHORES
  (medida interna declarada, arte por face, aba de pendurar dupla). Falta: luva+gaveta com fita, FEFCO 0200/0204/0211, bandeja snap-lock, bandeja de parede inclinada, divisorias.
- Discordancias resolvidas: E0013 (arte reprovou o visor -> faixa de logo); X0001/X0002 (vinco/corte/arte reprovaram na volta 1 -> correcoes; volta 2 todos de acordo;
  passo 6 do X0002 corrigido a pedido do vinco e do inventor).
- Tipos novos da noite p/ o kit: (rodadas 1-2: E0002..E0010) + E0011, E0012, E0013, E0014.
## Rodada 1h17 (rodada 4) - feita
- Aprovadas: E0001 sacola v2 (conversao da sacola do Paulo p/ biblioteca, alca=furos|vazada|sem), E0015 caixa aberta FEFCO 0200, E0016 abas centrais FEFCO 0204,
  E0017 caixa de abas coladas (cereal / ECMA A40), E0018 tampa e fundo em papelao FEFCO 0301, E0019 envelope (aba reta|bico).
- Modelos: MD-0299 a MD-0432 (134 novos). Total MODELOS.csv = 432. Estruturas aprovadas = 19.
- Biblioteca: vincos_extra (vinco de laco/achatar, com teste 3D), art['visivel'] + sem_arte tipo 'evitar_texto', legenda com "folha minima",
  bandeja(g_aba) e c0/cola t+1 so em ondulado (cartao igual ao aprovado), molderto_rsc.py (familia FEFCO 02xx com modo por ponta).
- Discordancias: fenda em meia-lua feita errada (fillet convexo) -> vinco e corte reprovaram na volta 2 -> voltou o fundo reto aprovado (meia-lua concava = ideia).
  E0001: cola do fundo do lado errado na ordem antiga (herdado da v1) -> ordem trocada; montagem do reforco depois de fechar o corpo.
  E0019: espessura nao descontada + arte sob a aba de fechar -> corrigido. E0018: arte nas paredes cobertas pela tampa -> faixa visivel.
- Investigador (resumo): Pacdora nao tem 0204 nem telescopica 0301 publicas; nossas facas declaram medida interna, folha minima e arte por face. Falta: 3D/DXF,
  escolha de onda no site, meia-lua de dedo na tampa total, presets de envelope (entraram como modelos), alcas torcida/arco, fundo SOS.
- PARA A REVISAO GERAL (6h17): E0007 tem o mesmo problema de arte da E0018 (paredes do fundo cobertas pela tampa) -> aplicar visivel/evitar_texto.
- Tipos novos p/ kit: + E0001(v2), E0015, E0016, E0017, E0018, E0019 (ondulado: no kit em escala reduzida, cartao).
## Rodada 2h17 (rodada 5) - feita
- Aprovadas: E0020 caixa cofrinho (fenda moeda|nota), E0021 caixa de doces com tampa articulada (visor, dedo), E0022 berco com furos para doces (grade auto p/ forminha n.4),
  E0023 pasta com bolso (folder, 1|2 bolsos, cortes de cartao), E0024 tag de pendurar (chanfrado|arredondado|reto, dobrada), E0025 divisoria em grade (colmeia, sem cola).
- Modelos: MD-0433 a MD-0567 (135 novos; todos gerados e testados um a um). Total MODELOS.csv = 567. Estruturas aprovadas = 25.
- Discordancias: E0025 largura da fenda (vinco t+0,3 x corte >= 1,5 mm) -> vinco aceitou 1,5 (fabricavel; ideia fenda=linha). E0020 fenda tapada pelas abas de po (vinco+corte BLOQUEIA)
  -> degrau nas abas de cima. E0022 arte reprovou logo na plataforma -> so cor; correcao do quadrado criou regressao (2x2 com 48 mm) -> passo 36 + limite 33/31 mm -> aprovado na volta 3.
  E0023 cortes do cartao passavam no canto + vao sem folga (vinco+corte) -> corrigido. E0024 arte: anel do furo "proibido" -> evitar_texto.
- Investigador (resumo): Pacdora nao tem cofrinho de cartao com fenda, nem berco parametrico p/ forminha n.4, nem divisoria NxM publica -> nossos MELHORES. Faltam: abas laterais + travas na tampa
  da E0021, bolso sem cola com travas e boca recortada na pasta, tag redonda/oval/bandeira + N-up por folha. Faltam no catalogo: travesseiro, gable com alca, display de balcao, hexagonal, caixa livro/flip-top.
- PARA A REVISAO GERAL (6h17): (1) molderto._art_faces exporta so o maior pedaco da area segura -> exportar MultiPolygon; (2) visivel_so_cor sem poligono_sangria -> incluir +3 mm;
  (3) regra unica do "para cima" do fundo (E0002 usa frente em cima, E0021 tras em cima); (4) bandeja(): ids PE/PD trocados em relacao aos nomes quando por_baixo; (5) furos/fendas como
  "proibido" no catalogo todo -> anel em volta = evitar_texto (cor passa); texto 'observacao' do evitar_texto; (6) lombada fina E0023: gravar cor_de = capa nos dados.
- Tipos novos p/ kit: + E0020, E0021 (+ E0022 dentro), E0023 (reduzida), E0024, E0025.
## Rodada 3h17 (rodada 6) - feita
- Aprovadas: E0026 caixa tampa e fundo sem cola (laterais duplas), E0027 caixa gaveta de laterais duplas (gaveta sem cola + luva), E0028 caixa explosao (1-3 camadas),
  E0029 cachepo / caixa aberta de fundo automatico (borda dobrada), E0030 display de balcao (testeira dupla).
- Modelos: MD-0568 a MD-0669 (102 novos, todos gerados e testados um a um). Total MODELOS.csv = 669. Estruturas aprovadas = 30.
- Biblioteca: faces de arte lado='verso' com para_cima_plano (estado aberto); evitar_texto nao corta o verso; PDF/SVG nao desenham verso.
- Discordancias: E0028 arte REPROVOU (verso nao existia como face) x vinco/corte (so melhoria) -> faces de verso criadas -> volta 2 todos APROVO.
- Investigador (resumo): E0026 IGUAL/MELHOR, E0027 MELHOR, E0028 so falta formatos (hexagonal, C!=L), E0029 IGUAL (borda melhor), E0030 IGUAL. Prioridades: janela como opcao,
  travesseiro, gable com alca, poligonais, display com berco/2 degraus.
- PARA A REVISAO GERAL (6h17): alivio O2 na raiz das paredes da E0028 (vinco+corte recomendam); interior misto (PEI/PDI) nas caixas de parede dupla -> padrao so cor no site.
- Tipos novos p/ kit: + E0026 (reduzida), E0027 (reduzida), E0028, E0029, E0030 (reduzida).
## Rodada 4h17 (rodada 7) - feita
- Aprovadas: E0031 caixa hexagonal (sextavada) de tampa encaixada, E0032 caixa fatia de bolo/torta (triangular), E0033 caixa octogonal (oitavada). fecho=reta|reversa.
- Modelos: MD-0670 a MD-0732 (63 novos, todos gerados e testados um a um). Total MODELOS.csv = 732. Estruturas aprovadas = 33.
- Biblioteca: molderto_prisma.py (prisma de base poligonal) + teste 3D generico por planos (box['planos3d']/['faces3d'], _secao5_planos) -> destrava paredes inclinadas.
- Discordancias: E0032 vinco+corte REPROVARAM na volta 1 (lingueta nascendo na ponta aguda; casco convexo apagando o recuo da tampa) -> correcoes -> volta 2 todos APROVO.
  Vinco queria lingueta 6 mm atras da ponta, corte ~2 mm: aplicado 3,2 mm (ponta a 2,0 mm da parede), os dois aceitaram.
- Investigador (resumo): Pacdora tem hexagono/octogono tuck end e 4 tipos de fatia; nossas 3 ficaram IGUAIS (a mais: fecho reto/reverso e ficha de arte).
  Falta: visor (fatia primeiro), fatia basculante, tampa e fundo poligonais, fecho flor, trava, DXF/3D.
- PARA A REVISAO GERAL (6h17): fendas de trava nas prismas; dado da emenda no JSON (todas as caixas coladas); cotas com 1 casa (hoje 52.1925); nome da folha (B3?) na legenda.
- Tipos novos p/ kit: + E0031, E0032, E0033 (todas cabem em A4/A3 no tamanho P).
## Rodada 5h17 (rodada 8) - feita
- Aprovadas: E0034 caixa pentagonal (5 lados) de tampa encaixada (fecho reta|reversa) + VARIACAO NOVA visor=nao|retangular|redondo nas prismas E0031, E0033, E0034.
- Modelos: MD-0733 a MD-0766 (34 novos: 24 pentagonal + 6 hex com visor + 4 oct com visor; todos gerados e testados). Total MODELOS.csv = 766. Estruturas aprovadas = 34.
- Biblioteca: molderto_prisma.visor_prisma (janela a Tk+6, m = max(8; 0,18 w), area_logo, logo vai p/ tampa se faixa < 20 mm, texto do acetato com mm);
  area_logo exportada no JSON e acompanha translate; PNG poe LOGO AQUI na area_logo; cotas das prismas com 1 casa; robustez numerica em _fecho (pentagonal reversa dava tampa vazia
  em alguns tamanhos; varredura C 40-300 sem falhas; saidas antigas identicas). Texto da fibra corrigido para "horizontal" (E0031-E0034).
- Discordancias: so a sobra do acetato na ponta da lingueta (corte <= 2 mm x vinco 3 mm com janela a Tk+6) -> corte aceitou 3 mm. Todos APROVO nas 2 voltas.
- Investigador (resumo): Pacdora tem poligonais 3-8 lados com medida diametro x altura igual a nossa, previa 3D e DXF; E0034 IGUAL; visor MELHOR (eles nao tem visor em poligonal
  nem regra de acetato). Prioridades: fundo colado/travado nas poligonais, travesseiro, prisma triangular e poligonal com tampa separada, janela movel no site, visor na tampa.
- PARA A REVISAO GERAL (6h17): sangria 3 mm para dentro da janela (visor em todas as caixas, inclusive E0002); nome do painel fora do furo; id do painel no sem_arte;
  arcos verdadeiros no SVG; R1 no degrau da reversa (prismas); aviso de folha A3/A4 no site.
- Tipos novos p/ kit: + E0034 (60x60x60 cabe em A3; com visor: 70x70x90 redondo).

## Proximas noites - sugestao de fila
(rodada 7 ja fez hexagonal, fatia, octogonal; o teste 3D por planos ja existe: gable/casinha, piramide, hamburguer, display inclinado ficam viaveis)
Prioridade nova: visor nas prismas (variacao), caixa travesseiro, gable com alca, tampa e fundo hexagonal, fecho flor, bandeja snap-lock, FEFCO 0711/0215.
(0200/0204 JA FEITAS) luva + gaveta com fita, caixa travesseiro, caixa gable com alca, display de balcao, hexagonal (estes 4 pedem plano inclinado/curvo no teste 3D: estender run_tests), bandeja snap-lock sem cola, caixa travesseiro (precisa vinco curvo: avaliar teste 3D),
caixa com alca (gable), display de balcao (parede inclinada: teste 3D precisa de plano inclinado), FEFCO 0215/0711.
- Novas da banca: FEFCO 0302 sem cola (caixa de sapato), 04xx (0401 livro, 0421, 0426), display de balcao, travesseiro, 0501 (tubo de deslizar), tag, porta-cartao, hexagonal (precisa plano inclinado no teste 3D).
- Exemplos de E0002-E0005 e E0008-E0010 no PC ficaram com a legenda antiga (geometria igual); regenerar e enviar no fechamento se sobrar tempo.

## Rodada 6h17 (fechamento) - feita
- Todas as 34 regeneradas e testadas (OK). Revisao geral: ver _revisao_geral_2026-11-26.md. E0006/E0007 com ficha de arte corrigida (arte APROVO na volta 2).
- MODELOS.csv: 5 linhas com variacao composta sem aspas corrigidas. Total 766 modelos, 34 estruturas aprovadas.
- Kit de teste fisico: kit_teste/KIT_TESTE_FISICO_2026-11-26.pdf (34 tipos + X0001/X0002 com passo a passo). Previa: previas/previa_2026-11-26_fechamento.png.
- PROXIMA NOITE: primeiro as pendencias de biblioteca da revisao geral (travas antes do site ir ao ar), depois travesseiro, gable, FEFCO 0215/0713/0421/0429/0302, hamburguer concha, pipoca, flip-top, garrafa.
