# E0081 – Calendário do advento (tampa com portinhas picotadas) – banca 29/11/2026 15h17

Kit de 4 peças: tampa (ECMA B) com 24/25/12/6 portas, fundo (ECMA B) e grade de tiras encaixadas (tira longa e tira curta, como na E0025), com uma célula embaixo de cada porta. Faixa de cabeçalho para a logo é opcional. Teste automático: OK em todas as variações (montagem 0,40 mm).

## Rodada 1
- VINCO – APROVO com ressalvas:
  - dobradiça como contra-vinco (a porta dobra para o lado impresso);
  - trava do rasgo no canto da dobradiça;
  - meia-lua R4 pequena: usar min(6, dh/5);
  - grade H = A−0,5 (com A−1 o aperto estourava o picote);
  - ≥ 12 mm entre portas se C > 250;
  - 400 g se max > 260;
  - fibra paralela a C.
- CORTE – APROVO com ajustes:
  - vinco reverso;
  - R1 nos 2 cantos picotados;
  - ficha: nicks retificados de 1,0 mm (não usar fio picotador 4x1 comercial); arco + trechos vizinhos num fio só com nick de 1,5; borracha de extração;
  - plotter: picote 4/1,5, pontas 2,0;
  - vinco no diâmetro da meia-lua;
  - aproveitamento em SRA3.
- ARTE – REPROVO:
  - parametros.portas fora do referencial da faca (deslocado pela origem do painel);
  - sem cabeçalho, a logo automática caía numa porta;
  - faltava faixa na dobradiça;
  - faixa de 2,5 mm em vez de 3;
  - texto "abre para cima" × "para a esquerda".
- INVESTIGADOR: o Pacdora não tem faca de calendário do advento publicada (só um artigo de blog) → MELHOR. É estrutura comum de mercado.

## Rodada 2
- Aplicado:
  - contra-vinco (params.vincos_reversos), vinco da dobradiça de ponta a ponta, ponte de 1,5 mantida;
  - rp = min(6, dh/5), vinco DM no diâmetro, H = A−0,5;
  - margem de 6 mm se C > 250; 400 g acima de 260; ficha completa;
  - portas acompanham translate (classe _TampaPortas);
  - sem cabeçalho, a logo vai para a parede frente da tampa e entra um aviso.
- VINCO: APROVO. Recuo de 0,5 no vinco é opcional.
- CORTE: REPROVO. A meia-lua maior caía sobre a tira da grade. Correção: margem assimétrica mdR = max(md, rp + 1,25 + folga/2).
- ARTE: REPROVO. A faixa saiu como retângulo cheio (a edição não tinha sido aplicada) e a área segura descartava o miolo das portas.
- INVESTIGADOR: concorda com a divisão entre ideias e estruturas novas.

## Volta final
- Aplicado:
  - mdR e checks novos (tira ≥ 1,25 com o jogo da tampa; dobradiça vizinha ≥ 6);
  - 4 tiras de 3 mm por porta (picote ×3 + dobradiça);
  - biblioteca: faces[].area_segura_ilhas (quando a face pede ilhas_seguras);
  - area_numero = porta − 6 mm, dentro das ilhas;
  - check novo: area_numero não toca nenhum sem_arte.
- VINCO APROVO, CORTE APROVO, ARTE APROVO → **aprovado**.

## Ideias anotadas
- Variações:
  - porta 24 maior (layout com portas de tamanhos diferentes) – prioridade do investigador;
  - portas redondas ou em estrela;
  - janela no cabeçalho;
  - versão livro.
- Estruturas novas: 24 gavetinhas (a mais pedida), 24 caixinhas em caixa-mãe, árvore/torre.
- Biblioteca: traço mínimo de 3,0 mm em picote() (no 220 sai um traço de 2,8 entre o R1 e a meia-lua).

# VARIAÇÃO formato_porta=redonda – banca 29/11/2026 22h17
Porta circular: picote 4/1 no arco de 270° (ponte 1,5 nas pontas e no vão da meia-lua), dobradiça = contra-vinco reto na corda da esquerda (90° de arco, 1,41 r), meia-lua de polegar (rp = min(6, dh/5, 0,42 r)) na ponta direita com vinco na corda entre os cruzamentos. Porta centrada no espaço da porta (mesmas margens md/mdR da retangular). Teste automático OK (P/M/G, 25/12/6 portas, com e sem cabeçalho, 160x240 retrato); retangular sem mudança (JSON idêntico, só + variação).

## Rodada 1
- VINCO – APROVO: dobradiça 17,2 mm (220) / 30,3 (360), razão 0,83 boa; cantos de 135° na junção; vinco da meia-lua 8,9 mm ok; aba solta no transporte → nick 0,5 mm no ápice da meia-lua; arte deve usar o contorno D (círculo truncado na corda).
- CORTE – REPROVO só pela ficha_faca (texto da retangular: cantos R1, fio único com nick, "diâmetro"). Geometria aprovada: traços 3,9–4,4 mm, pontes 1,0/1,5, cruzamentos a 78–82°, folga meia-lua/tira 2,0–3,1 nominal (1,25 pior caso = retangular), fio curvo R12+ viável, fio picotador comercial não serve.
- ARTE – APROVO: tudo no referencial dos cortes (desvio ≤ 0,02); area_numero dentro da porta e fora das no_art; algarismo ~5 mm (220), 8,8 (280), 14,7 (360). Recomendação: area_numero como zona segura própria (no 220 o miolo não vira ilha).
- INVESTIGADOR – MELHOR: Pacdora não tem calendário do advento (só artigo de blog). Porta redonda é estrutura comum. Falta: porta 24 maior, portas mistas, estrela; gavetinhas = faca nova.

## Rodada 2
- Aplicado: ficha_faca própria da porta redonda (fio curvo R, meia-lua fio separado com nick 0,5 no ápice, vinco na corda, contra-vinco reto na corda, plotter sem perfil automático); meia-lua em 2 cortes com 0,5 mm no ápice; portas[] com 'formato', 'circulo', 'area_numero_zona_segura': True e nota do contorno D; 'circulo' acompanha translate.
- VINCO, CORTE, ARTE: APROVO final. Investigador: concorda; ordem da fila: porta 24 maior → portas mistas → estrela; gavetinhas como estrutura nova.
- Ideias anotadas: arcos nativos no SVG (biblioteca); mdR +0,5 opcional no P; rótulo "TAMPA" do PNG cai sobre as portas (biblioteca).
- Modelos: MD-2092 a MD-2101 (10).

# VARIAÇÃO porta24=grande – banca 29/11/2026 23h17
Só com portas=24 e portas retangulares. Grade 5x5: 23 portas normais + porta 24 ocupando 2 células lado a lado no canto frente-direita (sem tira no meio). A tira curta dessa posição vira "tira curta da porta 24": começa num toco de encaixe antes da 1ª tira longa, com o topo do toco rebaixado 4 mm (R1). Ordem embaralhada sem o 24; a porta dupla é a 24. Teste automático OK (240x200x30, 280x210x35, 360x270x40, 220x170x30 sem cabeçalho, 200x300x40 retrato); retangular normal com JSON idêntico ao aprovado.

## Rodada 1
- VINCO – REPROVO: porta 24 virou tira 84x23 a 130x33 com dobradiça no lado CURTO (enverga antes do picote rasgar; vão 99–144 mm sem apoio). Solução: (a) porta de armário 2 folhas ou (b) dobradiça no lado longo de trás + meia-lua no meio da frente; pontes 3/1 nos lados longos.
- CORTE – APROVO com ressalva: toco com só 4 mm de cartão antes da fenda → 6 mm. Folga da fenda 1,1 mm (vinha da aprovada; w = t+0,8 opcional).
- ARTE – APROVO com ajustes: area_numero do 24 com ~11 mm de altura → recuo 3,5 mm das faixas; sem cabeçalho a area_segura da face B vira só o miolo da porta 24 (biblioteca).
- INVESTIGADOR – MELHOR: Pacdora não tem calendário do advento com porta 24 maior (só artigo de blog); estrutura comum; canto frente-direita é posição típica da "porta final". Ideias: posição no centro da última fileira; porta de armário 2 folhas.

## Rodada 2
- Aplicado: opção (b) – contra-vinco DP24 no lado LONGO de trás (abre para trás), picote 4/1 nos lados e 3/1 na frente, cantos da frente R1, meia-lua no meio da frente com vinco no diâmetro, margem da frente = mdR (check meia-lua >= 1,25 mm da parede + jogo; altura >= 20); toco = w/2+1+6; area_numero do 24 a 3,5 mm das faixas, ao lado ou acima da meia-lua (14,6 a 24,2 mm de altura); portas[] 'abre_para': 'tras'; montagem: "não empilhar peso sobre a tampa".
- VINCO, CORTE, ARTE: APROVO final. INVESTIGADOR: concorda, MELHOR.
- Anotado (biblioteca/ideias): area_segura principal da face B sem cabeçalho = maior ilha (já acontecia); folga da fenda w = t+0,8 (mudaria a grade de todas as variações); "24" pode ser desenhado centralizado contornando a meia-lua; posição central; porta de armário 2 folhas.
- Modelos: MD-2102 a MD-2111 (10).
