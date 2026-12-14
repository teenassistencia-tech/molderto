# E0121 – Caixa de papelão telescópica (tampa e fundo de abas, FEFCO 0320) – revisão da banca
Rodada 13/12/2026 23h17 (noite 13–14/12). Status: **APROVADO** (vinco, corte, arte e investigador – 4/4 na rodada 2).

## Projeto
- 2 peças FEFCO 0200 pela biblioteca `molderto_rsc.rsc` (geometria aprovada E0011/E0015): FUNDO com abas só embaixo (interna C x L x A); TAMPA com abas só em cima, vão C + 3t + folga x L + 2t + folga (fundo por fora C + 2t; emenda da tampa por dentro t), folga = max(2; 1,3t) arredondada a 0,5 (4 mm em onda B).
- tampa=total (padrão): altura interna A + t − 1 (abas encontro) / A + 1,5t − 1 (sobrepostas) → encosta 0–1,5 mm na mesa; tampa=altura em mm (40 até o total) = tampa parcial.
- abas=encontro (0201) | sobrepostas (maior da Frente por fora). t 2,5 a 7 (onda B/C/BC). Onda E fica para quando rsc() dividir a fenda de canto (teste de cobertura falha em t 1,5 – mesmo na E0011/E0015).
- Faca: tampa empilhada sobre o fundo (Y), 34 mm entre peças (cotas fora); parametros.folha_total_mm.

## Rodada 1
- VINCO: APROVO c/ ressalvas – tampa total com altura interna A ficava 3–4,5 mm (encontro) / ~6 mm (sobrepostas) acima da mesa: só a parede do fundo trabalhava no empilhamento → A + t − 1 / A + 1,5t − 1; texto da montagem; tampa parcial mín. 40 aceitável (emenda 30).
- CORTE: REPROVO – peças lado a lado: faca 1802–2978 mm (não cabe em mesa/chapa); empilhar em Y; vão 34 mm desperdiça (8–10 basta); camadas de arte cinza no SVG fora da saída de corte (biblioteca).
- ARTE: APROVO c/ ajustes – sobrepostas: TF (topo) deve ser a face principal; BV do fundo sobreposto fica escondida (não só cor); faixa evitar_texto ~10 mm na ponta da TF.
- INVESTIGADOR: APROVO – igual ao 0320 (Pacdora só mostra como mockup em /tools/customizable-shipping-boxes e /resource/shoe-box-packaging, sem opções de tampa parcial/abas/folga); comum de mercado (FEFCO). Falta: onda E, folga editável, furos de pega, respiros, fundo 0201 + tampa bandeja, fundo baixo/tampa alta.

## Aplicado
- Altura da tampa total corrigida + check; montagem "encosta (0 a 1,5 mm) na mesa".
- Layout próprio: tampa embaixo, fundo em cima (330x200x120 = 1150 x 490; 400x300x250 = 1495 x 850). Vão 34 mantido por causa das cotas (com 12 a cota caía nas abas); nota: na chapa de produção o faquista aproxima para 8–10 mm.
- Sobrepostas: TF principal, demais false; BV escondido_aceita_sangria; faixa evitar_texto 10 mm na ponta da TF.

## Rodada 2
- CORTE: APROVO (contornos fechados/simples, 34 mm entre peças, folhas conferidas; linha "cinza" do PNG entre LE e F do fundo = vinco #009FE3 correto, efeito da redução).
- VINCO: APROVO (alturas 122/123,5 em 330x200x120; check passa; sem pendências).
- ARTE: APROVO (TF única principal; BV escondida; parcial 60: faixa visível 63 mm com área segura; sem sobreposição de sangria).
- INVESTIGADOR: APROVO (nada piora frente ao Pacdora; ressalva: folha total mais alta, até 850 mm na G).

## Teste automático
P/M/G + tampa-60 + sobrepostas + 400x300x250 t4 sobrepostas + 600x400x300 t7 + 100x80x60 + 700x700x500 t7 tampa-40: todos OK, erro de montagem 0,00 mm. 25 modelos (MD-3511…MD-3535) testados.

## Fila
Onda E (biblioteca: fenda de canto do rsc); folga editável; furos de pega (alça vazada E0011/E0120); respiros (hortifrúti); fundo 0201 + tampa bandeja; fundo baixo/tampa alta; SVG de produção só corte/vinco/cola (biblioteca).
