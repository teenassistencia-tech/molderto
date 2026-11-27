# E0002 – Caixa de tampa encaixada reta – revisão da banca
Data: 25/11/2026 (rodada das 22h17). Tamanhos avaliados (C×L×A internos, mm): 50×20×80, 70×30×120, 100×40×160. Material: cartão 300–350 g, t = 0,4 mm.
Banca: Vinco, Corte, Arte e Investigador do Pacdora (4 agentes separados, 2 rodadas de conversa).

## Rodada 1
- **Vinco: REPROVO** – a aba de pó acompanhava o chanfro da tampa e passava 0,7 mm além do próprio vinco (aba 1,1 mm mais larga que o vão; raspava e estufava o canto). Melhorias: +1t na altura útil, raio/gancho na ponta das fendas.
- **Corte: APROVO** – mesmo ponto como prioridade alta; arcos com trechos de 0,39 mm; cortes soltos de 0,4 mm (degrau dos vincos escalonados).
- **Arte: REPROVO** (só metadados) – `data-para-cima` do SVG com eixo Y invertido; faltava polígono de sangria por face; cola encostada no vinco. `para_cima` do JSON e áreas seguras conferidos e corretos.
- **Investigador: IGUAL** (geometria padrão de mercado, pode fazer igual) / FALTA variações – as páginas públicas abriram só em texto (a galeria/editor carrega por script; páginas de detalhe bloqueadas por robots.txt), então a comparação foi com o que o Pacdora descreve (categorias, medidas/material/espessura editáveis, prévia 3D, exportação PDF/AI/DXF) e com o padrão de mercado (ECMA, fabricantes). Nada foi baixado.
## Correções aplicadas
1. Aba de pó não passa mais do vinco: do canto entra 0,8 mm em 2 mm e segue a 45°; entre aba e tampa fica uma cunha em V de refugo (2 facas que se encontram no canto).
2. Altura +1t (folga de altura útil).
3. Arcos com trechos ≥ ~0,8 mm.
4. Arte: `poligono_sangria` por face, `sem_arte.tipo` (proibido / escondido_aceita_sangria), cola recuada 2 mm do vinco, `vizinhas_por_vinco`, SVG com Y invertido + setas + sangria, "LOGO AQUI" na face principal.
Teste automático rodado de novo: OK nos 3 tamanhos.

## Rodada 2 (conversa)
Vinco: APROVO (lasca resolvida; concorda com Corte). Corte: APROVO (cunha correta, refugo sai sozinho). Arte: APROVO. Investigador: concorda em publicar como IGUAL ao mercado.
**Discordância:** Vinco queria a aresta 0,6 mm para dentro com canal de refugo; Corte queria corte único reto sobre o vinco. Solução aceita pelos dois: cunha em V (sem canal paralelo, sem lasca).

## Decisão: APROVADO
Ideias anotadas (não aplicadas): recorte de dedo na Frente, aba euro (5º painel), gancho/raio na ponta das fendas, arcos verdadeiros no SVG/PDF, DXF, espessura selecionável no site, aviso de formato mínimo de folha (70×30×120 já não cabe em A4), lingueta do fundo mais curta, aviso de logo mínima em faces de 14 mm.
