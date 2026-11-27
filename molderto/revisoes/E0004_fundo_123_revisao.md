# E0004 – Caixa de fundo 1-2-3 com tampa encaixada – revisão da banca
Data: 25/11/2026 (rodada das 22h17). Tamanhos avaliados (C×L×A internos, mm): 80×60×100, 100×80×150, 150×100×200. Material: cartão 300–350 g, t = 0,4 mm.
Banca: Vinco, Corte, Arte e Investigador do Pacdora (4 agentes separados, 2 rodadas de conversa).

## Rodada 1
- **Vinco: REPROVO** – a aba de pó acompanhava o chanfro da tampa e passava 0,7 mm além do próprio vinco (aba 1,1 mm mais larga que o vão; raspava e estufava o canto). Melhorias: +1t na altura útil, raio/gancho na ponta das fendas.
- **Corte: APROVO** – mesmo ponto como prioridade alta; arcos com trechos de 0,39 mm; cortes soltos de 0,4 mm (degrau dos vincos escalonados).
- **Arte: REPROVO** (só metadados) – `data-para-cima` do SVG com eixo Y invertido; faltava polígono de sangria por face; cola encostada no vinco. `para_cima` do JSON e áreas seguras conferidos e corretos.
- Fundo 1-2-3 – Vinco: trava funciona (língua 46, pescoço 39 em boca 40), mas ombro do Fundo 3 caía exatamente na borda da boca (sem espaço para subir 3 camadas). Corte: cantos vivos de 90° na boca (ponto de rasgo), mesma folga zero. Arte: as 4 abas do fundo não estavam nem em faces nem em sem_arte (15 % da faca).
- **Investigador: IGUAL** – o desenho (aba 1 do Verso com boca em U, 2 laterais, aba 3 com língua e orelhas) corresponde ao 1-2-3 padrão de mercado (QinPrinting, UPrinting, Pack.ly descrevem a mesma sequência).  as páginas públicas abriram só em texto (a galeria/editor carrega por script; páginas de detalhe bloqueadas por robots.txt), então a comparação foi com o que o Pacdora descreve (categorias, medidas/material/espessura editáveis, prévia 3D, exportação PDF/AI/DXF) e com o padrão de mercado (ECMA, fabricantes). Nada foi baixado.
## Correções aplicadas
1. Aba de pó não passa mais do vinco: do canto entra 0,8 mm em 2 mm e segue a 45°; entre aba e tampa fica uma cunha em V de refugo (2 facas que se encontram no canto).
2. Altura +1t (folga de altura útil).
3. Arcos com trechos ≥ ~0,8 mm.
4. Arte: `poligono_sangria` por face, `sem_arte.tipo` (proibido / escondido_aceita_sangria), cola recuada 2 mm do vinco, `vizinhas_por_vinco`, SVG com Y invertido + setas + sangria, "LOGO AQUI" na face principal.
Teste automático rodado de novo: OK nos 3 tamanhos.
5. Fundo: boca 1,5 mm mais funda que o ombro do Fundo 3; R1 nos cantos internos da boca; pescoço = boca − 3 (fendas de 4,5 mm); orelhas 4,5 mm/lado quando C ≥ 120; abas Fundo 2 sem lasca; abas do fundo em `arte.visivel_so_cor` (só cor, sem logo).
6. Pedido do investigador: norma sem código inventado ("fundo 1-2-3 / snap lock, família ECMA A60") e aviso de limite de peso (0,5–1 kg em 350 g; acima disso usar E0005).

## Rodada 2 (conversa)
Vinco: APROVO (boca 34,5 contra ombro 36,0; sobra furo ~1,5×1,5 mm em cada canto da boca, normal). Corte: APROVO ("pedi 1,5, Vinco pediu 0,8; o aplicado atende os dois"). Arte: APROVO. Investigador: concorda, com os dois avisos acima (aplicados depois da rodada 2, só texto).

## Decisão: APROVADO
Limite do gerador: C até ~2,5 × L (acima disso as abas laterais não cabem; falta a variação com aba central de reforço). Ideias: abas laterais a 45 % de L, cantos da língua R4, escolha tampa no Verso/Frente.
