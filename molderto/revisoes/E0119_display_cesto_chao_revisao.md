# E0119 – Display cesto de chão (dump bin) com testeira dupla – revisão (13/12/2026 02h17)

Status: **APROVADO** (banca 4/4 na rodada 2).

## Projeto
- Base E0015 / molderto_rsc.rsc (topo nenhuma, fundo encontro|sobrepostas). Onda C t=4 (BC 7).
- Frente Hf = max(120; pf% A) + t/2; laterais em rampa (patamar p = max(G+10; 0,15 Wl), quina R15, trecho reto ~12 mm na ponta dos vincos da frente, alívio 45° 4 mm no canto Verso/LE com vinco V|LE parando 4 mm antes).
- Testeira dupla: Verso até Hh+Hc, faixa TD w = max(1,25t; 5) (vinco duplo, régua dupla canal único), TI = Hc − (t+2) colada (lado verso) por dentro do Verso; arte da TI para o cliente (principal, para_cima 0,−1 na faca).
- Emenda começa a t+2, chanfro 15°. Limite: peça planificada <= 2050 mm (C 250–700, L 200–500).
- Teste automático: OK em P 300x300x350, M 400x400x500, G 560x400x600, frente 40/70, testeira=nao, fundo=sobrepostas, 250x200x250, 560x400x800 t7, e nos 25 modelos. Cola TI–Verso conferida por checks próprios (distância − t <= 1,5 mm).

## Banca
- R1: VINCO REPROVO (cantos côncavos nas pontas de vinco da frente e V|LE; TD 4 mm x canal; folga TI; 15 kg fraco; ordem de fábrica; chanfro emenda). CORTE REPROVO (TD inviável; alívio canto; pontes; patamar >= emenda+10; emenda t+2/15°; chapa 2,05 m; 2-up). ARTE APROVO c/ ressalvas (TD cor única; interior visível; aviso testeira=nao; rótulo TI; guia no Verso). INVESTIGADOR APROVO (Pacdora não tem dump bin – só displays de balcão; tipo comum Smurfit Westrock/PakFactory/Displays2go; faltam crash-lock, octogonal, divisórias/fundo falso, borda dobrada, alça, testeira removível).
- Aplicado tudo acima (+ params interno_visivel, faixa_testeira, guia_arte_verso_mm, pontes, chapa; fundo falso obrigatório > 10 kg; ordem de fábrica; aviso testeira=nao).
- R2: VINCO APROVO, CORTE APROVO, ARTE APROVO, INVESTIGADOR APROVO. Ressalva comum (reta 7 mm x "12 mm") corrigida: fr = 17 → reta ~12 mm.
- Mantido: Hh = A + t no fundo encontro (padrão E0011/E0015; A medido sobre as maiores – está no JSON).

## Pendências (biblioteca / fila)
- Biblioteca: pontes desenhadas; legenda da cola de verso na faca; linha guia da arte (guia_arte_verso_mm) na camada Arte; vizinhas_por_vinco atravessando faixa só-cor.
- Variações (investigador): fundo automático (crash-lock), octogonal, divisórias + fundo falso regulável, borda dobrada na rampa, furo de pega, testeira removível de encaixe.
