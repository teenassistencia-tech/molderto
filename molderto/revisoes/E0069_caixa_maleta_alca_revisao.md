# E0069 – Caixa maleta com alça (topo reto) – banca 28/11/2026 18h17
Base: E0038 (gable com alça, aprovada) com topo reto: meias-tampas (L+t)/2 − t/2 + alças costas com costas, lingueta do Verso em fenda da Frente; abas de pó nas laterais sob as meias-tampas. Variações: fundo=encaixado|automatico; visor=nao|retangular.
Teste automático: OK nos 12 exemplos + extremos 60x30x40 e 300x140x250 (erro de montagem 0,40 mm, tol 0,90).

## Rodada 1
- VINCO: APROVO. Ideias: furo mais alto; aviso de carga; alça = vinco reverso; ombros na lingueta; paredes longas do 220 (testar amostra); ficha de vinco 2 pt.
- CORTE: REPROVO – (1) ponte acima da fenda = Tt − 6,5 → 4 mm no 90; (2) lingueta entrava só ~4,7 mm. Ideias: furo 22–25; fenda reta 1,5–2 (aço); alívio R1 na raiz da lingueta; nesting em pares.
- ARTE: REPROVO – (1) lingueta TR visível no 3D sem arte; (2) com visor, area_logo = quadradinho em canto variável. Ideias: 2ª área de logo (acima do visor / TEF), rótulo LOGO AQUI ancorado, fenda em area_segura_furos.
- INVESTIGADOR (pacdora.com/tools/handle-box-template, /tools/box-with-handle-template, /dielines): IGUAL/MELHOR; Pacdora não tem maleta de topo reto com essa trava; visor é diferencial; estrutura comum de mercado. Falta (ideia): sem cola, fundo 1-2-3, kraft/micro-ondulado.

## Correções aplicadas
a) fenda com ponte FIXA 6 mm até o topo da alça da Frente (assert >= 5); Tt = min(18; 6 + 1,5 + 2t + 1 + 8) = 17,3 → entrada ~9,5 mm.
b) furo da alça hh = min(25; espaço) (19 no 90; 25 no 150/220), pontes 5/8 mantidas.
c) alças com VINCO REVERSO + montagem "pré-dobrar as alças para trás".
d) TR em visivel_so_cor (cor_de ALV).
e) com visor: area_logo = faixa inteira abaixo do visor (84x15 a 214x42 mm).
f) aviso de carga na montagem (encaixado ~0,5 kg; automático ~1 kg).

## Rodada 2
- VINCO: APROVO (conferiu reverso, ponte 6,0, Tt 17,3, furos alinhados). Ideia: no 90 a ponta da lingueta passa ~1 mm no vão do furo (inofensivo) → ponte furo-fenda 7 quando o furo é limitado pelo espaço.
- CORTE: APROVO (mediu: ponte 6,0; entrada ~9,5; furo 56x19 / 90x25 / 90x25; furos alinhados 0,00).
- ARTE: APROVO (TR so cor; faixa de logo igual em todas as variações; reverso não muda lado impresso).
- INVESTIGADOR: IGUAL/MELHOR; fundo 1-2-3 = melhor próxima variação.

## Resultado: APROVADO (4/4). 24 modelos MD-1560 a MD-1583.
Ideias anotadas: fundo 1-2-3; ombros na lingueta; alívio R1 na raiz da lingueta; fenda reta p/ aço; 2ª área de logo; ponta da lingueta x furo no 90; versão sem cola; micro-ondulado; nesting.

## Variação fundo=123 (mesma rodada, pedido do investigador)
Geometria da E0004 (aprovada); única mudança: profundidade da aba lateral (Fundo 2) limitada a 0,55·(L) − 1,5 porque a maleta tem C >> L (Fundo 2 quase triangular). Hh = A + 4t. Teste OK (erro 0,80 = camada interna a 2t, igual E0004).
- VINCO: APROVO (níveis 2t/t/0, sobreposição F1×F3 ~20 mm, carga coerente). Ideia: ≤ 0,5 kg para C ≥ 200.
- CORTE: APROVO (V 35° F1×F2, folga F2–boca 4/14/22 mm, orelhas 3/4,5 mm propositais). Ideia aplicada: R1 no bico do Fundo 2 → rodada 2 APROVO.
- ARTE: APROVO (fundo só cor, faixa de logo com visor 84x15 a 214x42). Ideia aplicada: cor_de nas abas do fundo (também no automático).
- INVESTIGADOR: IGUAL/MELHOR, estrutura comum (ECMA/BECF).
Aplicado também: aviso de carga 0,5 kg para C ≥ 200 no fundo 1-2-3.
## Resultado variação: APROVADA (4/4). +6 modelos MD-1584 a MD-1589. TOTAL E0069: 30 modelos.
