# E0003 – Caixa de tampa encaixada reversa – revisão da banca
Data: 25/11/2026 (rodada das 22h17). Tamanhos avaliados (C×L×A internos, mm): 40×40×100, 60×45×140, 90×60×200. Material: cartão 300–350 g, t = 0,4 mm.
Banca: Vinco, Corte, Arte e Investigador do Pacdora (4 agentes separados, 2 rodadas de conversa).

## Rodada 1
- **Vinco: REPROVO** – a aba de pó acompanhava o chanfro da tampa e passava 0,7 mm além do próprio vinco (aba 1,1 mm mais larga que o vão; raspava e estufava o canto). Melhorias: +1t na altura útil, raio/gancho na ponta das fendas.
- **Corte: APROVO** – mesmo ponto como prioridade alta; arcos com trechos de 0,39 mm; cortes soltos de 0,4 mm (degrau dos vincos escalonados).
- **Arte: REPROVO** (só metadados) – `data-para-cima` do SVG com eixo Y invertido; faltava polígono de sangria por face; cola encostada no vinco. `para_cima` do JSON e áreas seguras conferidos e corretos.
- **Investigador: IGUAL** (estrutura comum de mercado) / FALTA variações.  as páginas públicas abriram só em texto (a galeria/editor carrega por script; páginas de detalhe bloqueadas por robots.txt), então a comparação foi com o que o Pacdora descreve (categorias, medidas/material/espessura editáveis, prévia 3D, exportação PDF/AI/DXF) e com o padrão de mercado (ECMA, fabricantes). Nada foi baixado.
## Correções aplicadas
1. Aba de pó não passa mais do vinco: do canto entra 0,8 mm em 2 mm e segue a 45°; entre aba e tampa fica uma cunha em V de refugo (2 facas que se encontram no canto).
2. Altura +1t (folga de altura útil).
3. Arcos com trechos ≥ ~0,8 mm.
4. Arte: `poligono_sangria` por face, `sem_arte.tipo` (proibido / escondido_aceita_sangria), cola recuada 2 mm do vinco, `vizinhas_por_vinco`, SVG com Y invertido + setas + sangria, "LOGO AQUI" na face principal.
Teste automático rodado de novo: OK nos 3 tamanhos.

## Rodada 2 (conversa)
Vinco: APROVO (as 4 abas conferidas, inclusive as do fundo do lado da Frente). Corte: APROVO. Arte: APROVO (Fundo que sai da Frente correto no JSON e no SVG). Investigador: concorda.

## Decisão: APROVADO
Ideias anotadas: lingueta de 15–16 mm quando L ≤ 40 (hoje 19), trava de língua no fundo para produto pesado, variação "avião", imposição cabeça-com-pé (2 unidades giradas 180°), aviso de que a aresta superior da Frente é corte cru (fundo escuro mostra o miolo), 90×60×200 não cabe em A3.
