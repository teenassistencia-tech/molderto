# E0110 – Caixa laço (topo em laço travado) – revisão da banca (11/12/2026, rodada 03h17)

Base: E0069 (caixa maleta, aprovada) com a alça trocada por laço de 2 metades. Arquivos: exemplos\E0110_caixa_laco_60x50x60 / 90x70x90 / 140x90x120 (.pdf/.svg/.png/.json). Teste automático: OK em P, M, G e nas variações fundo automático, 1-2-3 (erro 0,80 = 2 camadas no fundo, igual E0069), visor, furos=nao; limites 50x30x40 e 250x140x200 OK; furos=sim em 60x50 recusa com mensagem.

## Rodada 1
- VINCO: REPROVO – vinco reverso só identificado na camada Textos (pede camada própria); dobra 180° da lingueta com vinco simples → vinco duplo; pontas do laço soltas; abas de pó do fundo com folga 2,4 mm; check de folga "0/0".
- CORTE: APROVO c/ ajustes – ombros da lingueta com canto interno vivo 97° → R1; SVG com cortes internos colineares de 0,4 e 6 mm (exportador).
- ARTE: REPROVO – 60x50x60 área segura do laço da frente partida (lado esquerdo sumia); texto cita olhos quando a medida não tem; visor sem JSON; rótulo LOGO sobre FRENTE no PNG.
- INVESTIGADOR: APROVO – Pacdora sem bow box público (só handle box genérico); tipo comum (bow boxes de lembrancinha, dies de scrapbook); patente de desenho US D507178 (2005) provavelmente expirada; nossa versão melhor; riscos: não usar rosa com bolinhas/nome de personagem no mockup; testar se o laço abre.
- (Antes da banca, desenho 1 trocado: lóbulos redondos pareciam orelhas de personagem → laço de pontas laterais.)

## Correções aplicadas
- Lingueta em VINCO DUPLO (tira TR0 de 1,0 mm, 2 dobras de 90°) com ombros R1 côncavos; planos extras "lingueta" e "topo_no" no 3D (erro 0,40).
- ALF/ALV com ilhas_seguras (área segura nas 2 partes).
- Montagem condicional: "Nesta medida o laço sai sem olhos vazados (olho mínimo 14 x 12 mm)".
- JSON/SVG das variações visor e fundo automático.
- Notas de montagem: pontas livres (só o nó trava); faca com lâmina de vinco dupla/twin 1,0 (sem ela, 1,5 mm); metades do laço em vinco reverso.

## Rodada 2
- VINCO: APROVO (vinco reverso em camada própria = pendência PRIORITÁRIA de biblioteca: SVG/DXF não distinguem).
- CORTE: APROVO (nota ao faqueiro: twin 1,0 ou 1,5 mm).
- ARTE: APROVO (exportador do site deve ler area_segura + area_segura_ilhas).
- INVESTIGADOR: APROVO (variações futuras: furo para fita, versão sem lingueta).

## Pendências de biblioteca
- Camada "Vinco reverso" no SVG/PDF/DXF (E0038/E0044/E0069/E0110…).
- Abas de pó do fundo encaixado (fecho_tampa) com folga 2,4 mm entre pontas em C 60–90 → >= 4.
- SVG: unir cortes internos colineares (trajetos_faca); rótulo LOGO AQUI x nome do painel no PNG.
