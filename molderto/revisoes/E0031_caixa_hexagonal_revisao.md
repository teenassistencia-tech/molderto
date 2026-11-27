# E0031 Caixa hexagonal (sextavada) de tampa encaixada – revisão da banca (rodada 7, 26/11)
Gerador comum novo: molderto_prisma.py (prisma de base poligonal). Teste 3D novo por planos quaisquer (molderto._secao5_planos).
## Volta 1
- VINCO: APROVO. Melhorias: sem fendas de trava; reversa: lingueta do fundo ao lado da emenda com folga ~0,1 mm (aba de cola por dentro da P6) -> recuar 1,1/1,5 mm;
  V de 15° sem alívio entre tampa e aba de pó da P2; fibra na legenda.
- CORTE: APROVO. Melhorias: mesma folga do reversa; cunha de 15° com refugo frágil -> >= 20°. Pontas das abas >= 6,7 mm a 3 mm. Aproveitamento 48-49%.
- ARTE: APROVO. Sangria/área segura/para_cima conferidos (paredes, tampa, fundo, reto e reverso). Melhorias: logo estreita no 60 (sugerir tampa < 35 mm), dado da emenda no JSON.
- INVESTIGADOR: IGUAL (Pacdora "hexagon gift box" tuck end; nós: fecho reto/reverso e ficha de arte). Falta: tampa e fundo hexagonal, visor, trava, fundo automático, 3D/DXF. Estrutura comum.
## Correções aplicadas
Recuo e + t = 1,1 mm no lado da emenda (reversa); cunha >= 20° com pé da aba 1,5 mm após o vértice; abas < 300 mm² suprimidas; montagem: fibra vertical, pré-dobrar 180°, "fundo até ~300 g".
## Volta 2
VINCO APROVO (folga do reversa 0,9 mm da face interna), CORTE APROVO (cunha 20°, base 1,9 mm; nenhum refugo < 2 mm), ARTE APROVO, INVESTIGADOR IGUAL.
## Ideias: fendas de trava (como E0002), visor, fundo automático hexagonal, tampa e fundo separados, fecho flor, faixa 360° no editor, logo na tampa em tamanho pequeno.
## Decisão: APROVADO.

## Rodada 8 (26/11, 5h17) - variacao VISOR (nao|retangular|redondo) - APROVADA
Banca (vinco, corte, arte: APROVO nas 2 voltas; investigador: MELHOR que o Pacdora, que nao tem visor em poligonal nem regra de acetato).
Correcoes acordadas na volta 1: janela a Tk + 6 mm da ponta onde entra lingueta; acetato com sobra lateral floor(min(8; m - 3)) e 3 mm em cima/embaixo;
m = max(8; 0,18 x largura); redondo centrado em A/2; area_logo = maior faixa fora da janela, < 20 mm -> logo na tampa; passo do acetato = passo 2; fibra "na horizontal".
Ideias: arcos verdadeiros no SVG, sangria 3 mm para dentro da janela, janela movel no site, visor na tampa.
Detalhes: revisoes/E0034_caixa_pentagonal_revisao.md.
