# E0047 Saia para cupcake (forminha decorativa): revisão da banca (27/11/2026, rodada das 2h17)

Exemplos: 45x60x35, 50x68x40, 60x80x48 e 50x68x40 com borda ondulada (papel cartão, t = 0,3). Teste curvo OK: a coroa enrolada no tronco de cone fecha no fundo e na boca, e a sobreposição e as fendas coincidem.

## Rodada 1
- **VINCO, APROVO com ajustes.** Com as fendas cruzadas, cada ponta fica por fora numa metade da altura (o texto e a arte diziam outra coisa). A fibra deve correr ao longo da GERATRIZ, não do arco. A fenda de 0,6 mm é inviável. Pediu pelo menos 8 mm de papel entre a fenda e a ponta.
- **CORTE, REPROVO.** Fenda de 0,6 mm não sai em faca de aço nem em plotter: pediu corte simples, alívio Ø2–3 (vazador) e boca em V. Na borda ondulada a fenda de cima caía no flanco da onda. Cantos R3–4. Sugeriu nesting de 3–4 saias por A4.
- **ARTE, REPROVO.** A área segura incluía a faixa escondida pela sobreposição. A area_logo tinha bordas em corda, não em arco. Faltava documentar a emenda e a estampa com período igual ao ângulo do setor.
- **INVESTIGADOR DO PACDORA.** Estrutura comum de mercado (cupcake wrapper), livre. IGUAL/MELHOR, porque é paramétrica (o mercado costuma vender um tamanho só). Faltam: bordas escalope, zigue-zague e rendada (laser), presets mini/standard/jumbo, fecho colado e nesting.

## Correções aplicadas
- Fendas em corte simples, com boca em V e alívio Ø2,5. Cada fenda tem 50% + 0,5 mm da faixa.
- Sobreposição G = max(17; min(24; 0,18C+8)), que garante pelo menos 8 mm de papel (vira checagem do teste).
- Cantos R3.
- As duas pontas viraram `evitar_texto` (só cor) e saíram da área segura.
- area_logo em arco, com 32 pontos.
- Nota de estampa: período igual ao ângulo do setor; texto girado pelo raio local.
- Fibra ao longo da geratriz.
- Texto de montagem corrigido.

## Rodada 2
- **Vinco:** APROVO.
- **Arte:** APROVO.
- **Investigador:** IGUAL/MELHOR. Considera a borda escalope "quase obrigatória", mas não impede a aprovação porque a ondulada já atende.
- **Corte:** REPROVO. A boca em V formava uma cunha de refugo de 17,1° (a regra pede no mínimo 20°), e a fenda da borda ondulada continuava fora da fase da onda.
  - Correção: boca de 1,2 mm na borda com 1 mm de fundo, o que dá uma cunha de 62° (menor ângulo do contorno: 61,9°). A fenda passou a cair num múltiplo exato de meia onda.
  - Corte: **APROVO**, com observação de que a ondulada ainda pode estar levemente fora de fase, mas sem canto vivo.

## Discordâncias e decisão
- Nenhuma discordância de mérito. O corte foi o último a aprovar, depois de uma volta extra.
- **Decisão:** APROVADO.

## Ideias anotadas
- Borda escalope (prioridade, apontada pelo investigador), zigue-zague e rendada.
- Fecho colado.
- Prancha de nesting: 3–4 saias por A4, 7–9 por A3.
- "LOGO AQUI" seguindo o arco.
- No editor do site, mostrar a faixa desenrolada.
- Pendência: rever a fibra do cone E0043, que hoje diz "ao longo da boca".

## Variação borda=escalope (mesma rodada, 2ª banca)
- **Rodada 1**
  - Arte: APROVO. Área segura a 3 mm da borda; a logo fica mais de 9 mm abaixo dos vales.
  - Vinco: REPROVO.
  - Corte: REPROVO.
  - Motivo dos dois: a regra "fenda só na crista" não achava crista com 8 mm de papel dos dois lados (G 17-19), e o código voltava calado para thG/2, deixando a fenda no flanco. Também pediram vale R1,5.
  - Investigador: IGUAL/MELHOR, borda comum de domínio geral. Pediu onda inteira nas pontas e quantidade de ondas ajustável.
- **Correção:** a FASE da onda foi deslocada para a crista cair exatamente em thG/2. Vale para ondulada e escalope, porque a periodicidade TH = nW × período se mantém. A volta calada saiu. Vales do escalope com R1,5.
- **Rodada 2:** vinco, corte e arte APROVO. Fenda na crista nos 3 tamanhos; menor raio de vale R1,47-1,5 (na ondulada R3,2).
- **Ideias:** quantidade de ondas ajustável, zigue-zague e coroa, presets de forminha (nº 4, 5, 6, mini). No site, avisar que o texto vai só até a linha dos vales menos 3 mm.
