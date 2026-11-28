# E0063 Caixa sanduiche triangular com visor (wedge) - banca 28/11/2026 13h17
Prisma de triangulo retangulo DEITADO (molderto_prisma): triangulos = laterais com tampa encaixada (presas nas Costas, lingueta na Base),
aba de po na Frente (hipotenusa) com janela embaixo e faixa da logo em cima; aba de cola na Base gruda por dentro das Costas.
Variacoes: visor=retangular|nao; fecho=reta|reversa. JSON: parametros.posicao_uso + para_cima_3d [0,0,-1] (caixa deitada).
## Rodada 1
- VINCO: REPROVO - montagem do fecho=reversa errada (tampa direita presa na Base, lingueta nas Costas); lingueta sem folga junto da emenda (parede + aba de cola ~0,6 mm).
- CORTE: REPROVO - raiz da lingueta no lado das Costas sem recuo (chanfro 0,4 inutil em faca de aco), raiz do lado da ponta com canto 92,9 vivo, ponta 45 da tampa viva, canal 1,05 mm na reversa.
- ARTE: APROVO - para_cima de todas as faces confere com a caixa deitada (fold3d), esquerda/direita certas, logo 47x64 mm (125) acima da janela. Detalhes: sangria em mitra da ponta de 45 (biblioteca), seta do PNG sobre o furo.
- INVESTIGADOR: IGUAL/MELHOR (Pacdora: triangle polygonal box / sandwich, sem janela citada). Falta: trava mortise sem lingueta, abertura pelas costas, display com apoio, picote de abrir. Estrutura comum.
## Correcoes
Lingueta reconstruida (_raiz_lingueta): vinco comeca 0,5 mm do canto + arco concavo R1 ate recuo 1,5 (2,5 na ponta externa); raiz do lado da ponta com arco R1;
ponta aguda 45 da tampa cortada 1 mm (cantos 112,5; cobertura do teste 3D = tampa cheia); montagem conforme o fecho.
## Rodada 2
VINCO APROVO (folga 1,5-2 mm; canal da reversa >= 2,6). CORTE APROVO (ressalva: degraus de t e chanfro de 0,83 a faca de aco faz reto). ARTE APROVO (sangria da ponta caiu para 3,6 mm). INVESTIGADOR de acordo; prioridade: trava mortise + picote no wedge, depois flip-top livro/escada.
## Resultado: APROVADO (4/4). 24 modelos (MD-1390 a MD-1413).
Pendencias de BIBLIOTECA anotadas: sangria em mitra nas pontas agudas (join round ou mitre_limit em _art_faces); seta "para cima" do PNG sobre furo/nome; hachurar evitar_texto no PNG.
