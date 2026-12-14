# E0122 – Caixa de papelão em cruz (peça única, FEFCO 0401) – revisão da banca
Rodada 14/12/2026 00h17 (noite 13–14/12). Gerador estruturas\E0122_papelao_cruz_0401.py (só molderto.py; sem DEPS de outra estrutura).

## Construção
Base C+t+1 x L+t+1; Frente/Costas sobem e viram abas externas; Laterais (recuadas t de cada lado, entram entre Frente e Costas, chanfro 45° na quina da base) sobem e viram abas internas. abas=encontro: as 4 abas se encontram no meio (fenda g = max(2; t)), fecha com 1 fita. abas=sobrepostas: tampa das Costas cobre o topo (ver também E0072, book wrap). Sem cola. t 1,5 a 7; folha <= 2050 x 1600.

## Rodada 1
- VINCO: REPROVO – altura útil A − t/2 (Lateral A + t/2). Pediu He = A + t + 1, Hf = He + t, Hb (sobreposta) = He + 2t.
- CORTE: REPROVO – cantos do chanfro sem raio; vinco F/V terminando na quina; perna do chanfro = t; aproveitamento declarado 70–75% (real 53–64%).
- ARTE: REPROVO – faltavam evitar_texto da fita (Laterais no encontro; borda da tampa e topo da Frente na sobreposta); notas/montagem da sobreposta copiadas da encontro.
- INVESTIGADOR: APROVO – FEFCO 0401 pública (abas internas e externas se encontram no centro), tipo comum de uso livre; Pacdora /tools/fefco-0401 só C×L×A + mockup; nosso melhor. Falta DXF, abas de pó (0415/0416), rasgo de abertura; sobreposta perto da E0072.

## Aplicado
He = A + t + 1, Hf = He + t, Hb = He + 2t; R2 (R3 t>=4) nos cantos de 135° do chanfro; vinco F/V recuado 1 mm; perna do chanfro mantida = t (é o recuo da Lateral; aceito por vinco e corte); ficha 55–65%; faixas evitar_texto da fita; notas e montagem corrigidas; aviso na face principal (fita cruza o topo; Frente como logo alternativa).

## Rodada 2
- VINCO: APROVO. ARTE: APROVO. INVESTIGADOR: APROVO (pede "ver também E0072" na ficha publicada).
- CORTE: REPROVO – 4 cantos côncavos de 135° (borda da Frente/Costas x chanfro) em R0. Aplicado arco R1,5 (R2 t>=4) preenchendo o vão, tangente a 0,62 mm da quina; vinco F/V a 1 mm. Fechamento: APROVO.

## Resultado: APROVADA 4/4. Teste automático OK (200x150x60, 300x220x100, 400x300x160 t4, 160x110x30 t1,5, 250x180x80 sobrepostas); montagem 3D erro 0.
Modelos MD-3536…MD-3560 (25, todos testados, sem medida+variação repetidas).

## Fila
DXF; abas de pó (FEFCO 0415/0416); fita de rasgo / recorte de dedo; aba de ponta curta para produto fino; teste automático deveria acusar canto côncavo sem raio (biblioteca).
