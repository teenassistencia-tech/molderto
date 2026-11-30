# E0082 Caixa envoltório 5 painéis (itens longos) – banca 29/11/2026 16h17 (2 voltas + volta final da arte)

Estrutura: five panel folder / five panel wrap (família FEFCO 04, tipo 0409/0410), papelão ondulado, peça única: Costas | Fundo | Frente | Tampa | Aba de fechamento (por fora das Costas). Cabeceiras: parede de ponta do Fundo (por fora), abas de pó das laterais (por dentro), aba da Tampa (por fora da parede). fecho=fita (padrão) | cola (tubo colado na fábrica, carrega pela ponta). Exemplos 300x60x40 e 600x100x60 (onda E), 1000x150x100 (onda B), 600x100x60 fecho-cola; extremos 150x30x20 t1 e 1500x400x300 t5 testados. Teste automático OK em todos.

## Rodada 1
- VINCO – REPROVO: altura sem desconto de espessura (Frente A+t dava altura interna A−t; Tampa inclinada sobre as Costas; parede de ponta t/2 acima da Tampa). Correção: Frente A+2t+1, Costas Frente−t, parede de ponta A+t/2+1, aba de fechamento Frente−3, abas de pó Costas−4t. Obs.: furinho t×t nas quinas verticais (estético), dizer que não tem trava própria, onda C/BC para C>1200 ou >5 kg.
- CORTE – APROVO com ressalvas: R1/R1,5 no fundo das fendas; R2 no canto livre das Costas; pontes 0,4 (E) / 0,6–0,8 (B/C) a cada 150–200 mm + 1 por aba de cabeceira; aviso de formato de máquina para peça > 1600 mm. Aproveitamento 87–93%.
- ARTE – REPROVO: sangria do Fundo invadia a faixa visível (3 mm) das Costas, que é só cor da aba; fecho=cola sem área 'proibido' sob a cola; notas de fita.
- INVESTIGADOR – IGUAL/MELHOR: Pacdora tem só página rasa (fefco-0409, fecha com fita, sem cabeceiras detalhadas). Estrutura comum (Fibrebox FPF / grupo 04; Rajapack, Kite, PakFactory, Rush). Falta (opcional): fecho sem fita, fita de rasgo, furo de gancho, cartão para pequenos. Número: Pacdora/varejo europeu usam 0409; Fibrebox chama FPF de 0410.

## Correções
Alturas do vinco aplicadas; R2 nas Costas; ficha com pontes e R1 opcional (faca de aço) no fundo das fendas; parametros.avisos para peça grande; biblioteca: so_cor_info.barra_sangria (faixa só-cor visível bloqueia a sangria da vizinha); fecho=cola: Costas 'proibido'; notas de fita em AF/TE/TD; montagem "sem trava própria"; material onda C/BC; texto onda F/N para t ~1.
Não aplicado (acordo dos 4): R1 na geometria do fundo das fendas (criaria corte no prolongamento do vinco; mantém fundo reto, lição E0072); recuo t+1 do vinco da parede de ponta mantido.

## Rodada 2
- VINCO – APROVO (altura interna A+1, coerente com L+1 e C+1).
- CORTE – APROVO (pediu texto de material para t 1 → corrigido).
- ARTE – REPROVO: no A pequeno (CE/CD só cor) faltava 'visivel' + barra_sangria → corrigido; volta final: APROVO (conferido com shapely nas 7 variantes).
- INVESTIGADOR – IGUAL/MELHOR. Prioridade da próxima variação: fecho=trava (lingueta na aba de fechamento / abas da Tampa), depois fita de rasgo.

ACORDO: APROVADO (4/4). 25 modelos MD-1991 a MD-2015.
Ideias: fecho=trava sem fita (prioridade), fita de rasgo, furo de gancho (five panel hanger), versão cartão para tamanhos pequenos, chanfro t/2 para fechar o furinho das quinas.


## 29/11/2026 19h17 – variação nova fecho=trava (fecha sem fita)
Proposta (fila do investigador): 2 linguetas (3 se comprimento >= 700) na borda da Aba de fechamento, com pescoço de 3 mm, entram em fendas cortadas sobre o vinco Costas/Fundo e deitam por dentro sobre o Fundo.
Rodada 1: VINCO reprovou (vinco da lingueta no plano médio do Fundo: a lingueta batia no Fundo; fenda curta do lado das Costas; lingueta embaixo do produto tirava altura útil). CORTE aprovou (obs.: trava segura só por atrito; ombro de retenção opcional). ARTE aprovou com ressalva (pedaço da fenda na faixa visível das Costas não virava furo no 3D). INVESTIGADOR: IGUAL/MELHOR (fornecedores públicos só mostram abas sobrepostas com fita); ideias: dedeira para abrir, fita de rasgo.
Correções: vinco da lingueta em yT1+HF−t (Ha = HF−t−3); fenda de −(2t+1) a +(t+1), largura lingueta + 1 mm por lado, R2, vinco interrompido 1,5 mm; ll = max(15, 2t+13) (deita >= 12 mm depois da fenda); HF = A+3t+1 (HV e Hf sobem t); furos da fenda também na faixa visível das Costas (so_cor_info V 'furos').
Rodada 2: VINCO aprovou; CORTE aprovou; ARTE reprovou só por coordenada (furos gravados em 'furos_painel', que não acompanha a translação) -> corrigido para 'furos' (padrão E0061) -> ARTE aprovou.
RESULTADO: APROVADA (3/3 + investigador). Modelos MD-2040 a MD-2049. Ideias: ombro de retenção 1,5 mm/lado (fenda continua pescoço+2), dedeira, fita de rasgo.
