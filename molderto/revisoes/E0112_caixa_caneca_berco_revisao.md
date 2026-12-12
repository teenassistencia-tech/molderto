# E0112 Caixa para caneca com berço – revisão da banca (noite 11–12/12/2026, rodada 23h17)

Estrutura: corpo da E0005 (fundo automático ECMA A60, padrão) ou E0002 (fundo encaixado) + tampa encaixada + BERÇO sem cola
(2ª peça): plataforma com furo = d + 2 e fenda da alça (14 mm, ponta R7, junção R2), 4 pernas. canecas=1|2 (kit casal, alças para fora).
Variações: canecas, d, alca, proj, berco, visor=nao|retangular|redondo, trava, fundo=automatico|encaixado.
Exemplos: 104x82x88, 130x98x102 (325 ml, d 82), 256x98x102 canecas=2, + fundo encaixado / visor redondo / kit com visor / 104 com visor.

## Rodada 1
- VINCO – REPROVO: folga real ~0 no berço (Wx = C−1−t não descontava a aba de cola na Lateral direita; Wy sem a lingueta do fundo encaixado). Pedido: Wx = C−1−3t; Wy = L−1−2t (automático) / L−1−3t (encaixado). Resto OK (vincos na divisa, recuos, pontes 6–7,3, altura do berço, ordem).
- CORTE – REPROVO: R2 da junção furo/fenda não existia (buffer(−2)(+2) arredonda o lado errado; union desfazia); 8 traços de corte soltos de 1 mm no fim dos vincos das pernas (não fabrica em aço); gap 34 mm entre peças.
- ARTE – REPROVO: area_logo 24x24 / 28x28 com visor (faixa livre ~250x25 / 122x21 abaixo); posicao_pecas sem origem/eixos/lado da alça/referência de z.
- INVESTIGADOR – APROVO: Pacdora tem mug box (8 modelos públicos: tuck end, janela, poligonal, clamshell…) mas nenhum berço de caneca com fenda da alça nem kit de 2; somos melhores nisso. Tipo comum de mercado, uso livre. Sugestões: visor coração, alça de transporte, presets (chopp, xícara, kit casal).

## Aplicado
- Wx = C−1−3t; Wy = L−1−2t / L−1−3t; d automático recalculado (maior caneca que cabe em C e L); mensagens de mínimo corrigidas.
- Junção por fechamento buffer(+2)(−2) + check automático de raio côncavo ≥ 1,9 mm.
- Pernas PF/PV recuadas 1 mm nas pontas, PE/PD recuadas t+1,5; vinco de ponta a ponta da perna (alívio virou degrau do contorno; sem traço solto). cover cheio para o teste 3D.
- Com visor: area_logo = retângulo deitado na faixa abaixo do visor (base+3,5 até visor−3,5, bordas 6); faixa < 18 mm → logo principal na tampa T1.
- posicao_pecas.berco: origem (canto interno Frente x Lateral esquerda, face interna do fundo), eixos C/L, borda_para_frente ymin, rotação 0, x/y_mm, plataforma_z_mm + z_referencia, lado_alca, lista de canecas (centro, furo, alca_para).
- Tamanho M = 130x98x102 (caneca 325 ml d 82 cabe).
- Gap 34 mm mantido (biblioteca/cotas); corte anotou: na montagem da faca encostar as peças a 8–10 mm.

## Rodada 2
- VINCO – APROVO (folgas 1,0 mm em C e L nos 2 fundos; vincos terminam no corte; d auto 82 / 81,5 / 63). Obs.: kit 2 canecas (até ~900 g) em triplex no limite → modelos de kit em micro-ondulado E.
- CORTE – APROVO (arco R2 real, sem traços soltos no berço, pontes 6,00–6,28 e 11,18 entre furos).
- ARTE – APROVO (logo 118x20 visor redondo; 244x24 kit visor; 104 visor redondo → T1 97x65; posicao_pecas suficiente para o 3D).
- INVESTIGADOR – APROVO (modelos devem usar 130x98x102, não 128).

RESULTADO: APROVADA 4/4 em 2 voltas.
Fila: visor=coracao; alca_transporte (maleta); caneca cônica (d_topo ≠ d_base, furo na altura de apoio); teste do kit em triplex.
Modelos: MD-3236…MD-3260 (25, todos com teste OK no t do material; kits/chopp em micro-ondulado E t 1,5).
