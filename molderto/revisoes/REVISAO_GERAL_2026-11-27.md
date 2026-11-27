# Revisão geral da noite 26-27/11/2026 (rodada 6h17)
Amostra: 7 estruturas por especialista (de E0035-E0053). Teste automático OK em todas; contornos válidos (shapely).

## Vinco (E0036, E0040, E0042, E0046, E0050, E0051, E0053)
- REPETIDO (biblioteca): o desconto da Lateral direita (L em vez de L+t) passa para as ABAS FILHAS: pétala PLD do E0046 = 24,98 mm (precisa 25,225: não chega ao centro); canto/crista do lado direito do E0051 0,4 mm menor (erro 0,587 mm no topo, teste passou mesmo assim); aba de pó direita do E0036 80 x 81,5.
- REPETIDO: tampa das caixas de tampa encaixada = L (não L+t/2): no ondulado (t=1,5) a lingueta fica ~0,75 mm curta. Conferir regra.
- ISOLADO: E0053 vincos se encontram no ápice -> racha; parar 1,5-2 mm antes ou ponta plana.
- Pendências que continuam: R1 na raiz das linguetas; lasca; vinco reverso sem camada.
## Corte (E0035, E0038, E0041, E0044, E0048, E0052, E0053)
- REPETIDO: lasca de 0,4 mm (agulha 21,8 graus) Verso/Lateral esq./aba de pó em E0038 e E0048 (+ microcortes soltos de 0,4 mm em 'internos'): corrigir na função comum como no E0044.
- Contorno sem fechamento explícito (exigir polilinha fechada no DXF).
- Nenhum erro grave isolado. Veredito: aprovado com ressalvas.
## Arte (E0037, E0039, E0043, E0045, E0047, E0049, E0051)
- OK: área segura 3,00 mm, "para cima" certo em todas.
- REPETIDO: face principal com area_logo nula (E0037, E0039, E0045); sangria entre faces vizinhas 0 mm (pendência 1 mm); sangria por cima de área proibida (cola E0045, fendas E0047, furos E0051) - recortar; códigos PE/PD trocados com os nomes (E0039, E0045).
- ISOLADO: E0043 polígono da face inclui a faixa de cola escondida (93,6 graus x 87,8); E0047 logo 4,7 graus fora do centro; E0045 sangria só-cor 2 mm.
## Investigador do Pacdora (falta para ficar igual)
1 caixa de bolo/cookie com janela; 2 cupcake com berço 1/2/4/6/12; 3 donut/rasa larga com janela; 4 loaf/pão de ló; 5 confeitaria com alça integrada; 6 sanduíche triangular; 7 torta rasa (pie box); 8 oyster pail (yakisoba); 9 tampa articulada interna (cigarro); 10 calço avulso para frasco; 11 display tipo boneca (versão própria); 12 blind box; 13 pouch/saquinho sem alça; 14 caixa rígida (miolo + forro); 15 tampa magnética / livro.
Apresentação: parâmetro muda 3D na hora + baixa AI/PDF/DXF/JPG/mockup; nome por uso com código técnico de subtítulo; presets BR no nome (bolo 20/25/30, 6 cupcakes, 4 brigadeiros).
## Decisão
Nada foi rebaixado a rascunho (nenhum erro de montagem grave), mas os 4 bugs de biblioteca (LD nas abas filhas, tampa = L no ondulado, lasca/microcortes, area_logo nula/PE-PD) ficam como PRIORIDADE 1 da próxima noite, antes de estruturas novas, com regeneração de todas e reteste.
