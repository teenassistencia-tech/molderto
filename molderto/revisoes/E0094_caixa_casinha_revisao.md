# E0094 – Caixa casinha (telhado de 2 águas) – revisão da banca (03/12/2026 03h17)

Teste automático: OK em todos os exemplos e nos 25 modelos (t do material 0,40/0,45); erro de montagem 0,64 mm (tol 0,95).
Exemplos: 70x50x60, 100x70x90, 150x100x120 (base), 70x50x60 janelas, 100x70x90 janelas+porta, 150x100x120 automático+janelas+porta.

## Rodada 1
- VINCO: APROVO c/ ressalvas – contra-vinco da porta sem traço próprio; telhado da frente +t/2 → +t; LD sem +t (aba de cola por dentro, ok).
- CORTE: REPROVO – pontas do corte da porta sem alívio (rasgo na dobradiça); base da porta a 5 mm do vinco do fundo (automático); olho de boi omitido sem nota; obs.: cortes de 0,45 na base da Frente herdados do fundo aprovado (E0038).
- ARTE: REPROVO – params.porta/janelas em referencial diferente da faca/SVG; sangria na faixa de 2 mm da aba de cola (padrão da biblioteca, aceito na r2); nota do olho de boi; sugerir degrau/varanda sob a porta.
- INVESTIGADOR: APROVO – desenho comum de mercado; Pacdora só tem house-shaped gable box com alça (= E0038); a nossa é superior. Sugestões: chaminé, furo de fita, beiral de neve, kit de tamanhos.

## Correções
- Ganchos anti-rasgo R1,5 virados para fora nas 2 pontas do corte da porta; base da porta ≥ 8 mm do vinco do fundo.
- Telhado da frente = hipotenusa + t (cumeeira rente sobre o telhado de trás).
- params.porta/janelas transladados junto com o layout (mesmo referencial dos painéis no JSON).
- Nota: olho de boi OMITIDO quando o oitão é pequeno (olho_de_boi=false); nota da porta sugere degrau/varanda só no fundo encaixado.

## Rodada 2
- VINCO: APROVO (pendência de biblioteca: traço próprio para contra-vinco extra).
- CORTE: REPROVO → gancho a 0,30 mm da ponta do contra-vinco; correção: contra-vinco 3 mm para dentro (folga 1,86 mm) → APROVO.
- ARTE: APROVO (nota da porta condicional ao fundo – aplicado).
- INVESTIGADOR: APROVO.

## Resultado: APROVADA (vinco, corte, arte e investigador).
