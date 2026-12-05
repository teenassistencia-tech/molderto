# E0010 – faixas da tampa sem tinta (05/12/2026 04h17)
Pedido: fila da noite (banca de arte da E0097, r1): na caixa de pizza as faixas dobradas 180° por baixo da tampa (TSF faixa da lingueta, TSE/TSD faixas das abas laterais) ficam com o lado impresso para DENTRO da caixa, em contato com o alimento.
Mudança: E0010_caixa_pizza.py – depois de caixa_parede_dupla, as entradas sem_arte dessas 3 faixas passam a tipo 'proibido' (motivo: contato com alimento, sem tinta). Biblioteca sem mudança.
Efeito: só DADOS PARA ARTE (sangria e área segura da Tampa recuam nas faixas). Corte e vinco idênticos (SVG comparado, linhas de faca iguais).
Teste: 47 modelos E0010 do MODELOS.csv × t 1,5 e 1,2 = 94/94 teste automático OK e 3 faixas 'proibido' em todos. 12 exemplos regerados (P/M/G, visor ret/red, respiro=nao).
Banca: não convocada (correção de arte não estrutural, mesma regra já aprovada pela banca na E0097).
