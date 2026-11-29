# E0078 Display de mesa triangular (table tent) – banca 29/11/2026 08h17
Tamanhos: 100x50x100, 150x70x150, 210x100x200 (pontas abertas e fechadas). Teste automático OK (erro 0,39 mm abertas / 0,70 mm fechadas, tol 0,90).
## Rodada 1
- VINCO: REPROVO (fechadas) – pontas não travam (triângulo no plano da lateral, recuo 1 mm, sem atrito; abre 20–30°); aresta dobra 152–155° (fibra paralela a C, sem UV na aresta); colar aba com C grande; check de 25° só marca FALHOU → assert A ≤ 2,25 L. Abertas OK.
- CORTE: REPROVO (fechadas) – idem pontas: abinha de cola 8 mm na borda inclinada, vinco a t+0,3 da Frente, 4 mm antes do vértice e 3 mm acima da base; assert A ≤ 2,2 L; aproveitamento 61–64% (G não cabe em SRA3); R0,5 opcional nos cantos corte-vinco.
- ARTE: APROVO – Frente para_cima (0,−1), Verso (0,+1), pontas para a aresta, base para a Frente; sangria/área segura ok; marcador de logo sobre o rótulo (cosmético).
- INVESTIGADOR: IGUAL/MELHOR (Pacdora só mostra mockup A-frame/single-panel). Falta: tri-panel sem cola, A-frame sem base, pirâmide 3 faces, tamanhos 4x6/5x7/5,5x8,5/8,5x11 pol. Estrutura comum.
## Correções
1. Pontas fechadas: abinha de cola 8–10 mm (chanfro 45° R2) colada no lado impresso por dentro da Frente; vértices da dobradiça inseridos no contorno da ponta (sem lasca na união).
2. assert A ≤ 2,2 L (G passou de 210x90x200 para 210x100x200).
3. Material: fibra paralela a C; sem verniz UV 1,5 mm de cada lado da aresta.
4. Montagem: abertas com C > 200 → fita dupla face/pega rápida + régua; fechadas → fita dupla face (recomendado) nas abinhas, fechar a Frente de uma vez.
## Rodada 2
VINCO APROVO (mudou), CORTE APROVO (mudou), ARTE APROVO, INVESTIGADOR APROVO. → APROVADO.
Ideias: zona "sem_verniz" no JSON ao longo do vinco F–V; encaixe cabeça-pé na folha; R0,5 corte-vinco; variações tri-panel sem cola, A-frame, pirâmide 3 faces (prioridade do investigador: tri-panel sem cola).

# VARIAÇÃO fecho=trava (sem cola) – banca 29/11/2026 10h17 (2 voltas)
Teste automático OK (3 tamanhos x pontas abertas/fechadas).
## Volta 1 (vinco, corte, arte REPROVO; investigador IGUAL/MELHOR)
- VINCO: fenda simétrica de 0,8 mm baixa demais (Verso inclinado) → 0,8 na base + 2t+1 no Verso; vinco parar 1,5 mm antes da fenda (trinca); ombro a 1,0 mm do vinco.
- CORTE: raiz da lingueta sem raio → R 1,5; ombro reto (R 0,5); orelha 1,5; fenda ≥ 2,0 mm.
- ARTE: fenda não aparecia como furo nos painéis (atravessa o vinco); cabeça à vista atrás pelo lado sem impressão.
- INVESTIGADOR: padrão de mercado lingueta+fenda; Pacdora público não tem faca de table tent. Faltam A-frame sem base, pirâmide 3 faces, porta-menu com cantoneiras.
## Correções
Fenda 2,6 mm assimétrica (0,8 base / 1,8 Verso), recuo de vinco 1,5 (campo novo 'recuo_vinco' na biblioteca); raízes R1,5; ombro reto a 1,0 mm do vinco; orelha 1,5; biblioteca exporta 'furos_painel' por face; lingueta 'proibido' com motivo "à vista atrás, lado sem impressão". Volta 2: corte pediu R 0,3 no pé das orelhas → aplicado.
## Volta 2
VINCO APROVO, CORTE APROVO (após R 0,3), ARTE APROVO, INVESTIGADOR IGUAL/MELHOR. → APROVADO (12 modelos MD-1885 a MD-1896).
## Ideias
A-frame sem base, pirâmide de 3 faces, porta-menu com cantoneiras, tipo 'visivel_sem_impressao' no site.
