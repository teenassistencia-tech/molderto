# Rodada 4 – volta 2 da banca (pareceres da volta 1 + correções já aplicadas e testadas)
Arquivos regenerados em /home/claude/Molderto/exemplos/ (mesmos nomes). Teste automático OK em todos.

## LOTE A
### Pareceres volta 1
- VINCO: E0015 APROVO (melhoria: aviso onda C/BC acima de C=350; LD = L+t/2 estético). E0016 APROVO (maiores + t/2 p/ vão real de 2 mm; avisar chapa).
  E0018 APROVO (c0 = t+1 = 4 mm; cola recuada t+1; folga total 4 mm; onda paralela a L; tampa total fica ~t acima da mesa).
- CORTE: E0015 APROVO (fundo da fenda em meia-lua R = s/2; avisar folha > 1000 mm / emenda dupla). E0016 APROVO (mesma fenda; CAMADAS centro = 1,5t → A+3t; folha).
  E0018 APROVO (c0 = t+1; estender PE/PD t/2 contra fresta visual; cola t+1; uma faca por peça).
- ARTE: E0015 APROVO (margem 5 mm junto ao vinco no ondulado; fresta de 2 mm no fundo-centro). E0016 APROVO (liberar logo no topo TF; fresta; margem 5 mm).
  E0018 **REPROVO** [BLOQUEIA]: paredes do fundo oferecidas inteiras para arte, mas a tampa cobre a parte de cima (tampa total cobre tudo).
- INVESTIGADOR: E0015 IGUAL/MELHOR (falta 3D, escolha de onda, DXF; ideia furo de alça). E0016 IGUAL/MELHOR (Pacdora não tem 0204; avisar consumo de chapa).
  E0018 IGUAL/MELHOR (Pacdora não tem telescópica 0301; faltam meia-lua de dedo na tampa, furo de alça, versão sem cola 0320/caixa de sapato).
  Todos comuns de mercado. Faltam no catálogo: FEFCO 0302 sem cola (caixa de sapato), família 04xx (0401 livro, 0420/0421/0426), display de balcão, travesseiro, 0501.
### Correções aplicadas (consenso das melhorias de baixo custo + o BLOQUEIA)
1. rsc (E0015/E0016): fundo da fenda em meia-lua R = s/2 = 3 mm tangente ao vinco (vinco cheio de x[i] a x[i+1]).
2. E0016: CAMADAS centro = 1,5 → altura vinco a vinco A + 3t; abas maiores (L+t)/2 − 1 + t/2.
3. E0015: aviso "topo aberto não trava as paredes: acima de C = 350 ou com peso, onda C/BC".
4. Biblioteca: legenda de todas as facas mostra "folha mínima" (planificado + 16 mm) e o formato (A4/A3/SRA3/33x48/A2/66x96/72x102/chapa).
5. E0018: c0 = t + 1 = 4 mm e cola recuada t + 1 = 4 mm (só quando t ≥ 1; cartão continua como aprovado); folga total máx(2; 1,3t) = 3,9 mm;
   onda paralela a L; aviso da tampa total. ARTE: paredes do fundo agora só têm área segura na faixa visível (vinco da base até Hw − (altura da tampa + 1,5t)),
   a parte coberta vai para sem_arte tipo "evitar_texto" (só cor); com tampa total (faixa < 12 mm) as paredes do fundo saem das faces de arte.
   Ex.: 300x220x100 tampa 50 → área segura da PF do fundo y 57,5–98,5 (41 mm).
### Ficou como ideia (não aplicado): margem 5 mm junto a vinco no ondulado; logo no topo da 0204; cor nos 10 mm centrais das abas internas;
   PE/PD + t/2; faca separada por peça; emenda dupla; furo/alça vazada; meia-lua de dedo na tampa; escolha de onda; 0302/04xx/display/travesseiro/0501.

## LOTE B
### Pareceres volta 1
- VINCO: E0017 APROVO (Lateral deveria ter A + t → Hh = A + 5t). E0001 **REPROVO** [BLOQUEIA]: cola do fundo no lado impresso da aba do Verso, mas a ordem
  (Frente e depois Verso por cima) deixa a cola para fora → trocar a ordem; melhorias: base da aba de cola em 45°, recuo 1 mm nas abas do fole, tira de cartão no reforço.
  E0019 **REPROVO** [BLOQUEIA]: espessura L não descontada nas abas (sobreposição real cai 2L) → hb += L, ht += L, ws += L/2 e teste hb+ht−H−2L ≥ 4;
  melhorias: cola 3 mm da borda livre; alívio de 1 mm nos cantos da Frente.
- CORTE: E0017 APROVO (degraus 0,4/0,8 mm no contorno; vão de 1 mm entre aba de pó e aba externa → 1,5–2 mm; folha mínima).
  E0001 **REPROVO** (só alça vazada) [BLOQUEIA]: ponte de papel acima do oblongo 6–14 mm e mão não passa em C pequeno → topo do recorte a 20 mm do vinco,
  exigir T ≥ 50 (A ≥ 250) e w ≥ 80 (C ≥ 134), reforço colado obrigatório; melhoria: aba de cola até o topo do reforço como na v1.
  E0019 APROVO (ws = mín(0,18W; 0,4H; 40) para caber na folha; fio do papel).
- ARTE: E0017 APROVO (rótulo LOGO no visor; nota "lida tombando a caixa para trás"; abas com espaço curto). E0001 APROVO (fundo: BV e BF visíveis → só cor;
  reforço aparece na boca → só cor; tirar diagonais do pé da área segura). E0019 **REPROVO** [BLOQUEIA]: parte da área segura da aba de baixo fica sob a aba de fechar.
- INVESTIGADOR: E0017 MELHOR (geometria) / falta 3D, fita de abrir, bico dosador, furo de pendurar. E0001 FALTA: alça torcida/cordão com área de colagem,
  alça em arco, fundo SOS sem alça, cartão de fundo, tamanhos P/M/G. E0019 FALTA: presets DL/C6/C5/C4/quadrado, aba redonda/carteira, janela, trava sem cola, envelope-luva.
  Todos comuns de mercado.
### Correções aplicadas
1. E0017: Hh = A + 5t (Lateral vinco a vinco = A + t, conferido no teste); abas de pó recuadas 1,5 mm de cada lado; notas de arte (topo de pé; fundo lido tombando para trás; espaço curto).
2. E0001: ordem do fundo trocada: abas dos foles → aba do Verso (faixa verde fica para fora) → cola → aba da Frente por cima (a Frente fica por fora, coerente com o só-cor);
   aba de cola com base a 45° (0,2)→(−G, G+2) e SUBINDO até o reforço (parte de cima dobra 180° com o reforço e cola por dentro dele, como a v1);
   abas do fole recuadas 1 mm; BV e BF em só-cor; reforço em só-cor (interno visível); triângulo das diagonais do pé = "evitar_texto" (sai da área segura);
   alça vazada: topo do recorte a 20 mm do vinco da boca (espelho no reforço), só aceita T ≥ 50 e w ≥ 80, reforço colado obrigatório; tira de cartão recomendada > 1 kg.
3. E0019: abas somam L (hb, ht + L; ws + L/2), assert hb + ht − H − 2L ≥ 4 (testei 150x3x80, 100x5x100: OK); ws = mín(0,18W; 0,4H; 40) na aba reta
   (bico mantém 0,22W e agora exige cartão ≥ 120 mm e largura ≥ 1,3 × altura, senão o gerador recusa); cola 3 mm da borda livre da lateral;
   abas começam 1 mm para fora dos cantos da Frente (furinho de canto ~2×3 mm, normal; teste de cobertura 100% fora desses cantos);
   área da aba de baixo coberta pela aba de fechar = "evitar_texto" (só cor, sai da área segura); fio do papel na legenda; mínimo cartão 80 × 50.
### Ficou como ideia: degraus de 0,4/0,8 mm (mesmo padrão das tampas encaixadas aprovadas); cola nas abas de pó; fita de abrir, bico dosador; alça torcida/arco,
   fundo SOS, cartão de fundo; presets DL/C5/C4, aba redonda, janela, trava sem cola, envelope-luva; reservar área dos Correios na frente do envelope.
