# E0090 Copo / pote de papel cônico com fundo e tampa – banca 02/12/2026 03h17
Estrutura nova (Alimentos). Corpo = coroa circular com emenda colada 12 mm; fundo = disco poligonal com dentes colados por dentro (recuado, batente na mesa); tampa=sim|nao (disco com dentes por fora da boca + aro 10 mm). Uso: secos/embalados; sorvete só com cartão PE; não é copo de líquido.
Teste automático: OK (P 55x72x55, M 62x88x100, G 78x98x70, M sem tampa) + 26 modelos.

## Rodada 1
- VINCO: REPROVO – disco maior que a boca de baixo (não entra por baixo); emenda não descontada (folga 0,2); dentes do fundo dobram p/ lado impresso (vinco reverso); tampa sem atrito (folga 0,4–0,8 + cone); montagem do aro contraditória; ponta do dente pequena.
- CORTE: REPROVO c/ ressalvas – pernas de 0,6 mm no vértice (faca de aço não faz); ponta ≥ 3,5 + R0,5; margem do aproveitamento ≠ legenda.
- ARTE: REPROVO – aro com área segura invertida e ponta de início sem marcação; cola da tampa com tinta; sem_arte dos dentes = disco cheio; sem_arte do corpo gigantes; mapa 3D ambíguo / sem direção de psi; área de logo 0,1 fora.
- INVESTIGADOR (pacdora.com/dielines/cup-container-dielines, /tools/custom-paper-cups, /tools/custom-ice-cream-cup): IGUAL na estrutura, MELHOR na engenharia, PIOR em presets/DXF/3D (do site). Estrutura comum de mercado (uso livre).

## Correções
- Fundo entra pela BOCA; dente chega a z = 0 (batente na mesa); vértice a 0,5 mm da parede (emenda); vinco REVERSO; gerador escolhe recuo (8 → 4 mm) e nº de dentes (ponta ≥ 3,5, flecha ≤ 0,35); afinamento 180/N + α + 2°; combinação impossível = erro explicado.
- Dentes: base no lado inteiro (corte reto até o vértice), vinco recuado 0,6 de cada vértice, quinas R0,5. Tampa: V entre dentes ≥ 30° (r2), folga 0,15 na boca (−0,25 na emenda), fecho leve não estanque; aro montado com o pote em pé + papel entre.
- Arte: aro poligono = parte visível, ponta de início "proibido"; cola dos dentes da tampa "proibido"; sem_arte por dente; sem_arte do corpo recortados; mapa "u = Rot(−giro)·((x,y) − centro)" + psi_mundo (x = r sin psi, y = r cos psi; horário visto de cima); orientações do fundo (−X), tampa (+X), aro (anti-horário). Logo 0,1 mm para dentro.
- Aproveitamento com margem 8 (igual à legenda).

## Rodada 2
VINCO APROVO; CORTE APROVO (sugeriu V da tampa ≥ 30° → aplicado); ARTE APROVO; INVESTIGADOR IGUAL/MELHOR. → APROVADO 4/4.

## Ideias (não aplicadas)
- Tampa com dentes a 90° + α e aro em arco (atrito em toda a altura); fundo industrial com saia (máquina) e borda enrolada; alça; kit com luva E0074; bowl largo (L > 1,7 C).
- PNG de conferência: rótulos "VINCO REVERSO" amontoados (biblioteca: um rótulo por peça); destacar a ponta de início do aro no PNG.
- Página dos modelos de sorvete: avisar "cartão com PE".
