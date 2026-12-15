# E0129 – Porta-retrato de cartão com cavalete – revisão da banca (15/12/2026 02h17)

**Status: APROVADO 4/4** (vinco, corte, arte, investigador) em 2 rodadas.

Gerador: `estruturas\E0129_porta_retrato_cavalete.py`. C x A = tamanho da FOTO (70–305 x 80–305), L = largura da moldura (17–40), t 0,3–0,7. Variações: janela=retangular|oval; base=igual|larga (+14 mm embaixo para nome/data); cavalete=sim|nao.
Exemplos: P 100x20x150, M 150x20x100 (deitada), G 210x28x297 + oval/base larga e sem cavalete. Varredura de 2.392 combinações, 0 falhas.

## Rodada 1
- VINCO – REPROVO: bolso só 2 mm maior que a foto (revelação 10x15 costuma medir 102x152); fenda da trava sem boca em V nem alívio. Mecânica asa x trava, inclinação e apoio conferidos em 3D: certos.
- CORTE – REPROVO: vinco reverso sem camada própria; fenda sem V/alívio; pontes não previstas. Sugestões: microvãos na linha da asa, cantos da janela, gancho no topo da dobradiça.
- ARTE – REPROVO: V2 (canto das Costas, só divisão do 3D) em visivel_so_cor contradizia a área segura.
- INVESTIGADOR – APROVO com a correção do bolso: formato comum de mercado (4x6" = 119x178, janela 89x127); faca equivalente não achada nas páginas públicas do Pacdora (não afirmar que não existe). Patentes parecidas US4622769, US4773173, US5950341 constam como expiradas/caducas; NÃO foram lidas US10687624 e US11064809 (Pratt, easel blank) nem feita busca no INPI.

## Aplicado
bolso = foto + 5 mm; L mínimo 17; boca em V 3x4 (3x2 na trava curta, H < 125) + corte simples + alívio em T 2 mm; camada de vinco reverso; asa/trava em 3 caminhos contínuos, gancho R1,5; janela R2 em 8 segmentos; pontes e extratores na ficha_faca; V2 fora de visivel_so_cor; posicao_uso_3d; area_logo das Costas fora do cavalete; assert contra tombamento; montagem corrigida.
Depois da rodada 2 (sugestões, sem mudança estrutural): V 3x2 na trava curta com teste da parte justa >= 5 mm; pontes da janela também na ficha sem cavalete. Teste e varredura refeitos, OK.

## Rodada 2
VINCO APROVO (validação só geométrica: montar 1 amostra em 0,45 antes de tiragem). CORTE APROVO. ARTE APROVO. INVESTIGADOR APROVO.

## Fila
Instax mini / 5x7 menores; versão que fica em pé e deitada; furo de parede; biblioteca: sangria para dentro da janela desenhada no SVG, texto "regra" de visivel_so_cor x regra_cor.
