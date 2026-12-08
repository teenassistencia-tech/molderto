# E0098 Caixa baú: variações alca=furo e fecho=cadeado (revisão da noite 07–08/12/2026, rodada 00h17)

**Status: APROVADA 4/4** (vinco, corte, arte, investigador) em 2 voltas. Com alca=nao e fecho=lingueta a faca sai IDÊNTICA à aprovada (SVG conferido byte a byte nos 3 tamanhos). Biblioteca sem mudança.

## Variações
- **alca=nao|furo.** Furo de dedo oblongo nas 2 laterais do corpo (PE/PD), centrado.
  - Medidas: altura 14 mm (12 mm se A < 45). Largura 0,35·(L+t), entre 26 e 60 mm, e no máximo o espaço livre entre as abas de cola menos 3 mm de cada lado.
  - Posição: começa max(12; 0,15·Hw) mm abaixo do topo da parede.
  - Precisa de um furo de pelo menos 24 mm (L ≈ 60 ou mais).
- **fecho=lingueta|cadeado.** A lingueta vira um cadeado, de cima para baixo:
  - aba de fecho;
  - argola com 2 pernas de max(6; 0,14·wb) mm e vão em U vazado que entra na aba (altura 0,28·wb, entre 10 e 14 mm);
  - corpo com largura w+6 (ombro de 2 mm de cada lado da fenda w+2) e altura 0,55·wb (entre 16 e 24 mm), com buraco de fechadura vazado: círculo Ø6, rasgo de 3 mm com ponta R1,5 até 6,5 mm do centro, junção R0,75;
  - meio vinco, que termina 0,5 mm antes do corte;
  - ponta de 7 mm que entra na fenda.
  - A fenda desce para (aba + argola + corpo). Exige parede ≥ fenda + 12 mm (A ≈ 60 ou mais em C 120).
- **Arte com cadeado.** A logo principal fica na parede da frente só quando a faixa abaixo da fenda tem pelo menos max(15; 0,25A). Senão ela vai para a faceta do alto da tampa (P e M), e a frente usa os 2 blocos ao lado do cadeado (params.logo_frente_cadeado). Os vazados são furos de AF/PE/PD/PF no JSON.

## Banca
- **Rodada 1:**
  - VINCO aprovou com 3 ajustes: perna ≥ 6; meio vinco 0,5 antes do corte; ponte ≥ 12 acima do furo.
  - CORTE reprovou: a fechadura tinha rasgo de 2,2 mm com R0,8, que não sai em faca de aço.
  - ARTE reprovou: a area_logo da frente ficava com 4,8 mm no P e 13,8 mm no M.
  - INVESTIGADOR aprovou: o Pacdora não tem baú, alça de furo lateral nem cadeado; são soluções de uso livre e a forma do cadeado é nossa.
- **Aplicado:** tudo o que foi pedido, mais simplify(0,01) na fechadura (pedido do corte na rodada 2).
- **Rodada 2:** 4/4 APROVO.

## Pendências de BIBLIOTECA (faca de conferência, não afetam a produção)
- Seta "para cima" da AF desenhada dentro do vão da argola.
- Rótulos sobre cortes ("ABA DE FECHO COM CADEADO" sobre a argola, "PAREDE DIREITA/ESQUERDA" sobre o furo de dedo).
- Blocos de logo laterais ainda vão só como medida em params. O ideal é a biblioteca aceitar várias area_logo por face.

## Fila (investigador)
- Visor na faceta do alto.
- Berço/divisória interna.
- Mais modelos temáticos.

Modelos: MD-2811 a MD-2835 (25), todos testados com t 0,45 e 0,6 (50/50 OK). Prévia: previas\previa_2026-12-08_0017_E0098_alca_cadeado.png.
