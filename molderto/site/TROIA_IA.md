# IA no Molderto – TROIA + BANCADA (30/11/2026, noite)
Pedido do Paulo (21h14): ver a IA do Pacdora e dar veredito. NADA foi implementado.

## 1. O que o Pacdora faz com IA (TROIA, conta grátis, Chrome Teen)
- **Design de embalagem com IA** (pacdora.com/pt/ai-design): chat com "briefing guiado" (produto, marca, público, logo, tipo de caixa, estilo, cores). Em 30–50 s entrega 4 artes (1K, 1:1), cara de foto de estúdio, texto em português correto. Custa 10 créditos/imagem. Depois: "Aplicar na faca" (ele já sugere a faca), "Gerar mockup 3D", "Criar vídeo", baixar. Grátis sai com marca d'água "Pacdora AI". Falha vista: ignorou o estilo pedido (não saiu pastel).
- **Fundo com IA**: sobe foto do produto → remove o fundo sozinho → cena pronta, texto livre (400 caracteres) ou foto de referência; 2 ou 4 imagens por vez.
- **Vídeo com IA**: a partir do mockup 3D, cenas de 5–10 s, 480p no grátis.
- **Logo com IA**, pôster, busca de mockup por foto. Não achamos "upscale" nem "encontrar semelhante".
- **Planos (US$):** Grátis = 50 créditos uma vez só (≈5 imagens; imagens PÚBLICAS); Lite US$ 14/mês (300 créditos); Pro US$ 29/mês (3.000, "uso pessoal"); Negócios US$ 99/mês (10.000, único com licença comercial). Anual com −35% de Black Friday.
- Teste: 1 geração (−40 créditos; a conta ficou com 10). Nada comprado, baixado ou publicado.

## 2. Bancada (4 especialistas)
- **PRODUTO:** o cliente (confeiteira, gráfica, personalizados) usaria mais o que conserta a arte DELE: (1) **remover fundo** da foto/logo do WhatsApp; (2) **aviso de resolução + "melhorar para 300 dpi"** (logo pixelado é o problema nº 1 na gráfica). Depois: **estampa por texto** (padrão repetível: "bolinhas rosé", "safari") e **fundo/cena para o mockup** (Instagram). NÃO fazer gerador de logo (texto sai errado, não é vetor, risco de marca).
- **TÉCNICO:** dá para fazer dentro do Cloudflare que já usamos (Workers AI, ligação `AI`, sem chave externa). Caminho: editor → /api/ia (confere assinante + desconta crédito no D1 + limite por dia + filtro de marcas/conteúdo) → a imagem entra pelo mesmo caminho do "Enviar imagem" (editor e 3D não mudam). Não guardar a imagem (só um registro). Modelo: FLUX.2 klein (até ~1920–2048 px); estampa = tile repetido (nitidez sem limite); texto da arte = texto do próprio editor. Plano B para texto na imagem/4K: Ideogram. Esforço: MVP 2–3 rodadas; completo 6–8.
- **CUSTO** (US$ 1 = R$ 5,57): Cloudflare FLUX.2 klein ≈ R$ 0,01–0,12 por imagem (depende do modelo/tamanho; testar); remover fundo pode ser GRÁTIS no navegador ou ≈ R$ 0,10 por API. Assinante normal (20–30 imagens) ≈ R$ 0,50–2/mês; pesado com teto ≈ R$ 6. Cabe com folga nos R$ 49,90. Sugestão: Mensal 100 créditos/mês, Anual 150, 3 grátis para testar (com login), teto 30/dia, pacote extra de 100 por R$ 9,90. Custo total estimado: 50 assinantes ≈ R$ 90/mês; 200 ≈ R$ 285; 1.000 ≈ R$ 1.300.
- **JURÍDICO** (não é advogado): risco MÉDIO – vira ALTO sem filtro de marcas. Imagem feita só por IA provavelmente não tem direito autoral no Brasil (o cliente usa e vende, mas não impede cópia). Maior risco = marca/personagem (Disney, times) numa caixa que vai ser vendida → bloquear nomes no pedido + moderação do provedor + aviso "a responsabilidade é sua" + canal de denúncia. Não usar FLUX dev (a licença proíbe em serviço pago sem contrato); schnell/klein via Cloudflare, OpenAI e Google ok. Atualizar Termos e Privacidade (LGPD: provedor, transferência internacional, guardar pouco tempo). Europa (AI Act art. 50): marcar a imagem como IA nos metadados.

## 3. VEREDITO
- **FAZER JÁ (MVP, ~2–3 rodadas, depois do OK do Paulo):** (1) remover fundo da imagem enviada (no navegador, custo zero); (2) selo de resolução (vermelho/amarelo/verde) no editor + "melhorar resolução"; (3) **estampa/arte por texto** com briefing curto (produto, estilo, cores) → 4 opções → "Aplicar na caixa" no editor/3D que já existe; só assinante (grátis: 3 testes com marca d'água). Imagens privadas (argumento contra o Pacdora, onde no grátis são públicas).
- **FAZER DEPOIS:** fundo/cena para o mockup, vídeo, histórico de gerações.
- **NÃO FAZER:** gerador de logo.
- **O QUE DEPENDE DO PAULO:** (a) dizer "pode fazer"; (b) no Cloudflare: plano Workers Paid (US$ 5/mês, ~R$ 28) se ainda não tiver – o cartão é dele; a ligação `AI` eu faço no painel; (c) aprovar o texto novo dos Termos/Privacidade (se possível, um advogado olhar); (d) só se quiser modelo premium (Ideogram/OpenAI): conta + cartão + chave colada por ele.
- Antes de lançar: testar a qualidade das estampas e o tamanho máximo real no Cloudflare.
