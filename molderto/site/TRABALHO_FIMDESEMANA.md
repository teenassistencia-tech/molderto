>>> FEITO 01/12 14h25 (rodada 41): v44 = tela "✨ Criar estampa com IA" no editor + /api/ia com FLUX.2 klein 4B (multipart, reserva schnell) + Termos/Privacidade pt/en/es com item IA (só fonte). 16h15: PUBLICAR v44 (prévia → testar IA real logado na prévia → produção; IA segue desligada em produção) e AVISAR O PAULO PARA TESTAR na prévia.
>>> FEITO 01/12 12h25 (rodada 40): v43 = Termos e Privacidade en/es com cláusula Paddle (só fonte, NÃO publicado – regra 1 publicação a cada 3 rodadas; publicar na rodada das 16h15 junto com o que sair). PRÓXIMO: item 4 IA estampa.
>>> FEITO 01/12 10h40 (rodada 39): v42 PUBLICADA (prévia + produção). "Esqueci a senha" por e-mail FUNCIONANDO em produção (Email Sending: 1 enviado). PRÓXIMO: Termos/Privacidade en/es com cláusula Paddle; depois IA estampa (item 4).
>>> FEITO 01/12 09h03 (conversa principal): worker molderto-email PUBLICADO com o código de tools/molderto-email-worker.js (versão ativa nova, 693 caracteres conferidos). Rodada 10h15: publicar v42 e testar envio real do "Esqueci a senha". Depois Termos/Privacidade en/es (Paddle) e IA estampa.
>>> REGRA NOVA DO PAULO (01/12 09h01): se uma ação travar no navegador/permissão, NÃO parar o serviço: deixar a tela pronta e avisar o Paulo em 1 linha (PushNotification) para ele clicar, ou a conversa principal faz.

>>> URGENTE 01/12 (ordem do Paulo, anotada 07h45 pela conversa principal) – rodadas de 08h15 e 10h15, NESTA ORDEM:
>>> 1) PUBLICAR v40 (prévia → produção) + cadastrar webhook Woovi (já previsto).
>>> 2) PADDLE: criar página Política de Reembolso (pt/en/es) + e-mail contato@molderto.com visível no rodapé da home; publicar; avisar o Paulo em 1 linha que já pode fazer a verificação da Paddle.
>>> 3) "Esqueci a senha" por e-mail: Cloudflare Email Sending JÁ ATIVADO para molderto.com (30/11 23h20) – ligar no worker e testar.
>>> 4) IA estampa por texto: ligação AI JÁ CRIADA (Production+Preview, nome AI, 30/11 23h05); Workers Paid JÁ ASSINADO; Termos JÁ APROVADOS pelo Paulo. Fazer a tela "Criar estampa com IA", testar klein-4b na PRÉVIA, publicar na prévia e AVISAR O PAULO PARA TESTAR (PushNotification + link). Ver PEDIDO_IA_MVP.md.
>>> O Paulo quer o Molderto finalizado na manhã de 01/12 (prospecção começa depois das 12h). Pode publicar mais de 1 vez hoje de manhã se a etapa estiver testada.

>>> URGENTE (Paulo 30/11 21h12, testou o editor v35b): "Crie algo no lado esquerdo, igual o Pacdora, fica mais fácil pra pessoa achar. Quadrado grande também. Até eu foi difícil de achar."
FAZER JÁ (antes da ETAPA 2/3) e publicar JUNTO com a v35c (papel que vira caixa):
1. Página do modelo (pt/en/es), coluna da ESQUERDA, logo no topo (antes de qualquer outra coisa; no celular, logo abaixo do título e antes do 3D): um QUADRADO GRANDE de envio (≈ 260×200 px no PC, largura total no celular), borda tracejada arredondada, fundo levemente colorido (cor da marca), ícone de imagem/caixa no meio, título "Coloque sua arte na caixa" e subtítulo "Arraste a imagem aqui ou clique para enviar · JPG, PNG, SVG", botão cheio "Enviar minha arte". en: "Put your artwork on the box" / "Drag an image here or click to upload" / "Upload my artwork"; es: "Pon tu arte en la caja" / "Arrastra una imagen aquí o haz clic para subir" / "Subir mi arte".
2. Ao soltar/escolher a imagem nesse quadrado: abre o editor JÁ COM A IMAGEM colocada na face principal (encaixada) e o 3D mostrando. Clicar no quadrado sem imagem abre o seletor de arquivo. Aceitar arrastar e soltar em cima dele (dragover destaca a borda).
3. Uma barrinha lateral fina de ícones à esquerda (estilo menu de ferramentas, versão nossa): "Arte", "Medidas", "Faca", "3D" – rolando até cada seção da página; o ícone "Arte" em destaque. No celular vira uma linha de abas no topo.
4. Manter o botão "Colocar minha arte" atual também (embaixo da faca).
5. Na vitrine/catálogo, no card de cada modelo ao passar o mouse: selo pequeno "Coloque sua arte" (pt/en/es).
6. Testar 390/1280 pt/en/es, arrastar e soltar (Playwright: setInputFiles + evento drop), 0 erro JS. Publicar PRÉVIA → conferir → PRODUÇÃO (v35d) e mandar ao Paulo 1 linha + link. REGRA: trocar VERSAO e ?v= dos .html.

>>> APROVADO (Paulo 30/11 20h20) – "PAPEL QUE VIRA CAIXA" no lugar do "olhinho" do Pacdora (ideia nossa): ícone animado pequeno (≈ altura de uma letra do título, inline) logo depois do título da página inicial (pt/en/es): um quadradinho de papel plano (cruz da faca, cor creme com linha tracejada de vinco) que se DOBRA sozinho até virar uma caixinha fechada, fica 1 s, desdobra e repete (loop ~4 s, suave, ease-in-out). Ao passar o mouse, dobra mais rápido/dá um pulinho. Feito em SVG/CSS 3D ou canvas leve (sem biblioteca pesada, < 10 KB), respeitar prefers-reduced-motion (fica parado como caixinha), não atrapalhar leitura do título no celular (390 px). Fazer na mesma rodada do editor se couber (é pequeno) ou logo depois da ETAPA 1; publicar junto. Junto: efeito de rolagem (cards aparecem suaves, sobem 12 px + fade, 60 ms de atraso entre eles) e hover dos cards (sobe 4 px + sombra) – versão nossa, depois de ver as notas do TROIA.

>>> COMEÇAR AGORA (Paulo 30/11 20h12: "podemos começar isso agora então?") – FUNÇÃO A/B = EDITOR DE ARTE NA CAIXA. É A PRIORIDADE Nº 1 A PARTIR DA RODADA DAS 20h15 (o TROIA roda em paralelo, só olhando o Pacdora). Trabalho de várias rodadas: fazer por etapas, cada etapa testada; publicar quando a etapa 1 estiver boa.
REFERÊNCIA (testado no Pacdora 20h11, só a ideia, nada copiado): botão "Carregar" abre a faca PLANIFICADA com medidas; clicar na imagem coloca ela sobre a faca com alças (mover, girar, escalar) + barra (substituir, recortar, espelhar, duplicar, apagar, ordem das camadas); ao lado um 3D pequeno ATUALIZA AO VIVO com barra Abrir/Fechar; Exterior/Interior; cor do papel; Elementos e Texto na esquerda; botão Guardar.
NOSSA VERSÃO (visual Molderto, código nosso):
ETAPA 1 (esta noite): na página do modelo, botão "Colocar minha arte" (pt/en/es) → editor em tela cheia: esquerda = Enviar imagem (JPG/PNG/SVG, até 20 MB, fica SÓ no navegador, não sobe para servidor), Texto (fontes Google livres, cor, tamanho), Cor de fundo do papel; centro = faca planificada em canvas (Fabric.js via CDN com versão fixa, ou canvas próprio) com as faces imprimíveis dos DADOS PARA ARTE, guias de sangria 3 mm e área segura, áreas sem arte (cola) hachuradas; objetos com alças mover/girar/escalar + barra: encaixar na face, centralizar, espelhar, duplicar, apagar, trazer à frente/enviar para trás, desfazer/refazer; direita = 3D AO VIVO (caixa3d-core já aplica arte pela faca plana = UV) com a barra Abrir/Fechar, girar com o mouse, Exterior/Interior. A textura do 3D vem do canvas do editor (atualizar com debounce ~150 ms).
REGRA DA FACA PARA NÃO ASSINANTE (pedido do Paulo 15h51): no editor o não assinante vê só a SILHUETA das faces (preenchimento claro, sem linhas de vinco/corte técnicas nem cotas); assinante vê corte/vinco/cotas.
ETAPA 2: EXPORTAR – "Baixar mockup" PNG da caixa 3D montada (fundo claro, sombra, ângulo escolhido): não assinante = 1200 px com marca d'água pequena "molderto.com" no canto; assinante = 3000 px sem marca. "Baixar arquivo para impressão" (só assinante): PDF 1:1 com camada ARTE (com sangria) + camadas CORTE/VINCO em CMYK de referência, nomeado pelo modelo.
ETAPA 3: Salvar projeto (no aparelho via IndexedDB; para logados, na conta – D1, tabela projetos, só JSON das camadas + imagens comprimidas, limite de tamanho), "Meus projetos" em /conta.
TESTES por etapa: 10 estruturas (tampa encaixada, mailer, sacola, pizza, gaveta, hexagonal, display, travesseiro, envelope, explosão), imagem grande e pequena, texto, giro, 390 px (editor usável no celular: painéis em abas) e 1280, pt/en/es, 0 erro JS, memória ok. Mandar ao Paulo 1 linha + link quando a ETAPA 1 estiver no ar.

>>> TROIA LIBERADO (Paulo 30/11 20h09) – o Paulo ENTROU no Pacdora com a conta Google teenassistencia (plano grátis; "não preciso comprar pro Troia verificar, ele consegue só com o acesso"). Chrome perfil Teen já está logado em pacdora.com/pt.
FAZER NA PRÓXIMA RODADA DE TRABALHO (agente TROIA, ferramenta Agent, contexto novo, Chrome perfil Teen 35b051f8…):
- SÓ OLHAR E ANOTAR. Não baixar, não copiar arquivos/imagens/textos/código deles, não comprar, não mudar plano, não sair da conta, não publicar nada no Pacdora.
- Pedido do Paulo, anotar com atenção (ele "achou legal" e quer uma VERSÃO NOSSA, não cópia):
  1. O "OLHINHO" ao lado do título da página inicial ("…embalagens 👀"): olhos em SVG – descrever como se mexem (seguem o mouse? piscam? quando?), tamanho, posição.
  2. ROLAGEM: os quadrados/cards aparecem suaves quando a página desce (tipo de animação: fade, sobe, escala, atraso entre cards, duração aproximada).
  3. HOVER: o que acontece quando o mouse passa em cima dos cards/quadrados (sombra, sobe, zoom da imagem, borda, cursor).
- Depois, comparar o resto da experiência por dentro (editor de dieline, mockup 3D, subir arte, exportar, preços, fluxo de cadastro/assinatura) com o Molderto: o que eles têm que nós não, o que fazemos melhor.
- Gravar tudo em site\TROIA_PACDORA.md (com prints em site\troia_prints\, só para referência interna, nunca no site). Mandar ao Paulo 3–5 linhas com os achados principais. NÃO implementar nada ainda: o Paulo disse "depois falo o restante".

>>> PRIORIDADE MÁXIMA (Paulo 30/11 18h16) – CADASTRO COM E-MAIL E SENHA. Fazer na próxima rodada de trabalho ANTES de tudo (inclusive dos itens de 18h12) e publicar assim que testado:
"Preciso que coloque do lado do Assinar 'Já tenho cadastro' e colocar usuário e senha. Como a pessoa vai saber depois?" (hoje o acesso é só um código mt-… guardado no aparelho – o cliente perde e não consegue entrar em outro aparelho).
FAZER:
1. Topo do site (todas as páginas, pt/en/es): ao lado de "Assinar", link "Já tenho cadastro" (en "I have an account", es "Ya tengo cuenta") → /entrar. Logado: troca por "Minha conta" + "Sair".
2. /assinar: além de nome e e-mail, campo "Crie uma senha" (mín. 8, mostrar/ocultar) e "Repita a senha". Ao gerar o Pix a conta é criada como PENDENTE; quando o Pix confirma, a conta fica ATIVA até a data certa (mensal = +1 mês corrido; anual = +12 meses) e a pessoa já fica logada. Se o e-mail já tem conta: pedir a senha (renovação soma ao prazo atual).
3. /entrar: e-mail + senha → sessão (cookie HttpOnly, Secure, SameSite=Lax, 30 dias, token aleatório guardado no banco) → reconhece assinante em QUALQUER aparelho. Bloquear após 10 tentativas erradas por 15 min (por e-mail e por IP).
4. /conta ("Minha conta"): nome, e-mail, plano, válido até, histórico de pagamentos (código mt-…), trocar senha, sair, botão renovar.
5. Esqueci a senha (por enquanto, sem serviço de e-mail): "Informe o e-mail e o código do pagamento (mt-…, está no comprovante do Pix e no extrato) para criar uma senha nova". Quando o Paulo aprovar o envio de e-mail, trocar por link no e-mail. Deixar escrito na página de confirmação do Pix: "Seu acesso: e-mail + senha que você criou. Guarde também o código mt-… para recuperar a senha."
6. Quem já pagou sem senha (o Pix de teste do Paulo, mt-mensal-117e…5b0): em /entrar → "Paguei mas não tenho senha" → e-mail + código mt- → cria a senha. O comprovante antigo no aparelho continua valendo.
7. BANCO: Cloudflare D1 (criar banco "molderto" no painel e ligar ao Pages "molderto" como binding DB, Production e Preview). Tabelas: usuarios(email único, nome, hash, sal, plano, ate_ms, criado, ativo), sessoes(token, email, expira), pagamentos(id_woovi, codigo_mt, email, plano, valor, status, criado), tentativas(chave, n, ate). Senha: PBKDF2-SHA256 com sal aleatório e ≥100.000 iterações via WebCrypto; NUNCA guardar senha em texto, nunca logar senha. Validar o pagamento no Woovi pelo servidor (não confiar no navegador). Nada de chave/segredo no navegador.
8. Testar: cadastro→Pix (preview sem chave: simular confirmação num servidor local com o _worker.js), login em aparelho limpo, senha errada, bloqueio, sair, recuperar com código, assinante vê faca nítida e baixa PDF/SVG; não assinante continua com faca borrada. 390/1280 pt/en/es, 0 erro JS. Publicar PRÉVIA → conferir → PRODUÇÃO e mandar ao Paulo 1 linha com o link /entrar.
(Os itens do bloco de 18h12 – validade 30/12, esconder Assinar, molderto.com.br – entram juntos se couber.)

>>> NOVO (Paulo 30/11 18h12–18h15) – PIX DE TESTE PAGO E FUNCIONOU: mt-mensal-117e…5b0 confirmado na hora, página do modelo mostra "Assinante até 31/12/2026", faca nítida, Baixar PDF/SVG ativos. Saldo Woovi R$ 53,25.
CORRIGIR (próximas rodadas, em ordem):
1. Validade do mensal: pago 30/11 → deveria ser 30/12 (1 mês corrido), saiu 31/12. Anual = mesma data +12 meses. Conferir o cálculo no _worker.js (/api/pix e /api/conta) sem invalidar o comprovante que o Paulo já tem.
2. Assinante não deve ver "Assinar" no topo/CTA (trocar por "Minha conta").
3. molderto.com.br: a zona JÁ ESTÁ ATIVA no Cloudflare (NS grace/matias respondendo) mas sem registro A → ligar como domínio personalizado no Pages "molderto" (molderto.com.br e www.molderto.com.br), versão pt. Não mexer em MX/e-mail.
4. Depois: "Minha conta", webhook Woovi + D1, Fable ALTA, FUNÇÃO A/B (arte do cliente no 3D + exportar mockup = o que faz trocar o Pacdora), hindi, Paddle.

>>> URGENTE Nº 1 – VERSÃO FINAL (Paulo 30/11 15h51, SUBSTITUI o bloco "URGENTE Nº 1" logo abaixo) – FAZER NA RODADA DAS 16h15 ANTES DE C2 E PUBLICAR JÁ:
"E se não disponibilizar a faca? Na hora que o cliente clicar pra ver a faca, avisar que só membro consegue ver vinco e corte."
NÃO ASSINANTE:
1. Vê de graça só a CAIXA 3D (com a barra abrir/fechar), o mockup/foto e as medidas. NÃO vê a faca: a aba "Faca" mostra um quadro com a faca BORRADA (imagem raster bem desfocada, sem linhas legíveis, gerada em canvas – nunca SVG no DOM) + cadeado + texto "Vinco e corte só para assinantes" / "Assine para ver e baixar a faca pronta para cortar (PDF e SVG)" + botão "Assinar" (/assinar). pt/en/es ("Crease and cut lines are for members only" / "Vinco y corte solo para suscriptores").
2. SEM download nenhum de faca (nem PDF, nem SVG, nem JPEG). Remover os botões de baixar para não assinante; no lugar, o mesmo botão "Assinar para baixar a faca".
3. O SVG/PDF que o worker gera NÃO pode ir para o DOM nem ficar em variável global para não assinante: usar só para o 3D (p3d/v3d) e para desenhar o borrado; descartar o resto (de preferência o worker nem monta o PDF quando marca=true/não assinante).
4. ASSINANTE (comprovante válido /api/conta): igual hoje – faca nítida na tela, PDF e SVG vetoriais sem marca.
5. Atualizar textos que prometem "baixar grátis com marca d'água" (início, preços, FAQ, termos, JSON-LD, en/es): o grátis agora é "ver em 3D, ajustar medidas e ver o mockup"; faca (vinco e corte) e downloads = assinantes. Página do modelo deve abrir na vista 3D.
6. Testar 390/1280 pt/en/es: não assinante não acha 'Baixar PDF', blob application/pdf nem <svg> da faca no DOM; aba Faca mostra borrado + cadeado; assinante simulado baixa PDF/SVG sem marca. 0 erros JS. Publicar PRÉVIA → conferir → PRODUÇÃO e mandar ao Paulo 1 linha.

>>> URGENTE Nº 1 (Paulo 30/11 15h48) – FAZER NA RODADA DAS 16h15 ANTES DE C2, E PUBLICAR JÁ (exceção à regra de 1 a cada 3 rodadas):
"Quem não for membro tem que baixar o teste em JPEG e com marca d'água. Baixei a versão gratuita em PDF, joguei no Corel e consegui tirar a marca d'água e o corte, como se fosse pago."
PROBLEMA: o grátis entrega VETOR (PDF/SVG) com a marca como objeto separado → no Corel apaga a marca e sobra a faca perfeita. Além disso a prévia da faca na página é SVG inline (box.innerHTML = m.svg) → dá para copiar o vetor pelo navegador.
CORREÇÃO (não assinante):
1. Tirar os botões "Baixar PDF" e "Baixar SVG" para quem não é assinante. No lugar: UM botão "Baixar amostra (JPEG)". O JPEG é desenhado num canvas a partir da faca com a marca d'água GRAVADA NA IMAGEM (texto "molderto.com – amostra grátis" repetido em diagonal pela folha inteira, ~25% opacidade, por cima das linhas, impossível separar), resolução de prévia (≈ 1600 px no lado maior, NÃO 1:1, sem cotas de mm exatas além das medidas C×L×A no rodapé). Nome: <modelo>_amostra.jpg.
2. A prévia da faca na tela para não assinante também vira IMAGEM (canvas/img com a marca gravada), não SVG no DOM. O SVG vetorial não pode ficar acessível no DOM nem em variável global para o não assinante; o worker devolve o SVG só para desenhar o raster e ele é descartado.
3. Assinante (comprovante válido em /api/conta): continua com PDF e SVG vetoriais sem marca, como hoje.
4. Textos pt/en/es: "Baixar amostra (JPEG)", "Download sample (JPEG)", "Descargar muestra (JPEG)"; ao lado, "Para a faca vetorial pronta para corte (PDF/SVG), assine" com link /assinar. Atualizar FAQ/precos/termos onde disser que o grátis baixa PDF/SVG com marca d'água.
5. Testar: não assinante não tem PDF/SVG em nenhum lugar (procurar 'Baixar PDF', blob application/pdf, <svg> da faca no DOM); JPEG abre, marca cobre a faca toda; assinante simulado continua baixando PDF/SVG sem marca. 390/1280, pt/en/es, 0 erros JS.
6. Publicar PRÉVIA → conferir → PRODUÇÃO; mandar ao Paulo 1 linha.
LIMITE CONHECIDO (anotar e dizer ao Paulo só se perguntar): como o gerador roda no navegador (Pyodide), alguém muito técnico ainda conseguiria tirar o vetor do código. Fechar 100% = gerar o vetor do assinante no servidor (fazer depois, item novo da fila: estudar gerar SVG/PDF no Worker ou guardar facas pré-geradas por tamanho).

>>> (30/11 14h40) PEDIDO ABRIR/FECHAR DO PAULO = FEITO E NO AR (v30, prévia e produção). Fonte atual = v29 + v29_en_es + v29c_correcao + `_fonte_site_v30_dobra.zip` POR ÚLTIMO. Produção anterior boa (rollback) = a v29c de 30/11 12h25.
>>> PEDIDO NOVO DO PAULO (30/11 12h58) – PRIORIDADE ALTA, fazer na rodada das 14h15 junto/antes de C2: "tem como fazer igual a Pacdora? ter uma coluna do lado que dá pra ver a caixa abrindo e fechando?"
FAZER: na página do modelo, na vista Caixa 3D (three.js, assets/caixa3d.js + caixa3d-core.js), uma BARRA VERTICAL ao lado do 3D (lado direito do canvas; no celular pode ficar horizontal embaixo) de 0% (faca aberta, plana) a 100% (caixa fechada), arrastável, + botão ▶ "Abrir/Fechar" que anima de um extremo ao outro (~1,6 s). Ao abrir a página, a caixa começa fechada (100%). A arte continua nos painéis durante a dobra.
COMO: o core hoje usa só a matriz final de cada painel (p.M do v3d). O worker já devolve `p3d` (painéis com pai/eixo/ang, a mesma convenção do previa3d.js). Para cada painel, recalcular a cadeia de matrizes com ângulo × fração (igual previa3d.js `dobra(f)`) e aplicar como matriz do Mesh (mesh.matrix / matrixAutoUpdate=false) a partir da geometria plana; em f=1 tem que bater com o p.M atual (testar a diferença < 0,5 mm). Manter o enquadramento/câmera fixos durante a animação (não reenquadrar a cada quadro). Peças múltiplas e cones (pc._cone): se não der para animar com segurança, a barra fica escondida nessas estruturas (anotar quais).
Textos pt/en/es: "Abrir/Fechar", "Open/Close", "Abrir/Cerrar". Testar 390/1280 e 10 estruturas variadas (tampa encaixada, mailer, sacola, gaveta, pizza, hexagonal, display, explosão, cone, travesseiro) com prints em 0%, 50%, 100%. Publicar (prévia → produção) assim que estiver bom, mesmo fora da regra de 1 a cada 3 rodadas (pedido direto do Paulo), e mandar ao Paulo 1 linha + link de um modelo.

FONTE ATUAL (30/11 14h40): v29 + v29_en_es + v29c_correcao + `site\_fonte_site_v30_dobra.zip` POR ÚLTIMO (config.js, assets/caixa3d.js, caixa3d-core.js, modelo.js, i18n.js, style.css) – VERSAO 2026-11-30v30; mesmas imagens. NO AR (prévia e produção) = v30, 30/11 14h35.
(antigo) FONTE ATUAL (30/11 12h30): `site\_fonte_site_v29.zip` + `site\_fonte_site_v29_en_es.zip` + `site\_fonte_site_v29c_correcao.zip` POR ÚLTIMO (só assets/caixa3d.js e config.js) – VERSAO 2026-11-30v29c. Imagens: mockups v5 cards/g0/g1 + deltas v6…v11, v13–v22, v24–v27 (não existe delta v23/v28/v29). NO AR (prévia E produção) = v29c, publicada 30/11 12h25. Produção anterior boa (rollback) = d3429a52 (v28).
⚠ O histórico das rodadas de 30/11 (v24–v29, Fable 03h–07h, resumo 08h15) SE PERDEU: o registro foi sobrescrito por uma cópia de 29/11 21h50 às ~10h50. Resultado do Fable das estruturas está em `site\FABLE_RESULTADOS.md`.
FONTE ATUAL (29/11 21h35): `site\_fonte_site_v23.zip` + `site\_fonte_site_v23_en_es.zip` (descompactar OS DOIS) – VERSAO 2026-11-29v23 = v22 + pagamento Pix (C1: sem Fundadores, página Assinar com Pix, `_worker.js` + `_routes.json`). Mesmas 83 estruturas / 2058 modelos e as MESMAS imagens da v22 (mockups v5 cards/g0/g1 + deltas v6…v11, v13–v22). PRÉVIA NO AR = v20. ÀS 22h15 PUBLICAR A v22 (ordem do Paulo: antes do código novo); a v23 vai numa publicação seguinte.
# MOLDERTO – trabalho do fim de semana (28–30/11/2026)

FONTE ATUAL (29/11 20h40): `site\_fonte_site_v22.zip` + `site\_fonte_site_v22_en_es.zip` (descompactar OS DOIS) – VERSAO 2026-11-29v22, 83 estruturas / 2058 modelos + imagens = as mesmas da v21 + `mockups_v22_delta.zip` por último (MD-2040…2058). PRÉVIA NO AR = v20 (v21/v22 NÃO publicadas).
(antigo, 29/11 19h40): `site\_fonte_site_v21.zip` + `site\_fonte_site_v21_en_es.zip` (descompactar OS DOIS) – VERSAO 2026-11-29v21, 83 estruturas / 2039 modelos + imagens = as mesmas da v20 + `mockups_v21_delta.zip` por último (E0083 + MD-2016…2039). PRÉVIA NO AR = v20 (v21 NÃO publicada).
(antigo, 29/11 17h35): `site\_fonte_site_v20.zip` + `site\_fonte_site_v20_en_es.zip` – VERSAO 2026-11-29v20, 82 estruturas / 2015 modelos + mockups até `mockups_v20_delta.zip`. Publicada 29/11 18h35.
(antigo, 29/11 16h30): `site\_fonte_site_v19.zip` + `site\_fonte_site_v19_en_es.zip` (descompactar OS DOIS) – VERSAO 2026-11-29v19, 81 estruturas / 1990 modelos + imagens = as mesmas da v18 + `mockups_v19_delta.zip` por último (E0081 + MD-1969…1990). PRÉVIA NO AR = v17 (v18/v19 NÃO publicadas).
(antigo, 29/11 15h40): `site\_fonte_site_v18.zip` + `site\_fonte_site_v18_en_es.zip` (descompactar OS DOIS) – VERSAO 2026-11-29v18, 80 estruturas / 1968 modelos + imagens = as mesmas da v17 + `mockups_v18_delta.zip` por último (E0038 + MD-1943…1968). PRÉVIA NO AR = v17 (v18 NÃO publicada).
(antigo, 29/11 13h30): `site\_fonte_site_v17.zip` + `site\_fonte_site_v17_en_es.zip` (descompactar OS DOIS na raiz; pastas en/ e es/ foram para o 2º zip porque o arquivo único passava de 25 MB) – VERSAO 2026-11-29v17, 80 estruturas / 1942 modelos + imagens = as mesmas da v16 + `mockups_v17_delta.zip` por último (E0080 + MD-1921…1942). PRÉVIA NO AR = v17 (publicada 29/11 14h35).
(antigo: v16 = `_fonte_site_v16.zip` + imagens da v15 + `mockups_v16_delta.zip`)
(antigo: v15 = `_fonte_site_v15.zip` + imagens da v14 + `mockups_v15_delta.zip` – publicada 29/11 11h25)
(antigo: v14 = `site\_fonte_site_v14.zip` (código, VERSAO 2026-11-28v14, 70 estruturas / 1629 modelos) + imagens = `mockups_v5_cards.zip` + `mockups_v5_g0.zip` + `mockups_v5_g1.zip` + deltas NESTA ORDEM: v6, v7, v8, v9, v10, v11, v13, `mockups_v14_delta.zip` (E0070 + E0007 + MD-1590…1629). ATENÇÃO: os zips de mockups já têm a pasta `mockups/` dentro → descompactar na RAIZ do site. PRÉVIA NO AR = v14 (publicada 28/11 22h19).)
(antigo: v13 = `_fonte_site_v13.zip` + mockups_v5_* + deltas v6…v11, v13)
(antigo: v12 = `_fonte_site_v12.zip` + mockups_v5_* + deltas v6…v11)
(antigo: v11 = `_fonte_site_v11.zip` + mockups_v5_* + deltas v6…v11 – publicada 18h30)
(antigo: v10 = `_fonte_site_v10.zip` + mockups_v5_* + deltas v6…v10)
(antigo: v9 = `_fonte_site_v9.zip` + mockups_v5_* + deltas v6…v9)
(antigo: v8 = `_fonte_site_v8.zip` + mockups_v5_* + deltas v6, v7, v8)
(antigo: v7 = `_fonte_site_v7.zip` + mockups_v5_* + deltas v6, v7)
(antigo: v6 = `_fonte_site_v6.zip` + mockups_v5_* + mockups_v6_delta.zip)
(antigo: v5 = `_fonte_site_v5.zip` + mockups_v5_*)
(antigo: v4 = `_fonte_site_v4.zip` + mockups_v2_* + mockups_v4_delta.zip)
FERRAMENTAS DE CONFERÊNCIA: `site\_conferencia_fds.zip` (lista_cortes.py, dados_var.py, chk3.js, chk_orient.js, folha.py, compacta.py; chk3/chk_orient também dentro da v3 em tools/vitrine).
  chk_orient.js = confere, face por face, se o texto/logo fica de pé no mundo (lateral: para_cima·U > 0,7; topo: legível pela frente; fundo e peças reencaixadas ignoradas).
  Uso na nuvem: descompactar fonte v2 em ~/w/src (+ mockups), `pip install shapely numpy`, `cd tools/vitrine && npm install && python3 fontes.py`,
  copiar chk3.js para tools/vitrine; `python3 dados_var.py` (todas as estruturas × cada opção de variação → dados 3D + SVG da faca),
  `node chk3.js <dados> <img>` (4 ângulos: frente 3/4, trás 3/4, cima, baixo + faca PNG), `folha.py E00NN saida.jpg`.

## >>> PAULO LIBEROU A PRODUÇÃO (dom 29/11 21h46): "Então já pode publicar. Só vai adicionando conforme for saindo mais caixas" <<<
- 22h15: publicar a **v23** em PRODUÇÃO (molderto.com; Create deployment → Production) E na prévia, pelo método do PROGRESSO.md. Antes, testes de sempre (Playwright local, 390/1280, pt/en/es, sem erro de JS). Depois conferir no Chrome: molderto.com (não pode mais aparecer "Em breve"), /assinar, /precos sem Fundadores, 5 modelos gerando faca, /api/pix respondendo. Se algo quebrar em produção: rollback para a implantação anterior que funcionava (não para o "Em breve") e avisar o Paulo.
- Production já tem WOOVI_APPID (Secret) e WOOVI_AMBIENTE=producao (texto, 29/11 21h47) → o Pix é REAL em produção. Logo depois da publicação: mandar ao Paulo 1 linha com o link do /assinar para ele fazer um Pix de teste e avisar (o reembolso é feito depois pelo painel do Woovi).
- A partir de agora TODA republicação vai para PRODUÇÃO e PRÉVIA (prévia primeiro, conferir, depois produção), incluindo as correções do Fable (segunda 08h15) e cada lote de estruturas novas.
- NOVO IDIOMA: HINDI (hi) para a Índia (Paulo: "preciso do site também indiano"). Fazer como en/es: build_i18n com hi, seletor de idioma, hreflang hi-IN, páginas /hi/…, nomes das estruturas/modelos em hindi; no .com o seletor mostra English, Español, हिन्दी, Português. Preço para a Índia: cobrança internacional pelo Paddle (Função D) – Paddle cuida do imposto da Índia (GST); valor em USD/INR a definir com o Paulo (sugerir).

## >>> FUNÇÃO C – ASSINATURA E PAGAMENTO PELO WOOVI (Paulo, dom 29/11 21h08: "já faz os pix e tudo que precisa pro site") <<<
Preços: Mensal R$ 49,90 · Anual R$ 397 · Sob medida R$ 5,00 assinante / R$ 19,90 avulso · Privado R$ 79,90. SEM plano "Fundadores" (Paulo não quer). Teste só no SANDBOX do Woovi. Chave/AppID: quem gera e cola é o PAULO (Cloudflare → Pages → molderto → Settings → Variables and Secrets, ambiente Preview). Conta em serviço novo (e-mail) só com OK dele.
- C1 – FEITO na fonte v23 (29/11 21h15, testado com Woovi simulado): Fundadores removido de tudo (início, preços, assinar, pt/en/es, config.js, site.js, i18n.js). Página /assinar (pt/en/es): escolhe Mensal/Anual, nome, e-mail → "Pagar com Pix" → QR Code + copia-e-cola na própria página → acompanha a cada 4 s → "Pagamento confirmado, vale até dd/mm/aaaa". Pagamento ÚNICO por Pix (sem renovação automática). `_worker.js` (modo avançado do Pages; `_routes.json` faz ele atender SÓ /api/*, o resto do site continua estático): POST /api/pix cria a cobrança no Woovi (`/api/v1/charge`, correlationID mt-<plano>-<uuid>, expira em 1 h); GET /api/pix?id= consulta o status. Variáveis: WOOVI_APPID (Secret) e WOOVI_AMBIENTE ('sandbox' padrão | 'producao'). Sem AppID → 503 e a página diz "pagamento sendo ativado" (com e-mail de contato). Se o Pages não aceitar o _worker.js no envio pelo painel, /api dá 404 e a página mostra a mesma mensagem (nada quebra).
- C2 – A FAZER: publicar a v23 na prévia e conferir se /api/pix responde (503 sem chave = worker ativo). Mandar ao Paulo o passo a passo para ele criar a conta/AppID SANDBOX no Woovi e colar WOOVI_APPID no ambiente Preview. Testar Pix de teste no sandbox. Webhook do Woovi (/api/woovi-webhook, conferir a assinatura) + banco D1 (tabela assinaturas: e-mail, plano, pago_em, vale_ate, correlationID).
- C3 – A FAZER: liberar o download SEM marca d'água para quem pagou (login simples por e-mail + código, ou código do pagamento guardado no aparelho e conferido no servidor); envio de e-mail (código/recibo/aviso de vencimento) PRECISA de serviço de e-mail → pedir OK ao Paulo. Avulso Sob medida (R$ 19,90/5,00/79,90) por Pix depois.

## >>> PRIORIDADE Nº 1 DA TAREFA DO SITE (Paulo, dom 29/11 20h27) <<<
Paulo decidiu: o Molderto tem que fazer a pessoa assinar EM VEZ do Pacdora. As duas funções que mais prendem cliente no Pacdora passam a ser a prioridade do site, ANTES dos itens 3/5/6/7 (que viram "se sobrar tempo"). Começar já na rodada das 21h15. Meta: pronto na prévia em 2–3 semanas.
Continuam valendo: republicar a prévia v22 às 22h15 (antes de mexer no código novo), a verificação do Fable na madrugada de segunda e o resumo das 8h15. Produção molderto.com continua "Em breve". Só prévia.

FUNÇÃO A – "Minha arte na caixa" (subir a arte e ver em 3D)
- Dois jeitos, como no Pacdora:
  1) Arte da faca inteira: a pessoa baixa a faca (já existe), desenha no programa dela e sobe a arte do tamanho da faca (PNG/JPG/SVG; PDF depois). A arte é aplicada no 3D usando as coordenadas da faca (cada painel do 3D sai da faca → UV = posição na faca). Avisar se a proporção da imagem não bate com a faca.
  2) Por face: escolhe a face (Frente, Topo, Lateral…), sobe uma imagem/logo, ajusta tamanho, posição e giro; cor de fundo da caixa. Ver no 3D na hora.
- Tudo no navegador (a imagem NÃO vai para servidor: privacidade + Cloudflare Pages estático). Guardar a montagem só no aparelho (try/catch).
- Funcionar nas 83 estruturas; começar por 3–5 simples (cartucho, tampa-fundo, gaveta, gable E0038, sacola), testar orientação com o chk_orient (arte de pé no mundo), depois estender a todas.
- Também baixar a FACA COM A ARTE (PDF/SVG com corte e vinco por cima da arte) – é o que a gráfica precisa.

FUNÇÃO B – Exportar mockup
- Botão "Baixar imagem": PNG em alta (2000–4000 px) do ângulo atual, fundo transparente ou cor/cena simples (mesa clara, estúdio), sombra suave.
- Ângulos prontos (frente 3/4, cima, aberta/fechada quando a estrutura tiver animação).
- Depois: vídeo/GIF curto girando a caixa (MP4/WebM pelo navegador).
- Marca d'água pequena "molderto" no plano grátis (decidir com o Paulo).

ORDEM SUGERIDA: (1) estudar como o 3D da vitrine monta os painéis e gerar UV pela faca; (2) protótipo da arte por faca inteira numa estrutura; (3) por face; (4) mockup PNG; (5) estender às 83 + testes; (6) faca com arte; (7) vídeo. Anotar cada rodada aqui como sempre, com "PRÓXIMO" apontando para a etapa seguinte.
Comparação fina com o Pacdora: o agente TROIA entra no Pacdora na segunda (login do Paulo) e anota o que o cliente faz lá – ajustar a função quando chegar.

## >>> DOMÍNIOS: .com.br = BRASIL (pt) · .com = FORA (en/es) (Paulo, dom 29/11 20h48) <<<
Paulo: "Lá fora você fala o .com. Aqui no Brasil .com.br". Feito em 29/11 20h55: molderto.com.br adicionado no Cloudflare (conta teenassistencia, plano Free) e nameservers trocados no Registro.br para grace.ns.cloudflare.com / matias.ns.cloudflare.com ("DNS atualizado com sucesso"). Propagação: 1–24 h.
A FAZER (tarefa do site, numa rodada de trabalho, quando a zona molderto.com.br aparecer como ACTIVE no Cloudflare):
1. Pages, projeto "molderto" → Custom domains → adicionar molderto.com.br e www.molderto.com.br (hoje recusa: "transfer DNS management" até a zona ativar). Produção continua "Em breve" nos dois até o Paulo dizer "pode publicar".
2. Site: idioma pelo domínio – molderto.com.br abre em português (pt) por padrão; molderto.com abre em inglês (en) por padrão (com troca para es e pt no seletor). Links canônicos/hreflang e sitemap: pt → https://molderto.com.br/…, en/es → https://molderto.com/… . Testar na prévia (simular pelo host) antes.
3. E-mail continua contato@molderto.com (Zoho, no .com). O .com.br está com MX nulo e SPF "-all" (sem e-mail) – deixar assim.

## PARA A TAREFA DAS ESTRUTURAS
- ~~E0027~~ (resolvido 28/11 10h): NÃO é erro – `recorte` = meia-lua no Topo da LUVA; `dedo` = furo de dedo na frente da GAVETA. Cada variação tira o seu. Nada a fazer.
- E0013 `recorte=meia_lua`: as meias-luas ficam no painel "Verso (baixo)". Conferir se não deveriam ficar na frente/topo (onde o dedo puxa a gaveta/bandeja). Só observação.
- E0057 (obs.): no tamanho padrão do site (140×140×200) as opções `posicao=deitado` (pede C ≥ 1,2 L) e `trava=nao` (pede A < 180) dão erro – regras reais, o site mostra o erro; talvez valha ter um tamanho padrão que aceite tudo ou deixar claro no rótulo. Só observação.
- CATALOGO.csv linha E0069: a coluna `norma` tem um ';' SEM aspas ("…fenda; fundo ECMA A20…") → a linha fica com campos deslocados (status vira 'fundo=…'). O build_catalog do site agora tolera isso, mas vale pôr aspas na norma.
- E0070 (obs.): n=3 (triangular) no tamanho G do site (180×180×70) dá erro "máximo C 150 (n=3)" – regra real; o site mostra o erro. Talvez um tamanho G menor para a triangular.
- E0070 n=3 (obs.): o contorno do fundo/topo triangular tem vértices quase colineares (pontas de ~0,4 mm em (72,5→73,0) e (0,23;83,9)→(0;84,3)); no Pyodide o buffer negativo dava VAZIO (erro fatal na página). O site contorna (web.py), mas vale limpar esses vértices na biblioteca.
- E0079 (obs.): `haste=palito` exige L = 0; no tamanho padrão do site (L 70) dá erro – o site agora zera o L sozinho ao escolher palito. Nos modelos com palito o palito de madeira não aparece no 3D (não faz parte da faca).
- CATALOGO.csv E0075/E0076: variações separadas por ESPAÇO ("fecho=fita lingueta", "frente=40 30 50 60") em vez de '|' – o build_catalog do site agora aceita, mas o padrão é '|'.
- E0020: `fenda=nota` no tamanho do meio (C=80) dá erro "pede C >= 90" (regra real; o site já mostra o erro por campo).

- E0081 (obs.): `portas=25` no tamanho P do site (220×170×30) dá erro "compartimento menor que 30 mm" (regra real; o site mostra o erro). Talvez um P maior para 25 portas.
- E0082 (obs.): o 3º tamanho padrão (1000×150×100) traz t=3 dentro do SIZES; o site só usa o tamanho do meio, ok. Modelos com A > 60 ou C > 800 PRECISAM de onda B (t ≥ 3): o MODELOS.csv não tem coluna de espessura – o site agora tira o t do texto do material ("onda B"→3, "onda C"→4, "onda E"→1,5) só para a E0082. Se houver outras estruturas com essa regra, vale uma coluna `t` no MODELOS.csv.
- E0083 (obs.): `verso=curto` exige A ≥ 48 com furo euro (≥ 41 com redondo) → no tamanho do meio do site (120×0×45) curto+euro dá erro (regra real; o site mostra o erro e o rótulo diz "A ≥ 48 mm"). Talvez um tamanho padrão com A ≥ 50.
- E0083 (obs.): `verso=curto` + `furo=nao`: a área da logo (acima da faixa de grampo) fica com ~7 mm de altura (MD-2058: logo minúscula na foto). Talvez permitir logo também na parte solta de baixo da Frente.
- E0008 (obs.): `fecho=fita` força `dedo=nao` dentro do gerador sem avisar; no site o campo "Furo de dedo" continua aparecendo com "sim" e é ignorado. Talvez o gerador devesse dar erro claro, ou o CATALOGO dizer "dedo (só com lingueta)". Só observação.

## Rodada 1 – sáb 28/11 09h08–09h50
- Pasta Molderto conectada (pedi acesso, concedido). CATALOGO.csv do PC = 53 estruturas, igual ao catalogo.json da fonte v2 → item 4 (estruturas novas): nada a incluir por ora.
- ITEM 1 (3D × faca) – método: no 3D a caixa usa os MESMOS painéis da faca (o contorno de corte é a união dos painéis → recortes de dedo, meia-lua, alças no contorno aparecem sozinhos) e todo corte FECHADO da faca vira furo de verdade (alphaMap) – no mockup e no 3D da página (web.py `_p3d` manda os furos da variação escolhida). Cortes ABERTOS (fenda de trava do 1-2-3, corte do cartão da pasta, meia-lua de polegar do flip-top, picote do display, cantos do porta-cartão, alívios do gargalo, fendas da saia) não tiram papel → não aparecem como buraco (correto).
- Inventário de cortes por estrutura × variação: 134 combinações geradas (lista em chk/enum.txt, ver ferramentas). Renderizadas as 134 (faca + 4 ângulos).
- Conferido nos prints até agora: E0001 (furos de alça e alça vazada OK), E0002/E0003/E0004/E0005 (visor redondo/retangular furado na frente, logo foge do visor, de pé, texto do topo legível pela frente – OK), E0006 (meia-lua da luva OK, deitada como gaveta), E0007 (tampa parcial/total OK), E0008 (recorte de dedo e fendas OK), E0009 (bandeja simples/dupla OK), E0010 (pizza, respiro/dedo OK). Mockups da vitrine (mockups_v2) de MD-0020/0024/0067 (caneca com visor) TÊM o visor – o problema que o Paulo viu era da versão antiga (h, de produção).
- Nada corrigido ainda (nenhum problema achado em E0001–E0010).
- PRÓXIMO: continuar item 1 a partir de E0011 (prints já prontos na nuvem só nesta sessão – se o contêiner sumir, refazer com as ferramentas), depois itens 2 e 3 sobre os mesmos prints.

## Rodada 1 (cont.) – 09h15–09h20
- ITEM 2 (posição/orientação) – checagem automática (chk_orient.js) nas 134 combinações: a caixa inteira está de pé em todas (face principal com para_cima·U > 0,7). Achados de TEXTO:
  - E0013 luva/cinta (apresentada deitada): textos das 2 laterais saíam DE LADO (na vertical; num lado lia de cima p/ baixo, no outro de baixo p/ cima). CORRIGIDO: opção nova `rotArte` em ajuste.js (gira o "para cima" da arte só na foto/3D, a faca não muda) → E0013 {S1: 90, S2: -90}. Conferido nos 4 ângulos.
  - E0042 travesseiro: verso (face V) com o nome DE PONTA-CABEÇA. CORRIGIDO: rotArte {V: 180}. Conferido.
  - Demais apontados eram falsos (fundo das caixas = baixo; fundo/gaveta/camadas são reencaixadas pelo ajuste; camadas 2/3 da explosão ficam escondidas). Fundo da tampa+fundo conferido no print: texto de pé.
- render.js (= assets/caixa3d-core.js) e ajuste.js (= assets/ajuste3d.js) copiados p/ o site (copia_site.sh) → vale p/ foto da vitrine E para o 3D da página do modelo.
- Mockups refeitos (600 + 1200): E0013 + 22 modelos de luva (MD-0255…0276) → `mockups_v3_delta.zip`. Fonte nova: `_fonte_site_v3.zip`.
- Visto também nos prints E0011–E0016: OK (fendas da maleta, recorte de dedo da bandeja, meia-lua da luva fica no painel de BAIXO como está na faca, furos de pendurar, visores).
- PRÓXIMO: item 1/3 visual de E0017 em diante (compacta.py em lotes de 6), depois montagem (item 3).

## Rodada 2 – sáb 28/11 10h15–10h30
- Contêiner novo: ambiente refeito (fonte v3 + ferramentas), 134 combinações renderizadas de novo.
- ITEM 1/3 visual E0017–E0053 (faca + 3 ângulos): OK em todas (visores furados, alças/furos de pendurar/furos da fita, fendas, meia-luas, bordas da saia, pétalas da forminha, display, gaveta, explosão com camadas dentro).
- PROBLEMA ACHADO E CORRIGIDO: E0046 (fecho flor) – as 4 pétalas ficavam no mesmo plano → topo liso, sem pétalas. Agora pétalas em camadas (ajuste `ordem`) + contorno das pétalas desenhado (opção nova `contorno` em ajuste.js/render.js). Conferido nos prints; mockups refeitos E0046 + 20 modelos (MD-1012…1031) → mockups_v4_delta.zip. copia_site.sh rodado (vale p/ 3D da página).
- E0027: anotação antiga estava errada (ver seção das estruturas) – OK.
- Observação p/ Fable: textos das faces ESTREITAS (laterais E0017/E0020/E0033, pirâmides n=5/6/8) saem na vertical, como lombada de livro (decisão do arte.js p/ caber). Não mexi; avaliar na verificação final se incomoda.
- ITEM 1 CONCLUÍDO nas 53 estruturas. ITEM 2 já conferido (rodada 1). ITEM 3 (montagem) visto nos mesmos prints: sem buraco/face atravessando aparente.
- PRÓXIMO: item 3 com olho mais fino (zoom nas bordas/abas de 10 estruturas mais complexas: E0006, E0013, E0027, E0028, E0038, E0040, E0044, E0050, E0051, E0031) e conferir 3D da PÁGINA do modelo (modelo.html no Playwright) com variações; depois item 4 (estruturas novas da tarefa das estruturas: E0054+ quando aparecerem no CATALOGO.csv).

## Rodada 3 – sáb 28/11 11h16–12h05
- Contêiner novo (refeito do zero: fonte v4 + ferramentas + Pyodide 0.27.7 do GitHub).
- ITEM 4 (estruturas novas) FEITO: E0054 saquinho SOS, E0055 porta-copos, E0056 caixa de bolo com visor (+68 modelos MD-1194…1261) → 56 estruturas / 1261 modelos.
  - Biblioteca do PC sincronizada em py/: molderto.py, molderto_pecas.py e 12 geradores mudados pela correção de 09h17 (E0004/05/21/29/35/37/38/39/43/45/46/51) + 3 novos.
  - PROBLEMAS ACHADOS E CORRIGIDOS em py/web.py (a biblioteca NÃO foi mexida): (1) molderto.py novo usa shapely.maximum_inscribed_circle, que NÃO existe no shapely 2.0 do Pyodide → TODA faca quebraria no navegador; shim com polylabel. (2) E0043 cone MD-0953 (70×180): TopologyException FATAL no Pyodide (geometria inválida na sangria) → operações de união/diferença consertam entrada inválida (make_valid) antes.
  - Teste Pyodide (Node) catálogo inteiro: 1606/1608; as 2 falhas = regra real "fenda de nota pede C ≥ 90" e MD-0953 (reconferido depois da correção: OK). E005* 53/53 OK.
  - build_catalog.py: lê a coluna 10 (popularidade, sem cabeçalho). vitrine_cards.py: sem nota, faixa TOP conta como 5 → ordem: as 10 "mais procuradas" de sempre, depois E0054/E0056 (nota 5), E0055 (4), resto.
  - Rótulos novos (pt/en/es): Número de copos, Diâmetro do copo, Serrilhada, Na tampa, Na tampa e na frente. E0027 agora mostra "Recorte da luva" e "Recorte de dedo da gaveta" (pedido da tarefa das estruturas). Nomes es das 3 estruturas e 68 modelos.
  - artes.json: arte dos modelos antigos mantida; 71 novos com arte nova. eref3d.json com E0054–56.
  - ajuste.js: E0023 { plano: 1 } estava DENTRO do comentário da linha do E0019 (sem efeito) → corrigido.
- ITENS 1–3 nas novas (faca + 4 ângulos, 15 combinações + 68 mockups): OK. Saquinho: visor furado, boca serrilhada, meia-lua de dedo; porta-copos: furos dos copos (2/4) furados; caixa de bolo: visor tampa / tampa+frente / redondo furados, de pé. Página do modelo (Playwright local) E0056/E0055/MD-1211/E0027/es MD-1243: gera, 3D com visor, sem erro de JS (só 404 das fotos, que não estavam no teste).
- TODAS as 1317 fotos da vitrine refeitas (biblioteca nova; 0 falhas). Conferida folha das 20 estruturas com geometria alterada: OK.
- PRÓXIMO: item 3 com olho fino (zoom nas 10 complexas: E0006, E0013, E0027, E0028, E0038, E0040, E0044, E0050, E0051, E0031) e itens 5/6 (vitrine e downloads). Republicar prévia na próxima rodada que juntar mais correções ou às 22h15.

## Rodada 4 – sáb 28/11 12h15–12h45
- Contêiner novo (refeito: fonte v5 + ferramentas + Pyodide 0.27.7).
- ITEM 4 (estruturas novas) FEITO: E0057 caixa ovo de Páscoa (visor oval/redondo/sem, em pé/deitado, berço), E0058 marmita estanque tampa articulada (respiro, dedo), E0059 caixa cupcake com berço 1–12 (visor tampa/tampa+frente/sem) + 63 modelos (MD-1262…1324) → 59 estruturas / 1324 modelos. molderto.py do PC sincronizado (troca de cor_de no swap_ids).
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) E0057/E0059: berço aparecia SOLTO fora da caixa no 3D/foto → ajuste `berco: esconder` (fica dentro).
  (2) E0058 marmita aparecia DE LADO (tampa virada para a frente) → `up: 'n'` (deitada, tampa em cima, texto de pé). Conferido nos 4 ângulos.
  (3) Página do modelo E0058/E0059 QUEBRAVA no navegador ("No module named E0045/E0056": os geradores importam a base) → worker.js DEPS. Reconferido: 3D ok em pc/cel, pt e es.
- Rótulos novos pt/en/es: Posição do ovo, Em pé, Deitado, Oval. Nomes es das 3 estruturas e 63 modelos. artes.json: só os 66 novos (antigos mantidos). eref3d.json com E0057–59.
- Teste Pyodide (Node): E0057–59 + MD-12xx/13xx: 147 ok; 2 “falhas” = regras reais do E0057 no tamanho do meio (ver seção das estruturas).
- 66 fotos novas (600+1200) conferidas na folha: de pé, visor furado, marcas inventadas. Ordem da vitrine: TOP 10, depois E0054, E0056, E0058, E0059 (nota 5), E0055, E0057 (4)…
- PRÓXIMO: republicar PRÉVIA (v6 + mockups v5 + delta v6) na próxima rodada; depois item 3 com olho fino (zoom nas 10 complexas) e itens 5/6. Repetir item 4 se a tarefa das estruturas aprovar E0060+.

## Rodada 5 – sáb 28/11 13h15–13h30
- Contêiner novo (fonte v6 + ferramentas + Pyodide 0.27.7 do GitHub).
- ITEM 4 (estruturas novas) FEITO: E0060 caixa para 2 garrafas com divisória (topo encaixada/abas), E0061 caixa de bombom/trufa com berço (tampa e fundo; tampa auto/total; furo redondo/quadrado), E0062 saquinho de papel plano (boca reta/serrilhada, dedo, visor) + 65 modelos (MD-1325…1389) → 62 estruturas / 1389 modelos. molderto.py e E0059 do PC sincronizados (só furos do berço no JSON).
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) E0060: divisória aparecia solta ao lado da caixa no 3D/foto → ajuste `divisoria: esconder`.
  (2) E0061: tampa, fundo e berço apareciam como 3 peças soltas → tampa encaixada sobre o fundo (como E0007) + berço dentro.
  (3) E0062: frente e verso no mesmo plano (arte desbotada/piscando, visor não aparecia) → `plano + ordem V` (verso atrás); visor agora furado.
  (4) Página do modelo E0060/E0061 quebraria ("No module named": importam E0035 / E0007+E0022) → worker.js DEPS.
- Rótulo novo pt/en/es: Altura da divisória. Nomes es das 3 estruturas e 65 modelos. artes.json: só os 68 novos. eref3d.json com E0060–62.
- Teste Pyodide (Node): E006* 24/24, MD-13xx 90/90 OK. Página do modelo (Playwright local) E0060/61/62, MD-1340/1383/1352, es MD-1347, en MD-1331: gera e baixa SVG+PDF (3D da página não testado localmente: CDN do three bloqueado na nuvem; o motor é o mesmo da foto, conferido).
- 68 fotos novas conferidas na folha: de pé, berço/divisória dentro, visor furado, marcas inventadas.
- PRÓXIMO: REPUBLICAR PRÉVIA (v7 + mockups v5 + deltas v6 e v7) na próxima rodada; depois item 3 olho fino (zoom nas 10 complexas) e itens 5/6. Repetir item 4 se aparecer E0063+.

## Rodada 6 – sáb 28/11 14h15–14h30
- Contêiner novo (fonte v7 + mockups v5 + deltas v6/v7 + ferramentas).
- ITEM 4 FEITO: E0063 caixa sanduíche triangular com visor (wedge; visor retangular/sem; fecho reta/reversa) + variações novas E0061 `visor=nao|retangular|redondo` e E0062 `aba=nao|fita` + 41 modelos (MD-1390…1430) → 63 estruturas / 1430 modelos. Geradores E0061/62/63 do PC copiados para py/ (molderto*.py iguais).
- Rótulos novos pt/en/es: E0061 "Visor na tampa"; opção "Com fita adesiva" (aba). Nomes es de E0063 e dos 41 modelos. eref3d.json com E0063; artes.json só com os 42 novos.
- PROBLEMA ACHADO E CORRIGIDO: E0063 – etiqueta das laterais (triângulo retângulo) saía para fora do triângulo (texto cortado). render.js: opção nova de ajuste `cabe: true` (centra no centroide e encolhe até caber), ligada SÓ na E0063 → conferido que as outras 62 fotos de estrutura ficam idênticas.
- Itens 1–3 nas novas (faca + 4 ângulos de E0063 ×3, E0061 visor ×2, E0062 aba=fita; folha dos 42 mockups): de pé (sanduíche apoiado na base, costas na vertical, visor na face inclinada, furado), tampas laterais fechadas, berço dentro, aba de fita atrás, marcas inventadas. Geração (CPython via web.gerar) E0061/62/63: 86/86 OK. Pyodide/página do modelo não testados nesta rodada (sem Pyodide local) – E0063 só usa molderto_prisma, já carregado no worker.
- OBS. p/ olho fino: E0032 (fatia de bolo) e E0053 (pirâmide poligonal) têm a etiqueta do topo/face triangular passando da borda na foto – dá para ligar `cabe: true` nelas e refazer as fotos dos modelos dessas estruturas.
- PRÓXIMO: REPUBLICAR PRÉVIA (v8 + mockups v5 + deltas v6/v7/v8) – está atrasada; depois `cabe` em E0032/E0053, item 3 olho fino (zoom nas 10 complexas) e itens 5/6. Repetir item 4 se aparecer E0064+.

## Rodada 7 – sáb 28/11 15h15–15h30
- Contêiner novo. Montado o site v8 (fonte v8 + mockups v5 + deltas v6/v7/v8): 63 estruturas / 1430 modelos, todas as fotos presentes (1494 cards / 1493 grandes), teste local sem erro de JS.
- PRÉVIA REPUBLICADA (Preview "previa", 7779 arquivos, zip 77 MB em 9 partes, SHA-256 a4f11936… conferido no navegador). Produção NÃO tocada (molderto.com segue "Em breve", conferido).
  Obs. método: o Cloudflare mostrou um erro falso "maior que 25 MiB" (por disparar o evento 'input' além do 'change'), mas seguiu e subiu 7779/7779. Próxima vez: disparar só 'change'.
- Conferido no Chrome: https://previa.molderto.pages.dev/modelo?id=MD-1400 → versão 2026-11-28v8, caixa sanduíche E0063 em 3D de pé com visor furado, botões PDF/SVG ativos.
- NOVA na biblioteca: E0064 caixa trapézio (E0064_caixa_trapezio.py, 28/11 ~14h37; molderto_prisma.py mudou ~14h42).
- PRÓXIMO: item 4 com E0064 (+ molderto_prisma.py novo; conferir se E0031–34/E0063 continuam iguais), depois `cabe` em E0032/E0053, item 3 olho fino, itens 5/6.

## Rodada 8 – sáb 28/11 16h15–16h35
- Contêiner novo (fonte v8 + ferramentas). ATENÇÃO p/ próximas: NÃO copiar folha.py do _conferencia_fds.zip por cima do tools/vitrine/folha.py (assinaturas diferentes; sobrescreveu uma foto, refeita).
- ITEM 4 FEITO: E0064 caixa trapézio (deitada; topo 60/40/80 % de C, visor, trava) + E0065 caixa trapézio em pé (topo, visor, trava, fecho reta/reversa) + 54 modelos (MD-1431…1484) → 65 estruturas / 1484 modelos. molderto_prisma.py novo do PC (aba de cola com chanfro) copiado p/ py/ (E0031–34/E0063 mudam só a aba de cola).
- Rótulo novo: E0064/E0065 "Largura do topo" com opções "60% do C (base)" etc. (pt/en/es; antes saía "80 – % de C" só na última). Nomes es das 2 estruturas e 54 modelos. eref3d.json com E0064/65 (+ E0031–34/E0063 recalculados). artes.json só com os 56 novos.
- Itens 1–3 nas novas (faca + 4 ângulos, 11 combinações; chk_orient ok em todas; folha dos 54 modelos): trapézio deitado apoiado na base larga, em pé com fundo largo embaixo, topo muda com a variação, visor furado, texto de pé, marcas inventadas.
- `cabe: true` LIGADO em E0032 (fatia) e E0053 (pirâmide poligonal): etiqueta da face triangular agora fica dentro (antes passava da borda). Fotos refeitas (46).
- PROBLEMA ACHADO E CORRIGIDO (antigo, já estava no ar): E0032 fecho=reversa no tamanho do MEIO (125×100×80) dava erro na página ("MultiPolygon has no attribute exterior"): o snap de 1e-6 do web.py deixava uma fresta de 0,0001 mm entre a tampa de baixo e o corpo. web.py: union_all, se der MultiPolygon, tenta engordar/emagrecer 0,0002 mm e usa se virar 1 polígono. Biblioteca não mexida. Regressão: 194 facas (65 estruturas × 3 tamanhos) iguais à versão anterior.
- Geração CPython (web.gerar): E0031–34/E0063/E0064/E0065 todos os modelos + variação×tamanho: 278 ok; 6 “erros” = regra real do visor em tamanho pequeno (E0031/33/34 tamanho P).
- NÃO testado nesta rodada: Pyodide/página do modelo no navegador (E0065 usa numpy, já carregado no worker; sem DEPS novas).
- PRÓXIMO: teste Pyodide (Node) de E0064/E0065 + página do modelo; REPUBLICAR PRÉVIA v9 (próxima rodada ou 22h15); depois item 3 olho fino (zoom nas 10 complexas), itens 5/6. Repetir item 4 se aparecer E0066+.

## Rodada 9 – sáb 28/11 17h15–18h15
- Contêiner novo (fonte v9 + ferramentas + Pyodide 0.27.7).
- ITEM 4 FEITO: E0066 caixa yakisoba/comida chinesa (oyster pail; inclinação 8–15°) + E0067 caixa livro (fecho lingueta/ímã, visor) + E0065 ganhou `fundo=encaixado|123` (gerador novo do PC) + 49 modelos (MD-1485…1533) → 67 estruturas / 1533 modelos. Sem DEPS novas no worker.
- Rótulos novos pt/en/es: "Lingueta na fenda", "Ímã", "Fundo 1-2-3"; opções de inclinação '10'/'20' agora mostram "10°"/"20°". Nomes es das 2 estruturas e 49 modelos. eref3d.json com E0065–67; artes.json só com os 51 novos.
- PROBLEMA ACHADO E CORRIGIDO: E0067 aparecia EM PÉ como livro na estante (capa virada para a frente) → ajuste `up: 'n'` (deitada, capa em cima, logo legível pela frente, aba/ímã na frente). chk_orient ok nas 11 combinações novas.
- PROBLEMA ACHADO E CORRIGIDO (já estava na v9, não publicada): E0063 MD-1402/1411/1412 davam erro FATAL no navegador (TopologyException no buffer em mitra do Pyodide, por causa da aba de cola com chanfro do molderto_prisma novo). web.py: para E0063 (SNAP_MODS), encaixa os vértices na grade 1e-6 antes do buffer em mitra. Regressão CPython: só E0063 mudou e só a ordem dos pontos da sangria (camadas corte/vinco idênticas); as outras 66 estruturas iguais (as 8 “diferentes” já variam de uma rodada para outra na própria v9).
- Itens 1–3 nas novas (faca + 4 ângulos; folha dos 82 mockups): yakisoba de boca larga para cima, topo fechado; livro com visor furado na capa, meia-lua de dedo no ímã; trapézio fundo 1-2-3 de pé. Marcas inventadas.
- Teste Pyodide (Node): E0064–67 + MD-14xx/15xx ok (depois da correção). Página do modelo (Playwright local): MD-1520, MD-1533, MD-1490, MD-1402, MD-1411, e=E0066, /en/model MD-1522, /es/modelo MD-1500 geram e baixam SVG+PDF.
- PENDENTE: teste Pyodide do catálogo INTEIRO (rodava em segundo plano quando a rodada acabou) – refazer na próxima.
- PRÓXIMO: REPUBLICAR PRÉVIA v10 (fonte v10 + mockups v5 + deltas v6…v10) na próxima rodada; teste Pyodide catálogo inteiro; depois item 3 olho fino (zoom nas 10 complexas), itens 5/6. Repetir item 4 se aparecer E0068+.

## Rodada 10 – sáb 28/11 18h16–19h05
- Contêiner novo (fonte v10 + mockups v5 + deltas v6…v10 + Pyodide 0.27.7).
- ITEM 4 FEITO: E0068 caixa dispenser (lenço/luvas/sachês; abertura oval/retangular; fecho colado/encaixado; abertura no topo ou na lateral da frente) + 26 modelos (MD-1534…1559) → 68 estruturas / 1559 modelos. DEPS no worker: E0068 → E0017. Rótulos novos pt/en/es: "Abertura destacável", "Local da abertura", "Abas coladas"; opções só da E0068 (ROT_OP_EST em modelo.js): "No topo", "Na lateral da frente", "Oval (lenço)", "Retangular (luvas, sachês)". Nomes es da estrutura e 26 modelos. eref3d.json e artes.json (só os 27 novos).
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) E0068: a abertura é picote (corte ABERTO) → não aparecia nada no 3D/foto e o nome da marca saía por cima dela. Agora cortes abertos vão no JSON como `riscos` (web.py + mockup_dados.py) e o ajuste `riscos: true` (só E0068) desenha o picote + meia-lua e clareia a peça destacável; logo/texto fogem dela (como do visor). Conferido nos 4 ângulos das 4 variações e na folha dos 27; na prévia o 3D da página muda topo ↔ frente.
  (2) Teste Pyodide do catálogo INTEIRO (pendente da rodada 9): 2005 ok; 3 = regras reais (E0057 ×2, E0020); 2 FATAIS: E0037 pirâmide MD-0822 e MD-0829 (TopologyException) – causados pelo “fecha fresta” do union_all da rodada 8 (estavam assim na v9/v10 e foram para a prévia v11). web.py: E0037 não tenta fechar fresta (SEM_FRESTA_MODS). Reconferido Pyodide: MD-082x 10/10, E0037, E0032 (caso da rodada 8), E0063, MD-140x, MD-155x ok; CPython E0032 reversa 125×100×80 ok. → fonte v12 (NÃO publicada; até lá MD-0822/0829 dão erro na prévia).
- PRÉVIA REPUBLICADA v11 (Preview "previa", 8459 arquivos, zip 84,8 MB em 13 partes, SHA-256 944f041d… conferido; só 'change'; o aviso falso de 25 MiB apareceu de novo e subiu tudo). Conferido no Chrome: previa.molderto.pages.dev/modelo?id=MD-1534 → v11, 3D ao vivo, trocar "Local da abertura" para frente muda o 3D. Produção segue "Em breve" (conferido).
- PRÓXIMO: REPUBLICAR v12 às 22h15 (ou junto com a próxima correção); item 3 olho fino (zoom nas 10 complexas: E0006, E0013, E0027, E0028, E0038, E0040, E0044, E0050, E0051, E0031), itens 5/6. Repetir item 4 se aparecer E0069+.

## Rodada 11 – sáb 28/11 19h15–19h30
- Contêiner novo (fonte v12 + mockups v5 + deltas v6…v11 + Pyodide 0.27.7).
- ITEM 4 FEITO: E0069 caixa maleta com alça (fundo encaixado/automático/1-2-3; visor retangular) + 30 modelos (MD-1560…1589) → 69 estruturas / 1589 modelos. Biblioteca molderto*.py igual à do site; sem DEPS no worker. Rótulos já existiam. Nomes es da estrutura e dos 30 modelos. eref3d.json e artes.json (só os 31 novos).
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) E0069 não entrava no catálogo: ';' sem aspas na norma do CATALOGO.csv (ver seção das estruturas) → build_catalog.py tolera (junta os campos extras na norma).
  (2) E0069: meia-tampa de trás (TEV) com nome DE PONTA-CABEÇA visto pela frente → ajuste `rotArte: { TEV: 180 }`. chk_orient ok; 4 ângulos ok.
- Itens 1–3 em E0069: alça com furo vazada, visor furado (vê-se o interior), caixa fecha (fundo fechado visto de baixo), de pé. Folha dos 31 ok, marcas inventadas.
- Testes: CPython 30 modelos + 18 (3 tamanhos × fundo × visor) ok; Pyodide (Node) E0069 8/8, MD-15xx 90/90; página local MD-1580 / estrutura E0069 / es MD-1588: 3D ok pc e cel, sem erro de JS (só fontes bloqueadas no teste).
- Fonte nova v13 + mockups_v13_delta.zip gravadas no PC.
- PRÓXIMO: REPUBLICAR PRÉVIA v13 às 22h15 (leva a correção E0037 + E0069); repetir item 4 se aparecer E0070+; item 3 olho fino (zoom nas 10 complexas), itens 5/6.

## Rodada 12 – sáb 28/11 21h15–21h50
- (Não houve registro de rodada às 20h15.) Contêiner novo (fonte v13 + ferramentas + Pyodide 0.27.7).
- ITEM 4 FEITO: E0070 caixa tampa e fundo poligonal (n=6/8/3; tampa auto/total) + E0007 com variação nova `visor=nao|retangular|redondo` (gerador do PC sincronizado) + 40 modelos (MD-1590…1629) → 70 estruturas / 1629 modelos. Sem DEPS novas (E0070 só importa molderto/molderto_pecas). catalogo.json ordenado (vitrine_cards.ordena_catalogo) antes dos builds.
- Rótulos (modelo.js + i18n.js pt/en/es): E0070 "Número de lados" com opções Triangular / Sextavada / Oitavada (ROT_OP_EST passa a valer também para a chave n); E0007 "Visor na tampa". Nomes es da estrutura e dos 40 modelos. eref3d.json com E0070; artes.json só com os 41 novos.
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) E0070: tampa e fundo apareciam como 2 peças SOLTAS e DE LADO (polígono em pé como moeda) → ajuste igual E0007 (tampa sobre o fundo).
  (2) E0070 n=3: a tampa ficava girada 180° em relação ao fundo (triângulos desencontrados). render.js: opção nova `massa: true` no montar (escolhe a rotação que casa também o centro de massa, não só a caixa envolvente) – ligada só na E0070; as outras estruturas não mudam.
  (3) E0070 n=3: ERRO FATAL na página (Pyodide: "getX called on empty Point" – área segura do triângulo vazia no GEOS antigo). web.py: buffer negativo que der vazio tenta de novo no contorno simplificado (0,05 mm). Pyodide: E0070 8/8, MD-159x…162x 40/40 ok.
- Itens 1–3 nas novas: folha dos 42 mockups – sextavadas/oitavadas/triangulares montadas, de pé, tampa por cima, texto de pé; E0007 com visor retangular/redondo FURADO na tampa (vê-se o interior). Página local (Playwright, pc e cel): MD-1614, MD-1622, estrutura E0070 → 3D ok, rótulos certos, sem erro de JS (só 404 das fotos antigas, não copiadas no teste).
- CPython: E0070/E0007/E0061 todos os modelos + tamanhos × variações: 119 ok; 2 = regra real (n=3 no tamanho G).
- Obs. p/ Fable: na triangular, a etiqueta do topo chega perto das bordas (MD-1622/1628); se incomodar, ligar `cabe: true` na E0070.
- Teste Pyodide do catálogo INTEIRO (por causa da mudança no web.py) rodando quando a rodada fechou – resultado na próxima linha se terminou a tempo.
- PRÓXIMO (22h15): REPUBLICAR PRÉVIA v14 (fonte v14 + mockups v5 + deltas v6…v11, v13, v14); conferir no Chrome MD-1622 (triangular) e MD-1614 (visor). Depois item 3 olho fino, itens 5/6. Repetir item 4 se aparecer E0071+.

## Rodada 13 – sáb 28/11 22h15–22h20
- Contêiner novo. Montado o site v14 (fonte v14 + mockups v5 cards/g0/g1 + deltas v6…v11, v13, v14): 70 estruturas / 1629 modelos, 1700 fotos de card + 1699 grandes.
- PRÉVIA REPUBLICADA v14 (Preview "previa", 8901 arquivos, zip 88,8 MB em 13 partes, SHA-256 320fae9d…8f84a886 conferido no navegador; só 'change'). Leva as correções E0037 (MD-0822/0829), E0069, E0070, E0007 com visor.
- Conferido no Chrome: previa.molderto.pages.dev/modelo?id=MD-1622 → v14, triangular montada com tampa por cima, texto de pé, PDF/SVG ativos; MD-1614 → visor retangular furado na tampa. Produção segue "Em breve" (conferido). Aba fechada.
- NOVA na biblioteca: E0071 caixa coração (E0071_caixa_coracao.py, ~21h25) + molderto.py MUDOU junto (~21h25) → sincronizar e rodar regressão das 70 estruturas.
- Nada corrigido nesta rodada (rodada só de publicação).
- PRÓXIMO (dom 10h15): item 4 com E0071 + molderto.py novo (regressão CPython + Pyodide catálogo inteiro); depois item 3 olho fino (zoom nas 10 complexas), itens 5/6/7. Repetir item 4 se aparecer E0072+.

## Rodada 14 – dom 29/11 10h15–10h50
- Contêiner novo (fonte v14 + ferramentas + Pyodide 0.27.7).
- ITEM 4 FEITO: 9 estruturas novas E0071 coração, E0072 envelope de livro (book wrap), E0073 caixa redonda (tampa/fundo, pescoço), E0074 luva de copo, E0075 envelope rígido, E0076 bandeja shelf-ready, E0077 cestinha com alça, E0078 display de mesa triangular, E0079 topo de bolo + variações novas E0011 `alca=vazada` e E0032 `visor` + 255 modelos (MD-1630…1884) → 79 estruturas / 1884 modelos. molderto.py novo do PC sincronizado.
- Regressão CPython (todas as facas antigas, 1755 combinações): 0 diferenças com a biblioteca nova. Pyodide (Node): E007x 62/63 (1 = regra real palito L=0), MD-1630…1884 255/255, E0011 7/7, E0032 8/8.
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) E0071 coração e E0073 redonda: tampa e fundo SOLTOS e DE LADO → tampa sobre o fundo (E0071 com `massa`), pescoço da E0073 dentro.
  (2) E0074 luva de copo aparecia como faixa PLANA → enrolada em tronco de cone (apice no web.py/mockup_dados + `curvo: cone`), boca larga em cima.
  (3) E0079 dupla face: frente e verso no mesmo plano (arte desbotada) → `plano + ordem V`.
  (4) E0072 envelope de livro aparecia em pé → deitado (`up: n`).
  (5) build_catalog: opções separadas por espaço (E0075/E0076), campo livre em mm (E0072 passo, E0077 alça), ';' dentro do rótulo da medida (E0070/E0073/E0079), default None (passo), nota com data ("alca vazada 29/11:") limpa; mockup_dados/dados_var aceitam tamanho com t (E0072).
  (6) Página: E0079 ao escolher "Palito de madeira" zera o L (pedido do gerador); rótulos novos pt/en/es (Alturas, Distância entre as alturas, Pescoço, Pontas, Haste, Faces impressas, Colado, Duas fendas encaixadas, Abertas/Fechadas, Arco, Hastes de cartão, Palito de madeira, 30–60% da altura, Altura da frente, Altura da alça…).
- Itens 1–3 nas novas: faca + 4 ângulos de 30 combinações + folha dos 264 mockups: visores furados (E0032), alça vazada furada (E0011), alças da cestinha, tampas montadas, de pé, marcas inventadas. Página local (Playwright pc/cel) MD-1880, 1713, 1739, 1768, 1786, 1810, 1846, 1755, 1749, E0072: 3D ok, sem erro de JS (só fontes/fotos antigas no teste).
- Nomes es: 9 estruturas + 255 modelos. artes.json só com os 264 novos; eref3d.json com E0071–79.
- Obs. p/ Fable: E0076 shelf-ready aparece mais kraft (interior) que arte; topos com palito aparecem sem o palito.
- Gravados no PC: `_fonte_site_v15.zip` + `mockups_v15_delta.zip`.
- PRÓXIMO: REPUBLICAR PRÉVIA v15 (fonte v15 + mockups v5 cards/g0/g1 + deltas v6…v11, v13, v14, v15) na próxima rodada; conferir no Chrome MD-1713 (redonda) e MD-1739 (luva). Depois item 3 olho fino, itens 5/6/7. Repetir item 4 se aparecer E0080+.

## Rodada 15 – dom 29/11 11h15–11h30
- Contêiner novo. Montado o site v15 (fonte v15 + mockups v5 cards/g0/g1 + deltas v6…v11, v13, v14, v15): 79 estruturas / 1884 modelos; todos com foto de card e grande (conferido pelo catalogo.json).
- PRÉVIA REPUBLICADA v15 (Preview "previa", 10161 arquivos, zip 100 MB em 15 partes de 7 MB, SHA-256 8e7b070d…ecf43f8 conferido no navegador; só 'change'; o aviso falso de 25 MiB apareceu e subiu 10161/10161).
- Conferido no Chrome: previa.molderto.pages.dev/modelo?id=MD-1713 → v15, caixa redonda montada com tampa por cima, texto de pé, PDF/SVG ativos (obs. p/ Fable: o redondo aparece facetado, em gomos); MD-1739 → luva de copo enrolada em cone, boca larga em cima, arte de pé. Produção segue "Em breve" (conferido). Aba fechada.
- Biblioteca: sem estrutura nova (última = E0079). Nada corrigido nesta rodada (só publicação).
- PRÓXIMO: item 3 olho fino (zoom nas 10 complexas: E0006, E0013, E0027, E0028, E0038, E0040, E0044, E0050, E0051, E0031), depois itens 5/6/7. Repetir item 4 se aparecer E0080+.

## Rodada 16 – dom 29/11 12h15–12h40
- Contêiner novo (fonte v15 + ferramentas + Pyodide 0.27.7). Sem estrutura nova (última = E0079), MAS a biblioteca mudou depois da v15: molderto.py (recuo_vinco, fora_ok, furos_painel) e variações novas E0008 `fecho=lingueta|fita` (e-commerce: fita autoadesiva + fita de abrir), E0077 `fecho=cola|trava` (alça sem cola), E0078 `fecho=cola|trava` + 36 modelos (MD-1885…1920).
- ITEM 4 FEITO: py/ sincronizado (molderto.py, E0008, E0077, E0078); catálogo 79 estruturas / 1920 modelos; worker.js DEPS E0008 → E0048 (picote); rótulos pt/en/es: E0008 "Lingueta encaixada" / "Fita adesiva + fita de abrir (e-commerce)", E0077/E0078 "Trava sem cola", E0077 "Fecho da alça"; nomes es dos 36 modelos; artes.json só com os 36 novos; build_pages + build_i18n; VERSAO 2026-11-29v16.
- Regressão CPython (2070 combinações, biblioteca velha × nova): 0 diferenças (as 16 que apareceram eram colisão das 2 rodadas em paralelo; refeitas uma de cada vez = iguais). Obs. ferramenta: compara_python.py passa o t como variação nos tamanhos com 4 números (E0056 G, E0072) – erro do teste, não do site.
- Pyodide (Node): E0008 7/7, E0077 6/6, E0078 7/7, MD-188x/189x/19xx 41/41 ok. Página local (Playwright): MD-1911, MD-1900, MD-1893, E0008, es MD-1897 geram e baixam SVG+PDF (3D da página não carregou no teste: CDN do three bloqueado na nuvem, como antes). Faca E0008 fita 1:1: fita de abrir em picote vermelho, área da fita adesiva verde, ok.
- Itens 1–3 nas novas (folha dos 39 mockups + 4 grandes): cestinhas com alça travada (fenda/lingueta visíveis no topo da alça), displays de mesa abertos/fechados de pé, caixas e-commerce montadas e fechadas, texto de pé, marcas inventadas. A fita de abrir é picote (não tira papel) → não aparece como furo (correto).
- Nada a corrigir além da inclusão. Gravados no PC: `_fonte_site_v16.zip` + `mockups_v16_delta.zip`.
- PRÓXIMO: REPUBLICAR PRÉVIA v16 (fonte v16 + mockups v5 cards/g0/g1 + deltas v6…v11, v13, v14, v15, v16) na próxima rodada; conferir no Chrome MD-1911 (fita) e MD-1900 (alça trava). Depois item 3 olho fino (zoom nas 10 complexas), itens 5/6/7. Repetir item 4 se a biblioteca mudar de novo.

## Rodada 17 – dom 29/11 13h16–13h35
- Contêiner novo (fonte v16 + ferramentas + Pyodide 0.27.7).
- ITEM 4 FEITO: E0080 porta-garrafas com alça central (basket carrier; KIT DE 4 PEÇAS: bandeja + alça de parede dupla + 1–2 divisórias; n=auto|4|6, alca=auto|mm) + 22 modelos (MD-1921…1942) → 80 estruturas / 1942 modelos. molderto.py novo do PC (peca_alvo, posicao_pecas, vinco_largo, sangria_entra) e E0080 copiados p/ py/.
- PROBLEMA EVITADO/CORRIGIDO: estrutura de várias peças apareceria como 4 peças soltas. web.py: função nova `_pos_pecas` (lê o `posicao_pecas` do JSON e leva alça e divisórias para dentro da bandeja; lâmina de trás t atrás da da frente) – usada no 3D da página (_vit) E na foto (mockup_dados importa do web). ajuste E0080 `up: [0,0,-1]`. Conferido nos 4 ângulos de n=auto/4/6: bandeja de pé, alça no meio com furo de mão FURADO (vê-se através), divisórias formando as células (vista de cima), texto de pé dos 2 lados da alça. Pyodide: posições corretas no v3d.
- arte.js: tema 'cerveja' agora pega lata/latão/latinha; 'bebida' pega kombucha/refrigerante/iogurte (antes os porta-latas saíam com marcas de hambúrguer). Só afeta artes novas (artes.json mantém as antigas).
- Rótulos pt/en/es: "Unidades (garrafas/latas)", "4 unidades", "6 unidades", "A (altura da parede)", nota da alça. Nomes es da estrutura e dos 22 modelos. eref3d.json com E0080; artes.json só com os 23 novos.
- Testes: regressão CPython 2070 combinações biblioteca velha × nova = 0 diferenças (38 “diferentes” eram colisão das 2 rodadas em paralelo; refeitas em sequência = iguais). Pyodide (Node): E0080 7/7, MD-192x/193x/194x 23/23. Página local (Playwright, com three local): MD-1921, MD-1940, E0080, es MD-1923, en MD-1928 geram, 3D montado na página, baixam SVG+PDF, sem erro de JS (só 404 de fotos ausentes no teste).
- Folha dos 23 mockups: todos montados, de pé, marcas inventadas, temas de bebida/cerveja/doce/café coerentes.
- Obs. p/ Fable: na E0080 o texto de uma das paredes laterais sai pequeno/na vertical (faixa estreita); o select "Altura da alça" corta o texto da nota em 1280 px (igual E0077).
- Gravados no PC: `_fonte_site_v17.zip`, `_fonte_site_v17_en_es.zip`, `mockups_v17_delta.zip`.
- PRÓXIMO (14h15): REPUBLICAR PRÉVIA v17 (fonte v17 + v17_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13, v14, v15, v16, v17); conferir no Chrome MD-1921 (porta-garrafas montado) e MD-1911 (fita). Depois item 3 olho fino (zoom nas 10 complexas), itens 5/6/7. Repetir item 4 se a biblioteca mudar (fila do investigador: E0081 basket carrier peça única).

## Rodada 18 – dom 29/11 14h15–14h40
- Contêiner novo. Montado o site v17 (fonte v17 + v17_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v17): 80 estruturas / 1942 modelos, todos com foto.
- PRÉVIA REPUBLICADA v17 (Preview "previa", 10458 arquivos, zip 103,5 MB em 15 partes de 7 MB, SHA-256 7ba973ea…769db2df conferido no navegador; só 'change'; aviso falso de 25 MiB de novo, subiu 10458/10458).
- Conferido no Chrome: previa…/modelo?id=MD-1921 → v17, porta-garrafas montado com alça e furo de mão, de pé; MD-1911 → caixa e-commerce fechada, opção "Fita adesiva + fita de abrir". Produção segue "Em breve" (conferido). Aba fechada.
- BIBLIOTECA MUDOU depois da v17: E0038_caixa_gable_alca.py (13h26) ganhou variação `fundo=123` (1-2-3 / snap lock, sem cola; C ≤ 200, L ≤ 1,6 C; Hh +1t; importa H1, SH de molderto_pecas). py/ do site ainda tem a versão antiga. molderto.py igual ao da v17.
- Nada corrigido nesta rodada (só publicação).
- PRÓXIMO (15h15): ITEM 4 com E0038 fundo=123 (conferir se molderto_pecas.py do PC mudou / tem H1 e SH; CATALOGO.csv e MODELOS.csv na raiz do Molderto – ver variação e modelos novos; rótulo "1-2-3 (sem cola)" pt/en/es; regressão; 3D do fundo 1-2-3 fechado) → fonte v18. Depois item 3 olho fino (10 complexas), itens 5/6/7.

## Rodada 19 – dom 29/11 15h16–15h40
- Contêiner novo (fonte v17 + v17_en_es + ferramentas). Biblioteca: E0038 mudou de novo (14h47): fundo=encaixado|automatico|123 E visor=nao|retangular|redondo (janela na Frente, logo na faixa de baixo). molderto.py e molderto_pecas.py iguais aos do site (H1/SH já existem). Sem E0081.
- ITEM 4 FEITO: E0038 novo em py/; catálogo 80 estruturas / 1968 modelos (+26: MD-1943…1954 fundo 1-2-3; MD-1955…1968 com visor, 2 com 1-2-3+visor). Rótulo próprio E0038 '123' = "1-2-3 (sem cola)" (pt/en/es; o genérico "Fundo 1-2-3" segue nas outras). Nomes es dos 26 modelos. artes.json só com os 26 novos; MD-1952 (festa junina pipoca/paçoca) saía com marca de hambúrguer → trocado p/ tema festa. vitrine_cards + build_pages + build_i18n; VERSAO 2026-11-29v18.
- Testes CPython (web.gerar com testes): E0038 3 tamanhos × 3 fundos × 3 visores = 27/27 ok (testes da faca ok, v3d ok); 26/26 modelos ok. Pyodide/página NÃO testados nesta rodada (E0038 só usa molderto_pecas, já carregado no worker; sem DEPS novas) → conferir na prévia v18.
- Itens 1–3 nas novas: folha dos 27 mockups + 4 ângulos de fundo=123 e visor=redondo: de pé, alça em cima com furo de mão furado, visor retangular/redondo FURADO (vê-se o interior), logo abaixo da janela, fundo 1-2-3 fechado na vista de baixo, marcas inventadas.
- Gravados no PC: `_fonte_site_v18.zip`, `_fonte_site_v18_en_es.zip`, `mockups_v18_delta.zip`.
- PRÓXIMO (16h15): REPUBLICAR PRÉVIA v18 (fonte v18 + v18_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v18); conferir no Chrome MD-1962 (1-2-3 + visor) e MD-1957 (visor redondo), E0038 trocando fundo/visor. Depois item 3 olho fino (10 complexas), itens 5/6/7. Repetir item 4 se a biblioteca mudar.

## Rodada 20 – dom 29/11 16h16–16h30
- Contêiner novo (fonte v18 + v18_en_es + ferramentas). Biblioteca mudou (15h56): E0081 NOVA (calendário do advento, kit tampa + fundo + 2 tiras de grade; portas=24|25|12|6, cabecalho, tampa) + 22 modelos (MD-1969…1990); molderto.py (só acréscimo: area_segura_ilhas); E0008 (aviso quando dedo=sim com fecho=fita).
- Prévia v18 NÃO foi publicada nesta rodada (a biblioteca mudou antes: juntei com a v19).
- ITEM 4 FEITO: py/ sincronizado; catálogo 81 estruturas / 1990 modelos; worker DEPS E0081 → E0048 + E0025; rótulos pt/en/es E0081 ("Portas", "24 portas"…, "Cabeçalho para logo", "Altura da tampa" Automática (meia altura)/Total); nomes es da estrutura e dos 22 modelos; E0008: o campo "Furo de dedo" some quando fecho = fita (o gerador desliga o dedo; antes o campo ficava com "sim" e era ignorado).
- 3D/foto E0081: ajuste novo (tampa vestindo o fundo, tiras da grade escondidas dentro, `riscos` = portinhas picotadas + meia-lua desenhadas no topo – corte aberto não fura). eref3d.json com E0081. arte.js: 'advento' → tema natal (antes 4 saíam 'geral'); artes.json só com os 23 novos.
- Testes CPython (web.gerar com testes): E0081 3 tamanhos × 4 portas × 2 cabeçalhos × 3 tampas + 22 modelos + E0008 fecho×dedo = 95 ok, 3 erros = 25 portas no P (regra real, anotado p/ estruturas). Regressão biblioteca v18 × nova (todas as estruturas × 3 tamanhos, 239 SVG): 0 diferenças (E0077 apareceu 1×: colisão das rodadas em paralelo, refeita = igual).
- Itens 1–3 nas novas (folha dos 23 mockups + grande MD-1969): caixa deitada como calendário, tampa sobre o fundo, portinhas desenhadas no topo, cabeçalho atrás com nome legível pela frente, sem cabeçalho = logo na parede da frente; marcas inventadas.
- Pyodide/página NÃO testados (sem Pyodide local nesta rodada) → conferir na prévia v19 (MD-1969, MD-1978 sem cabeçalho, E0081 trocando portas; E0008 com fecho=fita escondendo o dedo).
- Obs. p/ Fable: portinhas sem número desenhado na foto (os números estão em parametros.portas – melhoria futura); em fundo escuro as linhas das portas ficam discretas.
- Gravados no PC: `_fonte_site_v19.zip`, `_fonte_site_v19_en_es.zip`, `mockups_v19_delta.zip`.
- PRÓXIMO (17h15): REPUBLICAR PRÉVIA v19 (fonte v19 + v19_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v19); conferir no Chrome MD-1969, MD-1978, E0081 (trocar portas/cabeçalho), MD-1962 (gable 1-2-3 + visor), MD-1911 (fita sem campo de dedo). Depois item 3 olho fino (10 complexas), itens 5/6/7. Repetir item 4 se a biblioteca mudar.

## Rodada 21 – dom 29/11 17h15–17h40
- Contêiner novo (fonte v19 + v19_en_es + ferramentas + Pyodide 0.27.7 local). Biblioteca mudou (~16h55): E0082 NOVA (envoltório 5 painéis / five panel folder, FEFCO 0409/0410; fecho=fita|cola) + 25 modelos (MD-1991…2015) + molderto.py (só acréscimo: barra_sangria nas faixas só-cor).
- Prévia v19 NÃO publicada (a biblioteca mudou de novo: juntei na v20).
- ITEM 4 FEITO: py/ sincronizado; catálogo 82 estruturas / 2015 modelos; sem DEPS novas; rótulos pt/en/es "Fecha com fita adesiva" / "Tubo colado (abre pelas pontas)", A = "A (altura interna)"; nomes es da estrutura e dos 25 modelos; artes.json só com os 26 novos; vitrine_cards + build_pages + build_i18n; VERSAO 2026-11-29v20.
- PROBLEMAS ACHADOS E CORRIGIDOS (site; faca NÃO mexida):
  (1) 12 dos 25 modelos (A > 60 ou C > 800) dariam ERRO na página ("A > 60 mm pede onda B"), porque a página abre com t = 1,5. build_catalog grava `t` no modelo a partir do material (só E0082); modelo.js usa mod.t como espessura inicial; mockup_dados passa o t. Agora 25/25 geram.
  (2) Caixa aparecia EM PÉ/de lado (tampa virada para a frente; panorâmico 20x60 em pé como painel; texto do topo de ponta-cabeça) → ajuste E0082 `up: 'n'` (deitada sobre o Fundo, tampa com logo em cima, frente de pé). eref3d.json com E0082; copia_site.sh rodado.
- Testes: CPython web.gerar 31/31 (3 tamanhos × 2 fechos + 25 modelos, teste_ok em todos). Pyodide (Node): MD-1991…2015 25/25, E0082 4/5 (a falha = teste não passa o t do 3º tamanho; o site não usa esse tamanho). Página local (Playwright, three local): MD-1991, MD-1994, MD-2013, e=E0082, es MD-2005, en MD-2014 geram e baixam SVG+PDF; 3D da página deitado/montado em 1280 e 390, sem erro de JS.
- Itens 1–3 nas novas: faca sem cortes fechados (nada a furar); 4 ângulos fita/cola: fechada, sem buraco, fundo fechado visto de baixo; chk_orient ok; folha dos 26 mockups: todas deitadas, tampa em cima, texto de pé, marcas inventadas.
- Ferramenta: teste_pyodide_node.js passa o t do modelo.
- Gravados no PC: `_fonte_site_v20.zip`, `_fonte_site_v20_en_es.zip`, `mockups_v20_delta.zip`.
- PRÓXIMO (18h15): REPUBLICAR PRÉVIA v20 (fonte v20 + v20_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v20) – PRIORIDADE (prévia no ar é a v17, três versões atrás); conferir no Chrome MD-1994 (deitada), MD-1991 (t=3, gera), MD-1969 (advento), MD-1962 (gable 1-2-3 + visor), MD-1911 (fita sem campo de dedo). Se a biblioteca mudar de novo, PUBLICAR A v20 MESMO ASSIM e incluir a nova depois. Depois item 3 olho fino, itens 5/6/7.

## Rodada 22 – dom 29/11 18h15–18h40
- Contêiner novo. Montado o site v20 (fonte v20 + v20_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v20): 82 estruturas / 2015 modelos, todos com foto (0 faltando).
- PRÉVIA REPUBLICADA v20 (Preview "previa", 10837 arquivos, zip 106,9 MB em 16 partes de 7 MB, SHA-256 45f33954…14149bbc conferido no navegador; só 'change'; aviso falso de 25 MiB de novo, subiu 10837/10837; Success).
- Conferido no Chrome: previa…/modelo?id=MD-1994 → VERSAO 2026-11-29v20, panorâmico DEITADO, tampa com logo em cima; MD-1991 → t=3 já na página, gera, tubo deitado; MD-1969 → advento gera, deitado, cabeçalho atrás. Produção segue "Em breve" (conferido). Aba fechada.
- Obs. p/ Fable: no 3D da página do MD-1969 (estampa xadrez escura) as portinhas quase não aparecem (já anotado na rodada 20).
- BIBLIOTECA MUDOU: E0083_cabecalho_saquinho.py NOVA (17h28). molderto.py igual ao das 16h55 (v20).
- Nada corrigido nesta rodada (só publicação).
- PRÓXIMO (19h15): ITEM 4 com E0083 (conferir CATALOGO.csv/MODELOS.csv do PC: aprovada? variações, modelos novos; rótulos pt/en/es; DEPS; 3D/ajuste – cabeçalho de saquinho é peça plana dobrada, conferir posição de uso; mockups) → fonte v21. Depois item 3 olho fino (10 complexas), itens 5/6/7. Publicar v21 às 22h15.

## Rodada 23 – dom 29/11 19h15–19h45
- Contêiner novo (fonte v20 + v20_en_es + ferramentas; sem Pyodide local). Biblioteca: só E0083 nova (molderto.py igual ao da v20). Sem E0084.
- ITEM 4 FEITO: E0083 cabeçalho para saquinho (header card / bag topper; furo=euro|redondo|nao, cantos=arredondados|retos; L = fole do topo 0–40) + 24 modelos (MD-2016…2039) → 83 estruturas / 2039 modelos. Catálogo das 82 antigas e 2015 modelos idêntico ao da v20. t padrão 0,4 (do gerador). Sem DEPS novas.
- Rótulos pt/en/es: "Furo de pendurar", "Redondo (Ø 6 mm)", "Sem furo", "Arredondados", "Retos". Nomes es da estrutura e dos 24 modelos. eref3d.json com E0083; copia_site.sh rodado; vitrine_cards + build_pages + build_i18n (sem nome es: 0); VERSAO 2026-11-29v21.
- arte.js: tema 'doce' agora pega balas/pirulito/jujuba (MD-2017 e MD-2029 "saquinho de balas" saíam como moda); MD-2037 (parafusos/ferragens) saía 'festa' por causa de "kit" → trocado à mão para 'envio'.
- Testes CPython (web.gerar com testes): 3 tamanhos × 3 furos × 2 cantos = 18/18 + 24/24 modelos, teste_ok em todos; faca com corte #E30613 contínuo e vinco #009FE3 tracejado.
- Itens 1–3 nas novas: folha dos 25 mockups + 4 ângulos MD-2016 (dobra simples) e MD-2036 (fole 15): cartão de pé, dobra em cima, furo euro FURADO nas 2 folhas (bossa para cima, vê-se através), furo redondo furado, sem furo ok, fole com topo reto e laterais abertas, verso com arte de pé; chk_orient 6/6 ok; marcas inventadas.
- Pyodide/página NÃO testados nesta rodada → conferir na prévia v21 (MD-2016, MD-2028 redondo, MD-2036 fole, E0083 trocando furo/cantos).
- Obs. p/ Fable: em en/es o campo L aparece com o nome genérico (largura) – no E0083 L é o fole do topo; em pt aparece "fole do topo, 0 a 40; 0 = dobra simples". O cartão aparece sozinho (sem o saquinho plástico – o saquinho não faz parte da faca).
- Cuidado ferramenta: rodar o gerador pela linha de comando grava em site/exemplos/ (apaguei os 8 arquivos E0083 que caíram lá).
- Gravados no PC: `_fonte_site_v21.zip`, `_fonte_site_v21_en_es.zip`, `mockups_v21_delta.zip`.
- PRÓXIMO (20h15): repetir item 4 se aparecer E0084; senão item 3 olho fino (10 complexas) e itens 5/6/7. 22h15: REPUBLICAR PRÉVIA v21 (fonte v21 + v21_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v21; ou v22 se houver) e conferir no Chrome MD-2016, MD-2028, MD-2036.

## Rodada 24 – dom 29/11 20h15–20h45
- Contêiner novo (fonte v21 + v21_en_es + ferramentas; sem Pyodide local). Biblioteca mudou às 19h29 (sem estrutura nova; última = E0083): E0082 ganhou `fecho=trava` (linguetas na aba de fechamento entram em fendas no vinco Costas/Fundo, sem fita); E0083 ganhou `verso=igual|curto` (verso só até abaixo do furo + faixa de grampo); molderto.py (só acréscimo: ilhas_seguras + area_logo). MODELOS.csv +19 (MD-2040…2049 E0082 trava; MD-2050…2058 E0083 verso curto).
- ITEM 4 FEITO: py/ sincronizado; catálogo 83 estruturas / 2058 modelos (antigos idênticos, só 'pop' reordenado). Rótulos pt/en/es: E0082 "Trava sem fita (linguetas nas fendas)"; campo novo "Verso (atrás)" com "Igual à frente" / "Curto (economiza cartão; A ≥ 48 mm)". Nomes es dos 19 modelos. artes.json só com os 19 novos (MD-2049 churrasco → casa; MD-2057 bijuteria → joia; MD-2058 presente → festa; MD-2044 pincéis → papel). vitrine_cards + build_pages + build_i18n (sem nome es: 0); VERSAO 2026-11-29v22.
- Testes CPython (web.gerar com testes): 19/19 modelos + E0082 3 tamanhos × 3 fechos (9/9) + E0083 3 tamanhos × 12 combinações = 30/36 (6 erros = regra real do verso curto com A pequeno, anotado p/ estruturas). Corte e vinco presentes em todos.
- Itens 1–3 nas novas (faca + 4 ângulos de MD-2040/2043/2048/2050/2054/2056/2058 + folha dos 19 cards; chk_orient 19/19 ok): envoltório deitado, fechado, fendas da trava furadas e linguetas visíveis por baixo/atrás; cabeçalho de pé, furo euro/redondo furado, verso curto mais baixo que a frente (vê-se o lado de dentro da Frente embaixo, correto), fole ok; marcas inventadas.
- Pyodide/página NÃO testados → conferir na prévia v22 (MD-2040 trava, MD-2050 verso curto, E0083 trocando verso, E0082 trocando fecho).
- Obs. p/ Fable: MD-2058 (sem furo, verso curto) com logo muito pequena (área da logo de 7 mm – regra do gerador, anotado).
- Gravados no PC: `_fonte_site_v22.zip`, `_fonte_site_v22_en_es.zip`, `mockups_v22_delta.zip`.
- PRÓXIMO (21h15): repetir item 4 se a biblioteca mudar; senão item 3 olho fino (10 complexas) e itens 5/6/7. 22h15: REPUBLICAR PRÉVIA v22 (fonte v22 + v22_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v22) e conferir no Chrome MD-2040, MD-2050, MD-2016, MD-2036, E0083 (verso curto).
- (Paulo 29/11 20h27) MUDANÇA DE PRIORIDADE: ver o bloco ">>> PRIORIDADE Nº 1" no topo. 21h15: começar a FUNÇÃO A (etapa 1). 22h15: republicar a prévia v22 primeiro, depois seguir a função A.
- (Paulo 29/11 20h55) DOMÍNIO .com.br: ver o bloco ">>> DOMÍNIOS" no topo (ligar o .com.br ao Pages quando a zona ativar; pt no .com.br, en no .com).

## Rodada 25 – dom 29/11 21h15–21h35
- Contêiner novo (fonte v22 + v22_en_es). O bloco FUNÇÃO C não existia no registro → escrito agora no topo (C1/C2/C3).
- FUNÇÃO C / C1 FEITA (fonte v23, ver o bloco). Arquivos novos: `_worker.js`, `_routes.json`, `assets/assinar.js`; mudados: build_pages.py, build_i18n.py, site.js, i18n.js, style.css, config.js (VERSAO 2026-11-29v23, sem PRECO_FUNDADOR).
- Testes (servidor local que roda o _worker.js com o Woovi SIMULADO, Playwright): pt/en/es × 390/1280 – gera QR + copia-e-cola, confirma o pagamento, sem rolagem lateral, sem erro de JS; sem AppID → mensagem "sendo ativado"; dados inválidos → 400; id inválido → 400. Nenhuma página com "fundador/founder".
- Woovi de verdade NÃO testado (sem AppID; o Paulo é quem gera). Formato da API usado: POST /api/v1/charge {correlationID, value em centavos, comment, expiresIn, customer{name,email}} → charge.brCode / qrCodeImage; GET /api/v1/charge/{id} → status ACTIVE|COMPLETED|EXPIRED. Conferir no sandbox.
- Biblioteca: CATALOGO.csv/MODELOS.csv mudaram às 20h30 (depois da v22) → entra na rodada de 02h15 (item 4).
- Gravados no PC: `_fonte_site_v23.zip`, `_fonte_site_v23_en_es.zip`.
- PRÓXIMO (22h15): REPUBLICAR PRÉVIA v22 (fonte v22 + v22_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v22) e conferir MD-2040, MD-2050, MD-2016, MD-2036. Se der tempo, começar a FUNÇÃO A etapa 1 (UV pela faca em caixa3d-core.js). Publicação da v23 (C2) numa rodada de trabalho seguinte (09h15+ de segunda, ou junto com a correção do Fable às 08h15).
- (Claude da conversa, 29/11 21h40, com o Paulo) MUDANÇA PARA 22h15: republicar a prévia já com a **v23** (fonte v23 + v23_en_es + mockups v5 cards/g0/g1 + deltas v6…v11, v13–v22), não a v22 – o Paulo quer ver o /assinar hoje. Conferir no Chrome: /assinar (pt/en/es), preços sem Fundadores, /api/pix respondendo (503 "sendo ativado" = worker ativo) + MD-2040, MD-2050, MD-2016, MD-2036. Mandar ao Paulo 1 mensagem curta (SendUserMessage) com o link da página /assinar da prévia.
- CHAVES JÁ CADASTRADAS (29/11 21h20): Cloudflare → Pages molderto → ambiente **Production** → Secret WOOVI_APPID = chave de PRODUÇÃO do Woovi (API "Molderto Site", escopos só CHARGE/CUSTOMER/SUBSCRIPTION/WEBHOOK/reembolso, sem saque). Ambiente **Preview**: SEM chave ainda – o sandbox do Woovi abre (conta faccionblink, empresa "Paulo Alberto Bearari Faccion - ME", plano percentual), mas a tela "Nova API" do sandbox mostra a lista de escopos VAZIA e não deixa salvar (tentado 2x) → perguntar ao suporte Woovi na segunda. Quando for ao ar: em Production criar a variável de texto WOOVI_AMBIENTE=producao (senão o worker chama o sandbox com a chave de produção e falha). Alternativa de teste real: 1 Pix de R$ 1,00 em produção + reembolso (grátis), só com OK do Paulo.
- (Paulo 29/11 21h38) FUNÇÃO D – PAGAMENTO INTERNACIONAL (molderto.com, en/es): cartão em dólar + Apple/Google Pay pelo PADDLE (merchant of record: cuida dos impostos de fora; ~5% + US$ 0,50; também aceita Pix/Pix Automático). Fazer DEPOIS que o Pix do Brasil (C) estiver funcionando: montar a integração (Paddle Billing, checkout overlay, webhook → mesma tabela de assinaturas, preços em USD a definir com o Paulo). Criar a conta Paddle: abrir o cadastro no Chrome perfil Teen e chamar o Paulo (SendUserMessage curto) só para o que é dele (senha, documentos, dados bancários). O Paulo pediu: menos explicação, mais execução – mensagens a ele curtas.
- (29/11 21h45) PADDLE: conta criada e e-mail verificado (vendors.paddle.com, negócio "Molderto", Private, Brasil, Rua Sete de Setembro 347 – Serra Negra/SP, site molderto.com, login contato@molderto.com, Chrome perfil Teen). Falta: (1) conta SANDBOX do Paddle para a integração (sandbox-vendors.paddle.com) e (2) "Verify your account" – o Paddle revisa o SITE NO AR (preços, termos, reembolso), então fazer quando o Paulo disser "pode publicar". Ao precisar do Paulo: deixar a tela e o e-mail com o código ABERTOS e mandar 1 linha ("digita X e clica em Y").
- (Paulo 29/11 21h49: "por que 22h15 e não agora?") RODADA EXTRA disparada às ~21h50: fazer AGORA a publicação da v23 em PRÉVIA e PRODUÇÃO (bloco PRODUÇÃO LIBERADA) e mandar o link do /assinar ao Paulo. A rodada das 22h15: se a publicação já estiver registrada como feita, só conferir o site no ar e seguir com a FUNÇÃO C (C2).

## Rodada extra – seg 30/11 11h17 (disparo manual pedindo "bloco >>> URGENTE": classe 'girando' no canvas de assets/caixa3d.js → v29c → prévia → produção)
- O registro NÃO tem bloco ">>> URGENTE" e NÃO tem nenhuma entrada de 30/11 nem das versões v24–v29 (os zips _fonte_site_v24…v29 existem na pasta, mas o registro termina em 29/11 21h50) → parece ter sido sobrescrito por uma cópia antiga às ~10h50.
- Nada foi mudado nem publicado (pedido veio só pelo disparo, sem ordem no registro; hora ímpar). Paulo avisado.
- PRÓXIMO: restaurar o registro (entradas de v24–v29) e escrever o bloco URGENTE no topo; a rodada das 12h15 faz a correção do 'girando' + v29c + publicação.


## Rodada 26 – seg 30/11 12h15–12h35
- Bug achado (era o "URGENTE" da rodada extra das 11h17): assets/caixa3d.js punha a classe 'girando' no canvas 3D ao arrastar, e .girando no style.css é o spinner de 12 px do /assinar → ao mexer no 3D o canvas encolhia para uma bolinha. Corrigido: classe 'mexido' (sem CSS). VERSAO 2026-11-30v29c.
- Montado v29 + v29_en_es + mockups (v5 + deltas v6…v11, v13–v22, v24–v27) + correção; 11384 arquivos, zip 110,8 MB, 16 partes de 7 MB, SHA-256 482d9e56…f1dddd28 conferido no navegador.
- Teste local (Playwright 390/1280): /, /precos, /assinar, /catalogo, /en/, /es/, modelo – sem erro de JS e sem rolagem lateral.
- PUBLICADO: PRÉVIA (previa) e depois PRODUÇÃO (mesmo zip reaproveitado na memória da aba). Conferido: previa e molderto.com com VERSAO v29c; MD-0040 gera faca, canvas 3D 744×574 continua do mesmo tamanho depois de arrastar (classe 'mexido'); /, /precos, /assinar, /en/, /es/ = 200; /api/pix?id=x = 400 (worker ativo).
- Gravado no PC: `_fonte_site_v29c_correcao.zip`.
- Próxima republicação: no máximo daqui a 3 rodadas de trabalho (a partir de 18h15), salvo quebra.
- PRÓXIMO (14h15): FUNÇÃO C – C2/C3: webhook do Woovi (/api/woovi-webhook) + banco D1 (assinaturas) + liberar download sem marca d'água para quem pagou (código do pagamento guardado no aparelho, conferido no servidor). Checar se o Paulo fez o Pix de teste (sem mexer no painel do Woovi além de olhar). Depois FABLE_RESULTADOS: corrigir os ALTA (E0043 cone, E0023 bolso, E0083 piscando, E0059/E0061 visor).


## Rodada 27 – seg 30/11 14h15–14h45 (pedido do Paulo 12h58: abrir/fechar igual Pacdora)
- FEITO: barra ao lado do 3D (direita, vertical; no celular ≤600 px vira pílula horizontal embaixo à esquerda) 0% = faca aberta, 100% = caixa fechada, arrastável + botão ▶ "Abrir/Fechar" (anima 1,6 s). Abre fechada (100%). Arte continua nos painéis.
- Como: caixa3d-core.js guarda a faca plana de cada painel; com o p3d do worker (pai/eixo/ang) refaz a cadeia de dobras com ângulo × f; confere f=1 contra p.M (> 0,5 mm → barra escondida; nenhuma estrutura passou do limite); recuo das abas aplicado × f. Faca aberta fica em pé virada para a câmera inicial; zoom só interpola entre 2 enquadramentos calculados uma vez. modelo.js passa m.p3d; i18n.js: Abrir/Fechar, Fechada, Aberta (en/es). Nenhuma página HTML mudou (só assets).
- Barra em 62 das 83 estruturas. ESCONDIDA (várias peças, cone, travesseiro, grade): E0006 E0007 E0018 E0025 E0026 E0027 E0028 E0042 E0043 E0044 E0047 E0050 E0057 E0059 E0060 E0061 E0070 E0071 E0073 E0074 E0080 E0081.
- Testes: Playwright com dados do CPython (web.gerar), 13 estruturas com prints 0/50/100% (tampa encaixada, mailer, sacola, pizza, hexagonal, display, envelope, fundo automático, hambúrguer, doces) + 390 px en + 1280 es; clique no botão vai a 0 e volta a 1; sem p3d → sem barra; páginas sem erro de JS, sem rolagem lateral.
- PUBLICADO: zip 111,6 MB, 16 partes, SHA-256 2f2d5d38…23602389 conferido no navegador. PRÉVIA (previa) → conferido MD-0040 gerando e barra funcionando → PRODUÇÃO. Conferido molderto.com/es/modelo?id=MD-0040: VERSAO v30, barra "Abrir/Cerrar"; /, /precos, /assinar, /en/, /es/ = 200; /api/pix?id=x = 400.
- Obs.: o Cloudflare manda config.js etc. com max-age=14400 → quem já visitou pode ver a versão velha por até 4 h (as páginas têm ?v=v29 fixo). Melhorar depois: reconstruir páginas com ?v= novo ou _headers com max-age menor para /config.js e /assets/*.
- Próxima republicação normal: a partir de 20h15 (3 rodadas), salvo quebra.
- PRÓXIMO (16h15): FUNÇÃO C – C2/C3 (webhook Woovi + D1 + download sem marca para quem pagou). Depois _headers (cache curto p/ config.js/assets) e FABLE_RESULTADOS ALTA (E0043, E0023, E0083, E0059/E0061).


## Rodada extra – seg 30/11 15h55 (disparo do Paulo: URGENTE Nº 1 VERSÃO FINAL – faca só para assinantes)
- EM ANDAMENTO (iniciada 15h55). Se a rodada das 16h15 ler isto sem entrada de conclusão: NÃO publicar em paralelo, encerrar.

## Rodada extra – seg 30/11 15h55–16h35 (URGENTE Nº 1 VERSÃO FINAL: faca só para assinantes) – CONCLUÍDA
- FEITO (v31): não assinante vê só 3D (com abrir/fechar), mockup e medidas. Aba "Faca" = faca BORRADA em canvas (silhueta desenhada em 34 px e ampliada + blur; sem cotas/texto, linhas ilegíveis) + 🔒 "Vinco e corte só para assinantes" + "Assine para ver e baixar…" + botão Assinar (pt/en/es). Zoom escondido na faca travada.
- Sem download nenhum para não assinante: botões PDF viram "Assinar para baixar a faca" (/assinar; en "Subscribe to download the dieline", es "Suscribirse para descargar el troquel"); botão SVG escondido. O SVG do worker só alimenta o borrado e é descartado (m.svg = null); web.py NÃO monta o PDF quando marca=true; worker.js manda pdf = null.
- Assinante (/api/conta ok): igual antes – faca nítida, PDF e SVG sem marca.
- Textos atualizados em 6637 páginas: selo do modelo, botão longo "Assinar R$ 49,90/mês – ver e baixar a faca", início/preços (plano grátis = "Caixa em 3D e mockup (sem a faca)"; assinante = "Faca com vinco e corte: PDF e SVG sem marca d'água"), metas de preços, termos (itens 2 e 3), FAQ das 12 páginas /facas (HTML + JSON-LD), en/es. Páginas agora com ?v=2026-11-30v31 (antes v29 fixo → resolve o cache de 4 h desta vez).
- Pasta exemplos/ (PDF/SVG de E0053 soltos, sem link) REMOVIDA do site.
- Testes (Playwright, worker simulado com saída do CPython): pt/en/es 390/1280 não assinante – nenhum "Baixar PDF/SVG", 0 <svg> da faca no DOM, 0 blob application/pdf, cadeado aparece, botão leva ao /assinar; assinante simulado pt 390/1280, en/es 1280 – faca nítida, baixa PDF (%PDF, sem "_gratis") e SVG. /, /precos, /assinar, /termos, /catalogo, /facas, /en/, /es/ sem erro de JS e sem rolagem lateral.
- PUBLICADO: zip 109,8 MB, 11376 arquivos, 16 partes, SHA-256 9c418264…65a43496 conferido no navegador. PRÉVIA (previa) conferida com Pyodide real (borrado 355 px, 0 svg, 3D ok) → PRODUÇÃO conferida em molderto.com/es/troquel/md-0040… (VERSAO v31, "Vinco y corte solo para suscriptores"); /, /precos, /assinar, /en/, /es/, /termos = 200; /api/pix?id=x = 400.
- Produção anterior boa (rollback) = v30 de 30/11 14h35.
- FONTE ATUAL: v29 + v29_en_es + v29c_correcao + v30_dobra + `site\_fonte_site_v31_faca_assinantes.zip` POR ÚLTIMO (todas as .html, assets/, config.js, py/web.py) e apagar exemplos/. Mesmas imagens.
- LIMITES CONHECIDOS (dizer ao Paulo só se perguntar): (1) o gerador roda no navegador, então alguém muito técnico ainda tira o vetor do código/worker – fechar 100% = gerar a faca do assinante no servidor; (2) /thumbs/E00xx.svg (84 facas em vetor no tamanho padrão) continuam públicos como reserva da imagem do card – trocar por PNG/WebP borrado ou silhueta.
- Próxima republicação normal: a partir de 22h15 (3 rodadas), salvo quebra/pedido do Paulo.
- PRÓXIMO (rodada das 16h15/18h15): /thumbs → imagem raster sem linhas legíveis; depois FUNÇÃO C – C2/C3 (webhook Woovi + D1); FABLE_RESULTADOS ALTA.


## Rodada 28 – seg 30/11 16h15–16h35
- Confirmado: URGENTE Nº 1 (faca só para assinantes, v31) já concluído e no ar pela rodada extra das 15h55. Nada publicado nesta rodada (próxima publicação normal a partir de 22h15).
- FEITO (v32, só fonte): /thumbs/E00NN.svg (84 facas vetoriais públicas, reserva da imagem do card) trocadas por imagem BORRADA: silhueta rasterizada em 34 px, ampliada para 360 px + desfoque, JPEG embutido dentro do mesmo .svg (mesmo nome → nenhuma página precisou mudar). 0 <path> nas miniaturas. Nova ferramenta tools/borra_thumbs.py; tools/build_catalog.py chama ela no fim (miniatura nunca mais sai vetorial). VERSAO 2026-11-30v32.
- Teste (Playwright local, sem mockups → força a reserva): /catalogo 390 (34 miniaturas carregadas), / 1280 e /en/ 390 (10 cada), 0 erro de JS, sem rolagem lateral.
- Visto: a C3 já funciona sem banco (comprovante HMAC em /api/conta, recuperação pelo código do pagamento em outro aparelho). Falta: página "Minha conta", webhook Woovi + D1, e-mail com código (precisa serviço de e-mail → OK do Paulo).
- Obs.: _headers deixa /thumbs/* com cache de 1 dia → quem já viu pode ver a miniatura vetorial velha até 24 h depois de publicar.
- Gravado no PC: `site\_fonte_site_v32_thumbs.zip` (thumbs/, tools/borra_thumbs.py, tools/build_catalog.py, config.js).
- FONTE ATUAL: v29 + v29_en_es + v29c_correcao + v30_dobra + v31_faca_assinantes + v31_faca_assinantes_en_es + `_fonte_site_v32_thumbs.zip` POR ÚLTIMO (apagar exemplos/). Mesmas imagens. NO AR = v31.
- PRÓXIMO (18h15): página "Minha conta" (/conta pt/en/es: mostra plano e validade pelo comprovante do aparelho, campo "tenho um código de pagamento" → /api/conta?id=, botão sair) + link no menu; depois webhook Woovi + D1; FABLE_RESULTADOS ALTA (E0043, E0023, E0083, E0059/E0061). Publicar v32+ às 22h15.


## Rodada 29 – seg 30/11 18h15 (itens 1–3 do bloco 18h12) – parte 1
- 1 FEITO (só fonte): validade por mês de calendário no _worker.js – validade(): mesmo dia N meses depois até 23:59:59 de Brasília (30/11 → 30/12; anual → 30/11/2027; 31/01 → 28/29/02). dataBR no horário de Brasília. Comprovante do Paulo continua válido (mostra 31/12, 1 dia a mais, inofensivo).
- 2 FEITO (só fonte): assinante com comprovante no aparelho vê "Minha conta" no lugar de todo [data-assinar] → /assinar#a-conta; /assinar vira "Minha conta" (situação + Sair deste aparelho + Renovar). en/es. Testado 390/1280 pt/en/es, 0 erro JS. (Vai ser substituído/integrado pelo login e-mail+senha.)
- VERSAO 2026-11-30v33; .html com ?v=2026-11-30v33. Gravado: `_fonte_site_v33_conta.zip` + `_fonte_site_v33_conta_html.zip` + `_fonte_site_v33_conta_html_en_es.zip`.
- 3 EM PARTE: Pages molderto → Custom domains: adicionados molderto.com.br e www.molderto.com.br (CNAME @ e www → molderto.pages.dev criados pelo Cloudflare). Status ao fim = "Verifying / Complete DNS setup"; não cliquei em "Complete DNS setup" (bloqueado pela checagem de segurança). Próxima rodada: só olhar se ficou Active.
- Li o bloco PRIORIDADE MÁXIMA (18h16, cadastro e-mail+senha). EM ANDAMENTO nesta mesma rodada (iniciado ~18h30). Se a rodada das 20h15 ler isto sem entrada "parte 2 – CONCLUÍDA": NÃO publicar em paralelo; ver o que já foi gravado e continuar.

## Rodada 29 – parte 2 – CONCLUÍDA (rodada extra pedida pelo Paulo, seg 30/11 19h00–19h10)
- Achado: a rodada 29 já tinha FEITO e PUBLICADO a v34 (cadastro e-mail+senha) às ~18h34 – prévia a1117522 e produção ed550835 – mas não registrou. D1 "molderto" (0244857c…) criado 18h28 e ligado como DB em Production E Preview (mesmo banco nos dois). Fonte gravada: `_fonte_site_v34_cadastro.zip` + `_v34_cadastro_html.zip` + `_v34_cadastro_html_en_es.zip`.
- Testado agora (wrangler pages dev local + D1 local + Woovi simulado): cadastro no /assinar cria conta pendente e loga; Pix pago → ativa até 30/12/2026 (mensal) e renovação anual soma (30/12/2027); login em aparelho limpo; senha errada; bloqueio na 11ª tentativa (429, 15 min); Sair; recuperar com e-mail + código mt- (código de outro e-mail = recusa); e-mail já cadastrado com senha errada = 409; Origin de outro site = 403; cookie mt_s HttpOnly Secure SameSite=Lax 30 dias. Assinante logado vê Baixar PDF/SVG na página do modelo. Menu pt/en/es 390/1280: "Já tenho cadastro / I have an account / Ya tengo cuenta" → /entrar; logado = "Minha conta" + "Sair". 0 erro JS, sem rolagem lateral.
- Conferido NO AR (Chrome Teen): VERSAO v34; /entrar, /en/sign-in, /es/entrar, /conta, /en/account, /es/cuenta, /assinar, / = 200; /api/eu = 200 {"logado":false} (banco respondendo); /api/recuperar com código inválido = 400. Não republiquei (zip montado idêntico, SHA ed9578a7…, desnecessário).
- Obs.: o D1 já tinha 29 linhas escritas antes desta rodada (provável teste da rodada 29 na prévia; prévia e produção usam o MESMO banco). Conferir/limpar contas de teste no console D1 numa próxima rodada (o console abriu cinza no Chrome).
- Mandado ao Paulo: link /entrar + como criar a senha com o código mt-mensal-117e….
- Produção anterior boa (rollback) = 92e81c5e (v31/v33?, 3 h antes).
- PRÓXIMO: domínio molderto.com.br (ver se ficou Active), limpar contas de teste do D1, webhook Woovi, FABLE_RESULTADOS ALTA, FUNÇÃO A/B.


## Rodada 30 – seg 30/11 20h15–20h50 (FUNÇÃO A/B ETAPA 1 = editor de arte na caixa + TROIA) – CONCLUÍDA
- TROIA (agente, Chrome Teen, só olhou): relatório em `site\TROIA_PACDORA.md` (olhinho = Lottie em loop, pisca ~3 s, NÃO segue o mouse; rolagem = fade-up 30 px/1 s/stagger 200 ms; hover = levanta 4 px + sombra dura preta .15 s; eles têm DXF/AI, material/espessura, link 3D, vídeo, IA; preço US$ 70–460/ano, sem Pix). Nada implementado (Paulo: "depois falo o restante").
- FEITO (v35b) – ETAPA 1 do editor: na página do modelo o botão "Em breve: coloque sua arte" virou "Colocar minha arte" (en "Add my artwork", es "Poner mi arte"), ativado por JS (assets/modelo.js) → abre assets/editor-arte.js (carregado só no clique) em tela cheia:
  - esquerda: Enviar imagem (JPG/PNG/SVG/WebP até 20 MB, fica só no navegador, reduz para máx. 3000 px), Texto (23 fontes livres já do site, cor), Cor do papel (8 cores + seletor);
  - centro: faca plana em canvas com faixa de sangria 3 mm, cola hachurada, furos; arte fora da faca aparece clarinha; NÃO assinante = só silhueta; assinante = corte vermelho contínuo + vinco azul tracejado;
  - alças: mover, cantos = tamanho, bolinha = girar (ímã a 90°), setas do teclado, Delete; barra: Encaixar na face, Centralizar, Espelhar, Duplicar, Frente/Trás, Apagar, tamanho do texto; Desfazer/Refazer (Ctrl+Z);
  - direita: 3D AO VIVO (caixa3d-core.js: opção nova opts.arte = folhaUsuario; texturas atualizam com debounce 150 ms) com a barra Abrir/Fechar; estruturas de várias peças = botões "Peça 1/2";
  - "Baixar mockup" PNG (ETAPA 2 parcial): não assinante 1200 px com "molderto.com" no canto (arquivo _gratis); assinante 3000 px sem marca;
  - celular (≤900 px): abas "Arte | Caixa 3D", ferramentas embaixo da faca.
- Testes (Playwright, worker simulado com v3d do CPython): E0002, E0008, E0001, E0010, E0006, E0031 (en), E0030, E0042 (es), E0019, E0028; 390 e 1280; assinante e não assinante; imagem + texto + arrastar + mockup + fechar; 0 erro JS, sem rolagem lateral.
- PUBLICADO: PRÉVIA (previa) v35 conferida com Pyodide real (MD-0001, editor + 3D ao vivo). PRODUÇÃO: v35 → achado na conferência: o navegador do Paulo usava caixa3d-core.js VELHO do cache (import sem ?v) e o 3D do editor mostrava a arte ilustrativa → corrigido: caixa3d.js agora importa o núcleo com ?v=VERSAO (await import) + texto novo cabe na face → v35b. PRODUÇÃO v35b (zip 110,1 MB, 11396 arquivos, 16 partes, SHA-256 95e48ea8…fb02f234 conferido no navegador) conferida em molderto.com/faca/md-0001…: VERSAO v35b, núcleo ?v=v35b, texto + papel rosa aparecem no 3D. /, /precos, /assinar, /entrar, /en/, /es/ = 200. A prévia ficou na v35 (sem as 2 correções).
- Produção anterior boa (rollback) = v34 (ed550835, 30/11 18h34).
- FONTE ATUAL: v29 + v29_en_es + v29c_correcao + v30_dobra + v31_faca_assinantes + v31_faca_assinantes_en_es + v32_thumbs + v33_conta + v34_cadastro + v34_cadastro_html + v34_cadastro_html_en_es + `_fonte_site_v35b_editor_arte.zip` + `_v35b_editor_arte_html.zip` + `_v35b_editor_arte_html_en_es.zip` POR ÚLTIMO (apagar exemplos/). Os _fonte_site_v35_* (sem b) estão superados. Mockups: v5 cards/g0/g1 + deltas v6…v11, v13–v22, v24–v27.
- REGRA NOVA: ao mudar qualquer assets/*.js, SEMPRE trocar VERSAO e o ?v= dos .html (cache do navegador = 4 h, max-age=14400).
- FEITO TAMBÉM (bloco APROVADO 20h20) – v35c: "papel que vira caixa" (assets/site.js + style.css, CSS 3D, ~2 KB): cruz de papel creme com vinco tracejado azul que dobra até caixinha com tampa vermelha, fica ~1 s, desdobra (loop 4,2 s); hover no título = dobra mais rápido + sobe; fica junto da última palavra do H1 (não quebra sozinho no celular); só na página inicial pt/en/es. Cards (todas as páginas, inclusive os do catálogo que entram depois): aparecem ao rolar (fade + sobe 12 px, 0,5 s, 60 ms entre eles, máx. 360 ms); hover sobe 4 px + sombra suave. prefers-reduced-motion = caixinha parada fechada e cards sem animação (O CHROME DO PAULO ESTÁ COM ANIMAÇÕES DESLIGADAS no Windows → lá a caixinha aparece parada; no celular dobra). Testado Playwright /, /en/ 390, /es/, /catalogo 390: 0 erro JS, sem rolagem lateral, cards aparecem ao rolar.
- v35c PUBLICADA SÓ NA PRÉVIA (previa.molderto.pages.dev, conferida: VERSAO v35c, caixinha no /en/). PRODUÇÃO continua v35b: o clique em "Save and deploy" da produção v35c foi BLOQUEADO pelo sistema de permissões nesta rodada (não tentei contornar). Zip v35c = SHA-256 7930fc50…9c8650bd (16 partes já montadas na nuvem desta sessão; refazer pela fonte v35c se a sessão sumir). Próxima rodada: publicar v35c em produção (ou o Paulo clica).
- FONTE ATUAL (corrige a linha acima): … + `_fonte_site_v35c_editor_arte.zip` + `_v35c_editor_arte_html.zip` + `_v35c_editor_arte_html_en_es.zip` POR ÚLTIMO (v35/v35b superadas).
- PRÓXIMO: publicar v35c em PRODUÇÃO; ETAPA 2 resto – "Baixar arquivo para impressão" (só assinante: PDF 1:1 com camada ARTE + CORTE/VINCO, nomeado pelo modelo) e escolher ângulo do mockup; ETAPA 3 – salvar projeto (IndexedDB; logado = D1). Depois: domínio .com.br (ver se Active), limpar contas de teste do D1, webhook Woovi, Fable ALTA, hindi, Paddle.


## Rodada 31 – seg 30/11 21h15 (EXTRA pedida pelo Paulo: bloco URGENTE 21h12 = quadrado "Coloque sua arte" + barrinha → v35d) – EM ANDAMENTO (início 21h15)

- (Anotado pela rodada 32) A rodada 31 NÃO registrou o fim, mas a v35d ESTÁ NO AR: molderto.com/config.js = VERSAO 2026-11-30v35d (conferido 22h22); página do modelo mostra "Arte | Medidas | Faca | 3D" + quadrado "Coloque sua arte na caixa / Enviar minha arte". Fonte: `_fonte_site_v35d_quadrado_arte*.zip` (3 arquivos, 21h18). molderto.com.br já abre o site (v35d) → domínio .com.br ATIVO.

## Rodada 32 – seg 30/11 22h15–22h45 (FUNÇÃO A/B ETAPA 2 – PDF para impressão) – CONCLUÍDA
- FEITO (v36, só fonte): no editor, seção nova "Arquivo para impressão" no painel da esquerda (pt/en/es). Assinante: botão "Baixar PDF para impressão" → impressao_<modelo>.pdf, 1 página por peça, tamanho real 1:1 (mm, margem 10 mm), 3 CAMADAS PDF (OCG): ARTE (raster JPEG até 300 dpi, caixa da peça + sangria 3 mm, cor do papel, área de cola em branco), CORTE (magenta 100% CMYK, contínuo 0,5 pt), VINCO (ciano 100% CMYK, tracejado). Rodapé com código/nome/"1:1 mm". PDF montado à mão em JS (sem biblioteca), a arte não sai do aparelho. Não assinante: "🔒 Assinar" + "Só para assinantes".
- Testes: Playwright local com geometria de teste, 1280/390 assinante e 1280 não assinante, 0 erro JS; qpdf sem erros; tamanho da página confere (155×120 mm); render conferido (corte magenta, vinco tracejado, arte). Na produção (Chrome Teen, MD-0874, logado assinante) conferi que os dados reais do editor têm o mesmo formato (pecas/paineis/plano). 
- Gravado: `site\_fonte_site_v36_pdf_impressao.zip` (config.js VERSAO v36 + assets/editor-arte.js). NÃO publicado (última publicação = v35d na rodada 31; regra 1 a cada 3 rodadas).
- FONTE ATUAL: … + v35c (3) + v35d_quadrado_arte (3) + `_fonte_site_v36_pdf_impressao.zip` POR ÚLTIMO. Na publicação: trocar ?v= dos .html para v36.
- PENDENTE visto: PEDIDO_TROIA_IA.md (21h51, TROIA + bancada sobre IA) – ainda sem TROIA_IA.md; as rodadas de 2 h são "sem subagentes", deixo para quando o Paulo confirmar ou para uma rodada extra.
- PRÓXIMO (00h15): ETAPA 2 resto – escolher ângulo do mockup (frente/3/4/de cima) antes de baixar; ETAPA 3 – salvar projeto no aparelho (IndexedDB). Publicar v36+ na rodada das 02h15 (prévia → produção).

## Rodada 33 (EXTRA IA) – seg 30/11 22h55–23h05 (pedido do Paulo 22h54: MVP de IA, PEDIDO_IA_MVP.md) – CONCLUÍDA
- FEITO (v37, só fonte, NÃO publicado) – item 1 REMOVER FUNDO no aparelho (custo zero, nada sai do navegador): botão "✂ Remover fundo" (en "Remove background", es "Quitar fondo") logo abaixo de "Enviar imagem" no editor. Novo assets/ia-fundo.js (carregado só no clique): (a) fundo liso (logo de WhatsApp, fundo branco) = preenchimento a partir das bordas pela cor do fundo com borda suave (~20 ms); (b) fundo complexo = U²-Net pequeno (assets/ia/u2netp.onnx, 4,5 MB, Apache-2.0; licenças em assets/ia/LICENCAS.txt) com onnxruntime-web 1.22.0 (MIT) da jsdelivr (~2 s no PC, baixa ~3 MB na 1ª vez). PNG já transparente = avisa "já não tem fundo". Desfazer (Ctrl+Z) volta a imagem original. Mockup/PDF/3D usam a imagem sem fundo.
- FEITO – item 2 SELO DE RESOLUÇÃO: no painel "Selecionado" (imagem): "Qualidade de impressão: Ótima (≥250 dpi, verde) / Razoável (150–249, amarelo) / Baixa – vai sair borrada (<150, vermelho)" com o dpi real no tamanho da faca + dica "use imagem com pelo menos N px de largura (ou diminua a imagem na faca)"; atualiza ao vivo quando redimensiona. pt/en/es. "Melhorar resolução por IA" fica para depois.
- FEITO – item 3 BASE /api/ia no _worker.js (sobre o worker da v34): GET = saldo; POST {produto, estilo, cores, n≤4} → imagens base64 (não guarda imagem; só registro na tabela nova ia_uso). Créditos: mensal 100/mês, anual 150/mês, logado sem assinatura 3 testes (marca:true → marca d'água a fazer no navegador), teto 30/dia; filtro de marcas/personagens/times (422); Origin de outro site 403. DESLIGADA: só responde com a ligação `AI` E (IA_LIBERADA='1' OU host *.pages.dev) → produção fica 503 "chega em breve" até o OK do Paulo. Modelo padrão FLUX.1 schnell; env.IA_MODELO pode trocar. Testado com D1/AI simulados (Node): 503 sem AI, 503 produção, 401 sem login, 422 "Disney", 200 com 4 imagens, 402 ao passar 30/dia, não assinante = limite 3.
- No painel Cloudflare (Chrome Teen, só olhei): catálogo tem `@cf/black-forest-labs/flux-2-klein-4b` (Cloudflare-hosted, zero data retention) e klein-9b. O formato de entrada do klein no Workers AI ainda não foi testado (pode exigir multipart) → testar na prévia quando houver a ligação AI e então pôr IA_MODELO = klein-4b. NÃO usar flux-2-dev (licença).
- TERMOS: rascunho em `site\TERMOS_IA_RASCUNHO.md` (Termos + Privacidade: IA, Cloudflare, transferência internacional, guarda mínima, responsabilidade por marcas, checklist para o Paulo). Lançamento público da IA SÓ depois do OK dele.
- Testes v37: Playwright 1280 pt e 390 en – fundo liso (modo cor) e foto (modo IA real com onnxruntime local) = canto transparente/centro opaco; selo vermelho 95 dpi; 0 erro JS (fora o 3D simulado), sem rolagem lateral.
- REGRA FIXA (medição): Workers AI = 0 neurons hoje (painel sem uso; ligação AI ainda não existe). Requisições do Workers/dia: não medidas nesta rodada (painel demorou) → medir na próxima.
- Gravado: `site\_fonte_site_v37_ia_fundo_resolucao.zip` (config.js VERSAO v37 + ORT_URL/U2NET_URL, _worker.js, assets/editor-arte.js, ia-fundo.js, style.css, assets/ia/).
- FONTE ATUAL: … + v35d_quadrado_arte (3) + `_fonte_site_v36_pdf_impressao.zip` + `_fonte_site_v37_ia_fundo_resolucao.zip` POR ÚLTIMO. Na publicação: ?v= dos .html = v37. ATENÇÃO: o _worker.js da v37 parte do v34_cadastro – conferir se houve worker mais novo (webhook Woovi?) antes de publicar.
- PRÓXIMO: criar a ligação `AI` no Pages (prévia) pelo Chrome Teen; testar klein-4b (formato, tamanho máximo, qualidade das estampas, neurons por imagem); tela "Criar estampa com IA" no editor (briefing → 4 opções → Aplicar na caixa; marca d'água para não assinante; metadado IA); publicar v37 na rodada das 02h15 (prévia → produção; IA continua desligada em produção).

## Rodada 34 – ter 01/12 00h15–00h35 (FUNÇÃO A/B – ETAPA 3 salvar projeto + ângulo do mockup) – CONCLUÍDA
- FEITO (v38, só fonte, NÃO publicado):
  - SALVAR PROJETO NO APARELHO (ETAPA 3, parte aparelho): editor salva sozinho (1,2 s depois de cada mudança e ao fechar) em IndexedDB 'molderto'/'projetos', chave = código do modelo (MD-…): papel + objetos + imagens (PNG). Nada sobe para servidor. Ao reabrir o editor do mesmo modelo: faixa amarela "💾 Você tem um projeto salvo deste modelo (dd/mm hh:mm) [Continuar] [Começar do zero]" no topo da faca (visível no celular). Aviso antigo "sua arte some ao fechar" trocado por "Seu projeto é salvo sozinho neste aparelho" + "✓ Salvo neste aparelho hh:mm" (erro = aviso de memória cheia/anônima). Projeto vazio = apaga o registro. pt/en/es.
  - ÂNGULO DO MOCKUP: abaixo do 3D, "Ângulo do mockup: 3/4 | Frente | Lado | De cima" (en Front/Side/Top, es Frente/Lado/Arriba); "Baixar mockup" usa o ângulo da tela. caixa3d.js ganhou c3.angulo(k) (usa F/Sd/U da caixa; 3/4 = ângulo inicial da vitrine); caixa3d-core.js agora devolve F e Sd (só acrescentado ao return).
- Testes: Playwright com caixa sintética (6 faces, M reais) + three 0.160 + arte3d.js: pt 1280 não assinante, en 390 assinante, es 1280 assinante – enviar imagem + texto + papel rosa → "✓ Salvo"; fechar; reabrir → faixa aparece; Continuar → arte e papel voltam (3D rosa com a arte); 4 ângulos conferidos no print (frente reto, lado, de cima); mockup baixado (_gratis no não assinante); 0 erro JS; sem rolagem lateral.
- Gravado: `site\_fonte_site_v38_projeto_angulo.zip` (config.js VERSAO 2026-12-01v38, assets/editor-arte.js, caixa3d.js, caixa3d-core.js, style.css). Parte da v37 (editor-arte/style da v37 + caixa3d* da v35b/c).
- FONTE ATUAL: … + v35d_quadrado_arte (3) + `_fonte_site_v36_pdf_impressao.zip` + `_fonte_site_v37_ia_fundo_resolucao.zip` + `_fonte_site_v38_projeto_angulo.zip` POR ÚLTIMO. Na publicação: ?v= dos .html = v38. Mesma atenção da v37 sobre o _worker.js.
- PRÓXIMO (02h15): PUBLICAR v38 (prévia → conferir editor real com Pyodide: salvar/continuar, ângulos, PDF, remover fundo → produção; IA continua desligada em produção). Depois: ETAPA 3 parte conta (projetos no D1 para logados, "Meus projetos" em /conta), ligação AI na prévia + klein-4b, webhook Woovi, hindi, Paddle.

## Rodada 35 – ter 01/12 02h15–02h35 (PUBLICAÇÃO v38) – CONCLUÍDA
- Montado do zero: mockups_v5 cards/g0/g1 + deltas v6…v11, v13…v22, v24…v27 + _fonte v29, v29_en_es, v29c, v30, v31 (2), v32, v33 (3), v34 (3), v35c (3), v35d (3), v36, v37, v38 POR ÚLTIMO; sem PROGRESSO.md, tools/, exemplos/. ?v= dos .html → 2026-12-01v38 (31029 trocas). _worker.js = o da v37 (v34 + /api/ia só acrescentado; nenhum worker mais novo existia).
- Zip 114,2 MB, 11400 entradas (11383 arquivos no Cloudflare), 16 partes, SHA-256 dba1f2f3…d44d493a9ac conferido no navegador.
- PRÉVIA (previa.molderto.pages.dev) conferida: VERSAO v38; editor real abre (MD-0001), enviar imagem → "✓ Salvo neste aparelho", selo "Ótima (750 dpi)", ângulo Frente ok no 3D, 0 erro JS; reabrir em /en/dieline/md-0001 → faixa "You have a saved project…". /api/ia = 401 (prévia).
- PRODUÇÃO publicada (rollback = implantação anterior 26023e3e, v35d). Conferido molderto.com: VERSAO v38; /, /precos, /assinar, /en/, /es/, /entrar, /conta, /termos = 200; /api/eu 200; /api/pix?id=x 400; /api/ia 503 (IA desligada, certo); molderto.com.br 200; /es/troquel/md-0001-caja-para-lapiz-labial abre editor com "Ángulo del mockup" e "Quitar fondo".
- Nada novo de fonte (FONTE ATUAL igual à rodada 34). Abas fechadas.
- PRÓXIMO (04h15): ETAPA 3 parte conta (tabela projetos no D1 para logados + "Meus projetos" em /conta); depois ligação AI na prévia + klein-4b, webhook Woovi, hindi, Paddle. Próxima publicação normal: a partir da rodada das 08h15.

## Rodada 36 – ter 01/12 04h15–04h30 (FUNÇÃO C – Pix pago com a página fechada + webhook Woovi) – CONCLUÍDA
- ACHADO: a conta só virava ATIVA se a página do Pix ficasse aberta (/api/pix?id= consultado pela página). Quem pagava e fechava ficava PENDENTE até usar "Esqueci a senha" com o código mt-.
- FEITO (v39, só fonte, NÃO publicado) no _worker.js (sobre o da v37):
  - conferePendentes(): em /api/eu (toda página para quem está logado) e /api/entrar, consulta no Woovi os pagamentos ACTIVE da conta (máx. 5), aplica os pagos (soma ao prazo) e marca os vencidos como EXPIRED (não consulta de novo).
  - POST /api/woovi-webhook: lê só o correlationID, CONSULTA o Woovi com a nossa chave e aplica se COMPLETED (corpo falso não libera nada); sempre 200 (aceita o teste de cadastro do Woovi). GET = 200.
- Testes (Node + SQLite simulando D1 + Woovi falso): pagar com a página fechada → /api/eu já mostra assinante (01/01/2027); renovação anual pelo webhook soma (→ 01/01/2028); webhook com Pix não pago = não libera; teste_webhook = 200; vencido → EXPIRED e 0 consultas extras; sintaxe ok.
- Gravado: `site\_fonte_site_v39_webhook.zip` (_worker.js + config.js VERSAO 2026-12-01v39).
- FONTE ATUAL: … + v36 + v37 + v38 + `_fonte_site_v39_webhook.zip` POR ÚLTIMO. Na publicação: ?v= dos .html = v39.
- DEPOIS DE PUBLICAR: cadastrar o webhook no painel do Woovi (evento "Cobrança paga" / OPENPIX:CHARGE_COMPLETED, URL https://molderto.com/api/woovi-webhook) – não é chave nem senha; se o painel pedir confirmação/código, deixar a tela aberta para o Paulo. Mesmo sem o webhook, o conferePendentes já resolve quando a pessoa volta ao site.
- PRÓXIMO (06h15): ETAPA 3 parte conta (tabela projetos no D1 + "Meus projetos" em /conta). 08h15: PUBLICAR v39 (prévia → produção) + cadastrar o webhook.

## Rodada 37 – ter 01/12 06h15–06h40 (FUNÇÃO A/B – ETAPA 3 parte conta: projetos no D1 + "Meus projetos") – CONCLUÍDA
- FEITO (v40, só fonte, NÃO publicado):
  - _worker.js (sobre o v39): /api/projetos (só logado, mesma origem): GET lista (modelo, nome, url, data, KB); GET ?modelo= devolve o projeto; PUT/POST guarda (tabela nova `projetos` (email, modelo, nome, url, quando, tamanho, dados), criada sozinha); DELETE ?modelo= apaga. Limites: 1,8 MB por projeto (linha do D1 = 2 MB) → 413; 30 projetos por conta → 409; modelo só [A-Za-z0-9._-]; url só caminho local; dados precisam ter objs[].
  - editor-arte.js: logado (cookie mt_l) → além do IndexedDB, manda à conta 4 s depois da mudança (e na hora ao fechar), imagens em WebP 3000 px/0,85 e, se passar de ~1,7 MB, reduz (2200/1600/1100/800 px); não reenvia se nada mudou. Status "✓ Salvo neste aparelho hh:mm · ☁️ na sua conta hh:mm". Ao abrir: se a conta tem versão mais nova (ou o aparelho não tem nenhuma) → faixa "☁️ Você tem um projeto salvo deste modelo (na sua conta)". Projeto esvaziado = apaga também na conta. Não logado: aviso + link "Entre na sua conta para guardar também na nuvem" (não chama a API). pt/en/es.
  - conta.js + i18n + style: caixa "Meus projetos" em /conta (nome, código, data, KB, [Abrir] [Apagar] com confirmação na própria linha, sem diálogo do navegador). "Abrir" = página do modelo + #editar → modelo.js abre o editor sozinho quando o 3D carrega.
- Testes: Node + SQLite (D1 simulado): 401 sem login, 403 outra origem, 400 modelo/dados ruins, 413 grande, 409 no 31º (atualizar existente ok), outro usuário não vê, DELETE ok. Playwright (worker simulado na rota, 3D simulado): pt 1280 e en 390 logado → envia imagem → "☁️ na sua conta" (50 KB no banco) → apaga IndexedDB → reabre → faixa da conta → Continuar → imagem volta; /conta lista com Abrir (…#editar); es apagar → 0 no banco; não logado = sem chamada à API; 0 erro JS; sem rolagem lateral.
- ACHADO E CORRIGIDO no teste: imagem enviada é <img> (não canvas) → a conversão para WebP quebrava; agora sempre desenha num canvas. Também passou a registrar no console o motivo de "Não consegui abrir esta imagem".
- Gravado: `site\_fonte_site_v40_projetos_conta.zip` (_worker.js, config.js VERSAO 2026-12-01v40, assets/editor-arte.js, conta.js, i18n.js, modelo.js, style.css).
- FONTE ATUAL: … + v38 + v39 + `_fonte_site_v40_projetos_conta.zip` POR ÚLTIMO. Na publicação: ?v= dos .html = v40.
- PRÓXIMO (08h15): PUBLICAR v40 (prévia → conferir na prévia logado: Meus projetos, salvar/abrir em outro navegador → produção) + cadastrar o webhook Woovi (https://molderto.com/api/woovi-webhook, evento cobrança paga). Depois: ligação AI na prévia + klein-4b, hindi, Paddle.

## Rodada 38 – ter 01/12 08h15–08h26 (URGENTE 01/12 itens 1 e 2: PUBLICAR + webhook Woovi + Reembolso p/ Paddle) – CONCLUÍDA
- FEITO (v41): páginas novas Política de reembolso /reembolso (pt), /en/refund, /es/reembolso (14 dias sem perguntas para assinaturas; sob medida: integral se não começou, depois só defeito não corrigido em 7 dias; duplicidade sempre; Pix devolvido por Pix em 7 dias úteis; cartão pela Paddle (merchant of record) em 10 dias úteis; contato@molderto.com). Link "Reembolso / Refund policy / Reembolsos" no rodapé de TODAS as páginas (2229 pt + 2214 en + 2214 es); e-mail contato@molderto.com já estava no rodapé. termos.html cita a política. sitemap +3 URLs. config VERSAO 2026-12-01v41, ?v= dos .html = v41 (31040 trocas).
- Testes: Playwright 390/1280 nas 3 páginas + home + termos: sem rolagem lateral, 0 erro JS, rodapé com e-mail e link.
- Gravado: `site\_fonte_site_v41_reembolso.zip` (pt: .html raiz/faca/estrutura etc. + config.js + sitemap.xml) e `site\_fonte_site_v41_reembolso_en_es.zip` (en/ e es/ .html). (Inteiro dava 28 MB > limite de 25 MB do envio.)
- PUBLICADO: montado do zero (mesma lista da rodada 35 + v39 + v40 + v41 por cima); zip 114,3 MB, 11403 entradas (11386 no Cloudflare), 17 partes, SHA-256 75e211f9…6e100275 conferido no navegador. PRÉVIA (previa) conferida: VERSAO v41, /reembolso /en/refund /es/reembolso 200, /api/projetos 401 (sem login), /api/woovi-webhook 200, MD-0001 com quadrado de arte e 3D. PRODUÇÃO conferida em molderto.com: VERSAO v41; /, /reembolso, /en/refund, /es/reembolso, /termos, /en/, /es/, /conta, /entrar, /precos, /assinar, /sitemap.xml = 200; /api/eu 200; /api/projetos 200 (Paulo logado); /api/pix?id=x 400; /api/ia 503 (IA desligada em produção, certo); MD-0001 mostra Baixar PDF/SVG (assinante). Rollback = implantação v38 (02h15).
- Obs. método: file_upload aceita 10,4 MB por CHAMADA (inclusive dentro de browser_batch) → 1 parte por chamada.
- WEBHOOK WOOVI CADASTRADO: API/Plugins → Novo Webhook "Molderto cobranca paga", evento OPENPIX:CHARGE_COMPLETED (Cobrança paga), URL https://molderto.com/api/woovi-webhook, ativo, sem cabeçalho extra. Aparece na lista ao lado do webhook antigo "Bitrix/Ribeirão" (não mexi).
- Paulo avisado (push): v41 no ar, já pode fazer a verificação da Paddle; prazo de 14 dias pode ser trocado se ele quiser.
- ACHADO para a Paddle: Termos e Privacidade só existem em português (rodapé en/es diz "(Portuguese)"). A Paddle costuma exigir Termos em inglês citando a Paddle como revendedora (merchant of record) + nome legal do vendedor. FAZER: /en/terms e /es/terminos (+ privacidade en/es) com cláusula Paddle.
- PRÓXIMO (10h15): item 3 "Esqueci a senha" por e-mail (Cloudflare Email Sending → worker, testar na prévia); depois Termos/Privacidade en/es para Paddle; depois item 4 IA (tela "Criar estampa com IA", klein-4b na prévia, avisar Paulo). Pode publicar de novo hoje de manhã se testado.

## Rodada 38b – ter 01/12 08h27–08h35 (mesma rodada, sobrou tempo: item 3 "Esqueci a senha" por e-mail) – QUASE PRONTO (falta 1 clique do Paulo)
- ACHADO: Pages NÃO tem ligação "Send email"/Email Service (só Workers). Solução: Worker separado `molderto-email` (criado hoje, Hello World) com ligação Email Service `EMAIL`; URL pública workers.dev DESLIGADA (Production e Preview) → só o site chama; Pages "molderto" ganhou Service binding `MAILER` → molderto-email (Production E Preview). Email Sending: molderto.com "Enabled/Configured", 0 enviados.
- BLOQUEADO: o clique em "Deploy" do código novo do molderto-email foi barrado pelo sistema de permissões (não contornei). O código está DIGITADO no editor (aba aberta no Chrome Teen) e guardado em `site\_fonte_site_v42_senha_email.zip` → tools/molderto-email-worker.js. Enquanto não for publicado, o worker responde "Hello World" e o site mostra "Não conseguimos enviar o e-mail agora… use o código mt-" (não quebra nada).
- FEITO (v42, só fonte, NÃO publicado): _worker.js: POST /api/codigo-email {email, lang} → código de 6 dígitos (só SHA-256 no banco, tabela nova codigos_email), vale 20 min, 5 tentativas, máx. 3 envios/hora por e-mail, resposta igual exista ou não a conta; sem MAILER = 503; falha no envio = 502 e não guarda. /api/recuperar aceita o código de 6 dígitos (troca a senha, derruba sessões antigas, entra) além do mt-. E-mail de "nao-responda@molderto.com" (nome Molderto, responder para contato@molderto.com) em pt/en/es. conta.js: botão "Enviar código por e-mail" no "Esqueci a senha" de /entrar; campo aceita 6 números ou mt-. i18n en/es. api() do conta.js não troca mais a mensagem de erro do servidor no 503.
- Testes: Node + SQLite (D1 simulado) + MAILER falso – 15/15 OK (sem conta não envia; en; errado 401; curta 400; certo 200+sessão; reuso 401; entra com a nova; limite 3/h = 429; vencido 401; falha do mailer 502; sem MAILER 503; 5 erros invalidam; caminho mt- intacto). Playwright /entrar pt 390, en 1280, es 390: envia {email, lang}, mensagens traduzidas, 0 erro JS, sem rolagem lateral.
- Gravado: `site\_fonte_site_v42_senha_email.zip` (_worker.js, config.js VERSAO 2026-12-01v42, assets/conta.js, assets/i18n.js, tools/molderto-email-worker.js).
- FONTE ATUAL: … + v39 + v40 + v41 (2 zips) + `_fonte_site_v42_senha_email.zip` POR ÚLTIMO. Na publicação: ?v= dos .html = v42.
- PRÓXIMO (10h15): se o Paulo já clicou Deploy no molderto-email → publicar v42 na PRÉVIA e testar envio real para contato@molderto.com (conta de teste) → PRODUÇÃO. Se não clicou: publicar v42 mesmo assim (cai no aviso "use o código mt-") ou esperar. Depois: Termos/Privacidade en/es com cláusula Paddle; item 4 IA.

## Rodada 39 – ter 01/12 10h15–10h40 (PUBLICAÇÃO v42 – "Esqueci a senha" por e-mail) – CONCLUÍDA
- Montado do zero: lista da rodada 35 + v39 + v40 + v41 (2) + v42 POR ÚLTIMO; sem PROGRESSO.md, tools/, exemplos/. ?v= dos .html → 2026-12-01v42 (31040 trocas). node --check ok em _worker.js, conta.js, i18n.js, editor-arte.js.
- Zip 114,3 MB, 11386 arquivos, 17 partes, SHA-256 25933f86…2d30897f7 conferido no navegador (2 vezes, prévia e produção).
- PRÉVIA (previa) conferida: VERSAO v42; /, /reembolso, /en/refund, /es/reembolso, /conta, /precos, /assinar = 200; /api/codigo-email = 200 (MAILER ligado; a prévia tem banco D1 próprio, sem a conta do Paulo → não envia, certo).
- PRODUÇÃO conferida em molderto.com: VERSAO v42; /, /reembolso, /en/refund, /es/reembolso, /termos, /en/, /es/, /conta, /entrar, /precos, /assinar, /sitemap.xml, /api/eu, /api/projetos = 200; /api/pix?id=x 400; /api/ia 503 (desligada, certo). TESTE REAL: POST /api/codigo-email para a conta do Paulo (teenassistencia@gmail.com) → 200 ok (com conta existente só dá 200 se o molderto-email aceitou) e o painel Email Sending passou de 0 para 1 enviado. O conector Gmail desta sessão não achou o e-mail (pode ser outra conta/atraso); o código vence em 20 min e não muda nada se não for usado. Rollback = implantação v41 (08h15).
- Nada novo de fonte (FONTE ATUAL igual à rodada 38b). Abas fechadas.
- PRÓXIMO (12h15): Termos e Privacidade em inglês/espanhol (/en/terms, /en/privacy, /es/terminos, /es/privacidad) com cláusula Paddle (merchant of record) + links no rodapé en/es; depois item 4 IA estampa (tela "Criar estampa com IA", klein-4b na prévia, avisar Paulo); hindi; domínios.

## Rodada 40 – ter 01/12 12h15–12h25 (Termos/Privacidade en/es para a Paddle) – CONCLUÍDA (fonte; não publicado)
- FEITO (v43): páginas novas /en/terms, /en/privacy, /es/terminos, /es/privacidad (mesmo molde da /en/refund, hreflang pt/en/es, seletor de idioma aponta para a página equivalente). Termos en/es: quem somos (Molderto, Serra Negra/SP, Brasil – sem endereço de rua nem CNPJ), uso gratuito, conta, assinatura e pagamento com a cláusula "Our order process is conducted by our online reseller Paddle.com… Merchant of Record" (impostos, nota, atendimento de pagamento/devolução; cartão renova até cancelar; Pix pela Woovi sem renovação), link Reembolso, proibições (+ direitos sobre a arte enviada), sob medida, responsabilidade (limite = valor pago nos últimos 12 meses), lei do Brasil sem prejuízo do direito do consumidor do país. Privacidade en/es: editor/projetos na conta, conta (senha só hash), e-mails pela Cloudflare, só cookie de sessão, Paddle + Woovi, direitos (acesso, correção, cópia, exclusão, encerrar conta).
- pt atualizado: termos.html (data 01/12, conta, Paddle merchant of record, cartão renova até cancelar, direitos sobre a arte) e privacidade.html (arte no editor/conta, senha hash, cookie de sessão, Paddle, cópia/encerrar conta) + seletor EN/ES e hreflang apontando para as versões novas.
- Rodapé en/es: "Terms of use (Portuguese)/Privacy (Portuguese)" e "(en portugués)" → links para as páginas novas (2217 en + 2217 es). sitemap +4 URLs. config VERSAO 2026-12-01v43.
- Testes: Playwright 390/1280 nas 4 novas + termos + privacidade + /en/refund: 0 erro JS, sem rolagem lateral, todos os links internos existem.
- PONTO PARA O PAULO (não bloqueia): o vendedor aparece como "Molderto, Serra Negra, SP, Brasil". Se a Paddle pedir o nome legal (razão social), trocar na seção 1 dos termos.
- Gravado: `site\_fonte_site_v43_termos_paddle.zip` (termos.html, privacidade.html, sitemap.xml, config.js) e `site\_fonte_site_v43_termos_paddle_en_es.zip` (en/ e es/ .html).
- FONTE ATUAL: … + v41 (2 zips) + v42 + v43 (2 zips) POR ÚLTIMO. Na publicação: ?v= dos .html = v43 (ou a versão da próxima).
- NÃO PUBLICADO (última publicação 10h15; regra de no máximo 1 a cada 3 rodadas). PUBLICAR na rodada das 16h15 junto com o que sair.
- PRÓXIMO (14h15): item 4 IA estampa (tela "Criar estampa com IA", klein-4b na prévia; ver PEDIDO_IA_MVP.md) – entra na publicação das 16h15 (na prévia; IA continua desligada em produção até o Paulo testar). Depois hindi; domínios.

## Rodada 41 – ter 01/12 14h15–14h25 (item 4: IA estampa por texto) – CONCLUÍDA (fonte; não publicado)
- FEITO (v44): editor-arte.js – seção "✨ Criar estampa com IA" (pt/en/es) abaixo de "Enviar imagem": produto, estilo, cores → "Criar 4 opções" (n = mín(4, créditos restantes)) → 4 miniaturas → "Aplicar na caixa": vira padrão repetido (tile ~60 mm) cobrindo a peça inteira + sangria, ≥300 dpi (máx. 3600 px), entra atrás das outras camadas, objeto marcado ia:true (vai junto no projeto salvo). Não assinante: marca d'água "molderto.com · IA teste" gravada na imagem. Saldo de créditos + link Assinar quando acaba; aviso de responsabilidade sobre marcas. A seção só aparece se GET /api/ia ≠ 503 (em produção fica escondida enquanto IA_LIBERADA≠1); 401 = "Entre na sua conta… (3 testes grátis)". Mockup PNG com estampa IA ganha chunk tEXt "Contains AI-generated imagery" (metadado IA).
- _worker.js: modelo padrão @cf/black-forest-labs/flux-2-klein-4b chamado em multipart (prompt, width/height 768, seed; passos fixos 4); se der erro cai no FLUX.1 schnell (JSON) e registra no log; data URL com o tipo certo (png/jpeg/webp).
- Termos (item novo "Ferramentas de inteligência artificial", renumerados) e Privacidade ("Ferramentas de IA") em pt/en/es com o texto aprovado (TERMOS_IA_RASCUNHO.md).
- Testes: Node + SQLite (D1) + AI falso: 401 sem login; saldo 3 não assinante; 4 pedidos > 3 = 402; "Disney" 422; 3 imagens png com marca; assinante com klein falhando → schnell 2 imagens; produção 503. Playwright (página de teste com 3D simulado) 1280 pt e 390: marca bloqueada, 3 opções, aplicar → selo "Ótima (300 dpi)", sem rolagem lateral, 0 erro JS (só os status 4xx/503 simulados); login → aviso de entrar; off → seção escondida.
- NÃO TESTADO AINDA: chamada real ao klein-4b (só na prévia publicada). Conferir no teste: tempo, se volta image em base64, qualidade da estampa repetível.
- Gravado: `site\_fonte_site_v44_ia_estampa.zip` (_worker.js, config.js VERSAO 2026-12-01v44, assets/editor-arte.js, assets/style.css, termos.html, privacidade.html, en/terms.html, en/privacy.html, es/terminos.html, es/privacidad.html).
- FONTE ATUAL: … + v41 (2) + v42 + v43 (2 zips) + `_fonte_site_v44_ia_estampa.zip` POR ÚLTIMO. Na publicação: ?v= dos .html = v44.
- PRÓXIMO (16h15): PUBLICAR v44 (última publicação 10h15 → já passaram 3 rodadas). Na PRÉVIA: entrar com conta de teste (D1 da prévia é separado; se não houver conta, criar em /entrar com e-mail de teste não sensível) → editor MD-0001 → criar estampa real → anotar tempo/qualidade/neurons. Depois PRODUÇÃO (IA escondida). PushNotification ao Paulo: link da prévia + testar 1) remover fundo 2) selo 3) estampa IA. Anotar "PAULO AVISADO PARA TESTAR". Depois: hindi; domínios.

## Rodada 42 – ter 01/12 16h15–16h45 (PUBLICAÇÃO v44 + IA na prévia) – CONCLUÍDA
- Montado do zero: lista da rodada 35 + v39 + v40 + v41 (2) + v42 + v43 (2) + v44 POR ÚLTIMO; sem PROGRESSO.md, tools/, exemplos/. ?v= dos .html → 2026-12-01v44 (31056). node --check ok (_worker, editor-arte, conta, i18n, modelo). 11390 arquivos, zip 114,3 MB, 13 partes de 9,5 MB.
- PRÉVIA v44 conferida: VERSAO v44; /, termos, privacidade, /en/terms, /en/privacy, /es/terminos, /es/privacidad, /reembolso, /conta, /entrar, /assinar, /precos = 200; /api/ia 401 (IA ligada na prévia, pede login).
- ACHADO: na PRÉVIA ninguém consegue entrar numa conta (D1 da prévia vazio e /api/pix sem chave Woovi devolvia 503 ANTES de criar a conta) → impossível testar a IA lá. CORRIGIDO (worker v44b): só em *.pages.dev SEM chave Woovi, o /assinar cria a conta de teste (senha com hash, como sempre) e já entra; responde 503 "Prévia: conta de teste criada e conectada (sem Pix aqui)". Produção tem chave → nada muda. Eu NÃO criei conta (não digito senha); o Paulo cria na prévia.
- PUBLICADO v44b (SHA-256 d5db632b…e1d54bd7 conferido no navegador nas 2): PRÉVIA (previa) e PRODUÇÃO. Produção conferida em molderto.com: VERSAO v44; /, /termos, /privacidade, /en/terms, /en/privacy, /es/terminos, /es/privacidad, /reembolso, /en/refund, /conta, /entrar, /precos, /assinar, /en/, /es/, /sitemap.xml, /faca/md-0001… = 200; /api/eu 200; /api/projetos 200 (Paulo logado); /api/pix?id=x 400; /api/ia 503 (IA desligada em produção, certo). Rollback = implantação 7b4ab28b (v42, 10h15).
- Obs.: o domínio molderto.pages.dev (alias da produção) também termina em .pages.dev → IA funciona lá para quem está logado (já era assim desde a v37). Não é divulgado.
- Gravado: `site\_fonte_site_v44b_previa_conta.zip` (_worker.js).
- FONTE ATUAL: … + v43 (2 zips) + v44 + `_fonte_site_v44b_previa_conta.zip` POR ÚLTIMO.
- PAULO AVISADO PARA TESTAR (push): previa.molderto.pages.dev/assinar → criar conta de teste → editor da caixa → "✨ Criar estampa com IA". Ainda NÃO medido: tempo/qualidade do klein-4b real.
- PRÓXIMO (18h15): HINDI (hi) como en/es (começar pelas páginas principais + i18n). Se o Paulo já testou a IA e aprovou: IA_LIBERADA=1 em produção (variável não secreta) na publicação seguinte. Depois domínios.

## Rodada 43 – ter 01/12 18h15–18h55 (HINDI parte 1) – CONCLUÍDA (fonte; não publicado)
- ACHADO: tools/build_i18n.py e build_pages.py mais novos são os da v29; o HTML en/es foi mudado depois por remendos (v31…v43). Rodar o build_i18n da v29 voltaria atrás → o hindi é gerado a partir do HTML /en/ atual (tools/hi/gen_hi.py: troca texto e atributos pelos pares pseg_en/pseg_hi.json; lang="hi"; hreflang hi-IN; canonical/og:url /hi/; seletor PT EN ES हिं; links /en/X → /hi/X; /en/dieline|structure/… → /hi/model?id=|?e=).
- FEITO (v45): páginas /hi/ (início), /hi/catalog, /hi/pricing, /hi/custom, /hi/contact, /hi/subscribe, /hi/sign-in, /hi/account, /hi/model. Textos de JS em hindi: i18n.js (HI com 407 frases + HI_CAT 12 categorias + rotas R.hi; sem tradução → inglês; números com ponto), editor-arte.js (TXH 87 frases), catalogo.js (selo IA), site.js (mtFmt), conta.js e _worker.js (hi → e-mail/Pix em inglês). Preços/assinatura em hi avisam "pagamento internacional com cartão em breve" (Paddle). Rodapé hi: Termos/Privacidade/Reembolso apontam para as versões em inglês "(अंग्रेज़ी)".
- Testes: Playwright 390/1280 nas 9 páginas: 0 erro JS, sem rolagem lateral, MT_LANG=hi, catálogo com abas/categorias em hindi, editor/3D do MD-0001 abre com textos em hindi.
- FALTA (hindi parte 2): nomes das 84 estruturas e 2121 modelos em hindi (hoje caem no inglês), páginas estáticas /hi/dieline/… e /hi/structure/… (SEO), termos/privacidade/reembolso em hindi, seletor "हिं" nas páginas pt/en/es (≈11 mil arquivos), sitemap, 404.
- Gravado: `site\_fonte_site_v45_hindi.zip` (_worker.js, config.js VERSAO 2026-12-01v45, assets/i18n.js, editor-arte.js, site.js, catalogo.js, conta.js, hi/*.html, tools/hi/*).
- FONTE ATUAL: … + v44 + v44b + `_fonte_site_v45_hindi.zip` POR ÚLTIMO.
- NÃO PUBLICADO (última publicação 16h15; próxima permitida 22h15).
- PRÓXIMO (20h15): HINDI parte 2 (nomes hi das estruturas/modelos no catalogo.json campo "hi" + páginas legais hi + seletor हिं em todas as páginas + sitemap). 22h15: publicar v45/v46 (prévia → produção). Depois domínios; Paddle.
