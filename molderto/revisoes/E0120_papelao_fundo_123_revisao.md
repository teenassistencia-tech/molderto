# E0120 – Caixa de papelão com fundo 1-2-3 (engate) – revisão da banca

Data: 13/12/2026 03h17 (noite 12–13/12). Status: **APROVADO** (vinco, corte, arte, investigador = APROVO na rodada 2; vinco e corte reconfirmaram depois do teste dos modelos).

## Estrutura
- FEFCO 0216 ("regular slotted top, snap lock bottom"): corpo colado de 4 painéis (corpo_ondulado, emenda 30–40 mm) + fundo 1-2-3 sem cola e sem fita + topo de abas 0201 (encontro) ou variante sobreposta (tipo 0203).
- Fundo: aba 1 do Verso por dentro (vinco 2t acima, boca 0,40C no meio, profundidade 0,70L); abas 2 laterais trapezoidais (vinco t acima, ds = min(0,28C; 0,42(L+t) − 1; (C+t − 0,40C)/2 − 2 − t)); aba 3 da Frente por fora (vinco em 0, corpo L+t − 0,45L, língua k = max(10; 0,15L), orelhas max(4,5 [3,5 se C<120]; 2t), pescoço com folga max(1,5; t/2 + 0,5) por lado, fendas da trava com furo de alívio Ø2,5 (E) / Ø3 (B) e vinco curto do pescoço).
- Boca dB = 0,45L − max(3; 2t) (a língua sobe 2 camadas). Altura vinco a vinco A + 2t + camadas do topo. Plano do fundo no teste em y = t (3 camadas).
- Limites: C 80–450, L 60 a C, A 50–450; t 1,5 (onda E) ou 3 (onda B). Carga: ~3 kg (E), ~6 kg (B); fundo não vedado.

## Rodada 1
- Vinco: APROVO c/ ajustes – boca só 1,5 mm mais funda que o ombro (língua sem espaço para subir 2t) → dB = dR − max(3; 2t); vinco curto no pescoço; especificação de régua/canal; língua menor (0,15L); orelha 2t em onda B.
- Corte: APROVO c/ ajustes – corte solto de 1–2 mm no vinco da aba menor TLD; furo de alívio na ponta das fendas da trava; orelha maior em onda B.
- Arte: REPROVO – F1 em sem_arte e só-cor ao mesmo tempo (aparece por baixo); topo sobreposto sem ordem (qual aba fica por fora); língua da F3 escondida.
- Investigador: APROVO – tipo comum (snap lock / 1-2-3, vários fornecedores); Pacdora /tools/fefco-0216 só tem C/L/A, sem aviso de carga nem descrição do fundo (a nossa é melhor); norma correta FEFCO 0216 (boxshot, tabela de estilos pública); faltam avisos de fundo não vedado e de não levantar pelo topo.

## Rodada 2 (tudo aplicado, 4/4 APROVO)
- dB, k, orelha, vinco do pescoço, alívio Ø2 (→ Ø2,5 na ressalva do corte) / Ø3; vinco TLD até a borda; F1 só "visível só cor"; língua escondida; sobrepostas: TV primeiro, TF por último por fora (só cor, fita na borda, regra da E0011/0203); norma; avisos; spec de vinco (E régua 2 pt canal ~4 mm; B 3 pt canal ~7 mm; régua ~0,2 mm mais baixa cruzando a onda).

## Pós-banca (teste dos 25 modelos + varredura de 150 medidas aleatórias, 0 falhas no fim)
- 240x120x120: aba lateral do fundo não cabia → ds limitado a 0,42(L+t) − 1.
- Furinhos de canto 2 x 2,5 mm em onda E (s/2 + s/2) → nos cantos a fenda s = 2t (mín 4) fica 1 mm na aba maior/aba 1/aba 3 + (s − 1) na aba menor/aba lateral; borda livre da Lateral direita sem recuo.
- Retirada a exigência A >= 0,70L + 5 (a aba 1 deita no fundo; não dobra dentro da parede como no fundo automático).
- Vinco e corte reconfirmaram APROVO.

## Lições
- Fundo em 3 camadas (1-2-3 em ondulado): o plano do fundo no teste vai no meio (y = t), desvio de t em cada camada, tol t + 0,5.
- Varredura aleatória de medidas pega o que P/M/G não pegam (caixa larga e rasa, furinho de canto no limite da tolerância).
- Furo de canto do RSC em onda E fica exatamente na tolerância com s/2 + s/2; a divisão 1 + (s − 1) resolve sem mudar a fenda. A mesma falha existe na E0011 com abas sobrepostas em t = 1,5 (biblioteca: levar a divisão para abas_rsc/rsc).

## Fila
- Variante topo encaixado (FEFCO 0215 – conferir a E0036), parede dupla BC, furo de pega; ordem das abas sobrepostas também no 3D.
