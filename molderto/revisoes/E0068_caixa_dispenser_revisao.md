# E0068 Caixa dispenser com abertura destacável – banca 28/11/2026 17h17

Estrutura: caixa DEITADA, tubo ao longo de C (Fundo | Lateral da frente | Topo | Lateral de trás + aba de cola), pontas ECMA A40 (colado, base E0017) ou A20 (encaixado, base E0002); abertura destacável em picote 3/1 (pontas 1,5) oval ou retangular com meia-lua de polegar. JSON para_cima_3d = [0,0,-1].
Teste automático: OK em todos os exemplos (erro de montagem 0,8 colado / 0,4 encaixado; tol 0,9).

## Rodada 1
- VINCO: REPROVO – (1) instrução de fibra contraditória; (2) meia-lua perto do vinco da ponta (160 retangular encaixado: 3,6 mm da ponta da lingueta). Opcional: ponte 1,2 no oval C >= 230.
- CORTE: APROVO com ajustes – ponta do oval com raio 4–7 mm (rasgo escapa) → superelipse; retangular: arco da meia-lua chega a 90° no picote → descer centro 2–3 mm; meia-lua >= lingueta + 8 do vinco no encaixado.
- ARTE: APROVO (faces, para_cima, sangria 3/segurança 3, proibidas, principal = Lateral da frente, picote não é furo, PDF com camada Arte). Sugestões para o site: picote desenhado no 3D; aviso "esta parte sai no uso".
- INVESTIGADOR: pacdora.com abriu (tissue-box-template, custom-tissue-box, diy-tissue-box, tea-box-dieline). Estrutura comum, uso livre. Nosso MELHOR na abertura (eles não mostram picote/meia-lua/formato), igual no fecho (eles têm mais tipos de fecho). FALTA: cúbica em pé, fecho com trava/crash-lock, abertura na FRENTE para sachês, fenda com filme, capa de caixa de lenço.

## Correções aplicadas
1. Fibra: horizontal da faca, PERPENDICULAR aos vincos do corpo.
2. Abertura encurta sozinha para a meia-lua ficar >= 15 mm (colado) / >= lingueta + 8 mm (encaixado) do vinco da ponta; checagem no JSON; abertura mínima 50 mm (erro explicado).
3. Oval = superelipse expoente 2,5 (raio mínimo 6,9 / 8,0 / 10,2 mm nos P/M/G).
4. Retangular: centro da meia-lua 2,5 mm para dentro (arco ~148°, rasgo vira ~74°).
5. Variação NOVA local=topo|frente (abertura na Lateral da frente; face principal passa a ser o Topo inteiro).
6. (r2, vinco) local=frente com A >= 100: faixas >= 20 mm em volta da abertura; nota de transporte dentro de caixa de ondulado.

## Rodada 2
- VINCO: APROVO (correções resolvidas; ressalva local=frente aplicada no item 6).
- CORTE: APROVO (picote 2,97–3,02 / 1,0; folgas da meia-lua 29–46 mm; frente OK). Ponte 1,2: só opcional.
- ARTE: APROVO (inclusive local=frente). Sugestão site: avisar que as faixas da LE em volta da abertura são estreitas (~15 mm).
- INVESTIGADOR: IGUAL/MELHOR; nada essencial faltando nesta estrutura.

## Resultado: APROVADO (4/4). 26 modelos MD-1534 a MD-1559 (inclui cúbica = modelo C = L).
Ideias anotadas: caixa de lenço com fundo automático/crash-lock; fenda com filme (variação); capa de caixa de lenço; ponte 1,2 opcional no oval C >= 230.
