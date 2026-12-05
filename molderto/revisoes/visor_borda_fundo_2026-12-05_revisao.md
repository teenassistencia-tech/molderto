# Correção 05/12 02h17 – regra "borda do fundo × filme" nas tampas e fundos com visor
Origem: lição da E0026 + visor (05/12 01h17): em tampa que veste o fundo, a borda das paredes do fundo encosta por dentro do topo da tampa; o filme/acetato do visor tem de ficar >= 2 mm além dela com o fundo deslocado ao máximo.

## Conta por estrutura
- E0007 / E0061 (bandeja ECMA B, cantos colados; filme = janela + 6, colado ANTES de armar): borda do fundo vai de 1,5t (parede + aba da tampa) até 1,5t + folga + 2t = **3,5t + folga** a partir do vinco do topo. Moldura m = max(10; 0,12·menor lado; **8 + 3,5t + folga**). Antes era max(10; 0,12·menor lado) → em tampa com menor lado < ~87 mm a folga filme–borda ficava 1,6 mm.
- E0071 / E0092 / E0093 / E0095 (faixa facetada + dentes; acetato = janela + 6, colado DEPOIS sobre os dentes): borda do fundo de t/2 até t/2 + folga + 2t (parede + aba de emenda) = **2,5t + folga**. Moldura m = max(10 ou 11; 0,07C; **8 + 2,5t + folga**). No t padrão (0,4) nada muda; só muda com t >= 0,5 (E0093/E0095) ou t > 0,6 (E0071/E0092).
- Teste automático novo em todas: "filme/acetato a >= 2 mm da borda do fundo deslocado ao máximo" (tolerância 0,05 mm de discretização nos contornos poligonais).

## Regressão (116 modelos com visor das 6 estruturas, t padrão)
- 116/116 teste OK. SVG (corte/vinco) IGUAL em 111; MUDOU em 5 (janela 0,4 mm menor por lado):
  - MD-1414 E0061 80x80x35 ret: 63,8 x 44,54 → 63,0 x 44,14
  - MD-1415 E0061 115x80x35 ret: 98,8 x 44,54 → 98,0 x 44,14
  - MD-1419 E0061 80x80x35 red: Ø44,54 → Ø44,14
  - MD-1619 E0007 70x70x40 red: Ø37,54 → Ø37,14
  - MD-1621 E0007 100x80x40 red: Ø44,54 → Ø44,14
- JSON de todos ganha 1 linha no teste_automatico (a medida nova). visor=nao: sem mudança (código só roda com visor).
- Exemplos regerados: E0061_caixa_bombom_berco_80x80x35_visor-retangular/redondo (PDF/SVG/PNG/JSON). Os outros exemplos têm o mesmo corte.
- Banca: não convocada – mudança de folga (janela −0,8 mm em 5 modelos pequenos), não estrutural; nenhum vinco/aba/dobra mudou.
- Observação (já existia, fora desta correção): E0071 150x140x50 com t 0,6 acusa "dentes D16/D17 saem da base" (mesmo falso positivo que a E0093 corrigiu com _revisa_dentes). t 0,6 está fora do material indicado (250–350 g); fica na fila.
