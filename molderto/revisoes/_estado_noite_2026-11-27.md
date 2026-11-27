# Estado da noite 26->27/11/2026
## Rodada extra 20h48 (a pedido do Paulo, conta como a 1a da noite) - feita
- Aprovadas (banca 4 agentes x 2 lotes, 2 voltas): E0035 papelao fundo automatico (FEFCO 0711/0713), E0036 papelao tampa encaixada (FEFCO 0215),
  E0037 caixa piramide, E0038 caixa com alca (gable/casinha), E0039 bandeja inclinada (barca delivery), E0040 caixa de hamburguer (concha).
- Modelos: MD-0767 a MD-0893 (127 novos, todos gerados e testados). Total MODELOS.csv = 893. Estruturas aprovadas = 40.
- Biblioteca: molderto_inclinada.py (novo), corpo_ondulado/abas_rsc em molderto_rsc.py, fecho_tampa(ondulado=True), box['fora_ok'] no teste por planos.
  As 34 antigas regeneram iguais (teste OK em todas).
- Discordancias: E0036 tampa L (vinco) x L+t/2 (corte) x L+t (investigador) -> mantido L; E0039/E0040 pouso da aba 3 x 5 mm -> 5 (vinco retirou o 3);
  E0040 tampa 2t maior -> mantida borda igual (vinco retirou; corte/investigador como melhoria).
- Investigador (resumo): Pacdora so mostra listagens publicas (detalhes bloqueados por robots.txt); as 6 ficaram IGUAIS na estrutura (piramide IGUAL/MELHOR pelo fundo que reabre;
  o texto da 0215 deles esta errado). Faltam 0712/0216, piramide 3/6/8 e tronco, janela/fundo 1-2-3 na gable, cantos sem cola (gusset), respiro, presets, seletor de onda, 3D com arte.
- Tipos novos para o kit de teste fisico: E0035 (reduzida, cartao), E0036 (reduzida), E0037, E0038, E0039, E0040.
- INVENTOR: NAO rodou nesta rodada (roda as 0h17).
- Pendencias de biblioteca da revisao geral de 26/11 (regra unica do fundo, vazado+anel, MultiPolygon, sangria so_cor, id do painel em sem_arte, teste descontando camadas,
  legenda das prismas, fibra, R1 no degrau, folha minima) continuam abertas -> fazer numa das proximas rodadas (antes do site ir ao ar).
- Fila: 0712 e 0216 (variacoes rapidas), piramide N faces/tronco, cantos gusset (barca/concha), janela na gable, travesseiro, pipoca, flip-top, garrafa, 0421/0429, 0302.

## Rodada 23h17 - feita
- Aprovadas (banca 4 agentes, 2 voltas + confirmacao da arte): E0041 copo de batata frita / pipoca (frente recortada ou reta, inclinacao 5-15),
  E0042 caixa travesseiro (vinco curvo exato, janela opcional, "produto cabe ate").
- Modelos: MD-0894 a MD-0939 (46 novos, todos testados). Total MODELOS.csv = 939. Estruturas aprovadas = 42.
- Biblioteca: box['teste_curvo'] (teste 3D de caixa curva) e vinco curvo no PDF. As 40 antigas regeneram OK.
- Discordancia: arte bloqueou a janela da travesseiro (faixa de logo pequena) x vinco/corte achavam melhoria -> janela limitada (faixa >= 18 mm) e recusada em L pequeno.
  Arte reprovou a 1a area_logo do copo (invadia a cola) -> corrigida.
- Investigador: as 2 comuns de mercado, IGUAL/MELHOR; fila: fresta do pe do copo (1o), DXF, presets, copo sem cola, travesseiro com alca/aba, janela coracao/oval.
- Parte 2: E0043 cone de papel (boca reta/inclinada) APROVADO depois de 2 voltas (vinco+corte reprovaram a sobreposicao em cunha e a ponta viva -> faixa constante + ponta truncada).
  Modelos MD-0940 a MD-0961 (22). TOTAL: 961 modelos, 43 estruturas aprovadas.
- Tipos novos para o kit: E0041, E0042, E0043.
- INVENTOR: roda as 0h17.

## Rodada 0h17 - feita (INVENTOR)
- Inventor propos 2 caixas ineditas; projetadas, teste automatico OK, banca completa (vinco, corte, arte, investigador, inventor):
  X0003 Caixa Gemea Destacavel (kit 2 em 1, vinco-picote na divisoria) -> 5/5 na volta 2 -> aguardando teste do Paulo.
  X0004 Caixa Lacre-Facil (aba por fora + flecha + ziper = prova de violacao) -> volta 1: vinco/corte/arte reprovaram (abria pela lateral, farpas, area de arte);
  volta 2: farpa medida pequena e cola sem protecao de verniz; volta 3: 5/5 -> aguardando teste do Paulo. Ressalva de patente (Inno-Pak, EUA).
- Para o kit: X0003 45x75x35 (A3) e X0004 100x70x40 (A3), com passo a passo (IDEIA.txt).
- Biblioteca: molderto_ondulado aceita cartao (chanfro da faixa, lingueta t+1,2); Panel.label_dy. E0008-E0010 e as 13 estruturas testadas regeneram OK.
- Estruturas novas: NENHUMA nesta rodada (o tempo foi das invencoes). Fila para 1h17: 0712/0216, flip-top, garrafa, 0421/0429, 0302, piramide N faces/tronco.
- ATENCAO 1h17: nao usar curinga "X0003_*_*.*" para limpar arquivos (apaga o .py); limpar so *_NxNxN.*.

## Rodada 1h17 - feita
- Aprovadas (banca 4 agentes, 2 voltas + confirmacao de arte e corte): E0044 caixa flip-top (tampa articulada + colarinho, 2 pecas),
  E0045 bandeja estanque de cantos em fole (gusset, sem corte no canto, 2 colas por orelha).
- Modelos: MD-0962 a MD-1011 (50 novos, todos gerados e testados). TOTAL: 1011 modelos, 45 estruturas aprovadas.
- Volta 1: vinco reprovou as 2 (tampa raspava no colarinho / canto da bandeja vira mecanismo); corte e arte aprovaram com obrigatorios. Volta 2: 3/3 APROVO.
- Discordancia: 1,5 mm unindo as abas de cola "dobra com a dobradica" (minha correcao) x vinco/corte (cisalha) -> virou ponte de 0,8 mm.
- Investigador: E0044 IGUAL/MELHOR (doc.), comum de mercado; E0045 MELHOR que o Pacdora publico (nao tem bandeja estanque de fole), patente de 1980 expirada.
  Fila: flange e parede inclinada na E0045, trava (nib) na E0044, presets e 3D animado.
- Biblioteca (molderto.py): vincos_extra 'ponte', Panel.reverso, Panel.vinco_recuo, pc.so_cor_info (+ translate). As 43 antigas regeneram OK.
  ATENCAO site: site/py/molderto.py e a copia antiga (o site deve sincronizar com estruturas/molderto.py; nao mexi na pasta site).
- Tipos novos para o kit: E0044 (corpo + colarinho), E0045.
- So 2 estruturas nesta rodada (bancas longas). Fila para 2h17: 0712/0216, garrafa, 0421/0426, 0302, piramide N faces/tronco, caixa milk (gable top com crista), E0045 flange.

## Rodada 2h17 - feita (registro feito pela rodada 3h17, conforme CATALOGO/LEIA-ME)
- Aprovadas: E0046 fecho flor, E0047 saia para cupcake, E0048 display destacavel. Modelos ate MD-1079. TOTAL apos 2h17: 1079 modelos, 48 estruturas.

## Rodada 3h17 - feita
- Aprovadas (banca 4 agentes, 2 voltas): E0049 porta-cartao dobrado (gift card; 4/2 cantos, cantos R4/reto, lombada 0 ou >= 0,8),
  E0050 caixa para garrafa com calco de gargalo (corpo E0005 + calco de 2 pernas, furo >= 33 com 8 alivios, ombro 0,74 A).
- Volta 1: vinco e corte REPROVARAM a E0050 (furo 26 nao passava a tampinha; 4 alivios nao abriam); corrigido -> volta 2: 3/3 APROVO. E0049 aprovada na 1a com melhorias aplicadas (gancho R1, margem 6, vinco duplo PVC, area_logo).
- Investigador: E0049 IGUAL (Pacdora so tem envelope/luva; carteira de cantos e livre); E0050 MELHOR no calco (Pacdora nao mostra calco de gargalo) / IGUAL no corpo.
- Modelos: MD-1080 a MD-1123 (44 novos, todos testados). TOTAL: 1123 modelos, 50 estruturas aprovadas.
- Tipos novos para o kit: E0049 (85.6x1x54, cabe em A4) e E0050 (calco + corpo reduzido, ex. 62x62x230 em A3).
- Fila para 4h17: 0712/0216, 0421/0426, 0302, piramide N faces/tronco, caixa milk, E0045 flange, E0049 furo euro/meia-lua, E0050 recorte de dedo.

## Rodada 4h17 - feita
- Aprovadas (banca 4 agentes, 2 voltas): E0051 caixa milk (oitao rebaixado, crista de 4 camadas com 2 furos de fita, fundo encaixado/automatico),
  E0052 forminha de doces 4 petalas (sem cola, borda petala/reta, inclinacao 5-30).
- Volta 1: CORTE reprovou a E0051 (costura V/LD solta acima do ombro) -> aba de cola em 3 trechos; G 80x80x160 nao cabia em A3 -> G 68x68x130. Volta 2: 4/4 aprovam as 2.
- Discordancias: cola face impressa x face impressa nas abas do telhado/crista (vinco queria colar pelo verso no plano) -> mantido + area sem verniz + fita dupla face; alivio da forminha R0,5 x R1,0 -> R0,75.
- Investigador: E0051 MELHOR no fecho, FALTA apresentacao (3D, pendurar, janela, ml); E0052 MELHOR (Pacdora nao tem forminha de petalas).
- Modelos: MD-1124 a MD-1169 (46 novos, todos testados). TOTAL: 1169 modelos, 52 estruturas aprovadas.
- Tipos novos para o kit: E0051 (50x50x80 cabe em A4/A3) e E0052 (32x32x20, 4 por A4).
- Fila para 5h17: 0712/0216, 0421/0426, 0302, piramide N faces/tronco, E0045 flange, E0049 furo euro, E0050 recorte de dedo, milk com pendurar/janela.
