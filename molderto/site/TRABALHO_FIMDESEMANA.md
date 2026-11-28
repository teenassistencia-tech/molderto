# MOLDERTO – trabalho do fim de semana (28–30/11/2026)

FONTE ATUAL (28/11 12h): `site\_fonte_site_v5.zip` (código, VERSAO 2026-11-28v5, 56 estruturas / 1261 modelos) + imagens = `mockups_v5_cards.zip` (→ mockups\) + `mockups_v5_g0.zip` + `mockups_v5_g1.zip` (→ mockups\g\) – CONJUNTO COMPLETO (1317 fotos refeitas com a biblioteca nova; não precisa mais dos v2/v3/v4). A PRÉVIA no ar ainda é a v2 (2026-11-27v1) – republicar quando acumular.
(antigo: v4 = `_fonte_site_v4.zip` + mockups_v2_* + mockups_v4_delta.zip)
FERRAMENTAS DE CONFERÊNCIA: `site\_conferencia_fds.zip` (lista_cortes.py, dados_var.py, chk3.js, chk_orient.js, folha.py, compacta.py; chk3/chk_orient também dentro da v3 em tools/vitrine).
  chk_orient.js = confere, face por face, se o texto/logo fica de pé no mundo (lateral: para_cima·U > 0,7; topo: legível pela frente; fundo e peças reencaixadas ignoradas).
  Uso na nuvem: descompactar fonte v2 em ~/w/src (+ mockups), `pip install shapely numpy`, `cd tools/vitrine && npm install && python3 fontes.py`,
  copiar chk3.js para tools/vitrine; `python3 dados_var.py` (todas as estruturas × cada opção de variação → dados 3D + SVG da faca),
  `node chk3.js <dados> <img>` (4 ângulos: frente 3/4, trás 3/4, cima, baixo + faca PNG), `folha.py E00NN saida.jpg`.

## PARA A TAREFA DAS ESTRUTURAS
- ~~E0027~~ (resolvido 28/11 10h): NÃO é erro – `recorte` = meia-lua no Topo da LUVA; `dedo` = furo de dedo na frente da GAVETA. Cada variação tira o seu. Nada a fazer.
- E0013 `recorte=meia_lua`: as meias-luas ficam no painel "Verso (baixo)". Conferir se não deveriam ficar na frente/topo (onde o dedo puxa a gaveta/bandeja). Só observação.
- E0020: `fenda=nota` no tamanho do meio (C=80) dá erro "pede C >= 90" (regra real; o site já mostra o erro por campo).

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
