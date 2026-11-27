# Lote da rodada 8 (26/11, 5h17)
Leia antes: /home/claude/Molderto/revisoes/_brief_banca.md (padrão, formato da resposta).
Código: /home/claude/Molderto/estruturas/molderto_prisma.py (gerador comum das caixas prisma, já aprovado na rodada 7 para hexagonal/fatia/octogonal;
NOVO nesta rodada: função visor_prisma no fim do arquivo), molderto.py (biblioteca e teste automático), molderto_pecas.py (visor da E0002 aprovada, para comparar).
Arquivos: /home/claude/Molderto/exemplos/<codigo>_<nome>_<CxLxA>[_variacoes].png/.svg/.json ; geradores em /home/claude/Molderto/estruturas/.
Teste automático (contorno, sobreposição plana, vincos, medidas, montagem 3D por planos, cola, arte dentro) passou em todos. Cartão 300-350 g, t = 0,4.

## E0034 Caixa pentagonal (5 lados) de tampa encaixada  [ESTRUTURA NOVA]
C = diâmetro do círculo que cabe dentro (2 × apótema interna), L = C, A = altura interna. Mesmo gerador prisma() da E0031/E0033.
Emenda no vértice entre Parede 5 e Parede 1; tampa articulada na Parede 1; lingueta entra por dentro da Frente (aresta 2, não vizinha da tampa);
3 abas de pó (Paredes 2, 4, 5). fecho = reta | reversa (tampa de baixo na Frente, lingueta de baixo entra na Parede 1). Dmax = min(0,42C; C/2 − 8).
Exemplos: E0034_caixa_pentagonal_60x60x60, _90x90x80, _140x140x100, _90x90x80_fecho-reversa,
          _90x90x80_visor-retangular, _140x140x100_fecho-reversa_visor-redondo, _140x140x100_visor-retangular, _70x70x90_visor-redondo.

## VARIAÇÃO NOVA "visor" nas prismas (E0031 hexagonal, E0033 octogonal, E0034 pentagonal)  [pedido do investigador na rodada 7]
visor = nao | retangular | redondo. Janela na Frente (parede onde entra a lingueta do topo), recortada (corte interno), acetato colado por dentro.
Regra: margem lateral m = max(10; 0,18 × largura da parede); topo da janela a Tk + 3 mm do vinco da tampa (a lingueta que desce por dentro não tapa a janela);
embaixo a Tk + 3 se a lingueta de baixo também entra na Frente (fecho reta), senão m. Mínimo 15 × 25 mm (senão o gerador recusa: ex. pentagonal 60x60x60 recusada).
Retangular com cantos R4; redondo = círculo inscrito no espaço. sem_arte: visor = proibido; logo continua na Frente (área segura fora da janela) ou na tampa.
Exemplos: E0031_caixa_hexagonal_90x90x80_visor-retangular, E0031_caixa_hexagonal_140x140x100_fecho-reversa_visor-redondo,
          E0033_caixa_octogonal_90x90x80_visor-retangular, E0033_caixa_octogonal_140x140x100_fecho-reversa_visor-redondo (+ as da E0034 acima).
Também mudou (cosmético): cotas da PNG/PDF das prismas com 1 casa decimal.
