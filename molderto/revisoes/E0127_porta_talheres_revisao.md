# E0127 – Porta-talheres de papel (bolso) – revisão da banca (14/12/2026 23h17)

**Status: APROVADO 4/4** (vinco, corte, arte, investigador) em 2 rodadas.

Gerador: `estruturas\E0127_porta_talheres.py`. Parâmetros: C 35–150, L 1–20, A 120–320, t 0,1–0,4. Variações: boca=diagonal|reta|curva; frente=auto|mm.
Exemplos: P 57x5x200 (fecha 65x200), M 60x7x230 (70x230), G 75x10x250 (88x250), nas 3 bocas. Teste automático OK; varredura de 909 combinações sem falha.

## Rodada 1
- VINCO – REPROVO: cola da aba lateral com folga 0,0 até a borda das Costas; montagem mandava "alinhar o pé" (o pé fica 1 mm acima). Ajustes: cartão precisa de mais largura; topo da aba sem cola; raiz em canto vivo.
- CORTE – REPROVO: a mesma cola; medidas aceitas que falhavam no teste da logo; degrau 1x1 mm no canto.
- ARTE – REPROVO: a mesma cola (sangria só 2 mm na faixa exposta); sangria do verso das Costas sobre a cola.
- INVESTIGADOR – APROVO: formato comum (Huhtamaki, Yiassoo, Biopack, Hoffmaster); equivalente não encontrado nas páginas públicas do Pacdora (não afirmar que não existe). Mostrar o tamanho fechado.

## Aplicado
cola da aba lateral a 4 mm do vinco e da de baixo a 3 mm, aba lateral 12–15 mm, checks de folga >= 1,5 mm; visivel_so_cor AL (2 mm) e AB (1 mm) com cor_de F; face verso com poligono = faixa acima da boca; canto da Frente chanfrado 1 mm (lâmina única 45°); raiz da aba lateral R1; topo da aba quase reto (4–5 mm) antes do chanfro; vincos param 0,7 mm antes do corte; canto de baixo das Costas R3; ponto mais baixo da boca >= 64 mm bloqueado com mensagem; cartão (t > 0,2): W = C + 2L + 3; montagem corrigida (pé 1 mm acima, não alinhar; tamanho fechado; espessura com curvatura do garfo); ordem dos painéis F, AL, AB, V + params ordem_dobra/camadas; logo acima da seta; P passou a 57x5x200 (fecha 65x200).
Depois da rodada 2 (pedido do corte, sem mudança estrutural): vinco da aba lateral para 1,2 mm antes das pontas; teste e varredura refeitos, OK.

## Rodada 2
- VINCO APROVO (montar 1 peça em 300 g antes de anunciar cartão). CORTE APROVO. ARTE APROVO. INVESTIGADOR APROVO.

## Fila
- Aba de fechar (versão higiênica); protótipo em cartão; dica de guardanapo no site; biblioteca: legenda "Cola no verso da aba", verso no SVG, seta x texto da logo em extremos.
