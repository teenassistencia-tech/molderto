# Vitrine – mockups 3D das caixinhas (site\tools\vitrine)

Gera a foto de cada caixa MONTADA (3/4, sombra suave, fundo #F2F0EB) com arte de "marca fictícia" inventada em código.

```
cd site\tools\vitrine
npm install                      (three 0.160 + fontes @fontsource, licença OFL; playwright já vem no ambiente)
python mockup_dados.py ..\..\py ..\..\catalogo.json dados            (todas)   | ... dados E* | MD* | MD-0001
python fontes.py                  (copia os .woff2 das fontes para fonts\ e gera fonts.css)
node lote.js dados full 600,1200 [ids|E*|MD*]   -> full\<ID>.webp (600, cards) e full\<ID>_1200.webp (página do modelo)
python folha.py saida.png full\a.webp full\b.webp ...                (folha de conferência)
```
No site: `mockups\<ID>.webp` (600) e `mockups\g\<ID>.webp` (1200). ID = MD-0001 ou E0002 (estrutura, tamanho do meio).

- `mockup_dados.py`: roda o gerador Python, dobra (Piece.fold3d) e salva painéis + matrizes + faces de arte (para_cima, principal, área segura), cola, furos.
- `arte.js`: ~55 kits de marca inventados por tema (doce, choco, pizza, lanche, café, cosmético, joia, moda, festa, natal, bebida, horta, pet, papelaria, tech, envio, geral). Tema pela palavra no nome do modelo; kit e paleta escolhidos pelo hash do id. Ícones e padrões vetoriais próprios.
- `render.js`: desenha a arte na faca plana (logo de pé na face principal, nada na cola), usa a faca como UV e fotografa com three.js.
- `ajuste.js`: ajustes por estrutura (caixa deitada `up:'n'`, encaixe tampa+fundo / luva+gaveta, cone/saia enrolados, travesseiro estufado, divisória em grade).
- Nomes inventados: NÃO usar marcas reais nem nomes parecidos com marcas famosas.
