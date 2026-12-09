# E0104 – Caixa organizadora com alças e tampa (banker box, sem cola) – revisão da banca
Rodada 09/12/2026 04h17. Papelão ondulado onda B (t 3). Exemplos: P 300x220x180, M 390x300x260, G 460x330x250 (G era 460x330x300).

## Construção
Corpo: FEFCO 0422 alto (molderto_ondulado.caixa_parede_dupla, rolar E/D, sem tampa, folga 1): cabeceiras de parede dupla rolada (faixa wE = 2t+0,5, vinco duplo), orelhas da Frente/Verso entre as camadas (refeitas com alívio, refugo 8 mm), linguetas nas fendas do fundo (+1 mm). Alça oval 90x30 na externa, 94x34 na interna, entalhe 94x34 nas orelhas com quinas R2; topo da alça 25 mm abaixo da saia da tampa. Tampa: peça separada, mesma construção rasa (saia auto max(40; min(60; 0,2A))), vão livre = corpo por fora + 4 mm (regra E0018). Faixas com _strip_alivio da E0102.

## Rodada 1
- VINCO: APROVO c/ ajustes – lingueta 4,5 passa ~1 mm por baixo; folga alça–saia 14 → 25; onda vertical na Frente/Verso; furo interno 94x34.
- CORTE: REPROVO (só G: faca 1709 mm > 1550). Menores: canto vivo das “fendas” 3 x 6,5 (biblioteca); quinas do entalhe R2.
- ARTE: REPROVO – up3d no JSON; posição de uso das peças; linguetas na área segura; area_logo no topo da tampa.
- INVESTIGADOR: APROVO – Pacdora tem archive box / document box with handle / storage box (pacdora.com/tools/archive-box-template, /tools/custom-storage-box), sem detalhe de construção; nosso = padrão Bankers Box, comum de mercado. Falta (futuro): alça/recorte na tampa, aba de empurrar, divisórias, A mínimo 120.

## Aplicado
G 460x330x250 (faca corpo 1509 x 845); alça 25 mm abaixo da saia (check); furo interno e entalhe 94x34 R2; texto de onda; linguetas das camadas internas como evitar_texto (fora da área segura; conferido área segura ∩ sem_arte = 0 nos 3 tamanhos); area_logo do topo da tampa; parametros.posicao_uso. up3d: biblioteca exporta para_cima 2D (conferido certo pelo arte) – mantido.

## Rodada 2
- VINCO: APROVO (aceita lingueta t+1,5 = padrão de 5 aprovadas; pendência de biblioteca testar t+0,5).
- CORTE: APROVO (aviso, não assert, acima de 1550 como E0102; pedir aviso também no PDF/ficha do site; canto da fenda = pendência de biblioteca R1).
- ARTE: REPROVO só pela área segura de PEI/PDI ainda cruzar as linguetas → corrigido (tipo evitar_texto) e conferido: vira APROVO sem nova volta (condição dada pelo próprio arte).
- INVESTIGADOR: APROVO + 24 modelos (todos com faca do corpo <= 1550).
Resultado: APROVADA (vinco, corte, arte, investigador). Teste automático OK em P/M/G, variações alca=nao, tampa=40 e extremos 250x180x150 / 500x380x330; 24 modelos OK.

## Pendências
- Biblioteca: lingueta t+0,5 (todas as caixa_parede_dupla juntas); alívio R1 no canto Frente/Verso x vinco da cabeceira (E0009/E0102/E0104).
- Aviso de faca > 1550 mm também no PDF e na ficha do site.
- Futuro: recorte de dedo/alça na saia da tampa; aba de empurrar na alça; divisórias; A mínimo 120 (sem alça).
