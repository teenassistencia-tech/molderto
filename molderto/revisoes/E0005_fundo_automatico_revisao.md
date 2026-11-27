# E0005 – Caixa de fundo automático com tampa encaixada – revisão da banca
Data: 25/11/2026 (rodada das 22h17). Tamanhos avaliados (C×L×A internos, mm): 70×50×100, 100×70×140, 140×90×200. Material: cartão 300–350 g, t = 0,4 mm.
Banca: Vinco, Corte, Arte e Investigador do Pacdora (4 agentes separados, 2 rodadas de conversa).

## Rodada 1
- **Vinco: REPROVO** – (1) diagonais nos cantos errados: a abinha pousava sob a aba de cola lateral (71 % da abinha no tamanho P) e a emenda ficava na dobra do achatado; (2) área "recebe cola" espelhada, 0 % de sobreposição com o pouso real.
- **Corte: REPROVO** – mesma área "recebe cola" errada; folga zero no meio das abas grandes; canto reentrante vivo no gancho; trespasse curto.
- **Arte: REPROVO** – "recebe cola" no triângulo errado (reserva de verniz no lugar errado → fundo descola).
- **Investigador: IGUAL** (ECMA A60.20, estrutura comum) / FALTA variações.  as páginas públicas abriram só em texto (a galeria/editor carrega por script; páginas de detalhe bloqueadas por robots.txt), então a comparação foi com o que o Pacdora descreve (categorias, medidas/material/espessura editáveis, prévia 3D, exportação PDF/AI/DXF) e com o padrão de mercado (ECMA, fabricantes). Nada foi baixado.

**Erro do projetista (lição):** o modelo 3D dobrava a abinha 180° com a caixa armada; na caixa real a diagonal fica a 0° armada e 180° achatada. O teste automático passava porque conferia o modelo errado.

## Correções aplicadas (volta 1)
1. Diagonais nos cantos Verso|Lateral esquerda e Frente|Lateral direita; abas grandes espelhadas (metade curta do lado da abinha).
2. "Recebe cola" no pouso real (rotação de 90° em torno do canto); abinha a 0° no 3D armado (`angulo_achatada: -180`).
3. Teste automático novo: compara a área "recebe cola" com o pouso da aba (mutação testada: deslocar 8 mm faz o teste falhar).
4. Vinco das abas grandes 1t acima das laterais; folga 0,4 mm de cada lado no meio (0,5 abria fresta > tolerância); raio no gancho; trespasse ≥ 6 mm; aba de pó sem lasca; arte (sangria, visivel_so_cor) como nas outras.

## Rodada 2 (conversa)
Corte: APROVO. Arte: APROVO. Investigador: concorda (avisar que o fundo exige colagem – está na legenda de montagem). **Vinco: REPROVO** – a aba de cola lateral colaria na aba do fundo da Lateral direita dobrada para dentro (56,5 mm² de sobreposição).

## Correção (volta 2)
Base da aba de cola lateral sobe a 45° (de +1,4 mm no vinco até 18,4 mm na borda livre). Vinco reconferiu: sobreposição 0,00 mm², distância mínima 1,34 mm → **APROVO**. (Corte e Arte aprovaram antes desse chanfro; ele não muda faces de arte nem cria corte crítico.)

## Decisão: APROVADO
Atenção para o teste físico: é a estrutura mais delicada da noite (colagem do fundo); vale montar uma antes de divulgar. Ideias: 2 mm de folga em volta do "recebe cola", arco verdadeiro no gancho, limites de L/C avisados na tela, versão display e com berço.
