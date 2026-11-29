# E0072 Envelope de papelão para livro (book wrap) – banca 28/11/2026 22h17

Estrutura: faca em cruz sem cola de montagem. Base C+t x L+t; Frente (A+1,5t) com aba de topo de baixo (L−1); Costas (A+2,5t) com Tampa (Lb−3) fechada por 2 faixas de fita autoadesiva no verso; paredes de ponta (A+t/2) estreitadas t por lado, com abas de ponta (0,35C até 80 mm) que deitam sobre o livro. Exemplos 160x110x20, 230x160x30, 300x220x50 (t 1,5 onda E) e 210x148x15 (cartão 0,6). Teste automático OK (inclui extremos 80x60x10 e 450x350x100 t 3).

## Rodada 1
- VINCO – REPROVO: abas=nao não segura as pontas (livro escapa); texto da onda contraditório; borda da tampa rente à quina da Frente engancha no transporte (Lb−3 e 2 faixas de fita); A > 50 deve forçar onda B.
- CORTE – REPROVO: degrau de t na quina da base = canto côncavo vivo (chanfro 45° + vinco da ponta recuado); R2 nos cantos de 135° das abas de ponta; onda "paralela a L"; nesting em colunas alternadas (~85%); nicks 0,4 e canal 1,2/0,8.
- ARTE – APROVO: notas na Base (texto com a caixa virada pelo eixo C) e nas laterais baixas; desenhar area_logo no PNG (biblioteca).
- INVESTIGADOR – IGUAL ao mercado, MELHOR que o Pacdora (não tem book wrap dedicado; mais próximo FEFCO 0409, "Book Box" só rígida). FALTA: vincos múltiplos de altura, fita de rasgo, fecho de encaixe, proteção de canto. Norma "família FEFCO 04", sem cravar número. Estrutura comum.

## Correções
abas=nao removida (erro explicado); canal da onda paralelo a C (texto); Wt2 = Lb − 3 + 2 faixas de fita (borda e 40 mm); A > 50 com t < 2,5 = erro; chanfro 45° na quina da base + vinco da ponta recuado t+1 (ondulado) / t+0,5 (cartão); R2 nos cantos 135°; ficha_faca (nicks, canal, nesting); notas de arte; cobertura da tampa (Panel.cover) até a Frente para o teste 3D.

## Rodada 2
- VINCO – APROVO. Mantém onda paralela a C (vincos longos são os mais carregados; parede baixa cruzando a onda racha/tábua de lavar).
- CORTE – APROVO. Retira a sugestão de onda paralela a L e concorda com o vinco; pontes nas abas e tampa, não nas quinas chanfradas.
- ARTE – APROVO. Pendência: texto do material no cartão (corrigido depois) e area_logo desenhada no PNG (biblioteca).
- INVESTIGADOR – IGUAL/MELHOR. "85%%" no JSON (corrigido). Prioridade da próxima variação: vincos múltiplos de altura; depois fita de rasgo; depois fecho de encaixe.

ACORDO: APROVADO (4/4). 26 modelos MD-1655 a MD-1680 (onda E, A <= 50).
Ideias: vincos múltiplos de altura (prioridade), fita de rasgo, fecho de encaixe, proteção de canto, versão onda B para A > 50 como modelos com t 3 (o CSV não tem coluna t).


# Variação alturas=2|3 (vincos múltiplos de altura) – banca 28/11/2026 23h17
Vincos extras paralelos à base nas 4 paredes a −k·passo (passo 10; mínimo 6t). Exemplos 160x110x20 alt-2, 230x160x30 alt-3, 300x220x50 alt-3 (onda E); extremo 450x350x100 t 3 alt-3 (passo 18). Teste automático OK.

## Rodada 1
- VINCO – REPROVO: a primeira versão tinha uma "saia" vincada na tampa que descia na Frente; na posição baixa a saia passava da Frente (230x160x30 alt-3: 17 > 12,25), o vinco caía na quina (faltavam 2t) e a saia curta enganchava; passo mínimo 6t (vincos das pontas cruzam a onda); conferir cada posição.
- CORTE – APROVO: vincos borda a borda sem recuo; pré-dobrar hD/hE, canal 1,2; faixa da saia no limite; fita depois do corte.
- ARTE – REPROVO: visivel da Frente não descontava a saia; faixa das Costas acima do vinco baixo deita no topo; logo desloca até dz; 3D só altura cheia.
- INVESTIGADOR – IGUAL ao mercado (Uline, Bags Unlimited, Crown), MELHOR que o Pacdora (não tem multi-depth). Falta: fita rasga-fácil, 2ª fita de devolução, número das alturas, passo 12,7. Estrutura comum.

## Correções
Saia eliminada: tampa sem vincos e encurtada dz; aba de baixo encurtada dz; fitas pousam na aba de baixo em toda altura (assert); checks por posição; passo mínimo 6t (padrão sobe para 6t com onda B); arte: Frente visivel Hf−dz, Costas acima do vinco baixo evitar_texto, faixa de T1 à vista visivel_so_cor (cor da tampa); ficha_faca com pré-dobra e fita após corte.

## Rodada 2
- VINCO – APROVO (muda de opinião). Ressalva: teste 3D em cada altura numa próxima versão da biblioteca.
- CORTE – APROVO. Eliminar a saia foi melhor que corrigir a distância.
- ARTE – APROVO com correção obrigatória pequena: 'faixa_visivel' de T1 em coordenadas locais → trocado para 'visivel' (a biblioteca desloca); conferido no JSON (y 86–99 no 160x110x20).
- INVESTIGADOR – IGUAL/MELHOR; tampa lisa encurtada é como o mercado fecha. Apontou passo < 6t com onda B → padrão do passo agora max(10; 6t).

ACORDO: APROVADO (4/4). 8 modelos MD-1681 a MD-1688.
Ideias: número das alturas impresso junto dos vincos; fita rasga-fácil; 2ª fita de devolução; passo 12,7; teste 3D por altura.

## Correção estrutural +1 mm de folga – banca 29/11/2026 09h17 (2 voltas) – APROVADA 4/4
**Mudança**
- Base vinco a vinco: C + t + 1 e L + t + 1 (antes: C + t e L + t), ou seja, 0,5 mm de folga por lado.
- Ficha com canal = régua + 1,5 t: onda E ~3 mm; cartão 0,6 ~1,6 mm.

**Pareceres**
- VINCO: APROVO. Conferiu que Wt1, Wt2, as paredes de ponta (Lb − 2t), a fita e as alturas 2/3 acompanham. Recomendou declarar que as abas de ponta apertam ~t/2 o livro na altura (He = A + t/2); a frase foi incluída na ficha, sem mexer na geometria.
- CORTE: APROVO. Comparou painel a painel: tudo cresce exatamente 1 mm, sem lasca nem canal novo.
- ARTE: APROVO. As áreas seguras crescem +1 mm e os para_cima ficaram idênticos.
- INVESTIGADOR: IGUAL/MELHOR. O Pacdora não tem book wrap.

**Testes**
- Os 34 modelos (MD-1655 a MD-1688) passam no teste automático.
- Exemplos regenerados.
