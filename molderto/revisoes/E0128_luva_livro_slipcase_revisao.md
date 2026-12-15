# E0128 – Luva estojo para livro (slipcase) – revisão da banca (15/12/2026 01h17)

**Status: APROVADO 4/4** (vinco, corte, arte, investigador) em 2 rodadas. Análise geométrica, sem protótipo físico (a banca recomenda montar 1 antes de tiragem, principalmente coleção pesada).

Gerador: `estruturas\E0128_luva_livro_slipcase.py` (só molderto.py). C 60–330 (largura da capa), L 10–100 (espessura), A 80–360 (altura), t 0,3–0,7 (padrão 0,45). Variação: dedo=sim|nao.
Exemplos: 137x16x192, 142x30x212, 165x80x235 (t 0,6), com e sem meia-lua. Teste automático OK; varredura de 1.440 combinações, 0 falhas.

## Rodada 1
- VINCO – REPROVO: aba de canto era a camada de dentro (degrau de 1t onde o livro desliza); cola da aba interna a 3 mm da ponta na boca.
- CORTE – REPROVO: meia-lua com 178–182 microsegmentos < 0,3 mm; patamar de 1,2 mm ao lado das abas de canto.
- ARTE – APROVO: pediu area_logo centrada, TD/BD em visivel_so_cor, nota do lado estreito.
- INVESTIGADOR – APROVO: formato comum de mercado (Friesens, Saxoprint, Qin); slipcase de livro não encontrado nas páginas públicas do Pacdora abertas (não afirmar que não existe). Avisar peso.

## Aplicado
camadas trocadas para aba interna (0 / A+t) -> aba de canto (−t / A+2t) -> aba externa (−2t / A+3t), com montagem, cola e ordem de dobra; cola a 1,5 mm da boca; L < 20 sem aba de canto, Lado fechado na altura dos vincos do Verso; aba externa recua 0,5 mm; meia-lua em arco único (passo ~1 mm, quinas R2, raio inteiro 9–16); abas de canto nascem no canto (V 43°); pé da aba interna 1,5 x 3 mm (V 27°); pontas R2; area_logo centrada (com dedo=nao usa margem 6 mm); L máximo 100; 350 g até L 50, 450 g (t 0,6–0,7) acima, com aviso em params.avisos.

## Rodada 2
- VINCO, CORTE, ARTE e INVESTIGADOR: APROVO, nada obrigatório.

## Fila
- Borda da abertura dobrada (acabamento dobrado), versão em micro-ondulado/cartonagem para L > 100, visor na frente, CD fino (L < 10), aviso de peso na legenda.
