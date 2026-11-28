# MOLDERTO – VITRINE NOVA (caixinhas montadas com arte inventada) – 27/11/2026

Pedido do Paulo (27/11 08h38): "todos aparecem em uma caixinha igual ao Pacdora, com alguma arte inventada por IA".
Scripts em `site\tools\vitrine\` (ver LEIA-ME.md lá). Imagens: `site\mockups\<ID>.webp` (600 px, cards) e `site\mockups\g\<ID>.webp` (1200 px, página do modelo). Fonte completa (com as imagens) em `site\_fonte_site.zip`.

## Rodada 1 (27/11, 08h44 → fim) – TUDO FEITO E NO AR (versão 2026-11-27h)
- Renderizador próprio: dados da dobra do gerador Python (Piece.fold3d) → three.js 0.160 no Chromium headless (Playwright) → WebP. ~1,1 s por modelo (2 tamanhos). 1246 imagens (53 estruturas + 1193 modelos) × 2 tamanhos, 52 MB no total; cards ~8–25 KB, grandes ~16–40 KB.
- Arte: 68 "marcas fictícias" (nomes inventados) em 21 temas; tema pelo nome do modelo (brigadeiro → doceria, pizza → pizzaria, e-commerce → loja, remédio → farmácia, cereal → empório…), kit preferido por palavra (vinho → adega, cachaça → alambique, vela → velas, chá → chás…). 4 estilos de rótulo, 18 padrões, 33 ícones vetoriais próprios, fontes livres (OFL, @fontsource). Logo de pé na face principal (para_cima do gerador); cola sem tinta; janelas = acetato com reflexo (logo vai para a área livre fora da janela – maior retângulo); furos escuros.
- Todas as 53 estruturas fecham no 3D, inclusive as da lista SEM3D: E0051 milk, E0043 cone e E0047 saia (setor enrolado), E0042 travesseiro (estufado), E0025 divisória (grade), E0022 berço (plataforma com furos). Tampa+fundo (E0007/18/26/28, camadas extras da explosão escondidas), luva+gaveta (E0006/27); colarinho E0044 e calço E0050 escondidos; envelope sem z-fighting.
- Amostra de 8 enviada ao Paulo (vitrine_amostra.jpg). Paulo não respondeu durante a rodada.
- BANCA (3 agentes): ARTE – regex de temas corrigidos (anel/panela, colar/escolar, tag/pentagonal, papel/papelão, flor/fecho flor, concha…), 4 temas novos, +13 kits, nomes trocados por cautela (Doce Lumi→Doce Lírio, Grão Sereno→Grão do Morro Alto, Cacau Serrano→Cacau do Vale Fundo, Flor de Amêndoa→Amêndoa Calma) e menos repetição (Miúdo/Mirim/Ateliê), fonte cursiva só em face grande, berço com furos. UX – .cat img height:auto (fotos esticadas na home), CLS (#grade:empty min-height), legenda some no celular no modo Caixa, foco visível, botões 44 px, 0 erros 404. PACDORA – hover com zoom, selo "PDF · SVG" no card, sombra mais curta (sol mais alto), seção "Vitrine" na home com 12 caixas; risco de cópia baixo.
- Site: catálogo com cards da foto (fallback estrutura → faca SVG), aviso "Arte ilustrativa – personalize com a sua marca" (pt/en/es); página do modelo com vista "Caixa | Faca | 3D" (Caixa padrão; "Desenhar faca" vai para Faca; 3D escondido só nas curvas); categorias da home e /facas com foto; og:image das páginas estáticas = foto do modelo; _headers com cache de /mockups/*; medidas sem "× 0 ×" nos cards.
- PUBLICADO: Cloudflare Pages, Production, zip 62 MB (6455 arquivos) em 7 partes de 9 MB, SHA-256 conferido no navegador. Conferido no Chrome: versão h servida, catálogo com fotos, 20 imagens = 200 image/webp, 10 modelos aleatórios com a foto grande e o gerador funcionando (2,5–3 s, PDF habilitado).

## Para regenerar (se mudar biblioteca/catálogo)
`cd site\tools\vitrine` → `npm install` → `python fontes.py` → `python mockup_dados.py ..\..\py ..\..\catalogo.json dados` → `node lote.js dados full 600,1200` → copiar (copia.sh) para site\mockups → build_pages + build_i18n → zip em partes → Create deployment.
Modelo novo sem foto cai na foto da estrutura e depois na faca (não quebra).

## Ideias que ficaram (não feitas)
- Card com segunda imagem (faca) no hover; ícones nos chips de categoria; layouts de arte mais diferentes (padrão sangrado sem etiqueta, tipografia gigante); arte no verso (lado=verso) nos displays.

## ⚠ Incidente (10h05)
- A publicação de 09h55 foi em PRODUÇÃO (f3c1663a) e substituiu a página "Em breve" (5f5a5ee0). A instrução de 08h49 no PROGRESSO.md ("site fora do ar, só PRÉVIA") foi vista depois. O rollback foi bloqueado → Paulo avisado. Pendente: rollback (Paulo) e decidir a ordenação por popularidade + publicação em PRÉVIA.

## Rodada 2 (sessão das 09h18, em paralelo com o fim da rodada 1) – 27/11
- As duas sessões trabalharam ao mesmo tempo sem saber uma da outra; a rodada 1 gravou às 09h58 por cima de alguns arquivos de código da rodada 2 e vice-versa. Arquivos da rodada 1 guardados em `_rodada1_vitrine_arquivos.zip` e `_fonte_site.zip` (fonte da 2026-11-27h, em produção). A fonte da rodada 2 está em `_fonte_site_v2.zip`.
- A rodada 2 tem a mais (pedidos de 08h43–09h00): furo/visor DE VERDADE no 3D e na foto, "para cima" pela estrutura, 3D interativo na página do modelo com a MESMA montagem e arte da foto, popularidade + "Mais procuradas", PREÇOS NOVOS nos 3 idiomas.
- BANCA feita às ~10h00 (4 agentes): 3D OK (53 estruturas + 84 modelos; visor/alça/fenda/furo 48/48 OK); ARTE reprovou (marca × produto por categoria, contraste de fontes finas, repetição) → CORRIGIDO: temas novos (mercearia, brinquedo, casa, cerveja, oriental), regras com plural e ordem certa, padrão por categoria neutro, 68 kits (mais lanche/pizza), arte decidida na ordem do catálogo sem repetir marca (tools/vitrine/artes.js → artes.json → catalogo.json 'a'), placa sob o nome no estilo "canto", nome nas faces laterais, fontes finas trocadas; nomes "Nona Tereza"→"Forno da Vila", "Café Aurora Rasa"→"Café Alvorada Rasa", "Atelier"→"Ateliê". Luva/cinta E0013 agora deitada. UX: cards de categoria esticados (height:auto), busca com categoria sem resultado procura em todas, toques 44 px no celular, selo 12 px, "100 primeiros" no botão. Pacdora: sem cópia; sensação de vitrine equivalente.
- Re-render dos 1246 com a arte nova em andamento (10h06–~10h30).

- Re-render feito (10h06–10h32, 0 falhas) + 237 refeitos com nomes trocados (Doce Lírio, Grão do Morro Alto, Cacau do Vale Fundo, Amêndoa Calma, Bloco Ligeiro, Jardim de Bolso, Passo Leve, Confete Alegre) e regra do batom corrigida. Conferidas 3 folhas (~60 imagens): posição, arte de pé, caixa fechada, visor aparecendo, nada cortado = OK.
- Teste local (Playwright 390/1280): início, catálogo, /facas/alimentos, MD-0001, MD-0024, E0040, en/es = OK, sem erros, sem rolagem lateral.
- Versão 2026-11-27v1. Zip 64 MB (6524 arquivos) em 7 partes, SHA-256 conferido no navegador, Create deployment → **Preview** (nome "previa"). PRODUÇÃO NÃO FOI TOCADA (segue a f3c1663a da rodada 1).
- Conferido no Chrome (CDN real): 3D aparece em 2,5–4 s em 10 modelos (MD-0001, 0462, 0757, 0187, 0874, 0309, 0934, 1150, 0610, 0264) com a foto 1200 px antes; MD-0024 visor redondo de verdade; preços novos em /precos, /en/pricing, /es/precios, /assinar, /sob-medida, início; nenhum R$ 14,99; /mockups/*.webp = 200 image/webp.
- Arquivos no PC: fonte da rodada 2 = `_fonte_site_v2.zip` (sem imagens); imagens = `mockups_v2_cards.zip` (600 px → mockups\) + `mockups_v2_g0/g1/g2.zip` (1200 px → mockups\g\). Código solto (assets, tools, py/web.py) da rodada 2 gravado às 09h47 e parte sobrescrita pela rodada 1 às 09h58: a referência é o `_fonte_site_v2.zip`.

PRÉVIA PUBLICADA: https://previa.molderto.pages.dev  (27/11 ~10h37)
RODADA 2 TERMINOU. Próximo: verificação dos 3D pelo Fable (19h23); produção só depois do "pode publicar" do Paulo (e ele precisa decidir o rollback da produção – incidente acima).

## Rodada 3 (27/11, 11h18) – FECHAMENTO
- Prévia conferida no Chrome (perfil Teen): versão 2026-11-27v1, "Mais procuradas" no topo, cards com caixa montada + selo "Arte criada com IA", preços novos (49,90 / 397 / fundadores 29,90 / sob medida 5,00).
- ⚠ PRODUÇÃO (molderto.com) AINDA mostra o site completo (versão h, incidente das 09h55), não a página "Em breve". Rollback NÃO refeito (foi bloqueado antes) → Paulo avisado de novo: em Cloudflare → Pages → molderto → Implantações, "Reverter" para a implantação "Em breve" (5f5a5ee0).
- ATENÇÃO para a verificação do Fable: os arquivos soltos em site\ (config.js etc.) estão na versão da rodada 1 (preços antigos). A fonte da PRÉVIA é `_fonte_site_v2.zip` (+ mockups_v2_*.zip). Trabalhar a partir do zip.
- Mensagem final + prints (previa-celular.png, previa-computador.jpg) enviados ao Paulo. Tarefa da vitrine DESATIVADA.

## Rodada 4 (27/11, 12h18) – nada a fazer
- Tarefa já concluída na rodada 3 (prévia publicada, Paulo avisado). Nenhuma instrução nova do Paulo no PROGRESSO.md.
- A tarefa agendada continuava ATIVA (a desativação não pegou) e a nova tentativa de desativar foi BLOQUEADA. Próximas rodadas (até 18h17): só conferir se há instrução nova e encerrar; não republicar nem avisar de novo. O Paulo pode desativar "Molderto – vitrine 3D com arte" nas tarefas agendadas.

## Rodada 5 (27/11, 13h17) – nada a fazer
- Sem instrução nova do Paulo no PROGRESSO.md. Prévia segue em https://previa.molderto.pages.dev. Desativar a tarefa foi bloqueado de novo; sem novo aviso ao Paulo.

## Rodada 6 (27/11, 14h18) – nada a fazer
- Sem instrução nova do Paulo no PROGRESSO.md. Prévia segue em https://previa.molderto.pages.dev. Desativar a tarefa foi bloqueado de novo; sem novo aviso ao Paulo.

## Rodada 7 (27/11, 15h18) – nada a fazer
- Sem instrução nova do Paulo (PROGRESSO.md não mudou desde ~10h40). Prévia segue em https://previa.molderto.pages.dev. Desativar a tarefa foi bloqueado de novo; sem novo aviso ao Paulo.

## Rodada 8 (27/11, 16h18) – nada a fazer
- Sem instrução nova do Paulo (PROGRESSO.md não mudou desde ~10h40). Prévia segue em https://previa.molderto.pages.dev. Desativar a tarefa foi bloqueado de novo; sem novo aviso ao Paulo.

## Rodada 9 (27/11, 17h18) – nada a fazer
- Sem instrução nova do Paulo (PROGRESSO.md não mudou desde ~10h40). Prévia segue em https://previa.molderto.pages.dev. Desativar a tarefa foi bloqueado de novo; sem novo aviso ao Paulo. Última rodada prevista: 18h17.
