# E0107 – Caixa de pipoca: variação alca=sim – revisão (13/12/2026 04h17)

## Variação
- alca=nao|sim (padrão nao: gerador idêntico ao aprovado – JSON e SVG conferidos byte a byte).
- alca=sim (construção E0077): as 2 laterais (LE/LD) ficam com borda reta e sobem numa perna central de largura wa = clamp(0,35 L; 18; 26), raiz côncava R10 (R12 com perna de 26), borda reta ao lado da perna >= 8 mm (L >= wa + 16).
- Vinco no topo da perna; ponta da alça (cantos R4) dobra 90° para dentro; comprimento half = (C + t)/2 + ov/2; ov = clamp(0,3 C; 27; 40).
- Perna da LD 1 t mais alta (pousa por cima). Cola no lado impresso da ponta AE (faixa da sobreposição, recuada 1,5 mm), proibida para arte.
- Vão livre para a mão acima das pontas/ondas Hf = clamp(0,4 C + 10; 40; 70); perna acima da lateral Ha = hp + Hf.
- 3D: planos extra y_alca (Hh + Ha) e y_alca_cima (+ t); bbox sobe até a alça; cobertura das faces continua só no corpo.
- Frente/Verso mantêm a boca escolhida (pontas | ondas | reta).

## Teste automático
- 70x45x120, 90x60x150, 110x75x190 (pontas) + 90x60x150 ondas e reta: OK, erro de montagem 0,40 mm (tol 0,90). 25 modelos MD-3461…MD-3485 testados OK.

## Banca
- Rodada 1: VINCO APROVO (sugestão ov mínimo 27 no P; com fibra vertical canal mais largo/vinco raso nos 4 vincos de canto), CORTE APROVO (R12 na perna de 26; aproveitamento ~62% → produção 2 por folha cabeça-com-pé), ARTE APROVO (menores: segura da AE a 0,5 mm da borda da AD; espinho de sangria herdado junto à abinha; para_cima -0.0), INVESTIGADOR APROVO (Pacdora tem "popcorn box with handle" em /tools/custom-popcorn-boxes, sem geometria pública; tipo comum de uso livre).
- Aplicado: ov mínimo 27; R12 só com perna 26; ficha com canal/vinco raso e 2 por folha cabeça-com-pé.
- Rodada 2: 4/4 APROVO. Corte pede, antes do layout de PRODUÇÃO, montar a imposição 2 por folha (180°) conferindo >= 3 mm entre contornos (não é da faca da estrutura; vai para a fila da biblioteca/site).

## Fila
- Investigador: alça com furo de mão (vazada), alça travada sem cola (lingueta/fenda como E0077 fecho=trava), reforço da alça, tampa.
- Biblioteca: imposição 2 por folha cabeça-com-pé; recuo da área segura em face coberta por sobreposição (2–3 mm); limpar espinho de sangria junto à abinha do fundo A60.
