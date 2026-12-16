# E0131 – Porta-folheto de balcão ou parede – revisão da banca (15/12/2026 04h17)

**Status: APROVADO 4/4** (vinco, corte, arte, investigador) em 2 rodadas. Corte e investigador condicionaram o "aprovo" a UMA correção (área de logo invertida em folheto baixo e largo); corrigida depois da rodada 2 e conferida pela varredura, sem nova leitura deles. Sem protótipo físico: montar 1 A4 cheio (3,1 kg) antes de tiragem.

Gerador: `estruturas\E0131_porta_folheto.py` (usa E0029 como base do fundo automático). C 70–320, L 35–80, A 120–330, t 0,4–0,7.
Exemplos: 104x42x212 (t 0,45), 153x42x212 (t 0,5), 216x47x299 (t 0,6), 104x42x212 furo=parede, 104x42x212 testeira=nao. Teste automático OK; varreduras finais de 1.001 + 995 combinações aceitas, 0 falhas.

## Rodada 1
- VINCO – APROVO: sem colisões, espessuras certas; pior caso de equilíbrio é com 3 a 5 mm de folhetos encostados nas Costas (cerca de 2 a 2,5 graus para trás); pediu aviso, cola entre os furos, prensar o vinco de 180.
- CORTE – APROVO: menor V 23 graus, raios >= 1,5; par invertido aproveita 77 a 82%.
- ARTE – REPROVO: rótulo da testeira sob a seta; LOGO AQUI encostado na seta (G); interior cru não avisado.
- INVESTIGADOR – APROVO: tipo comum de mercado; não achou porta-folheto nas páginas públicas do Pacdora que viu (não afirmar que não existe). Pediu frente ajustável e frente mais alta no A4.

## Aplicado
Rótulo "arte de cabeça para baixo"; nome/logo/seta separados; triplex verso branco e avisos; cola em T entre os furos; fita dupla face ou parede na montagem; parâmetro tomba_com_4mm_de_folhetos_graus; frente=auto|mm (0,42 A; 0,5 A para A >= 260).

## Rodada 2
- VINCO e ARTE: APROVO. CORTE: APROVO a faca, com pendência no gerador. INVESTIGADOR: REPROVO por 1 item: 36 falhas "logo F" em 1.001 (folheto baixo e largo com recorte de dedo); "corrigido isso, é APROVO, sem nova rodada".
- Correção: raio do dedo limitado a 0,25 da Frente e área de logo com no mínimo cerca de 20 mm de altura.

## Fila
- Bolso de cartão de visita; versão micro-ondulado para A4; pé/cavalete para não depender de fita; entalhe da testeira a 60 graus; arcos verdadeiros no SVG e "recebe cola" legível (biblioteca).
