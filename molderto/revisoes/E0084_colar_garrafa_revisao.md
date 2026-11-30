# E0084 Colar de garrafa (bottle neck hanger) – banca 29/11/2026 20h17

Parâmetros: C largura, L diâmetro do furo (gargalo, 16–45), A altura; cartão 300–350 g.
Variações: furo=estrela|liso; formato=retangular|arco; face=simples|dobrado.
Tamanhos de exemplo: 50x26x100, 60x30x130, 80x36x170 (todas as combinações principais; teste automático OK).

## Rodada 1
- VINCO: REPROVO – com 6 fendas uma apontava reto para cima (ponte) e outra para baixo; vinco duplo 2t (0,8 mm) inviável no fio 2 pt (usar vinco simples, canal = fio + 1,5t); folheto abre sozinho (ponto de cola/fita); fibra/rachadura (avisar sem chapado no vinco); fendas de 3,75 mm (< 4); assert morto.
- CORTE: REPROVO – mesma fenda vertical (offset 0 com 6 fendas); fenda < 4 mm (ponte >= fenda + 8,5; arco 64 segmentos; assert fenda >= 4); texto do furo liso (L = tampa + 1). Resto OK: R3, meia-lua tangente, tampas comuns passam (rolha Ø31 → L30; coroa Ø29 → L26; azeite Ø31,5 → L28–30), plotter e faca ok, 6 peças 60x130 por A4.
- ARTE: REPROVO – área do furo "proibido" contra "cor pode passar" (→ evitar_texto); sangrias F/V na lombada sem vizinhas_por_vinco; nota da ponte só cor.
- INVESTIGADOR: pacdora.com sem colar de garrafa público (busca bloqueia robôs; página de tags só genérica). Frente ao mercado (Newprint, UPrinting, Vistaprint…): IGUAL/MELHOR (estrela e folheto são extras). Estrutura comum. Falta (ideias): fenda lateral "slit to hole", furo oval/fechadura, furo para cordão, outros contornos, folheto sanfona.

## Correções aplicadas
1. 6 fendas a 0°/60°/… (nenhuma vertical); 8 fendas a 22,5°/67,5°/….
2. Estrela: ponte = max(12; 0,3L; fenda + 8,5), lados = max(10; 0,25L; fenda + 8); arco 64 segmentos; assert fenda >= 4 e ponta >= 8 mm da borda (erro claro "use furo=liso").
3. Vinco sempre simples 180° (sem Lombada); ficha: fio 2 pt, canal fio + 1,5t; montagem: pré-quebrar, 1 ponto de cola ou fita dupla face no folheto, evitar chapado escuro no vinco ou laminar.
4. Arte: furo + fendas evitar_texto; F e V vizinhas_por_vinco (arte contínua pela dobra); nota da ponte.
5. Texto do furo liso: L = Ø da tampa/rolha + 1 mm.

## Rodada 2
- VINCO: APROVO (pendências não bloqueantes: teste próprio da ponte até a ponta das fendas; limpar código morto do vinco duplo).
- CORTE: APROVO.
- ARTE: APROVO (sangria cruzando 3 mm na dobra ok para fundo contínuo).
- INVESTIGADOR: IGUAL/MELHOR; nenhuma falta obrigatória (padrão do mercado = furo liso ~32 mm, já temos).

Resultado: APROVADO. 24 modelos MD-2059 a MD-2082.
Ideias futuras: furo=fenda_lateral (slit to hole), furo oval/fechadura, furo para cordão, folheto sanfona, topo chanfrado.
Biblioteca: legenda mostra "Cola" mesmo sem cola na peça.

## 29/11/2026 21h17 – VARIAÇÃO furo=fenda_lateral (slit to hole) – APROVADA (2 voltas)
Furo liso Ø L (= gargalo + 1) + fenda reta do furo até a borda direita a 30° acima da horizontal (corte aberto); encaixa de lado em gargalo com tampa larga/bomba/válvula.
- Volta 1: VINCO APROVO c/ ajustes (sobrepasso 0,5 mm na borda; ponta de 60° no retangular; 350 g trinca a ponte ao torcer → até 300 g, 350 só arco; texto "torcer levemente"). CORTE APROVO (sobrepasso 0,5; R1 opcional). ARTE APROVO (zona evitar_texto passava da peça; nota da ponte contraditória; sugestão: linha da fenda na textura 3D). INVESTIGADOR: Pacdora sem neck hanger nas páginas públicas (detalhes bloqueados p/ robô); estrutura comum (UPrinting/Newprint vendem com fenda) – pode fazer igual.
- Aplicado: retangular = fenda em 2 trechos (30° até C−3, depois perpendicular à borda até C+0,5); arco = radial + 0,5; check "sobrepasso 0,3–0,7"; zona recortada pelo contorno; material 250–300 g (350 só arco); montagem "torcer levemente as bordas da fenda (sem dobrar a parte acima do furo)"; nota da ponte = "estreita: só cor/ilustração ou texto pequeno" (todas as variações); ficha: "fenda em 2 peças de fio ou trecho final pelo faquista; na folha ≥ 1 mm livre do lado da fenda".
- Volta 2: VINCO, CORTE, ARTE: APROVO. Investigador: IGUAL/MELHOR (padrão de mercado).
- Ideias: linha da fenda na textura 3D (site); trecho final C−4 se faquista pedir; cupom destacável com picote; furo oval; formatos escudo/gota.
- Modelos: MD-2083 a MD-2091 (9).

## 30/11/2026 00h17 – VARIAÇÃO cupom=nao|sim (cupom destacável) – APROVADA
Pedido da fila do investigador (cupom picotado). Só com face=simples. Cupom embaixo, Hc = max(25, min(40, 0,25 A)).
Rodada 1:
- VINCO: APROVO (picote 4/1 certo para 300–350 g; fibra na altura mantida). Pediu legenda "Picote" e ficha do fio.
- CORTE: REPROVO – sobrepasso de 0,5 mm não existe na faca e rasga no transporte; cantos vivos ao destacar. Solução: entalhe duplo R3 nas laterais (ponta em x=3/C−3), picote de x=3 a C−3 com ponte de 1 mm na ponta de cada entalhe; camada "Picote" própria; arredondamento x0+k(cc+1).
- ARTE: APROVO com ajustes – "tipo":"picote" nos traços, parametros.cupom.linha, ilha do cupom identificada, nota QR 18–20 mm / verso sem impressão.
- INVESTIGADOR: estrutura comum, IGUAL/MELHOR que o mercado (UPrinting só vinco; Pacdora sem neck hanger com cupom público). Ideias: G ~90x190 com cupom 60–90; cupom + folheto; cupom lateral com picote vertical.
Aplicado: tudo acima (biblioteca: camada Picote no PDF/SVG para extra_cuts tipo='picote'; legenda só com o que existe – Vinco/Cola somem quando não há; regressão JSON/SVG idêntica nas outras).
Rodada 2: CORTE APROVO; VINCO APROVO (ficha: traço ~3,8 / ponte 1, passo ~4,8; fio 4x1 comercial centralizado com ponte 1–1,5 nas pontas – aplicado); ARTE APROVO (qr_max_mm descontando 2 mm de margem branca – aplicado: P 19, M 25, G 27); INVESTIGADOR mantém IGUAL/MELHOR, nenhuma ideia obrigatória.
Pendências cosméticas (biblioteca): rótulo "CUPOM" e ilha desenhados no PNG; rótulos sobrepostos (seta x texto) no arco/fenda lateral.
Modelos: MD-2112 a MD-2121 (10).
