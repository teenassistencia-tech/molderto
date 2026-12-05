# Revisão E0010 + VISOR (Caixa de pizza com janela na tampa) – 05/12/2026 00h17

Variação nova: `visor=nao|retangular|redondo` – janela no topo da TAMPA (micro-ondulado E t 1,5; testado t 1,5/1,2/0,6). Construção do visor da E0008 (aprovada 04/12) com regras de PIZZA: tampa ≥ 300 → ponte da dobradiça ≥ max(30; 8% da tampa) e janela ≤ 40% (empilhamento de 5–10 caixas); 200–300: dobradiça 20+t, laterais ≥ 25, janela ≤ 45%. Filme PET próprio para alimento 0,2–0,25 mm (janela + 8 mm), colado por DENTRO com dupla face acrílica ≥ 90 °C ou hot-melt de alta temperatura, só em filete na sobra. Respiro=sim recomendado (passo de montagem); visor com respiro=nao → aviso "só comida fria". Faixa da logo na FRENTE da tampa (area_logo até a área segura). visor=nao IDÊNTICO (JSON+SVG, 3 tamanhos).

Exemplos: exemplos\E0010_caixa_pizza_{250x250x40,300x300x45,350x350x45}_visor-{retangular,redondo}, 200x200x30_visor-retangular, 150x150x30_visor-redondo, 300x300x45_respiro-nao_visor-retangular (.pdf/.svg/.png/.json). Teste automático OK em todos.

## Rodada 1
- VINCO: REPROVO (retangular 300/350) – ponte da dobradiça 21,5 com vão ~254 transversal à onda torce; janela 45% afunda no empilhamento; hot-melt comum amolece com pizza quente; respiro obrigatório com visor.
- CORTE: REPROVO – flecha do redondo 0,0104 em 300/350; seta "para cima" da Tampa dentro da janela (sai com o refugo).
- ARTE: APROVO – ressalvas: seta no visor; "TAMPA" de cabeça para baixo vs para_cima; area_logo do retangular mais estreita que a do redondo.
- INVESTIGADOR: APROVO – comum de mercado (pizza box / window box); Pacdora tem pizza box, hexagon pizza box with window, mailer with window; nossa igual/melhor (parede dupla, filme, montagem).

## Aplicado
- Tampa ≥ 300: dobradiça max(30; 8% Ty) = 30 mm; janela ≤ 40% (300: 194 x 199,3; 350: 219 x 238,3).
- Redondo com flecha 0,009 (múltiplo de 4 pontos).
- BIBLIOTECA molderto.py: `_seta_fora_furo` – seta "para cima" que cairia num furo vai para a ponta da faixa da logo (PDF e SVG). Só muda facas onde a seta caía no visor (conferido: E0008 visor=nao idêntico; E0008 visor muda só o path seta_caixa_T).
- area_logo até a área segura; montagem com cola resistente a calor + respiros abertos; aviso com respiro=nao.

## Rodada 2
- VINCO: APROVO (dobradiça 30, janela 40%/32–34%, pontes laterais 57–72,5, filme 22 da dobradiça e ≥ 67 da lingueta). Ressalva: 150 com dobradiça 16,5 (aceitável < 200).
- CORTE: APROVO (flecha 0,0087–0,0097; seta 27–110 mm fora do recorte; visor=nao idêntico).
- ARTE: APROVO (area_logo com 5,75 de folga da área segura, 4,0 do visor; seta certa).
- INVESTIGADOR: APROVO.

RESULTADO: APROVADO (4/4, 2 voltas). Modelos MD-2686…MD-2710 (25, testados em t 1,5 e 1,2).

## Pendências de biblioteca
Nome do painel na faca segue a folha, não o para_cima ("TAMPA" invertido) – só guia. Regerar exemplos com visor das outras estruturas (E0006/E0008/E0019/E0027/E0095…) para a seta sair do visor.
## Fila (investigador)
Janela com tamanho/posição livres; formatos oval/hexágono/fatia; pizza hexagonal e triangular (fatia).
