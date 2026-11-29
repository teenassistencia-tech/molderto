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
