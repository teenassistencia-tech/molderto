# E0038 – Caixa com alça (gable / casinha) – revisão 27/11/2026 (rodada 20h48)
## Volta 1
- VINCO: REPROVO – ponte furo↔fenda 1,97 mm e furo↔vinco 4,28 mm no 80x50x80 (rasga). Melhorias: topo da alça da Frente 1 mm abaixo; fenda a Tt − 5; fundo automático padrão em caixas grandes.
- CORTE: REPROVO – mesma ponte; fenda fechada de 1,5 mm R0,75 não sai em faca de aço (3 mm R1,5). Melhorias: V de 12° FV × abinha; lasca 22° T2 × aba de pó; R1 na base da lingueta; aviso de plotter 12".
- ARTE: APROVO – melhoria: sombra da lingueta dobrada sobre a alça da Frente fora da área segura; lingueta só cor.
- INVESTIGADOR: IGUAL – faltam janela, fundo 1-2-3, preset cupcake; melhor: alça reforçada (dobra dupla), aba de conforto, trava de gancho.
## Correções
- Hc = máx(42; mín(60; 0,3C+12)); furo com altura calculada: ponte ≥ 5 mm até a fenda e ≥ 8 mm até o vinco (assert no gerador).
- Fenda 3 mm R1,5 a Tt − 5 abaixo do topo da alça da Frente; topo da alça da Frente 1 mm abaixo (volta da lingueta em 2 camadas).
- Sombra da lingueta = evitar_texto na alça da Frente; fundo automático: aba grande recua 2 mm do lado da abinha.
## Volta 2
- VINCO APROVO (pontes 8,5/5,5 – 10,75/7,75 – 15,75/12,75 mm; lingueta entra ≥ 5,5 mm). CORTE APROVO (fenda 3,0 R1,5; canal do fundo automático sumiu). ARTE APROVO. INVESTIGADOR: IGUAL, mais confiável no plotter.
## Decisão: APROVADO. Ideias: 4 → 5 mm entre fenda e topo no 80x50x80, lasca 22° na aba de pó, R1 na base da lingueta, lingueta em visivel_so_cor, fundo automático padrão em C ≥ 120, janela, fundo 1-2-3, alça reforçada, aba de conforto, preset cupcake com berço.

# Variação fundo=123 (fundo 1-2-3 / snap lock, sem cola) – revisão 29/11/2026 (rodada 13h17)
Origem: fila do investigador ("gable com trava de fundo"). Desenho do fundo = cópia do aprovado da E0004 (F1 com boca no Verso, F2 nas laterais, F3 com língua e orelhas na Frente); bases V 2t / laterais t / Frente 0; Hh = A + 4t; aba 2 limitada a 0,55(L+t) − 3 em caixa larga e rasa; só até C 200. Teste automático OK (erro 0,80 mm, tol 0,90; igual E0004). Encaixado/automático: JSON idêntico ao anterior (regressão).
## Volta 1
- VINCO: APROVO – dobras escalonadas coerentes (F1 por dentro, F3 por fora), descontos conferidos. Ressalva: carregada pela alça o tranco ~2x → limitar a 0,7 kg (350 g) e 0,5 kg (C > 150 ou 300 g). Opcional orelha 5,5 no G.
- CORTE: APROVO – obs: V de 35° (~1,3 x 3 mm) entre F1 e F2 na quina Verso/LE; ponta da língua 3 mm mais larga que a boca com C >= 120 → chanfro ch = orelha + 1.
- ARTE: APROVO – F1/F2/F3 só cor; furos e fenda da alça como furo; cosméticos de biblioteca (area_segura_furos sempre separada; rótulo LOGO sobre FRENTE no PNG); sugerir que a face vista por baixo é a F3.
- INVESTIGADOR: IGUAL/MELHOR – páginas públicas do Pacdora listam gable com "3-lock bottom" / "reverse three-button bottom". Faltam (ideias): gable com janela, mini cupcake gable (baixa e larga), reverse 1-2-3, gable grande de presente, alça de display dobrável. Tudo estrutura comum.
## Volta 2 (acordo)
- Todos CONCORDAM: texto de carga 0,7/0,5 kg; F2 com 1 mm reto no início; ch = orelha + 1 (ponta = boca − 2 mm); orelha fica 4,5. VINCO: k3 = max(8; 0,2L; ch + 3) (ombro reto >= 3 mm). CORTE: assert 1,8 + cm < um − 2 e check k3 − ch >= 3. ARTE: so_cor_info da F3 (vista por baixo, cor da Frente); cosméticos ficam para a rodada da biblioteca.
- Ajuste na aplicação: o ponto (1,0) ficava sobre o vinco (polígono inválido) → F2 começa em (1,0; 0) e o vinco do F2 começa 1 mm depois da quina (1 mm de corte reto na quina = alívio). Teste OK em 6 tamanhos.
## Volta final
- CORTE: APROVO (sem ângulo < 80° no fundo). VINCO: APROVO (o 1 mm sai como corte, conferido pelo corte no JSON).
- RESULTADO: APROVADA (vinco, corte, arte APROVO; investigador IGUAL/MELHOR). 12 modelos MD-1943 a MD-1954.


## 29/11/2026 14h17 – VARIAÇÃO visor=nao|retangular|redondo (janela na Frente, acetato por dentro)
Teste automático: OK em 18 combinações (visor × fundo × P/M/G) + 14 modelos; visor=nao idêntico à faca aprovada.
Rodada 1:
- VINCO: REPROVO – acetato (janela + 8 mm) ficava a 2 mm do vinco do telhado (mt = 10 no P) e das quinas (C < 66): descola/endurece a dobra. Pediu m e mt mínimos 13 mm, checagem do acetato >= 5 mm, "não apoiar no acetato". Resistência para carregar pela alça OK (ponte trabalha ~4 MPa com 1 kg). Lingueta do fundo encaixado fica 16 mm abaixo do acetato: OK.
- CORTE: APROVO – raio 4 mm OK, refugo sai limpo (expulsor na gráfica), não encosta em outro corte; pediu mt >= 12; ordem de corte (internos antes do contorno), arcos reais no SVG, acetato desenhado.
- ARTE: REPROVO – a sangria não entrava na janela (filete branco com variação de registro). Face principal = Frente, area_logo manual abaixo da janela (P 45x21, M 72x33, G 106x48 mm). Pediu também nota de moldura interna sem verniz.
- INVESTIGADOR: IGUAL/MELHOR na janela (Pacdora tem gable-box-with-window e mini-cupcake-gable-with-window; páginas de faca bloqueadas por robots). Estrutura comum de mercado. FALTA (ideias): mini cupcake gable, casinha com telhado de verdade, gable alta com travas laterais, gable sem cola, reverse 1-2-3, janela no telhado/lateral ou 2-3 janelas.
Correções aplicadas: m = max(13; 0,15 w); mt = max(13; 0,12 Hh); checagem 'acetato a >= 5 mm dos vincos'; no_art do visor com sangria_entra (tinta entra 3 mm no refugo); montagem: moldura de 8 mm por dentro sem verniz/laminação, não apoiar no acetato, tamanho do acetato (redondo: quadrado de diâmetro + 16).
Rodada 2: VINCO APROVO (acetato a 5,0–10,1 mm dos vincos); CORTE APROVO; ARTE APROVO (furo da sangria 3 mm para dentro da janela).
Resultado: APROVADO 3/3. Mínimo prático ~A 65 (janela >= 24 x 18; senão erro claro).
Para a rodada da BIBLIOTECA (todas as facas): cortes internos antes do contorno no SVG/plotter; arcos reais no SVG/DXF; camada informativa do acetato + anel de cola; contorno da area_logo e rótulo fora do visor no PNG; aviso de logo pequena (< 15 mm).
