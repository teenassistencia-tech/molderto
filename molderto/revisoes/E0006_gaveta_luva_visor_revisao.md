# Revisão E0006 + VISOR (Caixa gaveta com janela na luva) – 04/12/2026 03h17

Variação nova: `visor=nao|retangular|redondo` – janela no TOPO da luva para ver o produto dentro da gaveta; filme (acetato/PET 0,1–0,15 mm, janela + 8 mm, cantos chanfrados 2 mm) colado por DENTRO do Topo antes de fechar o tubo. Faixa da logo à ESQUERDA da janela (leitura com o comprimento na horizontal, para_cima = -x). visor=nao IDÊNTICO ao aprovado (JSON+SVG+PDF, 3 tamanhos + recorte=nao).

Exemplos: exemplos\E0006_gaveta_luva_{100x60x25,120x80x35,200x120x50}_visor-{retangular,redondo}.(pdf|svg|png|json). Teste automático OK em todos e em t 0,3/0,4/0,45/0,5.

## Rodada 1
- VINCO: REPROVO – filme a 3,00 mm exatos da meia-lua (±1 mm de colocação enrosca); folga de altura 1,0 − filme − fita = 0,65; contorno/cola do filme não desenhados; pontes de 12 mm no 200x120x50 (Topo afunda).
- CORTE: APROVO c/ correções – TP sem interiors no JSON (janela em corte.extras/furos_painel); cantos R3 com 4–5 segmentos (flecha 0,058); path do visor sem id no SVG.
- ARTE: APROVO – visor em furos_painel do TP, area_logo dentro da área segura e livre da meia-lua; recomendado: furo da sangria 3 mm para dentro do visor.
- INVESTIGADOR: APROVO – comum de mercado (windowed drawer / sleeve box with window), igual ou melhor que o Pacdora (que não escolhe formato da janela); faltam janela na lateral/na gaveta, formas livres, puxador, parede dupla.

## Aplicado
- Filme a >= 5 mm das bocas e da meia-lua (janela a max(M+1; r_meia_lua+13) das bocas); check grava o valor medido.
- Com visor a folga de altura da luva = 1,3 mm (vão = A + t + 1,3).
- Janela a 15 mm dos vincos quando a luva tem mais de 100 mm de largura (12 nas menores).
- Cantos R3 da janela com 12 segmentos por canto (flecha < 0,01; o fillet da biblioteca limita a 5 → arco feito no gerador); redondo com flecha <= 0,01 e pontos em 0/90/180/270°.
- Montagem: faca com borracha de expulsão no visor; filme 0,1–0,15, chanfro 2 mm, centrado, cola só na sobra (fita fina ou PVA/hot-melt); params visor_mm e filme_visor_mm.
- Não aplicado (convenção da biblioteca, igual E0002/E0013/E0019/E0092/E0093/E0071): painéis sem interiors – recorte em corte.extras + arte.furos_painel.

## Rodada 2
- VINCO: APROVO (filme a 5,00 mm; vãos 26,7/36,7/51,7 = A+t+1,3; pontes 15 no G). Ressalva: contorno/cola do filme = pendência de biblioteca.
- CORTE: APROVO (janela fechada, SVG/JSON/PDF batem, pontes >= 12/13 mm). Pediu tirar o limite de 5 segmentos no canto → FEITO no gerador (12 por canto) e arquivos refeitos; teste OK.
- ARTE: APROVO. Pendência aceita: sangria termina no corte da janela/meia-lua (filete branco até ~0,5 mm em fundo escuro).
- INVESTIGADOR: APROVO.

RESULTADO: APROVADO (4/4, 2 voltas). Modelos MD-2586…MD-2610 (25, testados em t 0,4/0,45/0,5).

## Pendências de biblioteca (todas as facas com visor; rodada própria com regressão)
sangria 3 mm para dentro do furo; id do visor no SVG; contorno do filme + anel de cola desenhados (fora das camadas de corte); fillet com mais segmentos em raio pequeno (flecha <= 0,01).
## Fila (investigador)
janela na lateral da luva e na frente da gaveta; janela em forma (coração/oval/arco); puxador de fita na gaveta; gaveta parede dupla com janela (E0027); divisória/berço.
