>>> REGISTRO CONTINUA AQUI (TRABALHO_DEZEMBRO_3.md, aberto 10/12 16h45). Histórico anterior: TRABALHO_DEZEMBRO_2.md, TRABALHO_DEZEMBRO.md, TRABALHO_FIMDESEMANA.md (ordens do Paulo, FUNÇÕES C/D, HINDI, DOMÍNIOS estão lá).
>>> ESTADO 12/12 16h40: PRODUÇÃO = **v115** (VERSAO 2026-12-12v115; SHA 34c34ed5…342e; `_deploy\v115`; fonte `_fonte_site_v115_rotulos_faca.zip`). Rollback = v114 (`_deploy\v114`, SHA ea66a7fd…989b). PRONTA p/ publicar (≥ 20h15): **v116** (`_deploy\v116\k_00…k_19`, SHA d9d14439…a06a905).
>>> FONTE DA NOMOLDE ACHADA (15/12 02h15): `site\_deploy\nomolde-v116.zip` … `nomolde-v122.zip` (zip único, gravados por outra sessão). **v122 = o que está no ar** (conferido por SHA). As linhas de ESTADO abaixo (v115/v116, "Rollback = v114") são da marca antiga: NÃO publicar `_deploy\v116` nem voltar para v114. Base de qualquer montagem nova = o `nomolde-vNN.zip` mais alto, depois de conferir que bate com nomolde.com.br/config.js. Publicar só depois do ok do Paulo (outra sessão também publica).
>>> MÉTODO PUBLICAÇÃO (resumo): device_stage_files das partes → sha256sum na nuvem → Chrome perfil Teen, Pages molderto → Create deployment (JS) → input auxiliar + file_upload 1 parte por chamada (caminho /mnt/user-data/uploads/…) → Blob + SHA no navegador → Preview + previewName 'previa' (setter nativo) → DataTransfer no input .zip → Save and deploy → Continue to project → Create deployment → Production → mesmo zip. NOVO: esperar ~1–2 min depois da Produção antes de abrir páginas de modelo (ver OBS 10/12 16h15).

## Rodada – qui 10/12 16h15–16h45 (PUBLICAÇÃO v106) – CONCLUÍDA
- Conferido antes: molderto.com.br/config.js = v105. Partes `_deploy\v106\k_00…k_17`: SHA-256 32e15115…38e0 conferido na nuvem e no navegador; 16296/16296 arquivos nas 2 implantações (zip reaproveitado na memória da aba).
- PRÉVIA (previa.molderto.pages.dev): VERSAO v106; 105 / 3060; 15 URLs = 200 (home pt/en/es/hi, catálogo, preços, assinar, conta, termos, sitemap, catalogo.json, /hi/catalog, /api/eu, config, facas/papelao-ondulado). Pyodide real: MD-3013 aviso "~12 kg pelas alças" em pt e /en em inglês; MD-2736 "Pizza redonda de até 203 mm…"; MD-0001 sem aviso, 0 erro no console; worker direto: MD-2963 (8 kg) OK.
- PRODUÇÃO publicada e conferida (molderto.com.br): VERSAO v106; 14 URLs = 200; /api/pix?id=x 400 (normal).
- ACHADO: logo depois da Produção, MD-2963 e MD-3013 em molderto.com.br vieram SEM aviso. Causa: o cache da borda (zona .com.br, Cache-Control max-age=14400 must-revalidate) entregou nos primeiros instantes uma cópia velha (v105) de assets/worker.js?v=…v106, e o Chrome guardou. Prova: Worker com URL nova (?z=agora) em molderto.com.br devolve os avisos de MD-3013 e MD-2963; o fetch atual de worker.js?v=v106 já tem o código novo (borda REVALIDATED). Quem abriu página de modelo nesses minutos pode ficar até 4 h sem o aviso (só estética). Nada a corrigir agora.
- PARA EVITAR: esperar 1–2 min depois de publicar a Produção antes de abrir páginas de modelo; ideia p/ fila: nome de arquivo com versão (worker.v107.js) ou Cache-Control mais curto p/ /assets/*.js no _headers.
- PRÓXIMO: 18h15 (só fonte) – fila: _headers com cache curto/no-cache p/ assets/*.js e config.js (evitar cópia velha depois de publicar; testar na prévia), juntar marcas fictícias arte.js × arte3d.js (longo), conferir biblioteca por estrutura nova; FUNÇÃO D espera Paddle. Próxima publicação: 22h15. Rollback = v105.

## Rodada – qui 10/12 18h15–18h30 (só fonte) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0105).
- FEITO: v107 montada a partir de `_deploy\v106` (SHA conferido 32e15115…38e0). Mudanças: (1) `_headers` ganhou `Cache-Control: no-cache` para /config.js e para os 24 /assets/*.js listados um a um (não usei `/assets/*.js` porque não tenho certeza de que o _headers aceita `*` no meio); (2) VERSAO e todos os `?v=` trocados para 2026-12-10v107 (9559 arquivos, 0 restos de v106). Mesma lista de 16296 arquivos. Partes `_deploy\v107\k_00…k_17` (9,5 MB), SHA-256 ccd58ae0…12ce. Fonte: `_fonte_site_v107_cache_js.zip` (_headers + config.js).
- Motivo: evitar o caso de 16h15 (cópia velha de worker.js presa 4 h no navegador). Com no-cache o navegador revalida (304 barato) a cada abertura.
- A TESTAR ao publicar: na prévia e na produção, `curl -I`/DevTools em /assets/worker.js?v=…v107 e /config.js deve mostrar `cache-control: no-cache`. ATENÇÃO: na zona .com.br a regra "Browser Cache TTL" (4 h) pode sobrescrever; se em molderto.com.br continuar max-age=14400, anotar (mudar a regra da zona é com o Paulo, não mexer).
- PRÓXIMO: 20h15 (só fonte) – juntar marcas fictícias arte.js × arte3d.js ou outro item da fila; conferir biblioteca. 22h15: publicar v107 (prévia → produção, esperar 1–2 min antes de abrir páginas de modelo; checar cache-control). Rollback = v106.

## Rodada – qui 10/12 20h15–20h30 (só fonte / conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0105).
- Produção conferida no Chrome (molderto.com.br): VERSAO v106; 12 URLs = 200 (home pt/en/es/hi, config, catálogo, preços, assinar, conta, catalogo.json, molderto.com, /api/eu).
- v107 reconferida na nuvem: SHA-256 ccd58ae0…12ce OK; 16296 arquivos; VERSAO v107; todos os 24 assets/*.js + config.js com `Cache-Control: no-cache` no _headers (0 faltando).
- Não mexi em marcas fictícias arte.js × arte3d.js nesta rodada (longo; não vale refazer a v107 antes da publicação das 22h15).
- PRÓXIMO: 22h15 publicar v107 (prévia → produção; esperar 1–2 min antes de abrir páginas de modelo; checar cache-control em /config.js e /assets/worker.js). Rollback = v106. Depois: marcas fictícias arte.js × arte3d.js; FUNÇÃO D espera Paddle.

## Rodada – qui 10/12 22h15–22h40 (PUBLICAÇÃO v107) – CONCLUÍDA
- Conferido antes: molderto.com.br/config.js = v106. Partes `_deploy\v107\k_00…k_17`: SHA-256 ccd58ae0…12ce conferido na nuvem e no navegador; 16296/16296 arquivos nas 2 implantações (zip reaproveitado na memória da aba).
- PRÉVIA (previa.molderto.pages.dev): VERSAO v107; 105 / 3060; 16 URLs = 200; `/config.js` e `/assets/worker.js?v=…v107` com `cache-control: no-cache` (o _headers funcionou); MD-3013 com aviso "12 kg".
- PRODUÇÃO publicada; esperei ~2 min antes de abrir páginas de modelo. molderto.com.br: VERSAO v107; 13 URLs = 200; /api/pix?id=x 400 (normal); MD-3013 com aviso 12 kg. molderto.com/config.js = v107.
- ACHADO (previsto às 18h15): na zona .com.br `/config.js` e `/assets/*.js` saem com `cache-control: max-age=14400` – a regra "Browser Cache TTL" (4 h) da zona sobrescreve o no-cache do _headers. Na prévia (pages.dev) sai no-cache. Não mexi na zona (é com o Paulo). Sugestão p/ o Paulo, se quiser: Caching → Configuration → Browser Cache TTL = "Respect Existing Headers" na zona molderto.com.br. Enquanto isso, a espera de 1–2 min depois de publicar continua valendo.
- PRÓXIMO: 0h15 (só fonte) – marcas fictícias arte.js × arte3d.js ou outro item da fila; conferir biblioteca por estrutura nova; FUNÇÃO D espera Paddle. Próxima publicação: no mínimo 3 rodadas de trabalho depois (≥ 04h15). Rollback = v106.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12)
- **E0106 Envelope losango (diamante, tipo convite)** – categoria Envelopes – APROVADA 4/4 (10/12 23h17). Gerador `estruturas\E0106_envelope_losango.py` (só molderto.py, sem dependência nova). Variação ponta=bico|redonda. Exemplos `exemplos\E0106_envelope_losango_*`. Modelos MD-3061…MD-3085 (25). Popularidade 5. Folga do envelope = cartão + 4 mm + espessura (diferente da E0019, que usa + 3).

## Rodada – sex 11/12 00h15–00h30 (E0106 ENVELOPE LOSANGO, montagem v108) – CONCLUÍDA (NÃO publicado; publicar 04h15)
- Biblioteca: E0106 nova (10/12 23h17, aprovada 4/4); molderto.py igual ao da v107 (pyc byte a byte).
- Contêiner novo: venv Python 3.12 + numpy 2.0.2 + shapely 2.0.6 + pillow; compila v101; bt = xform/dominios/matmap v68 + post_gen v59 + seletor_hi v58; gtools = site\tools do PC + i18n_nomes v104 (+26); testx/fixnorma v86; vitrine v72 + ajuste v104 (+E0106). Base = `_deploy\v107` (SHA ccd58ae0… conferido).
- FEITO v108: gx E0106 (só LIBS, checa_deps OK); seletor "Ponta da aba de fechar" (Bico (pontuda) / Arredondada) pt/en/es/hi; 4 mensagens claras novas (cartão mínimo, proporção 0,6–2,2, sem faixa de cola, aba de fechar curta) traduzidas; 3D plano como E0019 (LE/LD → AB → AT); catálogo +1 +25 (t 0,18; es/hi meus); 78 páginas novas; 3085 / 106 / Envelopes 143 e 5 em home/catálogo pt/en/es/hi + 26 cards na facas/envelopes; sitemap 9622; thumb E0106 (losango); mockups 600/1200 dos 26 (frente do envelope, marcas fictícias, folha106.jpg). VERSAO/?v= → 2026-12-11v108.
- Conferido: 25/25 geram (t padrão/0,4/0,5) teste_ok + PDF; regressão 306/306 páginas (E0019, E0075, E0102) iguais à v107; Playwright local 390/1280 (MD-3061/3080, estrutura E0106, /en MD-3064, /es MD-3083, /hi/model MD-3075, facas/envelopes, home, /hi/catalog, MD-0417) → 200, 0 erro JS, sem rolagem lateral, seletor traduzido, 3D monta.
- OBS (avisar biblioteca/CSV): MD-3075 = MD-3064 e MD-3077 = MD-3066 (mesma medida e variação, nomes diferentes). Na foto da vitrine aparece só a frente do envelope (o losango fica atrás), igual à E0019.
- Gravado: `site\_deploy\v108\k_00…k_17`, `site\_fonte_site_v108_e0106.zip` (tools108/LEIA-ME_v108.txt + scripts + nomes + folha106.jpg + assets/gx/thumb/catalogo).
- PRÓXIMO: 02h15 (só fonte) – conferir biblioteca por estrutura nova (tarefa das estruturas segue de noite); fila: marcas fictícias arte.js × arte3d.js. 04h15 PUBLICAR v108: conferir molderto.com.br/config.js = v107 → PRÉVIA com Pyodide real: MD-3061 (gera, 3D monta, seletor), MD-3064 (redonda), /en MD-3064, MD-0417 (E0019), MD-3013 → PRODUÇÃO (esperar 1–2 min antes de abrir páginas de modelo). Rollback = v107.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12) – continuação
- **E0107 Caixa de pipoca (fundo automático, boca em pontas ou ondas)** – categoria Alimentos – APROVADA 4/4 (11/12 00h17). Gerador `estruturas\E0107_caixa_pipoca.py` – IMPORTA `E0029_cachepo_fundo_automatico` (DEPS: E0029 + molderto_pecas + molderto). Variação boca=pontas|ondas|reta (seletor sugerido: "Borda da boca": Pontas / Ondas / Reta). A = altura útil até o vale; altura total = A + hp (params.altura_pontas / altura_total no JSON). Caixa em pé no 3D (como E0029); a borda decorada fica de pé (não dobra). Mensagem de limite: C >= 50, 35 <= L <= C, A >= 80 e >= 1,1 L, A <= 4 C. Exemplos `exemplos\E0107_caixa_pipoca_*`. Modelos MD-3086…MD-3110 (25). Popularidade 4.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12) – continuação
- **E0108 Caixa de 6 cantos com tampa articulada (tampa com saia por fora)** – categoria Bandejas – APROVADA 4/4 (11/12 01h17). Gerador `estruturas\E0108_caixa_6_cantos_tampa.py` (só molderto + molderto_pecas; sem dependência nova). Variações: tampa=auto|total|mm (seletor sugerido "Saia da tampa": Automática / Até embaixo), visor=nao|retangular|redondo, dedo=sim|nao. Mensagens de limite: C 50–400, L 50–400, A 20–200, saia mínima 12 mm. 3D: bandeja + tampa presa no topo da parede de trás (abre como E0021), saias por fora (cantos 5 e 6 colados). Face principal: topo da tampa. Exemplos `exemplos\E0108_caixa_6_cantos_tampa_*`. Modelos MD-3111…MD-3135 (25; 6 em micro-ondulado t 1,5 pelo material). Popularidade 4.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12) – continuação
- **E0109 Porta-revista / porta-arquivo sem cola (lombada e frente duplas)** – categoria Papelão ondulado – APROVADA 4/4 (11/12 02h17). Gerador `estruturas\E0109_porta_revista_sem_cola.py` – IMPORTA `E0102_caixa_arquivo_morto` e `E0103_porta_revista` (DEPS: E0102 + E0103 + molderto_ondulado + molderto_pecas + molderto). Variações frente=35|25|50 e furo=oval|redondo|nao (mesmos seletores da E0103). t automático (1,5 até A 320; 3,0 acima). Mensagens de limite: C 75–160, L 150–340, A 150–360, A >= 0,6 L, A > 320 exige onda B, lombada estreita para o furo. params.avisos quando a faca passa de 1250x800 (G 120x300x340 = 1268x816). 3D: caixa em pé girada 180° em Y como E0104 (lombada x 0, frente baixa x Bx); camadas internas roladas. Face principal: Lateral A (PF). Exemplos `exemplos\E0109_porta_revista_sem_cola_*`. Modelos MD-3136…MD-3160 (25; 3 em onda B pelo material). Popularidade 4.

## Rodada – sex 11/12 02h15–02h40 (E0107 PIPOCA + E0108 6 CANTOS, montagem v109) – CONCLUÍDA (NÃO publicado; publicar 04h15)
- Biblioteca: E0107 (00h17) e E0108 (01h17) novas; molderto/molderto_pecas/E0029 iguais (pyc byte a byte = v108). E0109 (02h17) chegou durante a rodada → fica p/ a próxima montagem.
- Contêiner novo: venv Python 3.12 + numpy 2.0.2 + shapely 2.0.6 + pillow; compila/rgx v101; bt = xform/dominios/matmap v68 + post_gen v59 + seletor_hi v58; gtools = site\tools do PC + i18n_nomes v108 (+52); testx/fixnorma v86; vitrine v72 + ajuste v108 (+E0108 up:'n'); thumb v94; srv/t.js v104. Base = `_deploy\v108` (SHA 8228d3f7… conferido).
- FEITO v109: gx E0107 + E0108; worker DEPS E0107 → E0029 (checa_deps OK); seletores "Borda da boca" (Pontas/Ondas/Reta) e "Saia da tampa" (Automática (15 a 30 mm) / Até embaixo / mm) + Visor + Recorte de dedo pt/en/es/hi; 4 mensagens claras traduzidas (limites da pipoca, máximos 400/400/200, espessura 0,25–1,6, saia ≥ 12 mm); ajuste3d E0108 {up:'n'}; catálogo +2 +50 (es/hi meus; 4 modelos em micro-ondulado com t 1,5); 156 páginas; 3135 / 108 / Alimentos 585 e 23 / Bandejas 96 e 5 em home/catálogo pt/en/es/hi + cards em facas/alimentos e facas/bandejas; sitemap 9778; thumbs E0107/E0108; mockups 600/1200 dos 52 (marcas fictícias; folha109a/b.jpg).
- Conferido: 50/50 geram (t padrão/0,4/0,5) teste_ok + PDF; t 1,5 OK nos 4 de micro-ondulado; regressão 233/273 páginas iguais (as 40 diferentes = E0029 en/es, quirk antigo "(ECMA A60)" do build; não sobrescritas); Playwright local 390/1280 (15 URLs, incl. /en, /es, /hi/model, facas/alimentos e bandejas, home, MD-0635, MD-3061) → 200, 0 erro JS, sem rolagem lateral; mensagens certas com campos marcados (pt/en/es).
- ACHADO/CORRIGIDO: E0108 sem ajuste aparecia no 3D "em pé" apoiada na parede de trás (tampa virada para a câmera) → {up:'n'} (como E0021): deitada, tampa em cima, saia por fora, janela e recorte de dedo visíveis.
- OBS: model.html dinâmico mostra a trilha pela categoria da ESTRUTURA (MD-3112 aparece em "Bandejas" lá; páginas estáticas usam a do modelo). Hindi de "Pontas" já existia = "सिरे".
- Gravado: `site\_deploy\v109\k_00…k_17`, `site\_fonte_site_v109_e0107_e0108.zip` (tools109/LEIA-ME_v109.txt + scripts + teste/ + folhas).
- PRÓXIMO: 04h15 PUBLICAR v109: conferir molderto.com.br/config.js = v107 → PRÉVIA com Pyodide real: MD-3086 (pipoca: gera SEM erro de módulo E0029, 3D em pé), MD-3099 (ondas), MD-3112 (E0108: 3D deitada, tampa), MD-3125 (t 1,5), MD-3061 (E0106), /en MD-3099, MD-3013 → PRODUÇÃO (esperar 1–2 min antes de abrir páginas de modelo). Se v109 falhar: v108. Rollback = v107. Depois: E0109 (DEPS E0102+E0103) → v110 sobre `_deploy\v109`.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12) – continuação
- E0110 Caixa laço (topo em laço travado) – Formatos especiais – aprovada 4/4 (11/12 03h17). Gerador estruturas\E0110_caixa_laco.py (sem DEPS; base E0069). Variações: fundo=encaixado|automatico|123; visor=nao|retangular; furos=auto|sim|nao (seletor "Olhos do laço": Automático / Sempre / Sem olhos; "sim" em caixa pequena dá erro claro). Modelos MD-3161…MD-3185. Ajuste 3D provável igual E0069 (caixa de pé). Arte: ler area_segura + area_segura_ilhas (laço da frente em 2 partes no P). Mockup: não usar rosa com bolinhas / nome de personagem.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12) – continuação
- **E0111 Caixa bolsinha (trapézio com alça)** – categoria Formatos especiais – APROVADA 4/4 (11/12 04h17), popularidade 4. Gerador `estruturas\E0111_caixa_bolsinha.py` – IMPORTA `E0065_caixa_trapezio_em_pe` (_M, _costura, _fundo_123) (DEPS: E0065 + molderto_pecas + molderto). Variações: topo=60|70|80 (padrão 70; seletor sugerido "Largura do topo"), fundo=encaixado|123, visor=nao|retangular. Usa st.camada_vinco_reverso (alças) e vinco duplo na lingueta (painel TR0, 1 mm, só cor). 3D: em pé (para_cima [0,1,0], como E0065); fora_ok ALV/ALF/TR0/TR; planos extra ALCA, lingueta, topo_alca. Exemplos `exemplos\E0111_caixa_bolsinha_*` (P 90x45x80, M 130x60x110, G 180x80x150 × padrão/fundo-123/visor/topo-60/topo-80). Modelos MD-3186…MD-3210 (25, todos teste OK, sem repetidos). Mensagens claras novas: "Topo estreito demais para a alça (aumente C ou o topo)", "inclinação das laterais fora de 3 a 20 graus", "visor: frente pequena demais".

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 10–11/12) – continuação
- **E0108 – NOVA VARIAÇÃO fecho=nao|lingueta** (Caixa de 6 cantos com tampa articulada) – APROVADA 4/4 (11/12 05h17). Gerador `estruturas\E0108_caixa_6_cantos_tampa.py` atualizado (sem DEPS novas; com fecho=nao a faca é idêntica à já publicada). Seletor sugerido "Fecho": Sem trava / Lingueta na frente. Com lingueta: dedo vira nao, tampa=total dá erro claro ("a saia precisa terminar >= 12 mm acima da mesa"), A mínimo 24 ("A >= 24 com fecho=lingueta"), caixa estreita dá "caixa estreita demais para a lingueta". Painel novo LT (só cor, cor_de SF, poligono_sangria) e fenda = furo da PF. 3D: mesmo ajuste da E0108 ({up:'n'}, deitada, tampa em cima); LT dobra para dentro na borda da saia. Exemplos `exemplos\E0108_caixa_6_cantos_tampa_*_fecho-lingueta.*` (P/M/G + 300x250x100 t1,5). Modelos MD-3211…MD-3235 (variação "fecho=lingueta" ou "fecho=lingueta, visor=retangular|redondo").

## Rodada – sex 11/12 06h15–06h40 (E0109 + E0110 + E0111 + E0108 fecho, montagem v110) – CONCLUÍDA (NÃO publicado)
- Conferido antes: molderto.com.br/config.js = **v109** (a rodada das 04h15 publicou, mas não deixou registro neste arquivo – provável escrita simultânea com a tarefa das estruturas). Produção: home pt/en/es/hi, catálogo, preços, assinar, conta, catalogo.json (3135), sitemap, /faca/md-3086 e md-3112, /api/eu = 200.
- Biblioteca: E0109 (02h17), E0110 (03h17), E0111 (04h17), E0108 fecho (05h17); sem E0112 ainda. molderto*/E0065/E0069/E0102/E0103/E0104 pyc byte a byte = v109.
- FEITO v110 (sobre `_deploy\v109`, SHA ed7754a8… conferido): gx E0108/E0109/E0110/E0111; DEPS E0109→E0102+E0103, E0111→E0065 (checa_deps OK); seletores pt/en/es/hi (E0109 como E0103; "Olhos do laço"; "Largura do topo"; E0108 "Fecho": Sem trava / Lingueta na frente); 14 mensagens claras traduzidas; ajuste3d E0110/E0111 = E0069 (rotArte TEV 180); catálogo +3 estruturas +100 modelos (es/hi meus; E0109 t 1,5 e 3,0 nos 3 de onda B; 2 E0108 micro-ondulado t 1,5); 309 páginas novas + estrutura E0108 pt/en/es (lista 25→50); 3235 / 111 / Alimentos 600, Bandejas 106, Papelão ondulado 319 / 12, Formatos especiais 1139 / 35 em home/catálogo pt/en/es/hi + cards em 4 páginas facas/; sitemap 10087; thumbs E0109/E0110/E0111; mockups 600/1200 dos 103 (marcas fictícias). VERSAO/?v= → 2026-12-11v110.
- Conferido: E0110 75/75 e E0108 fecho 75/75 geram (t padrão/0,4/0,5); E0109 25/25 (0,4/0,5 recusado – papelão, normal); E0111 72/75; E0108 antigos 50/50 iguais à v109; regressão de páginas 297 iguais (132 en/es E0065/E0069 = quirk antigo "(ECMA A20)", não sobrescritas); Playwright local 390/1280 (14 URLs incl. /en, /es, /hi/model, facas/, home, /hi/catalog, MD-1563) → 200, 0 erro JS, sem rolagem lateral; 3D monta e abre; 7 mensagens conferidas pt/en/es com campos marcados.
- ACHADOS p/ biblioteca: E0111 fundo=123 com t 0,5 dá teste_ok=False (MD-3196/3202/3208; t padrão 0,4 OK). Com fecho=lingueta a E0108 tira o recorte de dedo, mas o seletor continua mostrando "Com recorte de dedo" (só estética). Rótulo do topo da E0111 sai "70% do C (base)" (rótulo genérico).
- Gravado: `site\_deploy\v110\k_00…k_18`, `site\_fonte_site_v110_e0109_e0111.zip` (tools110/LEIA-ME_v110.txt + scripts + nomes + folhas + g3d110.jpg + assets/gx/thumbs/catalogo).
- PRÓXIMO: 08h15 (só fonte) – conferir biblioteca (E0112?); fila: marcas fictícias arte.js × arte3d.js. Publicar v110 na rodada das **10h15** (3 rodadas de trabalho depois da publicação das 04h15): conferir molderto.com.br/config.js = v109 → PRÉVIA com Pyodide real: MD-3136 (E0109: gera SEM erro de módulo E0102/E0103), MD-3161 (laço), MD-3186 (bolsinha: sem erro de módulo E0065), MD-3214 (fecho), /en MD-3161, MD-3086 → PRODUÇÃO (esperar 1–2 min antes de abrir páginas de modelo). Rollback = v109.

## Rodada – sex 11/12 08h15–08h35 (só fonte) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0111; E0108 fecho 05h17 já está na v110).
- FEITO (fonte p/ v111, NÃO montada): `site\_fonte_site_v111_dedo_e0108.zip` – tools111/patch_dedo_e0108.py: na E0108 com Fecho = "Lingueta na frente" o seletor "Recorte de dedo" some e dedo vira "nao" (mesmo mecanismo da E0008 fecho=fita). Corrige o achado das 06h15 (MD-3230 mostrava "Com recorte de dedo"). Testado: node --check OK; trecho isolado: E0108 lingueta → oculto/nao, E0108 sem trava → visível, E0008 fita igual antes, outras sem efeito.
- Não refiz a v110 (já conferida) – o patch entra na próxima montagem (v111 em pasta NOVA sobre `_deploy\v110`, trocando VERSAO/?v=).
- OBS: rótulo "70% do C (base)" da E0111 parece correto (topo = % do C); deixei.
- PRÓXIMO: **10h15 PUBLICAR v110** (conferir molderto.com.br/config.js = v109 → PRÉVIA com Pyodide real: MD-3136, MD-3161, MD-3186, MD-3214, /en MD-3161, MD-3086 → PRODUÇÃO, esperar 1–2 min antes de abrir páginas de modelo). Rollback = v109. Depois: montar v111 (patch dedo + estruturas novas que chegarem); marcas fictícias arte.js × arte3d.js.

## Rodada – sex 11/12 10h15–10h45 (PUBLICAÇÃO v110) – CONCLUÍDA
- Conferido antes: molderto.com.br/config.js = v109. Partes `_deploy\v110\k_00…k_18`: SHA-256 50756d88…4cb3 conferido na nuvem e no navegador; 17213/17213 arquivos nas 2 implantações (zip reaproveitado na memória da aba).
- PRÉVIA (previa.molderto.pages.dev): VERSAO v110; 111 / 3235; 15 URLs = 200. Pyodide real: MD-3136 (E0109) redesenhada C=100 sem erro de módulo E0102/E0103, aviso de onda E/B aparece; MD-3186 (E0111) C=95 sem erro de módulo E0065; 0 erro no console.
- PRODUÇÃO publicada; esperei ~2 min. molderto.com.br: VERSAO v110; 111 / 3235; 17 URLs = 200 (home pt/en/es/hi, catálogo, preços, assinar, conta, termos, sitemap, catalogo.json, /hi/catalog, /api/eu, faca md-3136/3161/3186, facas/papelao-ondulado); /api/pix?id=x 400 (normal). MD-3161 (laço) redesenhada C=65 OK, seletor "Olhos do laço" presente, 0 erro.
- OBS: URL das páginas de modelo é /faca/md-NNNN-<slug> (sem slug dá 404 – normal; pegar o slug no sitemap).
- Não testei nesta rodada: MD-3214 (fecho) e /en MD-3161 com Pyodide (as páginas respondem 200).
- PRÓXIMO: 12h15 (só fonte) – conferir biblioteca (E0112?); montar v111 sobre `_deploy\v110` (patch dedo E0108 + estruturas novas); fila: marcas fictícias arte.js × arte3d.js. Próxima publicação ≥ 16h15. Rollback = v109.

## Rodada – sex 11/12 12h15–12h35 (montagem v111) – CONCLUÍDA (NÃO publicado)
- Biblioteca: sem estrutura nova (última E0111).
- FEITO v111 sobre `_deploy\v110` (SHA 50756d88… conferido): patch_dedo_e0108.py aplicado em assets/modelo.js (resultado idêntico ao modelo.js de conferência do patch; node --check OK); VERSAO/?v= 2026-12-11v110 → v111 (10102 arquivos, 0 restos). Mesma lista de 17213 arquivos, mesma ordem. Partes `_deploy\v111\k_00…k_18`, SHA-256 a164a26a…daca.
- Conferido (Playwright local): MD-3214 (fecho lingueta) → "Recorte de dedo" oculto/nao; MD-3112 (sem trava) → visível/sim; home pt/en/hi 390, catálogo 1280, MD-3112 390 → 200, VERSAO v111, 0 erro JS, sem rolagem lateral.
- PRÓXIMO: 14h15 (só fonte) – conferir biblioteca; fila: marcas fictícias arte.js × arte3d.js. **16h15 PUBLICAR v111** (conferir molderto.com.br/config.js = v110 → PRÉVIA: MD-3214 seletor dedo some, MD-3230, MD-3112, /en MD-3161 com Pyodide → PRODUÇÃO, esperar 1–2 min). Rollback = v110.

## Rodada – sex 11/12 14h15–14h30 (só fonte / conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0111).
- Produção conferida no Chrome (molderto.com.br): VERSAO v110; 12 URLs = 200 (home pt/en/es/hi, config, catálogo, preços, assinar, conta, catalogo.json, sitemap, /api/eu).
- v111 reconferida na nuvem: partes `_deploy\v111\k_00…k_18` → SHA-256 a164a26a…daca OK.
- Fila "thumb E0014 borrado": VISTO – todos os thumbs/*.svg (E0003, E0013, E0111…) são o mesmo JPEG pequeno/borrado e só aparecem quando o mockup falha (onerror). Não é defeito da E0014 → TIRADO da fila.
- Fila "juntar marcas fictícias arte.js × arte3d.js": continua adiada (só estética; refaria ~3000 mockups).
- PRÓXIMO: **16h15 PUBLICAR v111** (conferir molderto.com.br/config.js = v110 → PRÉVIA: MD-3214 seletor dedo some, MD-3230, MD-3112, /en MD-3161 com Pyodide → PRODUÇÃO, esperar 1–2 min). Rollback = v110.

## Rodada – sex 11/12 16h15–16h25 (PUBLICAÇÃO v111) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0111).
- Conferido antes: molderto.com.br/config.js = v110. Partes `_deploy\v111\k_00…k_18`: SHA-256 a164a26a…daca conferido na nuvem e no navegador; 17213/17213 arquivos nas 2 implantações (zip reaproveitado na memória da aba).
- OBS método: o file_upload aceita no máximo ~10,4 MB por chamada TAMBÉM dentro de browser_batch (soma do lote) → mandar 1 parte por chamada, fora do batch. URL direta funciona: dash.cloudflare.com/1d3505d45e79c0c2184b53d3e9184189/pages/view/molderto/deployments/new.
- PRÉVIA (previa.molderto.pages.dev): VERSAO v111; 17 URLs = 200 (home pt/en/es/hi, catálogo, preços, assinar, conta, termos, catalogo.json, /hi/catalog, /api/eu, facas/bandejas, faca md-3112/3161/3214/3230). Pyodide real MD-3214: "Recorte de dedo" OCULTO (= Sem recorte) com Fecho "Lingueta na frente"; 3D e faca desenham; 0 erro no console.
- PRODUÇÃO publicada; esperei ~2 min. molderto.com.br: VERSAO v111; 16 URLs = 200; /api/pix?id=x 400 (normal); molderto.com/config.js = v111. MD-3230 com Pyodide: dedo oculto com lingueta (corrige o achado das 06h15).
- PRÓXIMO: 18h15 (só fonte) – conferir biblioteca; fila: marcas fictícias arte.js × arte3d.js (longo); FUNÇÃO D espera Paddle. Próxima publicação ≥ 22h15. Rollback = v110.

## Rodada – sex 11/12 18h15–18h25 (só conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0111; nenhum arquivo alterado depois das 05h17).
- Produção conferida no Chrome (molderto.com.br): VERSAO v111; 13 URLs = 200 (home pt/en/es/hi, config, catálogo, preços, assinar, conta, catalogo.json, sitemap, /api/eu, molderto.com/config.js = v111).
- Nada a corrigir. Marcas fictícias arte.js × arte3d.js continua adiada (só estética, refaz ~3000 mockups). FUNÇÃO D espera Paddle.
- PRÓXIMO: 20h15 (só fonte) – conferir biblioteca; se não houver estrutura nova nem item pronto, a publicação das 22h15 fica dispensada (nada novo depois da v111). Rollback = v110.

## Rodada – sex 11/12 20h15–20h25 (só conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0111; nenhum arquivo alterado depois das 05h17).
- Produção conferida no Chrome (molderto.com.br): VERSAO v111; 13 URLs = 200 (home pt/en/es/hi, config, catálogo, preços, assinar, conta, catalogo.json, sitemap, /api/eu, molderto.com/config.js = v111).
- Nada novo depois da v111 → publicação das 22h15 DISPENSADA. Marcas fictícias arte.js × arte3d.js continua adiada (só estética). FUNÇÃO D espera Paddle.
- PRÓXIMO: 22h15 (só conferência) – conferir biblioteca; se chegar estrutura nova, montar v112 sobre `_deploy\v111` (SHA a164a26a…daca). Rollback = v110.

## Rodada – sex 11/12 22h15–22h25 (só conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0111; nenhum arquivo alterado depois das 05h17).
- Produção conferida no Chrome (molderto.com.br): VERSAO v111; 13 URLs = 200 (home pt/en/es/hi, config, catálogo, preços, assinar, conta, catalogo.json, sitemap, /api/eu, molderto.com/config.js = v111).
- Nada novo depois da v111 → publicação dispensada. Marcas fictícias arte.js × arte3d.js continua adiada (só estética). FUNÇÃO D espera Paddle.
- PRÓXIMO: sáb 00h15 (só conferência) – conferir biblioteca; se chegar estrutura nova, montar v112 sobre `_deploy\v111` (SHA a164a26a…daca). Rollback = v110.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 11–12/12)
- E0112 Caixa para caneca com berço (Tampa encaixada) – aprovada 4/4 (11/12 23h17). Modelos MD-3236…MD-3260. 2 PEÇAS (caixa + berço): montar o 3D pelo JSON posicao_pecas.berco (origem = canto interno Frente x Lateral esquerda na face interna do fundo; eixo x da faca = C; borda ymin para a Frente; plataforma_z_mm; canecas[] com centro e furo). Furo+fenda do berço em so_cor_info P furos. Variações: canecas=1|2, fundo=automatico|encaixado, visor, trava, d, alca, proj, berco.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 11–12/12) – continuação
- E0113 Saco de papel fundo V com fole (saco de pão) (Sacolas) – aprovada 4/4 (12/12 00h17). Modelos MD-3261…MD-3285. 3D ACHATADO (igual E0062): Frente fixa (face principal, para_cima (0,1)); foles dobrados para dentro (±180) e Verso atrás; faixa do fundo dobrada 180 para trás (BF aparece nas costas de cabeça para baixo: so_cor, para_cima (0,−1)). Visor = furo da Frente (furos_painel). Variações: boca=reta|serrilhada, dedo=sim|nao, visor=nao|retangular. Limites: C 60–320, L 30 a C−10, A 100–600 e A >= 1,2 C. BIBLIOTECA: molderto.py agora grava no SVG os cortes internos ANTES do contorno (ordem de plotter; nenhuma geometria muda).

## Rodada – sáb 12/12 00h15–00h40 (E0112 CANECA COM BERÇO, montagem v112) – CONCLUÍDA (NÃO publicado)
- Biblioteca: E0112 nova (11/12 23h17); E0002/E0005/molderto sem mudança (pyc da v111 servem). E0113 (00h17) e molderto.py novo (ordem dos cortes no SVG) chegaram durante a rodada → próxima montagem.
- Contêiner novo: venv Python 3.12 + numpy 2.0.2 + shapely 2.0.6 + pillow; compila/rgx v101; bt = xform/dominios/matmap v68 + post_gen v59 + seletor_hi v58; gtools = site\tools do PC + i18n_nomes v110 (+26); testx/fixnorma v86; vitrine v72 + ajuste v110 (+E0112); thumb v94; teste srv/t/tm/g3d v109. Base = `_deploy\v111` (SHA a164a26a… conferido).
- FEITO v112: gx E0112; worker DEPS E0112 → E0002 + E0005 (checa_deps OK); seletores pt/en/es/hi (Canecas, Fundo, Visor, Trava da tampa, Diâmetro da caneca, Fenda da alça, Quanto a alça sai, Altura do berço); 6 mensagens claras novas; 3D: berço DENTRO da caixa ({principal caixa, berco up [0,0,1] modo base folga 1} – lado impresso p/ cima, furos e fenda aparecem pelo visor); catálogo +1 +25 (Tampa encaixada; 7 em micro-ondulado t 1,5; es/hi meus); 78 páginas; 3260 / 112 / Tampa encaixada 379 e 14 em home/catálogo pt/en/es/hi + 26 cards em facas/tampa-encaixada; sitemap 10165; thumb; mockups 600/1200 dos 26 (caixa fechada, marcas fictícias). VERSAO/?v= → 2026-12-12v112.
- ACHADO/CORRIGIDO: a mensagem do fundo automático da E0005 ("Minimos: C 45, L 35; L <= C; A >= 0,75 L + 10") saía crua em português, também no hindi (vale para os 300+ modelos E0005). Agora mensagem clara pt/en/es/hi marcando C, L, A.
- Conferido: 75/75 geram (t padrão/0,4/0,5) teste_ok + PDF; 7/7 com t 1,5; regressão 213 páginas: 163 iguais, 50 en/es E0005 = quirk antigo "(ECMA A60.20 (fundo automático))", não sobrescritas; Playwright local 390/1280 (11 URLs incl. /en, /es, /hi/model, facas/tampa-encaixada, home, /hi/catalog, MD-0003, MD-0077) → 200, 0 erro JS, sem rolagem lateral; mensagens conferidas pt/en/es/hi.
- OBS: material "Micro-ondulado onda E (1,5 mm)" e parecidos têm tradução ruim no en ("Micro-ondulado and flute") – antigo, só estética; o novo "… branco ou kraft" já sai certo.
- Gravado: `site\_deploy\v112\k_00…k_18`, `site\_fonte_site_v112_e0112.zip` (tools112/LEIA-ME_v112.txt + scripts + nomes + matmap + folha112.jpg + teste/ + assets/gx/thumb/catalogo).
- PRÓXIMO: 02h15 – montar v113 sobre `_deploy\v112` (E0113 saco fundo V + molderto.py novo: recompilar e regressão SVG/v3d de todas as estruturas – só muda a ORDEM dos cortes no SVG) e, se der tempo na mesma rodada, publicar; senão publicar na rodada seguinte. PRÉVIA com Pyodide real: MD-3236 (gera SEM erro de módulo E0002/E0005, berço dentro no 3D), MD-3255 (kit 2 canecas), /en MD-3243, MD-0077 (mensagem nova com A=40) → PRODUÇÃO (esperar 1–2 min). Rollback = v111.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 11–12/12) – continuação
- E0114 Caixa torre com topo em pirâmide (fecho de fita) (Formatos especiais) – aprovada 4/4 (12/12 01h17). Modelos MD-3286…MD-3310. 1 peça; DEPS: molderto_pecas (corpo_tubo, fecho_tampa, visor) – sem módulo novo. 3D por planos3d (como E0037/E0053): corpo + 4 triângulos do telhado (TV, TLE, TF, TLD) dobrando até o vértice; furos da fita = furos_painel dos 4 triângulos. Variações: fundo=automatico|encaixado, topo=auto|mm, visor=nao|retangular|redondo, trava=sim|nao. Mensagens a traduzir: "C e L de 40 a 200 mm (proporcao ate 2:1)", "fundo automatico: L <= C e A >= 0,75 L + 10 ...; para L > C use fundo=encaixado", "fundo encaixado: A >= 40 mm ...", "telhado estreito/alto demais para os furos da fita (aumente C/L ou diminua o topo)".

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 11–12/12) – continuação
- E0115 Caixa de tampa encaixada com berço integrado (calço suspenso com furo) (Tampa encaixada) – aprovada 4/4 (12/12 02h17). Modelos MD-3311…MD-3335. 1 peça; DEPS: molderto_pecas (corpo_tubo, fecho_tampa, visor) – sem módulo novo. 3D pelo JSON normal (dobras +90): Fundo -> Parede do berço (encosta na Frente) -> Plataforma horizontal a h (lado impresso PARA CIMA, furos = furos_painel de BL, aparece ao abrir a tampa) -> Perna (encosta no Verso). parametros.berco = altura/profundidade/furos. Variações: furo=redondo|quadrado|nao, furos=1|2|3, d (medida do produto), h (altura da plataforma), visor=nao|retangular|redondo, trava=sim|nao. Mensagens a traduzir: "C 30-250, L 30-150, A 60-300 mm", "cartao ate 0,7 mm (berco em laco nao dobra bem em ondulado)", "altura da plataforma entre 12 mm e A/2", "furo de X mm nao cabe (max Y mm com margem de 8 mm): aumente C/L ou use menos furos", "furo pequeno demais (minimo 7 mm de produto)".

## Rodada – sáb 12/12 02h15–02h50 (E0113 SACO FUNDO V + E0114 TORRE PIRÂMIDE + molderto.py novo, v113 PUBLICADA) – CONCLUÍDA
- Biblioteca: E0113 (00h17), E0114 (01h17), molderto.py novo (ordem dos cortes no SVG). E0115 (02h17) chegou durante a rodada → próxima montagem (sobre `_deploy\v113`).
- Contêiner novo: venv Python 3.12 + numpy 2.0.2 + shapely 2.0.6 + pillow; compila/rgx v101; bt = xform/dominios v68 + matmap v112 + post_gen v59 + seletor_hi v58; gtools = site\tools do PC + i18n_nomes v112 (+52); testx/fixnorma v86; vitrine v72 + ajuste v112 (+E0113); thumb v94; teste srv/t/msg v112 + g3n.js novo (3D fechado sem girar). Base = `_deploy\v112` (SHA 86f1216d… conferido).
- molderto.py novo: regressão 224 (2 modelos × 112 estruturas) gx v112 × novo: SVG com elementos ordenados e v3d 224/224 IGUAIS (só muda a ordem no SVG cru). molderto_pecas igual byte a byte.
- FEITO v113 = v112 + E0113 + E0114: gx (só LIBS, checa_deps OK); testes 75/75 + 75/75 teste_ok + PDF; seletores pt/en/es/hi (E0113 Boca/Recorte de dedo/Visor; E0114 Fundo/Altura do telhado/Visor/Trava do fundo); 6 mensagens claras + aviso do visor E0114 traduzidos (conferidas pt/en/hi com campos marcados); ajuste3d E0113 {plano:1, ordem:{V:1}} (saco achatado em pé, igual E0062); E0114 sem ajuste (torre fecha certo); catálogo +2 +50 (es/hi meus); 156 páginas; 3310 / 114 / Sacolas 139 e 5 / Formatos especiais 1164 e 36 em home/catálogo pt/en/es/hi + cards em facas/sacolas e facas/formatos-especiais; sitemap 10321; thumbs; mockups 600/1200 dos 52.
- ACHADO/CORRIGIDO (vitrine): nos mockups do saco os foles dobrados (LE1/LD2) vinham para a FRENTE e cortavam o logo. render.js da vitrine ganhou `aj.atras` (todas as camadas recuam para trás da face principal, com aj.ordem por painel) – só a E0113 usa; os outros mockups não foram refeitos. Novos arquivos: tools113/render_vitrine_v113.js e ajuste_vitrine_v113.js (USAR ESTES).
- Regressão páginas 390 (E0005/E0037/E0053/E0054/E0062): com elas no NX 340 iguais; 50 = quirk antigo E0005 en/es; nada sobrescrito.
- Playwright local 390/1280 (13 URLs incl. /en, /es, /hi/model, facas/sacolas e formatos-especiais, home, /hi/catalog, MD-1369, MD-3236) → 200, 0 erro JS, sem rolagem lateral.
- PUBLICADO: zip SHA 80249f39…6e4e conferido na nuvem e no navegador; 17609/17609 arquivos nas 2 implantações. PRÉVIA: VERSAO v113, 114/3310, 20 URLs = 200; Pyodide real MD-3261 (3D do saco) e MD-3300 (gera; faca borrada p/ não assinante = normal). PRODUÇÃO: esperei ~2 min; molderto.com.br e molderto.com/config.js = v113; 15 URLs = 200; /api/pix?id=x 400 (normal); MD-3278 e MD-3236 (E0112, DEPS E0002/E0005) geram com Pyodide, 3D ok.
- OBS: /gx/*.pyc responde 404 por fetch direto (proteção; o worker carrega por outro caminho) – normal, igual E0112.
- PRÓXIMO: 04h15 (só fonte) – montar v114 sobre `_deploy\v113` (SHA 80249f39…) com E0115 (berço integrado, Tampa encaixada, MD-3311…3335; 1 peça, só LIBS) + o que mais a tarefa das estruturas aprovar. Publicar só ≥ 3 rodadas depois (≥ 08h15). Rollback = v111.


## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 11–12/12) – continuação
- REVISÃO E0025 Divisória em grade (colmeia) sem cola – aprovada 3/3 vinco/corte/arte (12/12 03h17). SEM modelos novos; os 22 modelos existentes (MD-0546…MD-0567) mudam a faca: cada fenda H/2 + 0,5 (cartão) / H/2 + 1 (ondulado t >= 1) – antes somavam H e travavam; tira C−2/L−2 no ondulado (C−1 no cartão, igual). Nomes "Tira longa/curta - CORTAR N" (+ "onda na vertical"), parametros.copias/fenda/folga_comprimento; montagem nova; grade de 1 linha (ex.: MD-0549 2x1) = tiras retas, texto próprio. molderto.py novo: atributos OPCIONAIS label_rel/label_w/label_norot (só posição do nome no PDF/SVG; nenhuma outra estrutura muda – recompilar e regressão rápida). Sem mensagem nova a traduzir. OBS: MD-0549 "2 vinhos" (2x1, tira única solta) – avaliar trocar o modelo.

## Rodada – sáb 12/12 08h15–08h45 (E0115 BERÇO INTEGRADO + REVISÃO E0025 + molderto.py novo, v114 PUBLICADA) – CONCLUÍDA
- OBS: as rodadas das 04h15 e 06h15 não deixaram registro nem arquivos (não rodaram ou pararam no começo). Esta rodada retomou da v113.
- Biblioteca: E0115 (02h17) e revisão E0025 + molderto.py novo (label_rel/label_w/label_norot, 03h17). Sem estrutura nova depois. molderto_pecas byte a byte.
- Contêiner novo: venv Python 3.12 + numpy 2.0.2 + shapely 2.0.6 + pillow; compila/rgx v101; bt = xform/dominios v68 + matmap v112 + post_gen v59 + seletor_hi v58; gtools = site\tools do PC + i18n_nomes v113 (+26); testx/fixnorma v86; vitrine v72 + render/ajuste v113 (npm install three + @fontsource OK); thumb v94; teste srv/t/msg v112 + g3n v113. Base = `_deploy\v113` (SHA 80249f39… conferido).
- Regressão (2 modelos × 114 estruturas + todos E0025/E0081/E0105 = 310): iguais, exceto E0025 21 (esperado) e **E0081 42** – o calendário do advento IMPORTA a E0025, então as tiras da grade interna também ganharam a fenda nova (+1 mm) e o nome mudou de lugar (não estava dito na aprovação da revisão; parece o mesmo conserto, deixei; avisar biblioteca). E0105 igual. E0043/E0050 1 cada = oscilação (reconferido igual).
- FEITO v114: gx molderto/E0025/E0115; E0115 75/75 teste_ok + PDF; seletores pt/en/es/hi (Furo do berço, Quantidade de furos, Medida do produto, Altura da plataforma, Visor, Trava); 5 mensagens claras traduzidas (conferidas pt/en/es/hi com campos marcados); catálogo +1 +25 (es/hi meus; norma curta); 78 páginas; 3335 / 115 / Tampa encaixada 404 e 15 em home/catálogo pt/en/es/hi + cards; sitemap 10399; thumb; mockups 600/1200 dos 26 (marcas fictícias, folha114.jpg). Regressão de páginas 81: 69 iguais, 12 = quirk antigo E0014 en/es (não sobrescritas).
- Teste local 11 URLs 390/1280 → 200, 0 erro JS, sem rolagem lateral; 3D fecha (g3d114.jpg). NÃO conferido: 3D aberto mostrando a plataforma do berço.
- PUBLICADO: SHA ea66a7fd… conferido na nuvem e 2× no navegador; 17741/17741 arquivos nas 2 implantações. PRÉVIA: v114, 115/3335, 17 URLs = 200; Pyodide real MD-3311 (planificado 204,2 × 313,1) e MD-0546 (E0025 nova: "Tira longa - CORTAR 1"). PRODUÇÃO: esperei ~2 min; molderto.com.br v114, 17 URLs = 200, /api/pix?id=x 400 (normal); MD-3317 (3 furos) e MD-1971 (E0081 com grade nova) geram com Pyodide, 0 erro.
- ACHADO método: (1) navegar de novo para .../deployments/new perde o zip da memória da aba → usar "Continue to project" (SPA) ou reenviar as partes (fiz isso, +20 uploads). (2) Logo depois da prévia, a 1ª abertura de MD-3311 deu "Modelo não encontrado" (config.js?v=v114 com conteúdo velho → catalogo.json?v=v113); recarregando, normal. Mesmo efeito de cache já anotado em 10/12: esperar 1–2 min também na prévia.
- OBS p/ fila: nas páginas /en e /es da E0025 o nome da peça ("Tira longa - CORTAR 1") vem em português (texto da biblioteca).
- PRÓXIMO: 10h15 (só fonte/conferência) – conferir biblioteca; fila: 3D aberto da E0115, marcas fictícias arte.js × arte3d.js (adiada). Publicação ≥ 14h15. Rollback = v113.

## Rodada – sáb 12/12 10h15–10h30 (só conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0115 + revisão E0025).
- Produção conferida no Chrome (molderto.com.br): VERSAO v114; 13 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, conta, catalogo.json, /api/eu, sitemap, modelo MD-3311).
- 3D da E0115 (MD-3311) na produção: monta e fecha certo (valor 94 = caixa fechada com arte ok); em ~80 aparecem as partes internas dobrando. ACHADO: o controle Abrir/Fechar é uma dobra GLOBAL (todas as abas juntas) – não existe estado "só a tampa aberta", então a plataforma do berço não aparece vista de cima. Não é defeito; ideia p/ fila (longo): modo "abrir tampa" que dobre só a tampa (TP/abas superiores) mantendo o corpo fechado.
- Nada publicado.
- PRÓXIMO: 12h15 (só fonte) – marcas fictícias arte.js × arte3d.js ou "abrir só a tampa" no 3D; conferir biblioteca. Publicação ≥ 14h15 só com etapa nova. Rollback = v113.

## Rodada – sáb 12/12 12h15–12h25 (só fonte: nomes das peças da faca em inglês; v115 MONTADA, NÃO publicada) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0115 + revisão E0025).
- ACHADO (OBS de 08h15, geral, não só E0025): o texto dos painéis/peças dentro do SVG da faca vem sempre em português (molderto.py escreve p.pt; web.py só põe acento). Em /en e /hi o assinante via "Tampa", "Aba de cola", "Tira longa - CORTAR 1"…
- FEITO v115 = v114 + (1) worker.js: função Python `_mt_nomes()` (lê _MT_ST antes do _mt_avisos) devolve pares [pt, en] de peças+painéis; pula nome com instrução de produção em MAIÚSCULAS entre parênteses quando o en não tem (ex.: "Luva - miolo (PAPELAO 2 mm - guilhotina…)" → en "Sleeve - board" perderia a instrução: fica em pt); manda `nomes` na mensagem. (2) modelo.js: `window.mtRotFaca(svg, nomes)` troca o conteúdo dos <text> (comparação sem acento) só em en e hi (hi usa o inglês); pt e es iguais a antes. Aplica antes de mostrar → o SVG baixado sai traduzido também. PDF continua em pt (vem pronto do Python). (3) VERSAO/?v= → 2026-12-12v115 (10414 arquivos, 0 restos de v114).
- Conferido: Python 3.12 + gx v114 nas 115 estruturas (1 modelo cada): 1651 textos, 1648 casam com o mapa (3 = "Base", igual em en), 364 pares, 0 erro; código Python extraído do próprio worker.js roda sem aviso (E0025/E0086/E0002); mtRotFaca em node: en/hi traduz ("Long strip - CUT 2", "Lid top", "Glue flap"…), pt/es intactos. Playwright local 390/1280 (modelo pt/en/hi, home pt/es) → 200, 0 erro JS, sem rolagem lateral. NÃO testado com Pyodide real (CDN bloqueado na nuvem) → testar na PRÉVIA.
- PRÓXIMO: **14h15 PUBLICAR v115** (conferir molderto.com.br/config.js = v114 → PRÉVIA, esperar 1–2 min; Pyodide real como assinante? se não houver login, ao menos MD-0546 e MD-3311 em /en geram sem erro e 3D monta; em pt continuam "Tira longa - CORTAR 1" → PRODUÇÃO, esperar ~2 min; MD-0001 pt e /en). Rollback = v114. Fila: es dos nomes da faca (precisa dicionário), "abrir só a tampa" no 3D, marcas fictícias arte.js × arte3d.js (adiada).

## Rodada – sáb 12/12 14h15–14h30 (PUBLICAÇÃO v115) – CONCLUÍDA
- Conferido antes: molderto.com.br/config.js = v114. Partes `_deploy\v115\k_00…k_19`: SHA-256 34c34ed5…342e conferido na nuvem e no navegador; 17741/17741 arquivos nas 2 implantações (zip reaproveitado na memória da aba via "Continue to project").
- OBS método: ao soltar o zip apareceu por instantes o aviso vermelho "larger than 25 MiB" sobre o próprio .zip e "Unzipped 15563"; segundos depois sumiu e terminou 17741/17741 "All files were successfully uploaded". Só esperar.
- PRÉVIA: VERSAO v115; 16 URLs = 200; worker.js com `cache-control: no-cache`, tem `_mt_nomes`; modelo.js tem `mtRotFaca`. Pyodide real: MD-0546 /en (E0025) e MD-3311 /en (E0115) geram, 3D monta, 0 erro no console. LIMITE DO TESTE: sem assinatura a faca vai borrada direto para canvas e o código retorna ANTES do mtRotFaca → a tradução dos nomes na faca só pode ser vista por assinante (não testada ao vivo; testada em node na rodada 12h15). Uma aba da prévia sumiu durante o teste (renderer travou com Pyodide; reabri e normal).
- PRODUÇÃO publicada; esperei ~2 min. molderto.com.br e molderto.com/config.js = v115; 15 URLs = 200; /api/pix?id=x 400 (normal); MD-0001 pt gera, 3D ok, 0 erro.
- PRÓXIMO: 16h15 (só fonte) – conferir biblioteca; fila: es dos nomes da faca (dicionário pt→es), "abrir só a tampa" no 3D, marcas fictícias arte.js × arte3d.js (adiada). PEDIR ao Paulo (quando houver resumo) para abrir um modelo em /en logado como assinante e ver se a faca mostra "Lid top"/"Glue flap". Próxima publicação ≥ 3 rodadas de trabalho (≥ 20h15). Rollback = v114.

## Rodada – sáb 12/12 16h15–16h40 (só fonte: nomes das peças da faca em ESPANHOL; v116 MONTADA, NÃO publicada) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0115 + revisão E0025).
- Contêiner novo: venv Python 3.12 + numpy 2.0.2 + shapely 2.0.6; gx da própria v115 (SHA 34c34ed5… conferido). Rodar os 3335 modelos passa de 10 min → usei até 4 variações por estrutura (385 modelos, 3 min, 0 erro): 391 nomes pt distintos.
- FEITO v116 = v115 + modelo.js: `window.MT_FACA_ES` (364 chaves pt sem acento → es; números viram `#` e voltam no lugar, cobre "Tira longa - CORTAR N", "(xN)", "Parede N", "Tampa faceta N"…) e `mtRotFaca` traduz em /es também (pt igual; en/hi iguais à v115). Inclui as 4 peças com instrução de produção da E0088 ("Cartón de la TAPA (CARTÓN 2 mm - guillotina)"). VERSAO/?v= → 2026-12-12v116 (10414 arquivos, 0 restos de v115). Dicionário editável: `dicionario_faca_es.txt` dentro de `_fonte_site_v116_faca_es.zip`.
- Conferido: 1 modelo por estrutura (115) → todos os nomes de peça dos SVGs casam com o dicionário (só sobra a marca d'água); node: es "Tira larga - CORTAR 3", "Solapa de pegado", "Lengüeta de cierre 2", "Tejado trasero"; pt/en intactos; Playwright local /es MD-0546 390/1280 e pt MD-0001 → 200, 0 erro JS, sem rolagem lateral. 17741 arquivos, mesma lista da v115.
- PRÓXIMO: 18h15 (só conferência/fonte) – conferir biblioteca; fila: "abrir só a tampa" no 3D, marcas fictícias arte.js × arte3d.js. **20h15 PUBLICAR v116** (config.js produção = v115 → PRÉVIA, esperar 1–2 min, /es MD-0546 gera sem erro → PRODUÇÃO, esperar ~2 min). Rollback = v115. Tradução da faca só aparece para assinante (pedir ao Paulo conferir /en e /es logado).

## Rodada – sáb 12/12 18h15–18h35 (só conferência) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0115 + revisão E0025).
- ACHADO IMPORTANTE: molderto.com.br agora REDIRECIONA para **nomolde.com.br**; o site está com a marca **NOMOLDE** (título "Nomolde – facas de embalagem prontas para cortar") e config.js já = **2026-12-12v116**. Isso NÃO foi feito por esta tarefa (este registro não fala em Nomolde; v116 estava só montada p/ 20h15). Provavelmente outra sessão/o Paulo (existe pasta "Molde Certo" na Área de Trabalho, não conectada aqui). Não mexi em nada.
- Conferido em nomolde.com.br: 11 URLs = 200 (home pt/en/es/hi, catálogo, preços, assinar, conta, catalogo.json, /api/eu, sitemap) + MD-0001 pt/en/es (/faca/…, /en/dieline/…, /es/troquel/…) = 200.
- PRÓXIMO: **NÃO publicar a v116 deste registro às 20h15** (a produção já tem v116 com a marca nova; publicar `_deploy\v116` apagaria a Nomolde). Antes de qualquer publicação, achar a fonte/registro novo da Nomolde (perguntar ao Paulo onde está) e montar em cima dela. Rollback desconhecido para a versão Nomolde – não fazer rollback sem confirmar.

## Rodada – sáb 12/12 20h15–20h20 (só conferência; NADA publicado) – CONCLUÍDA
- molderto.com.br continua com 302 → nomolde.com.br; nomolde.com.br/config.js já = **2026-12-12v117** (objeto `window.NOMOLDE`). Ou seja: outra sessão/o Paulo segue publicando a Nomolde (v116 e v117 fora deste registro). Site no ar.
- NÃO publiquei `_deploy\v116` (apagaria a Nomolde). Nada mudado no Cloudflare.
- Avisei o Paulo (1 notificação) perguntando se esta tarefa deve parar ou onde está a fonte/registro da Nomolde.
- PRÓXIMO: até o Paulo responder, rodadas só de conferência (site no ar, biblioteca), SEM publicar e SEM rollback. Se ele indicar a pasta/registro da Nomolde, passar a trabalhar em cima dela.

## Rodada – sáb 12/12 22h15–22h25 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova (última E0115 + revisão E0025).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (outra sessão segue publicando: v117 → v119). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- Paulo ainda não respondeu a notificação das 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12)
- E0116 Display de chão com prateleiras (expositor de papelão) – aprovada (12/12 23h17), categoria Display de balcão, 25 modelos MD-3336…MD-3360. 4 PEÇAS: corpo, testeira (interna, separada), prateleira (CORTAR N = params.copias) e rodapé; folhas grandes (corpo G 1329 x 1850 mm: aviso_site traz a folha mínima e a carga). Variações: prateleiras=auto|2..6, testeira, rodape, frente (auto|mm). JSON: params.faces_verso_visivel (faces kraft visíveis para o 3D), posicao_pecas (alturas das prateleiras). Sem mudança na biblioteca (molderto*.py iguais). Se o site agora é a Nomolde, incluir na fonte certa quando o Paulo indicar.

## Rodada – dom 13/12 00h15–00h25 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além da E0116 (anotada acima; última E0116).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 22h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116 espera a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12) – continuação
- E0117 Display de balcão em degraus (escada, 2 a 4 níveis) – aprovada (13/12 00h17), categoria Display de balcão, 25 modelos MD-3361…MD-3385. 3 a 4 PEÇAS: display (bandeja + testeira, construção da E0030) + degrau1..degrau(n-1) (bandejas coladas montadas de boca para baixo). Variações: niveis=3|2|4, degrau=auto|mm, frente, testeira. JSON: posicao_pecas com transformação de cada degrau, params.onda/carga/ficha_faca. E0030_display_balcao.py ganhou parâmetros opcionais _wV/_cs (padrão inalterado: JSON da E0030 idêntico – não precisa republicar a E0030). Biblioteca molderto*.py sem mudança.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12) – continuação
- E0118 Envelope saco com fole e aba (sanfonado) – aprovada (13/12 01h17), categoria Envelopes, 25 modelos MD-3386…MD-3410. 1 PEÇA (base E0113 + Tampo AT + Aba de fechar AF). Variações: fecho=adesivo|sem, aba=reta|bico. 3D achatado com a aba FECHADA sobre a Frente (AT 180°, AF 0°); arte de AT/AF girada 180° (up3d 0,-1). JSON: cola da AF com lado "verso" (fita adesiva; não tira arte da face), 2 pousos sem verniz na Frente (vazio e cheio). Biblioteca molderto*.py e E0113 sem mudança.

## Rodada – dom 13/12 02h15–02h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116/E0117/E0118 (anotadas acima; última E0118).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 00h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116/E0117/E0118 esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12) – continuação
- E0119 Display cesto de chão (dump bin) com testeira dupla – aprovada (13/12 02h17), categoria Display de balcão, 25 modelos MD-3411…MD-3435. 1 PEÇA (papelão ondulado onda C; BC nos grandes). Variações: frente=50|40|60|70, testeira=dupla|nao, alt_testeira=auto|mm, fundo=encontro|sobrepostas. 3D DE PÉ (params.para_cima_3d [0,1,0]); testeira dupla: faixa TD (90°) + TI (90°) colada por dentro do Verso – TI é a face principal (arte de cabeça para baixo na faca, para_cima 0,−1). JSON: params.interno_visivel (lado de dentro sem impressão), faixa_testeira (TD cor única), guia_arte_verso_mm, pontes, chapa (peça <= 2,05 m), carga (fundo falso obrigatório > 10 kg). Biblioteca molderto*.py sem mudança.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12) – continuação
- E0120 Caixa de papelão com fundo 1-2-3 (engate) – aprovada (13/12 03h17), categoria Papelão ondulado, norma FEFCO 0216, 25 modelos MD-3436…MD-3460. 1 PEÇA (onda E 1,5; onda B 3 nos grandes). Variações: topo=encontro|sobrepostas. 3D DE PÉ (para_cima 0,1,0), Frente = face principal; fundo em 3 camadas (aba 1 por dentro, abas laterais, aba 3 por fora com língua escondida). JSON: cortes internos = 2 fendas da trava + 2 furos de alívio (Ø2,5 E / Ø3 B) na aba 3; vinco extra "pescoco". Sobrepostas: aba maior da Frente por fora (só cor), a do Verso escondida. Biblioteca molderto*.py sem mudança.

## Rodada – dom 13/12 04h15–04h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 (anotadas acima; última E0120).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 02h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12) – continuação
- E0107 VARIAÇÃO alca=nao|sim (caixa de pipoca com alça) – aprovada (13/12 04h17, banca 4/4). 25 modelos MD-3461…MD-3485 (variacao "boca=...; alca=sim"). Sem alça o gerador é idêntico ao aprovado. Site: novo seletor "Alça: sem | com" na E0107. Com alça: laterais com borda reta + perna central e ponta da alça (painéis AE/AD) dobrada 90° para dentro, pontas sobrepostas e coladas no meio; 3D DE PÉ, AE/AD horizontais no topo (para_cima 0,0,1 = texto lido da Frente); cola da AE = furo da arte. Biblioteca molderto*.py sem mudança; DEPS iguais (E0029 + molderto_pecas + shapely).

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 12–13/12) – continuação
- E0120 VARIAÇÃO alca=nao|vazada (caixa de papelão fundo 1-2-3 com alça vazada) – aprovada (13/12 05h17, banca 4/4). 25 modelos MD-3486…MD-3510 (variacao "topo=...; alca=vazada"). Sem alça o gerador é idêntico ao aprovado (JSON só ganha "alca":"nao" nas variações; exemplos padrão regerados). Site: novo seletor "Alça: sem | vazada" na E0120 (exige L >= 150 e A >= 120). Com alça: furo oblongo 90 x 30 nas 2 Laterais (furo das faces LE/LD) + aba menor do topo dobrada por dentro com furo espelho (TLE/TLD 180° em onda E; em onda B/C faixa TSLE/TSLD 90° + aba 90°). C vinco a vinco = C + 3t.

## Rodada – dom 13/12 06h15–06h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (anotadas acima).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 04h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e variações esperam a fonte certa.

## Rodada – dom 13/12 08h15–08h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 06h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e variações esperam a fonte certa.

## Rodada – dom 13/12 10h15–10h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 08h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## Rodada – dom 13/12 12h15–12h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 10h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## Rodada – dom 13/12 14h15–14h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 12h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## Rodada – dom 13/12 16h15–16h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 14h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## Rodada – dom 13/12 18h15–18h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 16h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## Rodada – dom 13/12 20h15–20h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 18h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## Rodada – dom 13/12 22h15–22h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0120 + variações E0107 alça e E0120 alça vazada (última alteração E0120, 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 20h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0120 e as variações esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12)
- **E0121 – Caixa de papelão telescópica (tampa e fundo de abas, FEFCO 0320)** – Papelão ondulado – APROVADA 4/4 (13/12 23h17). Gerador `estruturas\E0121_papelao_telescopica_0320.py` (só LIBS: molderto_rsc; sem DEPS de outra estrutura). 2 peças (tampa + fundo), layout próprio empilhado em Y; JSON parametros.folha_total_mm. Seletores sugeridos: "Tampa": Total (até a mesa) / Parcial (altura em mm, 40 até o total); "Abas": Que se encontram / Sobrepostas (topo da tampa vira face da logo). Espessura 2,5 a 7 (onda E dá erro claro: "espessura 2,5 a 7 mm..."). 3D: 2 peças como a E0018 (tampa veste o fundo por fora). Exemplos `exemplos\E0121_papelao_telescopica_0320_*` (P/M/G + 330x200x120 tampa-60 e abas-sobrepostas). Modelos MD-3511…MD-3535 (25).

## Rodada – seg 14/12 00h15–00h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0121 + variações E0107 alça e E0120 alça vazada (última alteração E0121, 13/12 23h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 22h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0121 e as variações esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12) – continuação
- **E0122 – Caixa de papelão em cruz (peça única, FEFCO 0401)** – Papelão ondulado – APROVADA 4/4 (14/12 00h17). Gerador `estruturas\E0122_papelao_cruz_0401.py` (só molderto.py; sem DEPS de outra estrutura). Seletor sugerido "Abas": Que se encontram no meio (fecha com 1 fita) / Sobrepostas (tampa inteira, logo no topo). Na ficha publicada: "ver também E0072" (book wrap). Espessura 1,5 a 7 (padrão 3 onda B). 3D: caixa deitada, abertura para cima (como E0072). Exemplos `exemplos\E0122_papelao_cruz_0401_*` (P/M/G + 160x110x30 t1,5 + 250x180x80 abas-sobrepostas). Modelos MD-3536…MD-3560 (25).

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12) – continuação
- **E0123 – Caixa fatia de pizza (triangular, tampa articulada)** – Alimentos – APROVADA 4/4 (14/12 01h17). Gerador `estruturas\E0123_caixa_fatia_pizza.py` (só molderto.py + molderto_pecas.cola_recuada; sem DEPS de outra estrutura). Seletores sugeridos: "Lingua de dedo" Sim/Não (dedo=sim|nao); "Respiro" Não/Sim (respiro=nao|sim; 2 fendas = furos da Tampa); "Ponta" automática ou mm (ponta=auto|mm, 18 a 35% de L). Espessura 0,4 a 2 (padrão 1,5 onda E). 3D: caixa DEITADA, tampa presa nas Costas (montagem por planos3d; a lingua de dedo passa da caixa – fora_ok T). Exemplos `exemplos\E0123_caixa_fatia_pizza_*` (P 165x130x30, M 190x155x35, G 270x200x40 + M dedo-nao + M respiro-sim). Modelos MD-3561…MD-3585 (25).

## Rodada – seg 14/12 02h15–02h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0123 + variações E0107 alça e E0120 alça vazada (última alteração E0123, 14/12 01h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 00h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0123 e as variações esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12) – continuação
- **E0124 – Aviso de porta (door hanger, maçaneta)** – Formatos especiais – APROVADA 4/4 (14/12 02h17). Gerador `estruturas\E0124_aviso_porta.py` (só molderto.py; sem DEPS de outra estrutura). Peça única sem vinco, impressão FRENTE E VERSO (JSON: 2 faces de arte no painel F, lado 'frente' principal e lado 'verso'; verso espelhado na faca). Seletores sugeridos: "Furo" Com fenda lateral (encaixa de lado) / Liso (furo=fenda|liso); "Topo" Reto / Arredondado (topo=reto|arco); "Cupom destacável" Não / Sim (cupom=nao|sim; picote = textura, não furo no 3D). L = diâmetro do furo (30–75; padrão 38). Modelos MD-3586…MD-3610. Prévia: previas\previa_2026-12-14_0217_E0124_aviso_porta.png.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12) – continuação
- **E0125 – Cinta para meias com cabeçalho de pendurar (sock wrap)** – Formatos especiais – APROVADA 4/4 (14/12 03h17). Gerador `estruturas\E0125_cinta_meias_pendurar.py` (molderto.py + molderto_pecas; sem DEPS de outra estrutura). C = largura do maço, L = espessura, A = altura da cinta. Seletores sugeridos: "Furo" Euro / Redondo (furo=euro|redondo); "Cabeçalho" Duplo (2 camadas coladas) / Simples (cabecalho=duplo|simples). Cabeçalho acima do tubo (bbox_cobertura só no tubo); 2ª camada HB dobra 180° (up3d em (0,-1) na faca = de pé montada); furos em F e HB (furos_painel). Campo do EAN no Verso em `area_etiqueta`. Modelos MD-3611…MD-3635. Prévia: previas\previa_2026-12-14_0317_E0125_cinta_meias_pendurar.png.

## Rodada – seg 14/12 04h15–04h30 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0125 + variações E0107 alça e E0120 alça vazada (última alteração E0125, 14/12 03h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 02h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0125 e as variações esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12) – continuação
- **E0126 – Caixa de papelão bliss (3 peças, cabeceiras coladas)** – Papelão ondulado – APROVADA 4/4 (14/12 04h17). Gerador `estruturas\E0126_papelao_bliss_3pecas.py` (só molderto.py; sem DEPS de outra estrutura). Tipo FEFCO 0601. 3 PEÇAS na mesma faca: corpo (Fundo + Frente + Costas + abas de topo) + 2 cabeceiras iguais com 3 abas coladas por dentro (cola no lado impresso = reserva 'proibido'). Seletor sugerido: "Topo" Abas que se encontram / Sobrepostas (abas=encontro|sobrepostas). 3D: montar pelo JSON `posicao_pecas.matrizes` (4x4, cabeceira plana -> corpo plano) descontando `posicao_pecas.deslocamento_layout`; caixa DE PÉ, boca para -Z no referencial do corpo. t padrão 3 (onda B); limites C 150–700, L 100–500, A 60–400, t 2,5–7. Modelos MD-3636…MD-3661 (26). Prévia: previas\previa_2026-12-14_0417_E0126_papelao_bliss.png.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 13–14/12) – continuação
- **E0126 – NOVAS VARIAÇÕES alca=nao|vazada e respiro=nao|sim** (Caixa de papelão bliss) – APROVADAS 4/4 (14/12 05h17). Gerador `estruturas\E0126_papelao_bliss_3pecas.py` atualizado (sem DEPS novas; sem variação a faca P/M/G é idêntica à já aprovada). Seletores sugeridos: "Alça" Sem / Vazada (exige L >= 150 e A >= 120; furo 90x30 = furo do painel P das 2 cabeceiras); "Respiro" Sem / Com (exige A >= 140; fendas de pé = furos dos painéis F e V do corpo). Com alça o JSON traz produto_max_mm = [C-60, L, A] e aviso de carga. Exemplos `exemplos\E0126_papelao_bliss_3pecas_*_alca-vazada*.*` / `*_respiro-sim.*`. Modelos MD-3662…MD-3686 (variacao "abas=...; alca=vazada; respiro=sim"). Prévia: previas\previa_2026-12-14_0517_E0126_alca_respiro.png.

## Rodada – seg 14/12 06h15–06h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: estruturas aprovadas na noite registradas acima (E0121…E0126 + variações E0126 alça/respiro, última 05h17); nada incluído (esperam a fonte certa da Nomolde).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 04h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 08h15–08h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 06h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 10h15–10h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17; CATALOGO/MODELOS.csv sem mudança depois disso).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-12v119** (igual às 08h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 12h15–12h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-14v120** (outra sessão publicou de novo: v119 → v120). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 14h15–14h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-14v120** (igual às 12h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 16h15–16h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-14v120** (igual às 14h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 18h15–18h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-14v121** (outra sessão publicou de novo: v120 → v121). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 20h15–20h25 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-14v122** (outra sessão publicou de novo: v121 → v122). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## Rodada – seg 14/12 22h15–22h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem estrutura nova além de E0116…E0126 + variações (última alteração E0126, 14/12 05h17).
- nomolde.com.br (Chrome perfil Teen): título "Nomolde – facas de embalagem prontas para cortar"; config.js = **2026-12-14v122** (igual às 20h15). 10 URLs = 200 (config, home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu). Site no ar.
- O Paulo ainda não respondeu a notificação de sáb 20h15; não mandei outra.
- PRÓXIMO: igual – rodadas só de conferência, SEM publicar e SEM rollback, até o Paulo indicar a fonte/registro da Nomolde. E0116…E0126 e as variações esperam a fonte certa.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 14–15/12)
- **E0127 – Porta-talheres de papel (bolso para talheres e guardanapo)** – Envelopes – APROVADA 4/4 (14/12 23h17). Gerador `estruturas\E0127_porta_talheres.py` (só molderto.py). Seletor sugerido: "Boca" Diagonal / Reta / Curva (boca=diagonal|reta|curva); "Altura da frente" automática ou em mm (frente). Mostrar na página o TAMANHO FECHADO (params.tamanho_fechado_mm) e recalcular ao trocar o papel: C + L + 3 (papel até 0,2 mm) ou C + 2L + 3 (cartão). A = altura das Costas. 3D: peça plana; dobrar na ordem params.ordem_dobra (AL, AB, V) e afastar 1 t por camada (faces coplanares tremulam). Face "dentro" = lado verso, só acima da boca. Modelos MD-3687…MD-3711 (25). Prévia: previas\previa_2026-12-14_2317_E0127_porta_talheres.png. Não anunciar "o Pacdora não tem".
- **E0128 – Luva estojo para livro (slipcase)** – Formatos especiais – APROVADA 4/4 (15/12 01h17). Gerador `estruturas\E0128_luva_livro_slipcase.py` (só molderto.py). Seletor sugerido: "Meia-lua de dedo" Sim / Não (dedo=sim|nao). 3D: caixa de pé, abertura à ESQUERDA da Frente (lombada do livro à vista); sem face na abertura (interior aparece); dobrar na ordem params.ordem_dobra. Mostrar params.avisos (L > 50 com t < 0,6) e usar t 0,6 nos modelos "450 g (0,6 mm)" (MD-3727, 3728, 3729). Mensagens de limite: C 60–330, L 10–100, A 80–360, t 0,3–0,7. Modelos MD-3712…MD-3736 (25). Prévia: previas\previa_2026-12-15_0117_E0128_luva_livro_slipcase.png. Não anunciar "o Pacdora não tem".
- BIBLIOTECA: molderto.py mudou SÓ a posição da seta "para cima" quando ela cairia fora de face baixa (vai para o lado do nome); JSON idêntico e só a seta muda no SVG (conferido em E0002, E0007, E0123, E0125, E0127).

## Rodada – ter 15/12 02h15–02h25 (conferência + FONTE ACHADA; NADA publicado) – CONCLUÍDA
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 22h15). Home pt/en/es/hi, catálogo, preços, assinar, catalogo.json, /api/eu, sitemap, worker.js e site.js = 200.
- ACHADO: a fonte da Nomolde está em `site\_deploy\nomolde-v116…v122.zip` (as rodadas anteriores não tinham visto). Comparei 12 arquivos da v122 com o site: config.js, catalogo.json, worker.js, site.js e sitemap.xml idênticos (SHA-256); os 7 HTML têm 245–252 bytes a mais no ar, provavelmente injeção do Cloudflare (não comparei o trecho). v122 = 17747 arquivos, 115 estruturas, 3335 modelos (até E0115).
- FALTAM na v122: 13 estruturas (E0116…E0128) e 401 modelos (biblioteca: 128 / 3736), mais as variações (E0107 alça, E0120 alça, E0126 alça/respiro). Novas desta noite: E0127 (23h17) e E0128 (01h17).
- NÃO montei v123: falta o Paulo dizer se esta tarefa continua publicando, já que outra sessão publica a Nomolde (v120–v122 só em 14/12). Mandei 1 notificação com essa pergunta.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (atenção: modelos de página/marca mudaram para Nomolde, `window.NOMOLDE`; os scripts antigos geram "Molderto"), PRÉVIA → PRODUÇÃO; rollback = o nomolde-vNN que estiver no ar. Sem resposta → só conferência, sem nova notificação.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 14–15/12) – continuação
- **E0129 – Porta-retrato de cartão com cavalete** – Formatos especiais – APROVADA 4/4 (15/12 02h17). Gerador `estruturas\E0129_porta_retrato_cavalete.py` (só molderto.py). ATENÇÃO aos rótulos: C x A = tamanho da FOTO (largura x altura, em pé ou deitada), L = largura da moldura. Mostrar params.tamanho_fechado_mm. Seletores sugeridos: "Janela" Retangular / Oval; "Faixa de baixo" Igual / Larga para nome (base=igual|larga); "Cavalete" Sim / Não. 3D: dobrar na ordem params.ordem_dobra e inclinar por params.posicao_uso_3d; V e V2 são a mesma face (sem emenda); CV/TR seguem regra_cor (a arte das Costas passa direto). Folga 3D: afastar as Costas 1 t (faces coplanares tremulam). Limites: C 70–305, L 17–40, A 80–305, t 0,3–0,7; mostrar as mensagens do gerador (moldura larga demais / foto pequena demais / tombaria). Modelos MD-3737…MD-3762 (26). Prévia: previas\previa_2026-12-15_0217_E0129_porta_retrato_cavalete.png. Não anunciar "o Pacdora não tem".

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 14–15/12) – continuação
- **E0130 – Caixa multipack para latas (6 latas com furos de dedo)** – Alimentos – APROVADA 4/4 (15/12 03h17). Gerador `estruturas\E0130_multipack_latas.py` (molderto.py + molderto_pecas.py). Rótulos: C = colunas x diâmetro, L = fileiras x diâmetro, A = altura da lata (+1 a 2 mm em cada). Seletor: "Furos de dedo" Sim / Não (alca=dedos|nao). 3D: caixa deitada com o Topo para cima, dobrar na ordem params.ordem_dobra; pontas em 3 camadas (afastar 1 t para não tremular); furos em furos_painel do Topo. Mostrar params.latas, lata_maxima_mm e peso_estimado_kg e as mensagens do gerador (grade, peso, furos só 3 x 2). Usar t 0,6 nos modelos "450 g (0,6 mm)". Modelos MD-3763…MD-3787 (25). Prévia: previas\previa_2026-12-15_0317_E0130_multipack_latas.png. Não anunciar "o Pacdora não tem" nem carga garantida (sem protótipo).

## Rodada – ter 15/12 04h15–04h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: novas desde as 02h15 = E0129 (02h17) e E0130 (03h17). Total 130 estruturas / 3.787 modelos; no site (v122) 115 / 3.335 → faltam 15 estruturas (E0116…E0130) e 452 modelos, mais as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 02h15); 26 URLs = 200 (home pt/en/es/hi, catálogo e buscas, preços, assinar, conta, entrar, sob medida, contato, vetorizador, MD-0001, catalogo.json, /api/eu, sitemap). Nenhum `nomolde-v123.zip` novo em `_deploy`.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 14–15/12) – continuação
- **E0131 – Porta-folheto de balcão ou parede (pegue o seu)** – Display de balcão – APROVADA 4/4 (15/12 04h17). Gerador `estruturas\E0131_porta_folheto.py` (precisa de molderto.py, molderto_pecas.py e E0029_cachepo_fundo_automatico.py). Rótulos: C = largura livre (folheto + 3 a 6 mm), L = profundidade da pilha, A = altura do folheto + 2 mm. Seletores: "Testeira" Sim / Não; "Furos de parede" Não / Sim (furo=nao|parede, só com testeira); "Recorte de dedo" Sim / Não; "Altura da frente" auto ou mm (frente=auto|mm). 3D: em pé, Frente para o cliente; dobrar na ordem params.ordem_dobra; a testeira (TT) dobra 180° para DENTRO e a face impressa fica virada para a frente (afastar 1 t para não tremular); furos em furos_painel de V e TT. Mostrar params.folheto_ate, peso_folhetos_kg e as mensagens do gerador. Avisar: no balcão prender com fita dupla face ou encostar na parede. Usar t 0,6 nos modelos "450 g (0,6 mm)". Modelos MD-3788…MD-3813 (26). Prévia: previas\previa_2026-12-15_0417_E0131_porta_folheto.png. Não anunciar "o Pacdora não tem" nem carga garantida (sem protótipo).

## Rodada – ter 15/12 08h15–08h25 (só conferência; NADA publicado) – CONCLUÍDA
- Não há registro da rodada das 06h15 neste arquivo (não sei se rodou).
- Biblioteca: nova desde as 04h15 = E0131 (04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 04h15); catalogo.json 115 / 3335. 15 URLs principais = 200 + amostra de 44 endereços do sitemap (10399 no total) = 200. Nenhum `nomolde-v123.zip` em `_deploy`.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## Rodada – ter 15/12 10h15–10h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem arquivo de estrutura novo desde as 08h15 (última E0131, 04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 08h15); catalogo.json 115 / 3335. 16 URLs principais = 200 + amostra de 43 endereços do sitemap (10399 no total) = 200. Nenhum `nomolde-v123.zip` em `_deploy`.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## Rodada – ter 15/12 12h15–12h25 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem arquivo de estrutura novo desde as 10h15 (última E0131, 04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 10h15); catalogo.json 115 / 3335. 15 URLs principais = 200 + amostra de 43 endereços do sitemap (10399 no total) = 200. Nenhum `nomolde-v123.zip` em `_deploy`.
- Página de modelo aberta no Chrome (MD-0874): 3D com arte aparece, medidas, seletores e botão Assinar na tela. Não testei Pix nem download.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## Rodada – ter 15/12 14h15–14h20 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem arquivo de estrutura novo desde as 12h15 (última E0131, 04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 12h15); catalogo.json 115 / 3335. 18 URLs principais = 200 + amostra de 40 endereços do sitemap (10399 no total) = 200. Nenhum `nomolde-v123.zip` em `_deploy`.
- Página em inglês aberta no Chrome (/en MD-0874): 3D com arte, medidas e seletores em inglês. Não testei Pix nem download.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## Rodada – ter 15/12 18h15–18h20 (só conferência; NADA publicado) – CONCLUÍDA
- Não há registro da rodada das 16h15 neste arquivo (não sei se rodou).
- Biblioteca: sem arquivo de estrutura novo desde as 14h15 (última E0131, 04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 14h15); catalogo.json 115 / 3335. 15 URLs principais = 200 + amostra de 42 endereços do sitemap (10399 no total) = 200. Home aberta no Chrome, 3D aparece. Não testei Pix nem download. Nenhum `nomolde-v123.zip` em `_deploy`.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## Rodada – ter 15/12 20h15–20h25 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem arquivo de estrutura novo desde as 18h15 (última E0131, 04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 18h15); catalogo.json 115 / 3335. 12 URLs principais = 200 + amostra de 41 endereços do sitemap (10399 no total) = 200. Home aberta no Chrome, 3D aparece. Não testei Pix nem download. Nenhum `nomolde-v123.zip` em `_deploy`.
- PISTA sobre quem publica: a tarefa agendada "Troia — revisão diária da busca do Nomolde" (criada 12/12 20h26; pasta `Molderto\troia\`) diz "não publique nada sozinho (quem arrasta a pasta no Cloudflare é o Paulo)" e usa `site\_deploy\atual\` (pasta que ainda não existe). É texto de outra tarefa, não ordem direta a esta, mas reforça esperar o ok.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## Rodada – ter 15/12 22h15–22h25 (só conferência; NADA publicado) – CONCLUÍDA
- Biblioteca: sem arquivo de estrutura novo desde as 20h15 (última E0131, 04h17). Faltam no site 16 estruturas (E0116…E0131) e as variações.
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 20h15); catalogo.json 115 / 3335. 17 URLs principais = 200 + amostra de 45 endereços do sitemap (10399 no total) = 200. Nenhum `nomolde-v123.zip` em `_deploy`.
- MD-3310 no Chrome (sem login): 3D com arte aparece; troquei C de 100 para 110 e cliquei em "Desenhar faca": a URL passou a C=110 e a aba Faca mostrou o desenho borrado com "só para assinantes" (esperado), sem erro na tela. Não medi a faca gerada. Não testei Pix nem download de assinante.
- Nenhuma resposta do Paulo neste registro à pergunta das 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.

## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 15–16/12)
- **E0132 Display de balcão com berço de furos** (Display de balcão; banca 4/4). Peças: display + berco1 (1 andar) ou display + berco1 + degrau + berco2 (2 andares). Posições e transformações em posicao_pecas (berços e degrau: faca plana já é a peça vista de cima, sem espelhar; display: igual à E0030/E0117). Furos em furos_painel do painel B de cada berço; pisos e frente do berço de trás = só cor (visivel_so_cor com poligono_sangria). Face principal = testeira, só na faixa `visivel` (params.faixa_livre_testeira). Campos do formulário: diâmetro e altura do produto (d, produto) são o que o cliente sabe; mostrar total_produtos, grade_por_andar, carga, interior (verso branco) e as mensagens do gerador. ATENÇÃO: E0030_display_balcao.py ganhou o parâmetro opcional _tl (padrão igual; JSON conferido idêntico): sincronizar os dois arquivos juntos. Não prometer preset de tubete nem de esmalte 8–12 ml (medida não confirmada). Modelos MD-3814…MD-3838 (25). Prévia: previas\previa_2026-12-15_2317_E0132_display_furos.png. Sem protótipo físico.

## Rodada – qua 16/12 00h15–00h23 (conferência + TESTE DAS PENDENTES; NADA publicado) – CONCLUÍDA
- nomolde.com.br: config.js = **2026-12-14v122** (igual às 22h15); catalogo.json 115 / 3335. 17 URLs principais + 45 sorteadas do sitemap (10399) = 200. Nenhum `nomolde-v123.zip` em `_deploy`. Não testei Pix nem download.
- Biblioteca: nova = E0132 (15/12 23h17). Faltam no site 17 estruturas (E0116…E0132) e 503 modelos (MD-3336…MD-3838, incluindo as variações E0107 alça, E0120 alça e E0126 alça/respiro).
- TESTE: gerei os 503 modelos pendentes na nuvem com a biblioteca atual (material do MODELOS.csv → espessura quando está escrita em mm; senão o padrão do gerador): **503/503 teste OK + PDF**. Não olhei os desenhos um a um, nem testei em Pyodide, 3D ou páginas.
- ATENÇÃO ao montar a v123: em E0124 e E0125 a coluna `variacao` do MODELOS.csv separa por VÍRGULA ("furo=fenda, topo=arco"); as outras usam ponto e vírgula. Se o script só separar por ";", 37 modelos dão AssertionError (aceitar os dois).
- Modelos pendentes com mesma medida, variação e material, só o nome muda: MD-3337=3339=3340=3352, 3338=3346, 3343=3353, 3349=3354, 3411=3424=3434, 3416=3429, 3418=3426, 3570=3585, 3586=3600=3604, 3591=3593.
- Script do teste: `site\tools\_valida_pendentes.zip`.
- Nenhuma resposta do Paulo neste registro à pergunta de 15/12 02h15; não mandei outra notificação.
- PRÓXIMO: com o ok do Paulo → montar v123 sobre o `nomolde-vNN.zip` mais alto (conferir com o config.js no ar), PRÉVIA → PRODUÇÃO. Sem resposta → só conferência, sem publicar e sem rollback.


## ESTRUTURAS NOVAS PARA PUBLICAR (tarefa das estruturas, noite 15–16/12, 0h17)
- **E0133 Caixa de confeitaria de cantos travados, sem cola** (Alimentos; banca 4/4). 1 peça; variações tampa=articulada|nao (bandeja), visor=nao|retangular|redondo, dedo=sim|nao. Espessura: chamar o gerador SEM t (automático: 0,4; 0,5 com C ou L > 200 ou A > 80; 0,6 com C ou L >= 250); t 0,4 fixo é recusado nas caixas grandes. 3D: abas C** ficam por dentro da lateral e só a ponta em flecha aparece por FORA (visivel_so_cor.visivel, 1 espessura para fora; recortar pelo polígono da aba); fendas são corte simples (sem furo). Título comercial sugerido: "Caixa para doces e confeitaria sem cola (cantos travados)"; buscas: caixa automontável, caixa para brigadeiro, caixa com visor. Não prometer peso máximo. Modelos MD-3839…MD-3863 (25). Prévia: previas\previa_2026-12-16_0017_E0133_cantos_travados.png. Sem protótipo físico.
