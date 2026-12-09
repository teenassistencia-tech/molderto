# E0102 Caixa arquivo morto (tampa articulada, sem cola) – revisão da banca

Rodada 09/12/2026 02h17 (noite 08–09/12). Categoria: Papelão ondulado. Status: **APROVADO** (vinco, corte, arte e investigador APROVO na volta 2).

## Estrutura
- Construção da FEFCO 0427 em pé (`molderto_ondulado.caixa_parede_dupla`), papelão onda B (t = 3 mm). C×L×A internos.
- Frente e 2 lombadas de parede dupla rolada, com linguetas nas fendas do fundo. As orelhas da frente e do verso ficam presas entre as camadas das lombadas.
- Tampa presa no Verso. As 3 dobras de 180° têm **vinco duplo** (borda TDE/TDD/TDF de d = t + 0,5, só cor).
  - Faixa lateral de 11,5 mm: a aba fica 1 mm antes da lombada interna.
  - Faixa da lingueta de 8,5 mm: a lingueta fica 1 mm antes da frente interna.
  - Aba lateral de 45 mm e lingueta de 55 mm (curtas, porque a caixa é alta).
- Verso = H + 2t + 0,5: a tampa fica nivelada (3D: tampa em z constante, faixas sobre o topo das paredes + t).
- Variações:
  - `furo=redondo|oval|nao`: redondo Ø30; oval DEITADO 60×30. A camada interna é 1 mm maior, e as orelhas têm entalhe.
  - `dedo=sim|nao`: recorte na frente para abrir a tampa.
- Lombada com `area_etiqueta` (polígono no JSON): começa 15 mm acima do pé e vai até 10 mm abaixo do furo, com largura L − 20.
- Face principal: Frente.
- Limites: C 200–450, L 90–200, A 150–330, C ≥ 1,5 L, A ≥ L. O furo exige que a parte abaixo dele tenha pelo menos 40 mm.
- Aviso automático quando a faca plana passa de 1550 mm (o G tem 1605×1326).

## Volta 1
- **VINCO REPROVO:**
  - As dobras de 180° tinham vinco simples em onda B.
  - O erro de montagem era 3,0 mm.
  - Faltava folga nas fendas para a camada interna.
  - As linguetas tinham 4,5 mm.
- **CORTE REPROVO:**
  - 16 V de 45° na ponta dos vincos do lado direito: SD, TSD, TSF, as 4 orelhas e o topo do Verso. Vêm do `_strip` da biblioteca, que é assimétrico.
  - Recomendações: refugo de 8 mm nas orelhas, canto de 90° entre Frente e Fundo, folha do G.
- **ARTE APROVO** com ajustes: área de etiqueta como polígono, nota do Verso, oval deitado.
- **INVESTIGADOR APROVO:** é tipo comum (o Pacdora tem archive box e document box). As medidas BR de A4 e ofício estão certas.

## Aplicado
1. Vinco duplo nas 3 dobras de 180° da tampa e recálculo das faixas (wS = 3t + 1 + t/2; wL = 2t + 1 + t/2).
2. Todas as faixas e orelhas com a ponta "lado E": chanfro para dentro e corte de alívio de 1,5 mm sobre a linha do vinco (`_strip_alivio`, local na E0102). Topo do Verso reto, com alívio de 1t na dobradiça.
   - Varredura de cantos de corte < 60° a ≤ 2,5 mm de ponta de vinco: 0 casos (P, M, G e extremos).
3. Orelhas a partir de 8 mm (refugo de 8 mm).
4. Fendas com +1 mm para dentro do fundo.
5. Oval deitado e entalhe acompanhando. Teste próprio "furo de dedo livre nas 2 lombadas" = 0 camadas tapando. Se o entalhe é retirado, o teste acusa 4, o que mostra que ele funciona.
6. `area_etiqueta`, nota do Verso e `params.etiqueta_lombada_mm`.
7. `params.avisos` para faca > 1550 mm.

## Volta 2
4/4 APROVO.

**Ajuste do vinco** (aplicado sem nova banca, porque é só uma medida): Verso mais alto para a tampa ficar nivelada sobre as faixas. Para isso a cobertura das faces laterais é exigida até o topo das paredes + t. O vão da quina da tampa é o mesmo de toda FEFCO 0427. A borda da tampa tem cover + t.

**Não aplicado, com justificativa aceita pela banca:**
- Linguetas de 4,5 mm (t + 1,5): é a regra da biblioteca. Com 6 mm a lingueta passaria do fundo e a caixa mancaria.
- Tolerância do teste: o modelo 3D é de espessura zero (tol t + 0,5, igual para todas as estruturas). O erro agora é 1,5 = t/2.
- Canto de 90° entre Frente e Fundo: fica como pendência da biblioteca.

## Teste automático
9/9 exemplos OK (P, M e G × redondo/oval/nao), com erro de montagem de 1,5 mm. Os 25 modelos (MD-2963…MD-2987) também passaram, além dos extremos 200×90×150 e 450×200×330.

## Biblioteca
`molderto.py`, mudança aditiva: `area_etiqueta` do art é transladada e exportada no JSON. Regressão byte a byte: SVG e JSON de E0008, E0010, E0097 e E0101 iguais (24/24).

## Pendências e fila
- **Biblioteca:** o `_strip` de `molderto_ondulado` tem a ponta "lado D" com V de 45° (E0008, E0009, E0010 e E0097 aprovadas usam). Trocar pela forma de alívio, com regressão e banca; vale o mesmo para o chanfro do topo do Verso e para as orelhas (v0 = 6 → 8).
- **Site:** mostrar `area_etiqueta` como guia no editor e no 3D. Os painéis novos TDE/TDD/TDF são só cor.
- **Variações** (investigador): banker box com tampa separada e alças; alça no topo da lombada; porta-revista.
