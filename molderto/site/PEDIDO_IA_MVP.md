# PEDIDO IA – MVP (Paulo disse "Sim" em 30/11 22h54)

Base: TROIA_IA.md (veredito da bancada). Fazer o MVP **no plano GRÁTIS do Workers** (FLUX.2 klein 4B não exige plano pago; cota grátis = 10.000 neurons/dia, ~90–100 imagens 1024²). NÃO assinar nada, NÃO colocar cartão.

## O que fazer (em ordem, pode levar 2–3 rodadas)
1. **Remover fundo** da imagem enviada no editor – no navegador, custo zero (modelo leve em WASM/ONNX ou equivalente). Botão "Remover fundo" ao lado de "Enviar minha arte".
2. **Selo de resolução** no editor (verde/amarelo/vermelho conforme dpi real na peça) + dica "use imagem maior". O "melhorar resolução" por IA fica para depois se não couber.
3. **Estampa/arte por texto**: briefing curto (produto, estilo, cores) → 4 opções → "Aplicar na caixa" (mesmo caminho do "Enviar imagem"; editor e 3D não mudam).
   - Rota /api/ia no _worker.js com ligação `AI` (Workers AI, @cf/black-forest-labs/flux-2-klein-4b ou o klein disponível; NUNCA FLUX dev).
   - Confere login/assinante no D1; créditos: Mensal 100/mês, Anual 150/mês; não assinante logado = 3 testes com marca d'água; teto 30/dia por conta; tabela nova no D1 (ia_uso).
   - Filtro de marcas/personagens no pedido (Disney, Marvel, times, marcas famosas…) + aviso "a responsabilidade pelo uso é sua".
   - Não guardar a imagem gerada no servidor (só o registro de uso). Marcar como IA nos metadados.
   - Estampa = padrão repetível (tile) para não depender de resolução.
   - pt/en/es.
4. A ligação `AI` no painel da Cloudflare (Workers & Pages → molderto → Configurações → Ligações) pode ser feita pelo Chrome Teen. Se o sistema de permissões bloquear, anotar e avisar o Paulo para clicar.
5. **Termos e Privacidade**: escrever o texto novo (IA, provedor Cloudflare, transferência internacional, guarda mínima, responsabilidade do usuário sobre marcas) num arquivo `TERMOS_IA_RASCUNHO.md` para o Paulo aprovar. **Lançar a IA para o público só depois do OK do Paulo nos Termos**; até lá, publicar só na PRÉVIA (previa.molderto.pages.dev) ou escondida.
6. Testar qualidade das estampas e o tamanho máximo real; registrar no log.

## REGRA FIXA (todas as rodadas, a partir de agora)
Conferir no painel da Cloudflare o uso do **Workers AI (neurons/dia)** e de **requisições do Workers/dia**. Se em 2 dias seguidos o uso de IA passar de ~70% dos 10.000 neurons, ou as requisições passarem de ~70.000/dia, ou aparecer erro de limite (429/5035/"daily limit"), **AVISAR O PAULO** que chegou a hora de assinar o Workers Paid (US$ 5/mês) – ele é quem assina, com o cartão dele. Anotar no log a medição de cada dia.

## AVISAR O PAULO PARA TESTAR (pedido dele 30/11 22h55)
Assim que a versão de teste com a IA estiver publicada na PRÉVIA (previa.molderto.pages.dev) e conferida, mandar ao Paulo UMA PushNotification + mensagem curta: link direto de uma caixa na prévia + o que testar (1. remover fundo, 2. selo de resolução, 3. estampa por texto se já estiver pronta). Anotar no log "PAULO AVISADO PARA TESTAR" para não repetir.

## FEITO (30/11 23h05, pela conversa principal)
Ligação Workers AI **já criada** no Pages "molderto": nome da variável `AI`, em **Production e Preview** (Configurações → Bindings). Vale a partir da próxima implantação. Não precisa refazer.

## OK DO PAULO (30/11 23h13) – "ok! pode fazer"
1. **Termos/Privacidade da IA: APROVADOS pelo Paulo.** Escrever o texto (rascunho em TERMOS_IA_RASCUNHO.md para ele poder reler) e publicar junto com a IA. Lançar a IA ao público depois que ela passar no teste da prévia (o Paulo testa quando for avisado) – não precisa esperar outro OK dos Termos.
2. **Workers Paid já ASSINADO pelo Paulo (30/11 23h03).** Sem limite diário de IA; mesmo assim manter teto 30/dia por conta e prévias pequenas (4 opções baixas, só a escolhida em tamanho grande). A REGRA FIXA de avisar sobre plano pago está CUMPRIDA – passa a ser só: anotar o gasto do dia e avisar se passar de US$ 2/dia.
3. **E-mail de recuperação de senha: OK para usar contato@molderto.com** como remetente (pendência antiga do registro). Pode configurar (ex.: Cloudflare Email Service / Email Routing). Senha/código de verificação continuam com o Paulo.

## FEITO 30/11 23h20 (conversa principal, Paulo presente)
- **Cloudflare Email Sending ATIVADO para molderto.com** (registros DNS cf-bounce MX/SPF/DKIM + _dmarc criados pelo próprio assistente da Cloudflare; reputação "Healthy"). Falta só no código: ligação `send_email` (ou API Email Sending) no Pages/worker e o fluxo "Esqueci a senha" mandando código de contato@molderto.com (ou nao-responda@molderto.com). Testar mandando para teenassistencia@gmail.com.

## PADDLE – preparar o site para a verificação (pedido 30/11 23h25)
A Paddle (vendors.paddle.com, "02 Verify your account") exige no site, ANTES do Paulo enviar a verificação: Termos de Serviço, Política de Privacidade e **Política de Reembolso (Refund Policy)** públicas (pt/en/es; criar reembolso.html / en/refund), preços no site batendo com o catálogo da Paddle, e **e-mail de contato visível na página inicial** (contato@molderto.com no rodapé). Fazer isso na próxima rodada e publicar; depois avisar o Paulo em 1 linha que já pode fazer a verificação da Paddle (dados pessoais e da empresa são dele).
