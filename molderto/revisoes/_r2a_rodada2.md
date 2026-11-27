# Lote r2a – Rodada 2 (conversa). Pareceres da rodada 1 (resumo) e correções aplicadas.
## Pareceres da rodada 1
- VINCO: E0008 REPROVO (Ty longa: lingueta não passa por trás da frente dupla; abas laterais da tampa vincadas na borda batem no topo da lateral rolada de 4,5 mm);
  melhorias: orelha com vinco 1t para dentro e base 1,5 acima do fundo; vinco duplo na rolagem (3,5 lateral / 2,0 frente); fendas a 0,5–1 mm do vinco → atravessar o vinco;
  Bx += 2t pelas abas da tampa; seta de direção da onda. E0009 APROVO (mesmas melhorias). E0010 REPROVO (mesmos 2 bloqueios; onda B a partir de 300; sangria da lateral não pode chegar na face interna).
- CORTE: E0008/E0009/E0010 REPROVO – fendas a 0,5 mm (frente) e 1,0 mm (laterais) do vinco: fenda deve atravessar o vinco (−1,0 a +4/5) com vinco interrompido;
  melhorias: vinco duplo na tampa (abas laterais 5,0; lingueta 3,0); vinco PFI atravessando o recorte de dedo → interromper; cantos internos vivos onde o vinco termina (raio/chanfro 1,5);
  lingueta de trava 3 → 4,5 mm; raio de fenda 1,0.
- ARTE: E0008/E0009/E0010 REPROVO – area_segura não descontava recorte de dedo, furos de respiro e fendas (fendas nem estavam em sem_arte); precisa buracos internos no JSON/SVG.
  Para cima de todas as faces conferido e certo. Melhorias: sangria 2 mm além da dobra rolada (ou faixa contínua); pizza: recuar tinta 1 mm antes da dobra rolada.
- INVESTIGADOR: E0008 IGUAL (estrutura) / MELHOR (documentação); falta: travas na lingueta da tampa, variação sem abas laterais (0426), rasga-fácil, janela, DXF, medidas Correios.
  E0009 IGUAL; falta: furo de alça, frente rebaixada/expositor, tampa/luva, divisórias. E0010 MELHOR em resistência; falta: sextavada/octogonal, fatia, janela, versão econômica parede simples, respiro na tampa, presets por diâmetro.
  Todas = estrutura comum de mercado (pode fazer igual).

## Correções aplicadas (código: molderto_ondulado.py e molderto.py; exemplos refeitos, teste automático OK em 10 arquivos)
1. Fendas ATRAVESSAM o vinco do fundo: frente de −1,0 a (wF + t/2 + 1,0) = 3,75; laterais de −1,0 a (wE + t/2 + 1,0) = 5,25; raio 1,0. Vinco interrompido 0,5 mm antes de qualquer corte fechado
   (fendas, recorte de dedo, furos) – vale para toda a biblioteca (JSON ganhou 'vincos_tracado').
2. Rolagem com VINCO DUPLO: parede externa | faixa do topo (lateral wE = 2t+0,5 = 3,5; frente wF = t+0,5 = 2,0) | parede interna (Hi medida do 2º vinco). Respiro interno realinhado.
3. Tampa: frente com faixa wL = 2,5t+0,5 = 4,25 que dobra 180° por baixo da tampa e lingueta descendo por trás da frente dupla (plano y = 3,5); laterais com faixa wS = 3t+folga+t/2+0,5
   (5,75 no correio) dobrando 180° por baixo da tampa e aba descendo por dentro da lateral interna. (Escolhemos o vinco duplo do Corte em vez de encurtar a tampa/recortar a borda: a tampa continua cobrindo o topo inteiro.)
4. Bx += 2t quando há tampa (abas laterais por dentro).
5. Orelhas: vinco 1t para dentro (Frente/Verso com largura Bx − 2t, entre as laterais externas); base da orelha a 3,0 mm do fundo (2,0 deixaria canal de refugo estreito);
   pontas junto ao vinco chanfradas 1,5 × 45° (canto interno a 135°). Faixas também com pontas chanfradas.
6. Arte: area_segura = painel −3 mm, menos (áreas proibidas + 3 mm); buracos internos exportados ('area_segura_furos') e desenhados no PDF/SVG. Fendas entram em sem_arte (proibido).
   Faixas do topo das paredes roladas = 'visivel_so_cor'. Pizza: faces internas proibidas (alimento).
7. Pizza: t automático – onda E (1,5) abaixo de 300 mm, onda B (3,0) a partir de 300.
8. Lingueta de trava mantida em t + 1,5 = 3,0 mm: a borda livre da parede interna fica 1,25 mm acima do fundo, então a lingueta já atravessa o fundo inteiro (1,5 mm) e sobra 0,25 mm;
   com 4,5 mm sobrariam 1,75 mm por baixo e a caixa mancaria. (Pedido do Corte – responda se aceita.)
9. Bandeja: gerado também 300x200x60_frente-dupla.
Não aplicado nesta volta (fica como ideia/variação futura): travas na lingueta da tampa, variação sem abas (0426), alça, janela, sextavada, presets Correios/diâmetro, seta da onda desenhada (o passo 1 da montagem diz a direção).
