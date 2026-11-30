# Revisão geral – fechamento seg 30/11/2026 01h17

Amostra: 11 facas (E0075 lingueta, E0076 frente 30, E0077 trava, E0078 pontas fechadas/trava, E0079 arco face dupla, E0080 n=6, E0081 porta 24 grande e 12 redondas, E0082 trava, E0083 sem furo verso curto, E0084 arco com cupom).
Varredura automática E0075–E0084: 845 combinações tamanho × variação, 0 falhas; 355 recusadas com mensagem clara (regras de tamanho). Teste também no t do material mais grosso: E0075 t=1,5; E0076 t=3; E0077/E0078/E0081 t=0,6; E0083 t=0,45 – todos OK.

## Rodada 1
- VINCO: reprova E0075 (fole L+2t = folga zero com a lingueta), E0076/E0081 (faca com t menor que o do material sugerido), E0083 (2 vincos a 0,8 mm). Erro repetido: t do cálculo abaixo da faixa de material; teste aceita folga zero.
- CORTE: reprova E0080 (chanfro da aba da alça encontra a lâmina com raio zero na ponta do vinco de carga) e E0083 (vinco duplo 0,8 mm inviável em faca de aço). Erro repetido: material × t; raiz das orelhas de lingueta R≈0,25–0,3 (E0077/E0078); picote/contra-vinco sem camada própria.
- ARTE: reprova E0084 (cupom sem área segura) – retirado na rodada 2 (o campo area_segura_ilhas existe; o script dele não lia).
- INVESTIGADOR: amostras IGUAL ou MELHOR (E0079, E0080, E0084 melhores). Faltam tipos: caixa com janela genérica (tampa encaixada/fundo automático, back-open window), caixa rígida revestida, copo/pote com tampa, calço para cosméticos, cartela de bijuteria, prisma triangular, shoulder box, hot dog, display de chão, handbag box, blind box (versão nossa), envelope com janela.

## Rodada 2 (acordo 4/4)
1. Material × t: as facas estão certas para o t delas; o modelo tem de ser gerado com o t do material do MODELOS.csv (cartão 250–300 g 0,4; 350 g 0,5; 400 g 0,6; onda E 1,5; onda B 3; onda C 4) → ATENÇÃO SITE. Micro-ondulado na E0075 = faca própria (t=1,5).
2. E0083 L=0: vinco simples de 180°. APLICADO.
3. E0080: alívio no encontro chanfro/lâmina. NÃO APLICADO: arredondar o polígono da aba criou V de refugo de 11° e tirou o eixo da divisa (teste reprovou). Desenho acordado para a próxima rodada: furo de alívio Ø3–4 mm centrado no fim do vinco, unido ao refugo, sem mexer no polígono da aba (vinco para na borda do furo).
4. E0075: fole g = max(L+3t+1; max(3,5;3t)+t) (vinco pediu L+3t+1; corte e arte concordaram). APLICADO.
5. E0084: sem defeito.

## Volta 3 (E0075 e E0083 corrigidas)
Vinco APROVO / Corte APROVO / Arte APROVO as duas. Investigador já tinha concordado.

## Anotado para a próxima rodada da BIBLIOTECA
- Teste no t máximo do material + folga mínima 0,5 mm nos critérios ">=".
- Contra-vinco e picote em camada/cor própria obrigatória (E0081 picote ainda na camada de corte).
- Orelhas de lingueta R>=0,8 E0077/E0078 mantendo passe >=1,5 mm por lado (E0078 aumentar a orelha).
- Micro-espinhos de 0,05 mm (vai e volta) na E0082; 8 segmentos < 0,02 mm na E0084.
- Fendas da grade E0081 = t + 0,4.
- E0080: furo de alívio (acima); 25–30 mm de papel acima do furo de mão.
- E0076: onda vertical na parede do verso; lateral 0,5 mm abaixo da frente.
- E0083 com fole L=3: vincos a 3,4 mm → lombada max(L+t; 3,5).
- Validador de arte/3D tem de ler area_segura_ilhas e visivel_so_cor.furos.
- E0075: a variação lingueta usa parede de topo = fole − t e a fita = fole + t (intencional: lingueta entra por dentro, fita fecha por fora).
- Variações sugeridas: shelf-ready com picote de destacar (expedição + display); porta-garrafas 4 un. (já existe n=4 – conferir rótulo); advento de 24 gavetinhas.
