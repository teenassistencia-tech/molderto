# E0074 Luva para copo (cup sleeve) – banca 29/11/2026 03h17
Estrutura nova (Alimentos, pop 4). Faixa de tronco de cone; fecho=cola (padrão) | fendas (só cartão t < 0,6).
Teste automático: OK (P 62x76x50, M 68x84x60, G 74x92x66, M fendas); montagem curva confere 38–53 pontos em cada arco, sobreposição coincidente, cola 100% sob a sobreposição.

## Rodada 1
- VINCO: APROVO c/ ressalvas – hot-melt EVA amolece no copo quente; t fixo 0,4 come a folga no micro-ondulado; onda paralela à geratriz; "guardar achatada" esmaga a onda; legenda mostra Vinco/Cola na variação fendas.
- CORTE: REPROVO – cola a 1,2 mm do canto R3; fenda largura zero não serve no micro-ondulado; aproveitamento ruim (girar com bissetriz vertical, informar peças/folha).
- ARTE: REPROVO – logo centrada em setor/2 (não oposta à emenda, ~13 mm); área segura 1,5 mm da emenda; faltam dados 3D (bbox do disco, centro/ângulos/mapa).
- INVESTIGADOR (pacdora.com/tools/custom-coffee-sleeve, dielines/sleeve-dielines etc.): IGUAL/MELHOR ao público deles; estrutura comum. Falta: preset curta/longa; trava quebra-cabeça; vinco de achatar; recorte de dedo/textura.

## Correções aplicadas
- Montagem: cola PVA/dispersão ou hot-melt >= 100 °C (contato indireto com alimento); estocar achatando sem prensar (cartão) ou empilhada aberta (micro-ondulado). Material: gerar com o t do material; fibra/onda ao longo da geratriz.
- Sobreposição 14 mm; cola recuada 2,5 mm das bordas e 3,5 mm da ponta (útil 9,5 mm).
- fecho=fendas só com t < 0,6 (erro explicado).
- Faca girada (bissetriz vertical); parametros.aproveitamento_folha (P 3/A4 6/A3; M 2/A4 5/A3; G 3/A3 5/SRA3).
- Arte: face com 'poligono' = faixa visível; área segura 3 mm dos 2 lados da emenda; logo no meio da faixa visível; bbox montada = copo; parametros.geometria_3d (centro_arcos, giro, theta início/emenda/fim, r1/r2, R1/R2, mapa psi/z).
- Teste curvo reforçado (centro dos arcos recalculado depois da diagramação; exige >= 20 pontos por arco). OBS: o teste da E0047 tem a mesma fraqueza (usa hypot(x,y) depois do layout) – ver ideia.

## Rodada 2
VINCO APROVO; CORTE APROVO; ARTE APROVO; INVESTIGADOR IGUAL/MELHOR (aceita curta/longa como modelos, resto como ideias). → APROVADO 4/4.

## Ideias (não aplicadas)
- Trava tipo quebra-cabeça (3ª opção de fecho sem cola); vinco de achatar; recorte de dedo / textura térmica.
- Biblioteca: legenda condicional (sem "Vinco"/"Cola" quando não há); E0047: reforçar o teste curvo (centro após layout).
- Arte: na variação fendas, área segura simétrica em volta das fendas.
