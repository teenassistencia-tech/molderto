# E0040 Caixa de hambúrguer (concha) – REVISÃO DA TRAVA (08/12/2026 04h17)

## Motivo
Lição da E0101 (08/12 03h17): a lingueta precisa entrar >= 7 mm ALÉM da fenda. Na E0040 aprovada (27/11) a fenda ficava a Tl−3 = 15 mm da borda e a lingueta de 18 mm só passava 1,5 mm – a tampa escorregava.

## Mudança (só a trava; resto idêntico)
- Lingueta sempre 18 mm (antes max(12, min(18, 0,45 hs))).
- Fenda 3 mm R1,49 com centro a DS = 9 mm da borda livre da Parede frente (fundo) → passa 7,5 mm; ponte de cartão 7,5 mm.
- Comprimento da fenda = largura da lingueta a 9 mm + 1 mm (0,5 de folga por lado) = wt − 2 (P 25,36 / M 31,36 / G 37,36). Antes wt + 2.
- Vinco da lingueta para 1 mm antes de cada ponta (alívio contra rasgo; o 1 mm vira corte emendado no contorno).
- A mínimo 28 (antes 20): ponta da lingueta >= 10 mm do vinco do fundo. Todos os 20 modelos (MD-0874…MD-0893) têm A >= 30 → continuam válidos.
- Fenda passa 'painel': 'PF' explícito (furo da Parede frente (fundo) no JSON; já era).
- Testes novos: lingueta entra >= 7 mm além da fenda; fenda = lingueta na altura + 1 mm; ponta da lingueta >= 10 mm do vinco do fundo (ao longo da parede).

## Teste automático
P/M/G + tampa=30: OK, erro de montagem 0,39 mm. 20/20 modelos OK. Extremos OK: 60x60x28; 200x120x84 t 0,5; inclinação 5° (A 28) e 25°.

## Banca (2 voltas) – 4/4 APROVO
- Rodada 1: VINCO APROVO (alívio 1 mm em linha com o vinco, dobra 30°, dobradiça igual; obs: 3D mostra lingueta só dobrada, nome do teste). CORTE APROVO (contorno válido, fenda 31,36 × 3 no M, folga 0,5/lado, ponte 7,5 mm, > 3 mm de outros cortes; obs: R1,49 do rrect com 2 segmentos/quarto, desvio 0,11 mm). ARTE APROVO (fenda em furos de PF + furos_painel + sangria_furos; proibido/evitar_texto acompanharam; obs: sangria do furo = corte; rótulo LOGO de ponta-cabeça no PNG). INVESTIGADOR APROVO (fecho = padrão de mercado, Pacdora só tem clamshell genérica; sugere orelhinhas, meia-lua de dedo, respiro, 2 linguetas, visor, concha combo).
- Rodada 2: todos fecharam APROVO; aplicado: teste renomeado "ponta da lingueta >= 10 mm do vinco do fundo (ao longo da parede)". Orelhinhas/meia-lua/respiro/2 linguetas → fila como VARIAÇÕES (banca própria; com orelha a fenda cresce para largura com orelha + 1 mm; meia-lua muda evitar_texto/area_segura da PF).

## Pendências de BIBLIOTECA (não bloqueiam)
- rrect: mais segmentos no arco (6–8 por quarto) para todas as fendas de uma vez (com regressão).
- sangria de furo = corte; rótulo LOGO de ponta-cabeça sobre o nome do painel no PNG.
- 3D: lingueta enfiada na fenda (hoje só dobrada 30°).
