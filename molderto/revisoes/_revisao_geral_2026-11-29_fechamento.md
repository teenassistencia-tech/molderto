# Revisão geral – fechamento dom 29/11/2026 06h17

Escopo: estruturas aprovadas desde o último fechamento (E0054–E0074 + variações E0032 visor, E0011 alça, E0073 pescoço).
Amostra para a banca (4 agentes, 2 rodadas): E0011 alça, E0032 visor, E0055, E0058, E0063, E0065, E0067, E0069, E0071, E0072, E0073 pescoço, E0074.

## Varredura automática (código)
- 21 geradores E0054–E0074 rodados em ~470 tamanhos (P/M/G de cada + variações ±25–40% em C, L, A): 0 FALHOU, 0 travamento; fora dos limites = erro explicado. OK.
- Invenções: X0006 FALHAVA no teste automático com A entre 40 e ~47 mm (cola do fole fora do pouso da aba), embora o gerador aceitasse A >= 40. CORRIGIDO: limite A >= 50 (erro explicado). Tamanhos aprovados (120x120x50, 200x150x70, 280x210x90) iguais. X0005: OK (limite de escora já dá erro explicado).

## Rodada 1 → Rodada 2 (posição final)
- VINCO: nenhuma faca deixa de fechar/travar; sem erro sistemático. Final: E0058 e E0069 viram só TEXTO (aviso de material: E0058 cantos com 4–5 vincos + diagonal 180° em cartão com PE pode trincar → "caldo: cartão próprio para bandeja vincada / comida seca ou pastosa"; E0069 lingueta TR 180° e vinco reverso da alça paralelos à fibra → pré-dobra). E0072: +1 mm de folga em C e L na geometria (base C+t+1, L+t+1), altura não.
- CORTE: contornos válidos, nenhuma ponte < 3 mm. E0058 lingueta (140,45 só na linha da dobra, 139,0 a 0,7 mm) = região do raio da dobra → retirado (vinco concorda). `closed:true` sem repetir o 1º ponto = convenção do JSON (PDF/SVG fecham) → só anotar para o exportador DXF do site. Raio 0,5 mm na raiz dos dentes (E0071/E0073) e ≤ 1 mm na cúspide do coração = melhoria de prioridade baixa (vinco: não atrapalha se o vinco termina antes do raio).
- ARTE: orientação OK em todas, nenhum furo faltando no 3D, nada de arte em cola/visor. Final: tipo 'furo' na biblioteca (sangria 3 mm passando por cima de recortes/visores; hoje borda branca 0,4–1,1 mm em alça E0011, dedo E0058, meia-lua E0067) = acabamento, rodada própria com regressão + banca. Convenção única da face de BAIXO: topo do texto para a FRENTE (caixa tombada para trás); exceção peças sem frente (redonda, coração). Muda B de E0055, E0058, E0067, E0072 – mesma rodada da biblioteca. PNG da E0058: título cortado e seta sobre "LOGO AQUI" (legenda do PNG, arte certa).
- INVESTIGADOR: pacdora.com só mostra categorias (lista por JavaScript). E0069 IGUAL/MELHOR; E0073 IGUAL/MELHOR (observação dos discos retirada: 80 vértices no JSON); E0058 MELHOR nas instruções. Legendas dos PNGs sem acento e cotas/rótulos sobrepostos na E0073 (só o PNG de conferência). Prioridade REAL de tipos que faltam: 1) mailer com fita de abrir + fecho adesivo (ondulado); 2) berço/calço recortado para produto; 3) bandeja shelf-ready/PDQ; 4) porta-latas/garrafas 4 ou 6 com alça; 5) envelope rígido de papelão. Depois: caixa de brinquedo com visor e topo inclinado, cartela blister, blind box, display de chão, sacola com alça vazada. Rígidas (cinza revestido) fora: não são faca única.

## Resultado
Nenhuma faca reprovada; nada de "corrigir já". Fila para as próximas rodadas (ver ESTADO).
