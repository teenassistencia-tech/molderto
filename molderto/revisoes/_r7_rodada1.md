# Rodada 7 - pareceres da volta 1 (resumo) e correções aplicadas

## Pareceres
- VINCO: E0031 APROVO (melhorias: fendas de trava; reversa: lingueta do fundo ao lado da emenda com folga ~0,1 mm -> recuar 1,1/1,5 mm;
  V de 15° sem alívio -> aba de pó começar 1,5 mm após o vértice; fibra na legenda). E0032 REPROVO [BLOQUEIA]: tampa termina com largura zero na ponta aguda,
  lingueta e vinco da tampa se encontram num ponto a 0,58 mm do vinco vertical -> lingueta começa ~6 mm atrás da ponta, ponta >= 1,5 mm da face interna.
  (melhorias: reversa idem; aba das costas cobre 26% -> aviso "até ~300 g"). E0033 APROVO (reversa idem; fendas; aba da P2 pequena (167 mm²) -> suprimir < ~400 mm²;
  "pré-dobrar 180° e voltar").
- CORTE: E0031 APROVO (reversa 0,1 mm -> 1,1 mm; cunha 15° -> >= 20°). E0032 REPROVO [BLOQUEIA x2]: (1) raiz da lingueta na ponta, interferência 0,2 mm + canto 49° sem raio
  -> começar a lingueta d = (t/2+0,5)/sen α + 1 do canto; (2) casco convexo apagou o recuo da tampa junto às Costas (canto 68°) -> sem casco em canto < 90°, linha recuada e desde o vinco.
  (folha: 150x120x90 não cabe em SRA3 -> aviso). E0033 APROVO (pontas das abas de 4,2 mm no 70 -> Dmax = min(0,42C; C/2 − 10); reversa; cunha 20°).
- ARTE: E0031/E0032/E0033 APROVO. Melhorias: logo estreita nos tamanhos pequenos (sugerir tampa < 35 mm de largura), dado da emenda no JSON, fatia: 2º para_cima
  na tampa (eixo costas→ponta) e opção "logo na tampa"; octógono: editor com faixa única.
- INVESTIGADOR: E0031 IGUAL, E0032 IGUAL (falta visor e fatia de tampa basculante), E0033 IGUAL. Pacdora tem hexágono/octógono tuck end e 4 tipos de fatia;
  faltam: tampa e fundo poligonais, fecho flor (pétalas), visor, prévia 3D e DXF. Cotas da PNG com 4 casas (52.1925).

## Correções aplicadas (molderto_prisma.py, regenerado e teste automático OK nos 12 exemplos)
1. Tampa: chanfro H1 (casco) só nos cantos >= 90°; em canto agudo a borda segue a linha recuada e desde o vinco (vinco da tampa fica mais curto). [corte 2]
2. Lingueta: em canto da tampa < 80° começa d = (t/2 + 0,5 + 1,5)/sen(ângulo) atrás do canto (≈3,2 mm na fatia 125x100, ponta >= 1,5 mm da face interna). [vinco 1 / corte 1]
3. Reversa: lado da tampa que encosta na parede da emenda recuado e + t = 1,1 mm (lingueta estreita junto, mais 1 mm do afunilamento = ~2,1 mm). [vinco/corte]
4. Cunha tampa x aba de pó vizinha: >= 20° e pé da aba 1,5 mm depois do vértice. [corte/vinco]
5. Aba de pó com menos de 300 mm² é suprimida (P2 no octógono 70 e 100; P4/P6 de 392 mm² ficam). Octógono: Dmax = min(0,42C; C/2 − 10). [vinco/corte]
6. Montagem: fibra na vertical, "pré-dobrar 180° e voltar" (hex/oct), "fundo encaixado: até ~300 g".
Ficaram como ideia (não aplicados): fendas de trava, dado da emenda no JSON, 2º para_cima da fatia, visor, fatia basculante, fecho flor, tampa e fundo poligonais, cotas com 1 casa, DXF.
