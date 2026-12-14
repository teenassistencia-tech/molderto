# E0126 – Caixa de papelão bliss (3 peças, cabeceiras coladas) – revisão da banca

Rodada 14/12/2026 04h17 (noite 13–14/12). Status: **APROVADA 4/4** (vinco, corte, arte, investigador).

## Estrutura
- Tipo FEFCO 0601 (bliss de 3 peças, abas nas cabeceiras / cabeceira recuada). Uso: hortifruti, peças, mudança, carga empilhada.
- CORPO: tira Fundo + Frente + Costas + 2 abas de topo (encontro com fenda max(2; t) ou sobrepostas, Costas Hf + t por cima). Cb = C + 2t + 1; Lb = L + 3t + 1; Hf = A + 2t + 1.
- 2 CABECEIRAS: We = vão − t − 1 (largura real dobrada We + t = vão − 1), He = Hi − t/2 − 0,5; abas Fw = clamp(0,2·min(L,A); 35; 60) coladas por dentro (lado impresso, reserva de cola sem tinta/verniz). Aba lateral começa t + 1 acima do pé; chanfro 45°; vinco lateral recuado 1 mm nas 2 pontas.
- Livre: C+1 x L+1 x A+1. Variações: abas=encontro|sobrepostas.
- JSON: posicao_pecas com texto + matrizes 4x4 (cabeceira plana -> corpo plano) + deslocamento_layout.

## Teste automático
OK em 300x200x150 t3, 400x300x200 t3, 600x400x300 t4, 400x300x200 sobrepostas t3, 500x350x250 sobrepostas t7 (erro de montagem 0). Encaixe entre peças conferido por script (abas a 3,5 mm do plano das paredes, abas de baixo das 2 cabeceiras sem cruzar, topo 0,5 abaixo das abas de topo). 26 modelos testados.

## Rodada 1
- VINCO: REPROVO – cabeceira sem desconto de espessura (largura real We + t: bojo de 2–3 mm; pé levantado t/2: −1 a −1,5 mm no topo); cola no lado impresso precisa de reserva; vinco lateral paralelo à onda.
- CORTE: APROVO com ajustes – recuo do vinco da AE trocado; canto vivo do entalhe; pontes não desenhadas; nesting/aproveitamento da ficha errado; fonte do PDF não embutida (biblioteca).
- ARTE: REPROVO – AE/AD trocadas em posicao_pecas e alvos da cola; posicao_pecas só texto; cola não 'proibido' em sem_arte; faixa de 6 mm não cobria T1/T2; "fita em H" sem faixa.
- INVESTIGADOR: APROVO – Pacdora sem bliss / série 06 nas páginas públicas; tipo comum (FBA, FEFCO 06); citar "tipo FEFCO 0601"; faltam furo de mão, respiros e 0606 (variações futuras).

## Aplicado
Lb = L + 3t + 1; We = vão − t − 1; He = Hi − t/2 − 0,5; reserva de cola 'proibido' (cola + 2 mm); alvos AE/AD corrigidos + matrizes 4x4 + deslocamento do layout; vinco_recuo 1 mm nas 2 pontas; ficha com pontes a cargo do faqueiro (0,4 B / 0,5 C / 0,8 BC), mesa digital sem pontes, régua mais alta ou vinco duplo no vinco lateral em C/BC, espaço de produção ~10 mm, aproveitamento corrigido; layout com cabeceiras na coluna do corpo quando cabe em 2050; faixa de 6 mm de T1 a T2; montagem sem "fita em H"; norma "tipo FEFCO 0601".

## Rodada 2
VINCO APROVO · CORTE APROVO · ARTE APROVO (ressalvas: sangria da face P encosta/entra ~2 mm na reserva de cola – limitar a 1 mm no lado das abas, fila; matriz dada antes do layout – resolvido com deslocamento_layout) · INVESTIGADOR APROVO.

## Fila
Variações furo de mão e respiros na cabeceira (prioridade hortifruti); variação 0606 (abas no corpo, por fora); sangria da cabeceira x reserva de cola (biblioteca: recortar sangria pela reserva 'proibido' com folga); fonte embutida / texto em curvas no PDF (biblioteca); logo centrada na variação encontro.

## Lições
- Peça colada por dentro de outra (cabeceira no corpo): descontar t na largura (dobra cresce t/2 por lado) e t/2 na altura (dobra da aba de baixo levanta o pé); o 3D de espessura zero não mostra esse bojo.
- Estrutura de várias peças: dar posicao_pecas com matriz numérica + deslocamento do layout e conferir lado esquerdo/direito com produto vetorial (texto se engana).
- Cola no lado impresso: marcar reserva 'proibido' (sem tinta/verniz), não só 'escondido'.


# Variações alca=nao|vazada e respiro=nao|sim – rodada 14/12/2026 05h17 – APROVADAS 4/4

## Construção
- alca=vazada: furo de mão 90 x 30 R15 (real R14,7) centrado em cada CABECEIRA, topo a 35 mm da borda de cima (qualquer onda); 1 camada; carga passa pelas abas laterais coladas. Exige L >= 150, A >= 120. produto_max_mm = [C-60, L, A] (dedos). Aviso: até ~8 kg onda B / ~12 kg C / ~18 kg BC; topo sempre com fita. Encontro: fita desce 20–25 mm na cabeceira (faixa evitar_texto 20 mm).
- respiro=sim: fendas DE PÉ (no sentido da onda) 12 x 50 (14 x 50 em t >= 6), ponta toda redonda, na Frente e Costas, centro a max(45; 0,4·parede) do vinco do fundo, >= t + aba + 20 da ponta, passo >= 80, até 8 por parede. Exige A >= 140. params.respiro com % de área aberta e alerta BCT −10 a 15%.
- Furos/fendas = extra_cuts fechados (furos dos painéis P / F / V no JSON) + 'proibido' +1 mm. ficha_faca: sem pontes nos furos, borracha de expulsão (alça 80x20 ~40 Shore; fenda largura−3), mesa digital corta furos antes do contorno.
- Base sem variação: P/M/G idênticos (JSON byte a byte). Correção extra: área de logo (encontro) com margem 3 mm quando a faixa ficaria < 20 (L ~100 em onda E/B falhava "faixa da logo >= 20").

## Banca
- Rodada 1: VINCO APROVO c/ ressalvas (fendas deitadas cortavam ~33% das colunas da onda -> de pé; carga 8/12/18; ponte 35 em toda onda; produto C-60; fita "pressionar bem"); CORTE APROVO (notas de ficha; BC fenda 14 mm); ARTE APROVO (raios reais; evitar_texto passa 7–16 mm² da faca nos cantos – já na base, fila); INVESTIGADOR APROVO (Pacdora sem bliss com alça/respiro; desenho comum de hortifruti; típico 90–110 x 30–38 a 25–40 mm do topo).
- Rodada 2: VINCO APROVO · CORTE APROVO (script: contornos fechados, mín. 0,24 mm, distâncias >= 35 mm; t7 = 14x50 ok) · ARTE APROVO · INVESTIGADOR APROVO.

## Teste automático
OK em 15 combinações P/M/G (base, alça, respiro, alça+respiro, sobrepostas+alça+respiro) + 150x150x140, 160x100x140 t2,5, 400x300x200 t7, 700x500x400 t7. Modelos MD-3662…MD-3686 (25) testados com run_tests.

## Fila
Aba de conforto no furo de mão; alça de 2 camadas (reforço colado) > 10 kg; respiros no fundo e nas cabeceiras (alinhados no empilhamento); evitar_texto recortado pela faca (biblioteca).

## Lições
- Fenda de ventilação em ondulado: DE PÉ no sentido da onda (deitada corta as colunas e derruba o BCT); somar a área aberta e avisar a perda.
- Alça em peça de 1 camada colada: carga conservadora e espaço para os dedos no produto máximo.
