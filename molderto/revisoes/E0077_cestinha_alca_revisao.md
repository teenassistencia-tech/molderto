# E0077 Cestinha com alça – banca 29/11/2026 07h17 (2 voltas)
Teste automático OK (P/M/G, 200x160x120 t0,6, 50x50x30 t0,3).
## Volta 1
- VINCO: APROVO – ficha: vinco da ponta 1 pt fino (→ 2 pt); 250x200x150 em 400 g cede.
- CORTE: APROVO com ajuste obrigatório – 250x200x150 planificava 1101 mm (> faca de cartucho) → alça auto ≤ 80 e erro > 1000 mm; ficha 2 pt.
- ARTE: REPROVO – topo da alça AD com up3d (1,0,0) (texto atravessado) → (0,1,0); AE visível fora da sobreposição → face de arte.
- INVESTIGADOR: IGUAL/MELHOR – Pacdora não tem cesta com alça das laterais; falta: versão sem cola (fenda/lingueta na alça), janela, fundo automático.
## Correções
AD/AE up3d (0,1,0), AE com arte (cola proibida); alça auto = min(max(35;0,5Bx);80); C ≤ 200, L ≤ 160, A ≤ 120; erro se planificado > 1000 mm; ficha 2 pt, conteúdo leve; montagem com sobreposição em mm.
## Volta 2
VINCO APROVO, CORTE APROVO, ARTE APROVO (mudou), INVESTIGADOR IGUAL/MELHOR. → APROVADO.
## Ideias
Versão sem cola (pontas travadas por fenda/lingueta), janela lateral, fundo automático; mostrar no site o motivo do limite ("acima disso use ondulado").

# VARIAÇÃO fecho=trava (alça sem cola) – banca 29/11/2026 10h17 (2 voltas)
Teste automático OK (70x70x50, 100x80x60, 150x100x70, 50x50x30).
## Volta 1 (todos REPROVO, correções simples)
- VINCO: orelha 1,2 (pega 0,7) flamba com carga → 2,0; ombro reto a ~1,6 do centro da fenda; sugeriu vincar a lingueta (a_s±1,2).
- CORTE: orelha 2,0, ombro reto; pescoço max(10; 0,45 wa) (saía 8,4); raízes R 1,0; fenda 2,0 mm (faca de gráfica).
- ARTE: nota da AE ainda falava em cola; AE sob a AD sem marcação; lingueta na área segura; zona da AD sob a cabeça sem evitar_texto; cabeça devia ser painel filho (aparecer por cima no 3D).
- INVESTIGADOR: MELHOR na alça (estrutura comum); FALTA cesta 100% sem cola (cantos travados) e gable com trava de fundo.
## Correções
Alça ≥ 22 mm na trava; pescoço max(10;0,45wa); orelha 2,0; ombro reto 1,6 mm (R0,3/0,5); raízes R1; fenda 2,0 x (wn+1); lingueta = painéis NK (pescoço 2t, −90°) + HD (cabeça, +90°, por cima da AD), SEM vinco (vincos paralelos < 3,5 mm não funcionam; 'macio'); AE sob AD = escondido_aceita_sangria; NK proibido; AD sob a cabeça evitar_texto; HD face de arte; montagem: "pré-curvar a lingueta com o dedo".
## Volta 2
VINCO APROVO (aceita sem vinco na lingueta), CORTE APROVO, ARTE APROVO, INVESTIGADOR MELHOR. → APROVADO (12 modelos MD-1897 a MD-1908).
## Ideias
Cesta 100% sem cola (cantos travados), trava borboleta (2 meias-fendas), gable com trava de fundo, nesting 180° na folha.
