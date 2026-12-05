# E0018 + VISOR – Caixa de papelão tampa e fundo (telescópica, FEFCO 0301) com janela no topo da tampa
Rodada 05/12/2026 05h17 (noite 04–05/12). Variação visor=nao|retangular|redondo (combina com tampa=auto|total|altura). visor=nao IDÊNTICO ao aprovado (SVG comparado P/M/G: só o título muda).

## Motivo
O CATALOGO.csv já anunciava "visor=... (visor 05/12)" na E0018, mas o gerador não tinha o parâmetro (inconsistência). Fila item "visor na E0018". Investigador: Pacdora só tem "window box" genérico; tampa e fundo com visor é produto muito vendido no Brasil (uso livre).

## Regras (_visor no gerador)
- Borda das paredes do fundo por dentro do topo da tampa, com o fundo deslocado ao máximo: laterais xbf = 2t + folga + 2t + t (parede+aba da tampa, folga, parede+aba do fundo, margem); Frente/Verso ybf = t + folga + t + t.
- Filme (janela + 8 mm por lado) >= 3 mm além dessa borda (banca vinco r1: 2 → 3 mm).
- Pontes laterais >= 15 (25 se tampa > 200); ondulado: janela <= 45% do topo; tira do Verso >= largura/10; faixa da logo junto da Frente >= 20 mm e terminando >= 8 mm antes da janela (banca arte r1).
- Retangular: cantos r 4 (t>=1) e emenda no meio do lado do Verso; redondo: flecha 0,008/rr (banca corte r1), segmentos múltiplo de 4.
- Montagem: borracha de expulsão <= 3 mm da lâmina, bisel central, cortar o visor ANTES do contorno; fita dupla face <= 0,15 contínua como padrão (hot-melt alternativa); PET 0,3 se janela > 250 mm.

## Banca
- R1: VINCO APROVO (ressalvas: folga 2→3 mm; fita dupla face; borracha/bisel). CORTE APROVO (flecha 0,009→0,008; internos antes do contorno; id do visor). ARTE APROVO (area_logo dentro da zona 3–8 mm do filme → 8 mm; id/data no SVG). INVESTIGADOR APROVO (comum; sugere janela na frente, oval/coração, 20x20x7).
- Aplicado tudo o que é do gerador; teste automático OK em todos.
- R2: VINCO APROVO, CORTE APROVO, ARTE APROVO, INVESTIGADOR APROVO → APROVADA 4/4.

## Teste
Exemplos 200x150x80, 300x220x100, 400x300x150 (retangular/redondo), 300x220x100 tampa total, 200x150x60/200x200x70/120x100x50 t1,5, 150x120x60: todos teste=OK. Modelos MD-2761…MD-2785 (25) testados com t 3 e 1,5: 50/50 OK.

## Pendências de BIBLIOTECA (todas as facas com visor)
id/data no SVG do visor e da area_logo; emitir furos internos antes do contorno no SVG/trajetos_faca.

## Fila (investigador)
Janela na parede da frente; formatos oval/coração; visor no fundo.
