# Banca Molderto – informações comuns (leia antes de avaliar)

Molderto = site brasileiro de facas (moldes planificados) de embalagem, paramétricas, para gráficas rápidas, plotters de recorte
e pequenos negócios. Cada estrutura sai de um gerador próprio. O cliente final vai colocar logo/arte direto na caixa no site.
Faca errada gera reembolso: seja rigoroso e concreto (cite painel, medida em mm e a correção).

## Padrão da faca (aprovado pelo dono)
- Escala 1:1, mm. Vista pelo LADO EXTERNO (impresso). Corte = linha contínua vermelha (CMYK 0/100/100/0) 0,2 mm.
  Vinco = tracejado ciano (CMYK 100/0/0/0) 0,2 mm. Cola = verde claro (tracejado verde = cola no verso da aba).
  Nomes dos painéis em cinza; cotas e legenda fora da faca; tudo vetor.
- C × L × A = medidas INTERNAS. Vinco a vinco = interna + espessura t. Material: cartão ~300–350 g, t = 0,4 mm.
- Folga de encaixe 0,5–1 mm em cartão. Desconto de espessura nas dobras (vincos escalonados por camada).
- Arte: sangria 3 mm para fora do corte, margem de segurança 3 mm para dentro; no JSON cada face imprimível tem polígono,
  "para_cima" (direção na faca plana que fica para cima com a caixa montada), área segura, face principal da logo, e lista "sem_arte".

## Arquivos (pasta /home/claude/Molderto/exemplos/)
Para cada estrutura e tamanho há: `<codigo>_<nome>_<CxLxA>.png` (conferência, 150 dpi, com cotas e legenda de montagem),
`.svg` (1 unidade = 1 mm, camadas arte/cola/vinco/corte/textos), `.pdf` e `.json`.
JSON: `pecas[].paineis[]` (id, papel, poligono, pai, dobra{eixo, angulo}), `corte` (contorno, internos, extras), `vincos`, `cola`,
`arte`, `teste_automatico` (já passou: contorno fechado, sem sobreposição plana, medidas, montagem 3D virtual com espessura zero).
Você pode ler os PNG (ferramenta Read), os JSON/SVG, e escrever pequenos scripts Python (shapely/numpy instalados) para medir.
NÃO altere nenhum arquivo. Não leia a pasta `revisoes/` além deste arquivo.

## Formato da resposta (em português, objetivo)
Para CADA estrutura, um bloco:
`### E0NNN – VEREDITO` (APROVO ou REPROVO; o investigador usa IGUAL / MELHOR / FALTA)
- Problemas (numerados, cada um com: onde, medida, por que é problema, correção proposta com valor). Marque cada um como
  [BLOQUEIA] (impede aprovar) ou [MELHORIA] (pode aprovar sem).
- Ideias de melhoria/variações (curto).
Máximo ~250 palavras por estrutura. Só REPROVE por defeito real que faria a caixa não fechar, rasgar, não cortar ou sair com arte errada.
