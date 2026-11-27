# MOLDERTO – site (progresso da noite 26→27/11/2026)

## Rodada 1 (26/11, ~20h40–21h20) – FEITO
- Fonte do site em `Molderto\site\` (estático, para Cloudflare Pages). Ferramentas em `Molderto\site\tools\`.
- Gerador NO NAVEGADOR funcionando para as **34 estruturas** (não só 3): Pyodide 0.27.7 (CDN jsdelivr) + numpy + shapely, em Web Worker (`assets/worker.js`).
  - `py/` = cópia de `estruturas\molderto*.py` + `E00NN_*.py` (sem alteração) + `py/web.py` (ponte) + `py/minipdf.py`.
  - PDF no navegador: `minipdf.py` imita a parte do reportlab usada por `molderto.export_pdf` → o PDF do site usa **a mesma função** do PC: CMYK de verdade (corte 0/100/100/0, vinco 100/0/0/0, 0,2 mm), escala 1:1, camadas Arte/Cola/Vinco/Corte/Textos (+ Marca). Decidi NÃO usar jsPDF/svg2pdf (svg2pdf só faz RGB).
  - SVG = `molderto.export_svg` (mesma função) + grupo `marca-dagua`.
  - Marca d'água "molderto.com – versão gratuita" em diagonal, centrada na faca, no SVG e no PDF. Hoje TODO download sai com marca (pagamento ainda não existe).
  - PROBLEMA ACHADO E RESOLVIDO: o GEOS do Pyodide não consegue tratar a exceção interna de topologia (vira erro fatal e mata o gerador) → 37 casos falhavam (E0006 todos, prismas com fecho reverso). Solução em `web.py`: operações de geometria com `grid_size=1e-6` (snap-rounding, robusto). Resultado: 985/985 casos geram no Pyodide (único "erro" é a regra real "fenda de nota pede C >= 90").
  - CONFERÊNCIA contra o Python do PC (sem a correção): 828 combinações (3 tamanhos de cada estrutura + 766 modelos): 651 SVG idênticos byte a byte; 177 com corte e vinco iguais (diferença < 0,002 mm; só ordem do 1º vértice ou moldura de arte); 0 diferentes. PDF do minipdf x reportlab: conteúdo idêntico, raster com 15 pixels de diferença (antialias de texto).
  - Teste Playwright (localhost, Pyodide servido local): E0002, E0008, E0011, E0001, E0006, E0022, E0024, E0031/E0034 reverso, MD-0001/0010/0686 → desenha em ~4–5 s e baixa SVG+PDF.
- Páginas: Início, Catálogo (abas Modelos/Estruturas, filtro por categoria, busca sem acento, 48 por vez), Modelo (`/modelo?id=MD-0001` ou `/modelo?e=E0002`, C×L×A, espessura, variações, zoom/arrasto, folha mínima, montagem, Baixar PDF/SVG grátis, Assinar), Sob medida (formulário → e-mail com todos os itens do LEIA-ME + autorização obrigatória exceto privado), Preços, Assinar (lista de fundadores por e-mail), Contato, Termos, Privacidade (LGPD), 404, sitemap, robots, `_headers`, og.png, favicon.
- `config.js` = ponto único: `PAGAMENTO_URL` (vazio → "Assinar" vai para /assinar = lista de fundadores por mailto).
- `catalogo.json` (34 estruturas, 766 modelos) e `thumbs/E00NN.svg` gerados por `tools/build_catalog.py` a partir de CATALOGO.csv/MODELOS.csv. Páginas por `tools/build_pages.py`. Exclusivas X0001/X0002 NÃO entram.
- Visual próprio: papel claro, vermelho do corte + azul tracejado do vinco, fonte Archivo, wordmark MOLDER**TO** com tracejado azul.

## Como regenerar
```
python tools/build_catalog.py <pasta Molderto> site
python tools/build_pages.py site
node tools/serve.js site 8080        (teste local; URLs sem .html como no Cloudflare)
```

## Rodada 1 (cont., ~21h15–21h30) – BANCA + PUBLICAÇÃO (adiantado)
- BANCA (3 agentes, contexto novo):
  - Corte: 5 facas do site = Python (Hausdorff 0,00000 mm em corte/vinco/cola; painel E0002 = 100,4 mm; CMYK K 0/1/1/0 e 1/0/0/0, 0,5669 pt, tracejado 2/1 mm, OCG ok). Achou: PDF terminava em "%EOF" (pypdf não abria) → CORRIGIDO para "%%EOF"; marca d'água do SVG sem camada Inkscape → CORRIGIDO. Observações (iguais ao Python do PC, NÃO corrigido): amostras da legenda usam as cores de corte/vinco na camada Textos (plotter que separa por cor pode cortar 2 tracinhos da legenda, fora da faca); sem overprint; SVG só RGB. Sugestão p/ biblioteca: legenda com cor diferente.
  - UX/celular: CORRIGIDO: rolagem presa no desenho (touch-action), palco 44vh, barra fixa no celular (Medidas | Baixar PDF), erro por campo ("Comprimento (C) mínimo: 25 mm.") + selo sobre o desenho + campo vermelho, limite 1500 mm, vírgula decimal, filtros em linha rolável no celular, contagem dos filtros acompanha a busca, estado vazio com sugestões, "Mostrar mais" escondido, rótulos curtos C/L/A, botões PDF/SVG lado a lado, textos honestos do "Assinar" enquanto não há pagamento ("Quero assinar – entrar na lista"), "grátis para prova e avaliação", contraste (#62666E), toques 44 px, acentos nos textos vindos do Python (mínimos, pó, não...).
  - Investigador Pacdora: igual/melhor em grátis com download, preço, técnica na página, catálogo. Falta (prioridade): páginas indexáveis por modelo/categoria (SEO – maior lacuna), prova social/fotos reais, prévia 3D, DXF, mockup, plano anual, espanhol. Feito agora: title por modelo, canonical com id, sitemap com 766 modelos + 34 estruturas.
- PUBLICADO: Cloudflare Pages projeto "molderto" (upload do zip `_deploy\molderto_deploy.zip` pelo Chrome perfil Teen, file_upload). https://molderto.pages.dev funcionando: 10 modelos aleatórios desenharam em ~2,5 s com o Pyodide do CDN real.
- Domínios: molderto.com e www.molderto.com adicionados (Cloudflare criou CNAME @ e www → molderto.pages.dev, proxied). MX/SPF/DKIM do Zoho intactos. Às 21h26 dava 522; às ~21h35 **molderto.com e www.molderto.com NO AR** (home e /modelo?id=MD-0300 gerando no Chrome).
- Para republicar: Workers & Pages → molderto → Create deployment → subir o zip novo (gerar com tools + zip da pasta site sem PROGRESSO.md e tools/).

## Rodada extra (26/11 ~21h30, disparo manual pedindo "etapa 1") 
- Etapa 1 já estava pronta (ver acima); segui com o próximo item.
- SEO: 11 páginas estáticas por categoria em /facas/<categoria> (texto próprio, estruturas com medida livre, lista com links reais para todos os modelos da categoria, FAQ + dado estruturado FAQPage). Home e rodapé apontam para elas. sitemap.xml com 819 URLs.
- Republicado (versão 2026-11-26c, deployment de produção) e conferido em https://molderto.com/facas/caixas-de-envio.

## Rodada agendada 1 (26/11, 21h47–22h10) – FEITO
- O catálogo do PC passou a ter **40 estruturas aprovadas** (E0035–E0040: papelão fundo automático, papelão tampa encaixada, pirâmide, caixa com alça/gable, bandeja inclinada, hambúrguer) e **893 modelos**. Biblioteca nova copiada para `py/` (molderto.py, molderto_pecas.py, molderto_rsc.py mudaram; novo molderto_inclinada.py – incluído na lista LIBS do `assets/worker.js`, senão E0039/E0040 quebrariam no navegador).
- `tools/build_catalog.py`: opção "graus (5 a 30)" agora vira valor livre (antes virava opção fixa). Rótulos novos em `assets/modelo.js`: topo, telhado, inclinação, abas/encaixada/encaixado/automático, 15°.
- Testes: Python nativo 158/158 casos das 6 novas (com run_tests ok); Pyodide 0.27.7 (Node) 1140/1141 casos de TODO o catálogo (único "erro" = regra real da fenda de nota); SVG Pyodide x Python sem grid nas 6 novas: 83 idênticos byte a byte, 60 com corte/vinco de pontos idênticos (só ordem/arte), 0 diferentes. Playwright local: E0035–E0040, MD-0830, MD-0880, MD-0001 desenham em ~3 s e baixam SVG+PDF.
- Páginas regeneradas (contagens 40/893, /facas/*, sitemap 952 URLs). Versão 2026-11-26d.
- REPUBLICADO (Create deployment → Production → zip) e conferido em https://molderto.com/modelo?e=E0040 (gera, variações ok).
- Obs.: o Pyodide para teste local veio do tarball do GitHub (jsdelivr bloqueado no container): `pyodide-0.27.7.tar.bz2`, extraindo só pyodide*, python_stdlib.zip, numpy*, shapely*.
- Cosmético pendente: texto "Outro valor (graus (5 a 25))…" no seletor.

## Rodada agendada 2 (26/11, 22h48–23h05) – FEITO
- CATALOGO.csv sem novidades (40 estruturas / 893 modelos).
- SEO: **página estática por modelo e por estrutura** (933 páginas): `/faca/md-0001-caixa-para-batom` e `/estrutura/e0002-caixa-de-tampa-encaixada-reta`. Cada uma já traz título/H1/descrição/canonical/BreadcrumbList no HTML, o gerador completo (mesmo corpo do /modelo, via `window.MOLDERTO_SEL`), texto "Sobre esta faca" e links para modelos da mesma estrutura.
  - `catalogo.json`: estruturas ganharam `s` (slug); `build_catalog.py` já gera.
  - `site.js`: `mtUrlModelo` / `mtUrlEst`. Catálogo, páginas /facas/* e home apontam para as estáticas; `/modelo?id=` continua funcionando, com canonical para a estática. sitemap 952 URLs (estáticas).
  - Testado no Playwright local (E0002, E0040, E0022, MD-0300, parâmetros ?C=&L=&A=) e no ar.
- Versão 2026-11-26e. REPUBLICADO (Production, 1055 arquivos) e conferido em https://molderto.com/faca/md-0500-berco-9-trufas (gera).
- Fonte completa no `_fonte_site.zip` (as 933 páginas estáticas ficam só no zip; os arquivos soltos da pasta foram atualizados só os de código).

## Rodada agendada 3 (26/11, 23h47–00h10) – FEITO
- CATALOGO.csv ganhou **E0041 copo batata/pipoca, E0042 caixa travesseiro, E0043 cone** → **43 estruturas / 961 modelos**, categoria nova "Travesseiro" (página /facas/travesseiro com texto próprio; intro de Alimentos atualizada). molderto.py novo (teste_curvo + vinco curvo em polilinha no PDF) copiado para `py/` – o minipdf já suporta drawPath.
- `build_catalog.py`: (1) lê MODELOS.csv tolerando ';' dentro da variação (MD-0916 e MD-0917 vieram com "frente=recortada; inclinacao=15" → 11 colunas; **sugestão p/ a tarefa das estruturas: usar vírgula**); (2) estrutura sem L (todos os SIZES com L=0, ex. E0043) = semL automático; (3) opção com observação entre parênteses ("sim (L com faixa de logo >= 18 mm)") vira opção "sim" + nota no rótulo, e só é "valor livre" o que termina em mm/NxM ou tem graus. Variações das 40 antigas conferidas: iguais.
- `modelo.js`: rótulos Janela/Boca/Recortada/Inclinada, graus com "°", cosmético "Outro valor (5 a 25°)…" CORRIGIDO.
- Testes: Pyodide 0.27.7 (Node) 1224/1225 casos do catálogo inteiro (único "erro" = regra real da fenda de nota). Pyodide x Python sem grid nas 3 novas: 20 SVG idênticos, 12 corte/vinco idênticos, demais com diferença máx. 0,02 mm (snap do grid_size nas curvas – invisível no corte). Playwright local: E0041/42/43, MD-0916, MD-0950, /estrutura/e0042…, E0002 desenham em ~4 s e baixam SVG+PDF; PDF do travesseiro com vinco curvo ok.
- Versão 2026-11-27a. REPUBLICADO (Production, 1194 arquivos) e conferido em https://molderto.com/estrutura/e0042-caixa-travesseiro e /modelo?e=E0043 (gera, L escondido, variações ok).
- Arquivos soltos atualizados: py/ (E0041–43, molderto.py), assets/modelo.js, tools/build_catalog.py e build_pages.py, catalogo.json, config.js, sitemap, index/catalogo/modelo.html; resto no `_fonte_site.zip`.
- Cosmético pendente: nome do arquivo do cone sai "80x0x150" (L=0).

## Rodada agendada 4 (27/11, 00h47–01h15) – FEITO
- CATALOGO.csv sem novidades (43 / 961). A tarefa das estruturas mudou `molderto.py` (label_dy: nome do painel deslocado) e `molderto_ondulado.py` (lingueta/faixa para cartão fino) → copiados para `py/`. Pyodide 0.27.7 (Node): 1224/1225 do catálogo inteiro (único "erro" = regra real da fenda de nota).
- **PRÉVIA 3D SIMPLES** (sem biblioteca): `assets/previa3d.js` + botões "Faca | 3D" no palco. `web.gerar` devolve `p3d` (painéis, pai, eixo, ângulo, papel) e o navegador dobra com a mesma convenção do `Piece.fold3d`; canvas com pintor + correção de painéis no mesmo plano (aba/reforço por dentro da parede), lado impresso claro e verso kraft, controle "Dobrar" 0–100 %, arrastar = girar, animação ao abrir. Conferido em prints das 43 estruturas: caixas, prismas, gaveta, mailer, gable, hambúrguer, copo ok; E0042 travesseiro e E0043 cone (dobra curva) ficam SEM o botão 3D (lista SEM3D em modelo.js). Textos da home/preços atualizados ("prévia 3D simples já existe").
- `[hidden]{display:none!important}` adicionado no CSS.
- Versão 2026-11-27b. Testes Playwright local (E0002, MD-0001, E0043, /faca/md-0500…) baixam SVG+PDF; 3D em 1280 e 390 px ok.
- REPUBLICADO (Production, 1134 arquivos – os 52 a menos eram só __pycache__) e conferido em https://molderto.com/estrutura/e0008-caixa-correio-mailer-tampa-com-lingueta (gera, 3D aparece).
- Obs. upload: o file_upload do Chrome só aceita arquivo da pasta de saída da sessão (/mnt/user-data/outputs/molderto_deploy.zip), não o caminho do PC.
- Cosmético pendente: nome do arquivo do cone "80x0x150".

## Rodada agendada 5 (27/11, 01h47–02h10) – FEITO: INGLÊS E ESPANHOL
- CATALOGO.csv sem novidades (43 / 961); biblioteca do PC igual à de `py/`.
- Páginas novas: /en/ (home, catalog, model, pricing, subscribe, custom, contact) e /es/ (inicio, catalogo, modelo, precios, suscribirse, a-medida, contacto). Gerador por `tools/build_i18n.py` (rodar DEPOIS de build_catalog e build_pages: `python tools/build_i18n.py site`).
  - Nomes: inglês do CSV; espanhol em `tools/i18n_nomes.json` (43 estruturas, 961 modelos, 12 categorias – traduzidos esta noite). build_i18n acrescenta `es` e `catn` ao catalogo.json. Modelo novo sem tradução cai no inglês (o script lista "sem nome es").
  - `assets/i18n.js` (só nas páginas en/es): textos do catálogo, da página do modelo, variações, erros, material. A chave é o texto em português (`mtT('...')`); no português nada muda.
  - Página do modelo em en/es usa /en/model?id=… (sem páginas estáticas por modelo nesses idiomas ainda). Nomes dos painéis DENTRO do SVG/PDF e passos de montagem continuam em português (avisado na página).
  - Sob medida en/es: formulário reduzido, e-mail com rótulos no idioma do cliente. Termos/privacidade só em português (link indica).
  - Seletor PT · EN · ES no topo de todas as páginas (inclusive as 1004 estáticas, que apontam para o mesmo modelo em en/es); hreflang nas páginas principais; sitemap 1036 URLs.
- Testes: Playwright local (Pyodide 0.27.7 local): /en/model MD-0001, E0011; /es/modelo E0008, MD-0500; /faca/md-0001 → desenham ~3,5 s e baixam SVG+PDF; formulários en/es montam o e-mail; sem erros de JS; prints 1280/390 ok.
- Versão 2026-11-27c. REPUBLICADO (Production, 1158 arquivos) e conferido em https://molderto.com/es/modelo?id=MD-0300 (gera) e /en/, /en/catalog, /es/catalogo, /en/custom etc. (200).

## Rodada agendada 6 (27/11, 02h47–03h15) – FEITO
- CATALOGO.csv ganhou **E0044 flip-top, E0045 bandeja estanque cantos em fole, E0046 fecho flor, E0047 saia cupcake, E0048 display destacável** → **48 estruturas / 1079 modelos**. molderto.py novo (pontes, vinco reverso, vinco_recuo, so_cor_info) copiado para `py/`; demais libs iguais.
- `build_catalog.py`: LigualC automático quando parametros tem "L = C" (E0046). Rótulos novos: Ondulada, Escalope (pt/en/es). E0047 (saia, curva) sem botão 3D (SEM3D).
- Nomes em espanhol das 5 estruturas e 118 modelos novos em `tools/i18n_nomes.json`.
- **SEO en/es: páginas estáticas por modelo e estrutura** (2254): `/en/dieline/md-0001-lipstick-box`, `/en/structure/e0002-…`, `/es/troquel/md-0001-…`, `/es/estructura/e0002-…`. Regra de slug em `tools/i18n_urls.py` (usada por build_pages e build_i18n); catalogo.json ganhou `sen`/`ses`; `site.js` (mtUrlModelo/mtUrlEst) aponta o catálogo en/es para elas; páginas pt /faca e /estrutura com seletor PT/EN/ES e hreflang para as estáticas en/es. sitemap 3413 URLs. Versão 2026-11-27d.
- Testes: Pyodide 0.27.7 (Node) **1365/1366** casos do catálogo inteiro (único "erro" = regra real da fenda de nota). Pyodide x Python nativo (mesmo web.py) nas 5 novas: 95 SVG idênticos byte a byte, 40 com diferença máx. 0,015 mm (float wasm x nativo; corte/vinco/cola iguais). Playwright local: E0044–E0048, /en/dieline/md-0962, /es/estructura/e0048, /faca/md-1043, MD-0001, /es/modelo?id=MD-1060 → desenham ~4 s e baixam SVG+PDF.
- **Zip agora tem 13 MB (3549 arquivos)** e o file_upload do Chrome aceita no máx. 10 MB por chamada → solução: dividir o zip em 2 partes (`split -b 7000000`), subir as partes num <input> criado na própria página do Cloudflare, juntar no navegador (Blob), conferir SHA-256 e colocar o zip no input .zip da página (DataTransfer + change). Funcionou.
- 3D (para a banca): bandejas (E0012, E0009, E0045) aparecem com o fundo para cima (parece caixa fechada) – já era assim; E0044 mostra corpo e colarinho separados.

## Rodada agendada 7 (27/11, 03h48–04h30) – BANCA + E0049/E0050
- CATALOGO.csv ganhou **E0049 porta-cartão dobrado** e **E0050 caixa para garrafa com calço** → **50 estruturas / 1123 modelos**. Libs do PC iguais às de `py/`.
  - `build_catalog.py`: medida com vírgula decimal no MODELOS.csv ("85,6") agora aceita (fnum); rótulos ">=" viram "≥".
  - **E0050 importa o E0005** (spec_from_file_location) → `assets/worker.js` ganhou mapa `DEPS` (E0050 → E0005_fundo_automatico.py). Se outro gerador novo importar outro, acrescentar no DEPS.
  - Rótulos novos: fixação do cartão, cantos (4/2 cantos, reto), altura do ombro, furo do gargalo (pt/en/es). Nomes es de E0049/E0050 + 44 modelos em `tools/i18n_nomes.json`.
  - Nome do arquivo sem L quando L=0 (cone e porta-cartão: "90x50" em vez de "90x0x50").
  - Testes: Pyodide (Node) E0049 7/7, E0050 8/8, MD-1000…1123 124/124; Playwright local E0049/E0050/MD-1080/1081/1103/1118, /es/troquel/md-1110 desenham ~4 s e baixam SVG+PDF.
- **BANCA** (3 agentes, contexto novo):
  - Corte: 7 facas do site (E0002, E0005, MD-0500, E0031, E0049, E0050, MD-1118) = Python nativo (Hausdorff ≤ 0,0002 mm, mesmos segmentos, 1:1 SVG e MediaBox, CMYK 0/100/100/0 e 100/0/0/0 0,2 mm, vinco 2/1, camadas ok, marca em camada própria só preenchimento). Bloqueante: nenhum. Importante (da BIBLIOTECA, não do site – não alterei): amostras da legenda na camada Textos usam as cores exatas de corte/vinco (plotter que separa por cor pode cortar ~10 mm de traço) → sugestão p/ tarefa das estruturas: cor 0/90/90/0 ou retângulo preenchido. Feito: aviso no site de que a marca fica na camada "Marca".
  - UX (390/1280): percurso inteiro funciona, sem rolagem lateral e sem erro JS. CORRIGIDO: faca grande quase invisível na prévia (traço 0,2 mm reduzido) → `vector-effect: non-scaling-stroke` só na tela (arquivo não muda); subtítulo repetido com parênteses duplos; "≥"; nome do arquivo 90x0x50; texto do 3D cortado no celular (agora "Arraste para girar", resto no title); aviso de lançamento ACIMA dos planos em Preços (pt/en/es). NÃO feito (anotado): acentos em nomes de peça vindos dos geradores ("Calco de gargalo", "cartao") – é da biblioteca; en: C/L/A em vez de L/W/H e nomes de peças em pt; no PC (1280×860) Baixar PDF/SVG fica abaixo da dobra; sob medida exige medida interna; catálogo mostra "90 × 1 × 55" em envelope; home diz "montagem conferida virtualmente" (conferir se vale p/ todos).
  - Pacdora (páginas públicas; home e preços oficiais não abriram): falta prova social/fotos reais, DXF, mockup com arte, plano anual (eles ~US$ 199/ano), FAQ por página de modelo, og:image por modelo, "imprimir com gráfica parceira". Molderto melhor em: download grátis sem cadastro, medida interna explicada, PDF CMYK em camadas, 1123 páginas com medida no título, sob medida barato, português. Ideias rápidas: seletor mm/polegada, FAQ JSON-LD nas páginas de modelo, botões WhatsApp/"copiar link com estas medidas".
- Versão 2026-11-27e. **REPUBLICADO** (Production, 3678 arquivos, zip em 2 partes + SHA-256 conferido) e conferido no Chrome: https://molderto.com/estrutura/e0050-… (gera), /es/modelo?id=MD-1080 (gera), /precos (aviso acima dos planos).
- PROBLEMA ACHADO E RESOLVIDO: a versão dos ?v= nas páginas estava fixa em `build_pages.py` (V='2026-11-27d') → o navegador usava worker/config antigos do cache e a E0050 falhava no ar. Agora `build_pages.py` e `build_i18n.py` LEEM a versão do `config.js` (basta trocar VERSAO lá a cada publicação).
- Obs.: o container não acessa molderto.com (proxy) → conferência no ar só pelo Chrome.

## Rodada agendada 8 (27/11, 04h47–05h15) – FEITO
- CATALOGO.csv ganhou **E0051 caixa milk (gable top)** e **E0052 forminha 4 pétalas** → **52 estruturas / 1169 modelos**. molderto.py novo (planos_extra3d acompanham a faca; sangria limitada a corte + 3 mm) copiado para `py/`; demais libs iguais. Nenhuma dependência nova (DEPS do worker igual).
- Rótulo novo "Pétala (4 pétalas)" (pt/en/es). Nomes es de E0051/E0052 + 46 modelos em `tools/i18n_nomes.json`. E0051 SEM botão 3D (a prévia simples não mostrava o telhado – entrou na lista SEM3D); E0052 3D ok.
- Item da banca FEITO: botão **"Baixar PDF" no topo do palco** (ao lado de Faca/3D) no computador (>960 px); no celular segue a barra fixa. pt/en/es e páginas estáticas.
- Testes (container novo: Pyodide 0.27.7 baixado de novo do GitHub): Pyodide (Node) **1482/1483** do catálogo inteiro (único "erro" = regra real da fenda de nota). Pyodide x Python nativo nas 2 novas: 55 SVG idênticos, 1 com mesmos pontos de corte/vinco (só ordem). Playwright local: E0051, E0052, MD-1140/1150/1162, /faca/md-1127, /es/modelo MD-1158, /en/model E0051, E0002, MD-0500 desenham e baixam SVG+PDF; botão do topo baixa o PDF; sem erros JS.
- Versão 2026-11-27f. **REPUBLICADO** (Production, 3874 arquivos, zip em 3 partes, SHA-256 conferido no navegador).
- **CONFERÊNCIA NO AR (Chrome, molderto.com):** versão 2026-11-27f servida; E0051 gera em 6,5 s; 12 modelos (MD-1130, MD-1155 + 10 aleatórios) geram em 2–5 s; 15 páginas (início, catálogo, preços, sob medida, assinar, contato, termos, privacidade, estáticas novas, en, es, /facas, sitemap) = 200.

## Rodada agendada 9 (27/11, 05h47–06h15) – FEITO
- CATALOGO.csv ganhou **E0053 pirâmide de base poligonal (3/5/6/8 faces)** → **53 estruturas / 1193 modelos**. Libs do PC iguais às de `py/` (só o gerador novo copiado). Variação "n" com rótulo "Número de faces" / "N faces" (pt/en/es; antes o "5" viraria "Furo de 5 mm"). Nomes es de E0053 + 24 modelos em `tools/i18n_nomes.json`. 3D ok (pirâmide).
- PROBLEMA ACHADO E RESOLVIDO (Pyodide, GEOS 3.12): `buffer(-3)` do fundo poligonal com ponta estreita voltava VAZIO (no PC, GEOS 3.14, dá certo) → `centroid.x` de ponto vazio = erro fatal. Correção em `py/web.py`: buffer negativo que volta vazio é refeito em 2, 3, 4… passos (mesmo resultado; área 3713,53 igual ao PC); `distance` com geometria vazia devolve nan (como no PC). Biblioteca do PC NÃO alterada.
- Testes: Pyodide (Node) E0053 7/7 e MD-1100…1193 94/94; Pyodide x Python nativo: corte/vinco com diferença 0,000 mm em todos (diferenças só na arte/sangria, versão do GEOS). Playwright local: E0053, MD-1188, /faca/md-1187, /es/modelo MD-1180, MD-0001, E0002 desenham ~4,5 s e baixam SVG+PDF; prints 1280/390 ok.
- Versão 2026-11-27g. **REPUBLICADO** (Production, 3969 arquivos, zip em 4 partes, SHA-256 conferido no navegador).
- **CONFERÊNCIA NO AR (Chrome):** versão g servida; MD-1185 gera; 12 modelos (4 pirâmides + 8 aleatórios) geram em 2–2,5 s (iframe 390 px); 15 URLs = 200 (páginas, estáticas novas, en, es, sitemap, py/E0053).
- Falta p/ 6h47: mensagem final ao Paulo + prints + reativar trig_01LdqF5XLUjQxfDkz7eYU8WU + desativar esta tarefa.

## FALTA (próximas rodadas)
- (feito 2h47: estáticas en/es por modelo). Extra: /facas/* traduzidas; conferir CATALOGO.csv novo e py/ atualizado a cada rodada (se entrar estrutura nova: nome es em tools/i18n_nomes.json).
- (3h47 banca FEITA e 2026-11-27e no ar). Próximas (4h47/5h47): conferência no ar (10 modelos aleatórios, celular); itens rápidos da banca: botões Baixar mais perto do topo no PC, FAQ JSON-LD por modelo, copiar link/WhatsApp, mm/polegada, plano anual (preço = decisão do Paulo).
- 5h47: (conferência no ar já feita às 5h10; repetir rápido no celular + itens rápidos: FAQ JSON-LD por modelo, copiar link/WhatsApp); 6h47: mensagem final ao Paulo + reativar tarefa das estruturas (trig_01LdqF5XLUjQxfDkz7eYU8WU) + desativar esta.
- Pendências do Paulo: conta Asaas/Mercado Pago (link em config.js), molderto.com.br (registro.br), teste físico X0001–X0004, Google Search Console.

## FALTA (antigo)
- Próximo (rodada 0h47+): prévia 3D simples e/ou inglês/espanhol; sempre conferir se o CATALOGO.csv ganhou estruturas novas (a tarefa das estruturas roda em paralelo nas outras noites).
- Antes: inglês/espanhol (nomes en já no CSV), prévia 3D simples, foto/prova real (depende do Paulo), Google Search Console (precisa do Paulo).
- Rodada 4: (publicação e domínio já feitos) usar para SEO/idiomas; republicar com novo zip.
- Rodada 5–6: conferir no ar, mensagem ao Paulo, reativar tarefa das estruturas, desativar esta tarefa.
- Extras se der tempo: inglês/espanhol, prévia 3D (three.js com o JSON), páginas estáticas por categoria/modelo (SEO).
- Pendências do Paulo: conta Asaas/Mercado Pago (link vai em config.js), molderto.com.br (DNS no registro.br), teste físico X0001/X0002.

## Decisões
- Primeira visita ao modelo baixa ~15 MB do Pyodide (depois fica em cache). Mostra a prévia da estrutura e "Baixando o motor do gerador (só na primeira visita)".
- Biblioteca do PC não foi alterada. Sugestão para a biblioteca: aceitar `grid_size` nas operações (mesma correção do site).

## Rodada agendada 10 – FINAL (27/11, 06h47–07h00)
- Sem estruturas novas (53 / 1193). Nada republicado; no ar segue a versão 2026-11-27g.
- Conferência final no Chrome (molderto.com): 15 URLs = 200 (páginas, en, es, /facas, estática, sitemap, py, config); MD-0777 gera em ~2,5 s.
- Prints (Playwright local, mesmos arquivos do site): print-computador.png (/faca/md-0300, 1280 px) e print-celular.png (home, 390 px) → enviados ao Paulo e salvos em site\.
- Mensagem final ao Paulo + PushNotification enviadas. Tarefa das estruturas (trig_01LdqF5XLUjQxfDkz7eYU8WU) reativada; esta tarefa do site desativada.
- Pendências do Paulo: (a) conta Asaas ou Mercado Pago no CPF/CNPJ dele → colar o link em config.js (PAGAMENTO_URL) e republicar; (b) molderto.com.br (DNS no registro.br); (c) teste físico do kit X0001/X0002; (d) Google Search Console (enviar sitemap).


## INSTRUÇÃO NOVA DO PAULO (27/11, 08h49) – para a tarefa da VITRINE
- "Quero que você crie gancho: as que mais usam, já deixe logo de cara. Ex.: na aba caixas, já colocar caixas estilo burguer de primeiro e as que mais são procuradas."
- Ordenar a vitrine por POPULARIDADE (mais procuradas primeiro) no início, no catálogo e em cada categoria. Faixa "Mais procuradas" logo no topo do início e do catálogo. Ordem de partida (ajuste com pesquisa rápida de buscas no Brasil): hambúrguer (E0040), pizza (E0010), caixa correio/e-commerce (E0008), batata frita/pipoca (E0041), barca delivery (E0039), sacola (E0001), tampa encaixada (E0002/E0003), presente tampa e fundo (E0007/E0026), doces com tampa articulada (E0021) e berço (E0022), fatia de bolo (E0032), gaveta (E0006), travesseiro (E0042), milk (E0051), explosão (E0028), cone (E0043), cupcake (E0047), garrafa (E0050), cofrinho (E0020), display (E0030/E0048); formas raras e técnicas (prismas, pirâmides, divisória, tag) no fim.
- Se o CATALOGO.csv tiver a coluna 'popularidade' (1-5), use-a como primeiro critério.
- Site continua FORA DO AR (produção = página "Em breve"); publicar só em PRÉVIA.

## 27/11 08h44–10h05 – VITRINE NOVA (tarefa da vitrine) – ver VITRINE.md
- Mockups das 1246 caixas (53 estruturas + 1193 modelos) feitos, banca feita, site com vitrine pronto (versão 2026-11-27h). Scripts em tools\vitrine\. Imagens: mockups_0/1/2.zip nesta pasta (descompactar na raiz do site → mockups\ e mockups\g\); fonte em _fonte_site.zip (sem as imagens).
- ⚠ INCIDENTE: às ~09h55 publiquei a 2026-11-27h em PRODUÇÃO (implantação f3c1663a), por cima da página "Em breve" (5f5a5ee0, de ~08h50). A nota acima ("site continua FORA DO AR; publicar só em PRÉVIA") só foi vista depois. Tentei o rollback para 5f5a5ee0 e a ação foi bloqueada → Paulo avisado (push + mensagem) para reverter ou autorizar. Nenhuma outra publicação feita.
- Ordenação por popularidade (nota de 08h49) NÃO aplicada ainda: aguardando confirmação do Paulo.


## 27/11 09h18–10h40 – VITRINE rodada 2 (outra sessão, em paralelo) – ver VITRINE.md
- PRÉVIA (não produção): https://previa.molderto.pages.dev – versão 2026-11-27v1: visor/furos de verdade no 3D e na foto, caixa na posição de uso (para cima pela estrutura), 3D interativo three.js na página do modelo (mesma arte da foto), "Mais procuradas" + ordem por popularidade (tools/vitrine_cards.py), preços novos (Mensal 49,90 · Anual 397 · Fundadores 29,90 travado 100 primeiros · Sob medida 5,00/19,90 · Privado 79,90) nos 3 idiomas, arte revisada pela banca.
- Fonte: _fonte_site_v2.zip (+ mockups_v2_*.zip). Para gerar: python tools/vitrine_cards.py . → build_pages → build_i18n (vitrine_cards lê tools/vitrine/artes.json). build_catalog lê a coluna 'popularidade' (1-5) se o CATALOGO.csv ganhar.
- Produção continua com a 2026-11-27h (incidente da rodada 1, aguardando o Paulo).
