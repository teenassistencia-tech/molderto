# Correções aplicadas (volta 2) – arquivos regenerados nos mesmos caminhos; teste automático OK em todos
## E0066 (P/M/G + inclinacao-8/-15)
1. Cola: "hot-melt ou selagem a quente (PE/PLA com PE/PLA; PVA não pega)" na montagem e nota.
2. Bissetriz do fole = contra-vinco nos 4 cantos (reverso: true no JSON, "VINCO REVERSO" na faca).
3. Lingueta TF: raiz wk = 35 (M); orelhas +1,5 mm de cada lado entre 3 e 4,5 mm da raiz (total 38; fenda 37x3 R1,5 -> orelha 0,5 mais larga por lado, entra inclinada); pescoço wk−2 até 6,5 mm; ponta wk−4; R1 transições, R2 raízes, R3 ponta; vinco parcial na raiz 29 mm (para 1 mm antes dos R2). Comprimento 12.
4. Abas laterais do topo: raiz recuada 1,4 mm (2t+0,5) de cada canto, chanfro 45 a partir dali.
5. Cantos côncavos 135° tampa/fole: arco R1,2 tirado só do fole.
6. PE (−x) = "Lateral direita", PD = "Lateral esquerda"; lingueta (com orelhas) = sem_arte escondido_aceita_sangria; área segura da TF começa 3 mm acima da raiz (y 15 vs raiz 12 no M).
7. alca=furos REMOVIDA (parede de 1 camada; reforço muda a estrutura) -> ideia.
## E0067 (12 combinações)
1. Dobradiça: degrau 0,4 e corte 1 mm removidos; alívio R1 (furo de canto aberto Ø2 centrado no canto da lombada) em cada ponta; vinco 1 mm mais curto em cada ponta (vinco_recuo). Alívio = sem_arte proibido R1,3. (Rampa 45° num degrau de 0,4 daria só 0,57 mm, por isso alívio.)
2. Raiz da lingueta R1 côncavo dos 2 lados; vinco LG 1 mm mais curto em cada ponta.
3. Lt 8–10 (M 10); aba Hf 12–15 = 0,4 parede (M 15); fenda 15 mm abaixo da borda, ponte 13,5, 23,7 mm do vinco do fundo; aviso "deixe folga >= Lt".
4. fecho=ima: fo = t+0,5+2 = 2,9 mm, capa 113,3 (M, era 111,3); meia-lua de dedo R10 x 6 mm no meio da borda da aba, quinas R2 (sem_arte proibido); ímã a 13 mm da borda (2 mm até a meia-lua); fecho=ima exige A >= 22.
5. C > 150: "Cartão triplex 350 g (obrigatório)"; fibra perpendicular à dobradiça na legenda/montagem.
6. Arte: capa sempre principal; com visor area_logo na faixa da moldura entre lombada e visor; aba frontal secundária; evitar_texto da frente = Hf + 1.
## E0065 fundo=123 (P/M/G; encaixado idêntico byte a byte)
1. Vinco AL1/AL2 em z = 2t (v0 = 2t/cos φ), só no fundo=123.
2. Boca FB = 2·ov + 1: P 27,4x13,9 / M 34,6x17,1 / G 45,4x20,3; lingueta 9,7 / 12,1 / 14,5.
3. Carga: lingueta < 12 mm -> 300 g, senão 500 g (montagem + JSON parametros.carga_max_g).
4. evitar_texto da FB recalculado pela geometria real dos ombros (2·ov).
