# Lote da rodada 7 (26/11, 4h17) - caixas PRISMA (base poligonal) de tampa encaixada
Leia antes: /home/claude/Molderto/revisoes/_brief_banca.md (padrão, formato da resposta).
Código: /home/claude/Molderto/estruturas/molderto_prisma.py (gerador comum NOVO das 3), molderto.py (biblioteca; NOVO teste 3D por planos
quaisquer: _secao5_planos), molderto_pecas.py (tampa encaixada retangular E0002 aprovada, para comparar: fecho_tampa/_dust_canon).
Arquivos: /home/claude/Molderto/exemplos/<codigo>_<nome>_<CxLxA>[_fecho-reversa].png/.svg/.json ; geradores em /home/claude/Molderto/estruturas/.
Teste automático (contorno, sobreposição plana, vincos na divisa, medidas, montagem 3D por planos inclinados, cola no alvo, arte dentro) passou em todos.
Cartão 300-350 g, t = 0,4.

Regras do gerador comum (molderto_prisma.prisma):
- Polígono interno da base + t/2 para fora = vinco a vinco das paredes. Altura tampa a tampa = A + 2t; abas de pó vincam 1t abaixo da tampa (como E0002).
- Corpo: N paredes + aba de cola (G = 8..15 mm, chanfro, recuo 1 mm das pontas, cola recuada 2 mm do vinco) na borda esquerda da Parede 1, gruda por dentro da última parede;
  dobra da aba = ângulo externo do vértice da emenda.
- Tampa (topo e fundo): polígono da base com as arestas laterais recuadas e = t/2 + 0,5 e a aresta da lingueta recuada t; chanfro de entrada H1 = 3 mm junto do vinco
  (casco convexo do vinco até a linha recuada em 3 mm). Lingueta: Tk = max(10; min(20; 0,7 raio inscrito + 5; 0,45 A)), cantos de cima R = min(0,6 Tk; 0,2 do comprimento), estreita 1 mm por lado.
  Sem trava (fendas) nesta versão.
- Abas de pó nas outras paredes: célula da aresta (pontos mais perto dela que das outras arestas), 0,8 mm de folga de cada lado da bissetriz, t + 1 da parede da lingueta
  (a lingueta desce entre a aba e a parede), altura máx. Dmax, cantos de cima R2. Aba vizinha da parede da tampa NA FACA: borda abre cunha em V >= 15° em relação à borda da tampa.
- fecho = reta (tampa de baixo na mesma parede da de cima) | reversa (tampa de baixo na parede da lingueta de cima).
- Arte: todas as paredes (para cima = topo); logo na parede da lingueta ("Frente"); tampa: para cima = da frente para trás; fundo: invertido.

## E0031 Caixa hexagonal (sextavada): C = interna entre faces (L = C), A. Tampa na Parede 1 (trás), lingueta na Frente (oposta), 4 abas de pó.
   Exemplos: E0031_caixa_hexagonal_60x60x60, _90x90x80, _140x140x100, _90x90x80_fecho-reversa.
## E0032 Caixa fatia de bolo/torta (triangular isósceles): C = comprimento interno ponta→costas, L = largura interna nas costas, A. Tampa articulada na Lateral esquerda,
   lingueta por dentro da Lateral direita, aba de pó só nas Costas; emenda no canto Costas/Lateral esquerda. Exemplos: _110x80x70, _125x100x80, _150x120x90, _125x100x80_fecho-reversa.
## E0033 Caixa octogonal (oitavada): C = interna entre faces, A. Tampa na Parede 1, lingueta na Frente (Parede 5), 6 abas de pó.
   Exemplos: E0033_caixa_octogonal_70x70x60, _100x100x80, _160x160x100, _100x100x80_fecho-reversa.
