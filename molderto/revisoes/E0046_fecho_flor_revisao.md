# E0046 Caixa de fecho flor (tampa de pétalas): revisão da banca (27/11/2026, rodada das 2h17)

Exemplos: 50x50x50, 70x70x90, 100x100x120 (cartão, t = 0,45). Teste automático OK (erro de montagem 0,45 mm, tolerância 0,95).

## Rodada 1
- **VINCO, REPROVO.** O texto mandava girar no sentido horário, mas o lobo invade a parede seguinte V→LE→F→LD, o que dá giro ANTI-HORÁRIO visto de cima. A trava estava fraca: flecha 0,16 deixava só 5,7 mm de sobreposição no 50×50. Pediu flecha de 0,20–0,22, ponta além do centro e 350 g para C ≥ 90.
- **CORTE, APROVO com ressalvas.** O V de 55° entre pétalas tinha canto vivo sobre o cruzamento dos vincos: pediu alívio R1–1,5. Apontou uma lasca de 21,8°/0,45 mm no encontro Verso/Lateral esquerda/aba de pó e cantos de 90° sem raio na base da Frente com a aba de pó.
- **ARTE, REPROVO.** O campo `visivel` das pétalas não era transladado no JSON (bug da biblioteca). Ideias: para_cima nas pétalas e selo pequeno opcional na pétala da Frente.
- **INVESTIGADOR DO PACDORA.** Estrutura comum de mercado (flower/petal lock), livre para fazer igual. Não há faca pública equivalente no Pacdora. Ficou igual ao mercado. Faltam variações: fundo automático, base retangular, janela/gota para fita, presets.

## Correções aplicadas
- Montagem: anti-horário (V, LE, F, LD).
- Flecha do lobo de 0,20. Com 0,21 o lobo já passaria 0,1 mm do canto da parede.
- Alívio em gota R1 no fundo de cada V entre pétalas.
- Material: 300 g, e 350 g para C ≥ 90.
- Biblioteca: `Piece.translate` agora move `so_cor_info['visivel']`.
- Pétalas com para_cima (0,1), da parede para o centro.

## Rodada 2
- Vinco, corte e arte concordaram com os outros pareceres e com o que não foi aplicado. **APROVO** dos três.
- Investigador: IGUAL ao mercado. As faltas são variações futuras.

## Discordâncias e decisão
- **Ponta além do centro (vinco):** não aplicada. As 4 pontas cruzariam sem ordem definida no catavento. O furinho de 2–3 mm no centro é normal no fecho flor. Vinco concordou.
- **Lasca de 0,45 mm e cantos de 90° (corte):** vêm da peça de fundo encaixado da biblioteca e também existem na E0002/E0003. Viraram PENDÊNCIA DE BIBLIOTECA, para corrigir todas juntas. Corte concordou, com a condição de ficar registrado.
- **Decisão:** APROVADO.

## Ideias anotadas
Fundo automático, base retangular (C≠L), selo opcional na pétala da Frente, recortar o `visivel` pelo polígono da pétala, janela ou gota para fita, aviso quando a pétala for muito maior que a altura.

## Teste físico
O furinho do centro fica pequeno? A flor segura apertando o centro em 300 g?
