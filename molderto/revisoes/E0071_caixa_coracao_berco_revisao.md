# E0071 Caixa coração (tampa e fundo) – variação BERÇO de bombons (berco=sim) – APROVADA 4/4 (08/12/2026 05h17)

## O que é
3ª peça, sem cola: berço-guia em forma de coração dentro do fundo. Plataforma = coração recuado 1 + t da parede interna (curvas em arco fino, recuo extra 0,15–0,3 mm onde as cordas de 10 mm da parede entram no círculo), cortada por corda horizontal no alto dos 2 lóbulos (flecha 2 mm). 4 pernas dobradas 90° para baixo: 2 nos lados retos (recuo na ponta até refugo ≥ 6 mm; 4,5 mm no M) e 2 nas cordas dos lóbulos (17–25 mm). Hb = min(12, A − 20), perna = Hb − t/2. Furos Ø30,5 (forminha nº 4) ou d=34 (nº 5, passo 42); passo ≥ d + 6; ponte ≥ 5 até borda/vinco; fileiras simétricas no eixo. Doce mais alto = A − 3. A ≥ 30.
Tampa e fundo SEM mudança (regressão byte a byte: P/M/G e visor=coracao JSON + SVG idênticos).

## Teste automático
3 exemplos + 22 modelos: teste OK. Novos checks: folga plataforma-parede ≥ 1 + t (medido 1,42), folga máx. lados retos ≤ 2, ponte furo-borda ≥ 5 (5,1–9,5), furo-furo ≥ 5,5 (6,0), base da forminha ≥ 9 mm da parede (fora dos dentes de 8 mm), corda ≥ 15, menor segmento ≥ 1 mm. Montagem própria (_teste_berco): plataforma z=0, pernas verticais até −Hl, pegadas dentro da parede interna do fundo, sem se cruzar.

## Banca
Rodada 1: VINCO APROVO (pernas podem pousar nos dentes: +0,4 mm, irrelevante; aba de emenda cabe na folga). CORTE APROVO (fundir segmentos 0,21–0,66 mm; R1,5 na ponta opcional). ARTE APROVO (posicao_3d numérica; sangria do só-cor). INVESTIGADOR APROVO – MELHOR: Pacdora (heart-box-template) só tem corpos de coração, sem berço integrado; comum de mercado, uso livre.
Aplicado: contorno sem segmento < 1 mm (teste novo); parametros.berco com z_plataforma_sobre_piso_interno_mm, z_pe_pernas_mm, giro_z_graus, alinhamento, ponta_xy, reentrancia_xy; sangria_mm 3 no só-cor. R1,5 na ponta não aplicado (corte livre entre pernas recuadas; banca concordou).
Rodada 2: 4/4 APROVO final.

## Fila (investigador)
Furo quadrado/oval para trufas no berço; berço + visor já funciona (modelos com visor=coracao); coração com fita/luva.
