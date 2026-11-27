# Lote da rodada 3 (26/11, 0h17)
Leia antes: /home/claude/Molderto/revisoes/_brief_banca.md (padrão, formato da resposta). Código comum: /home/claude/Molderto/estruturas/molderto.py e molderto_pecas.py.

## Lote A (cartão e ondulado comuns)
- E0011 Caixa de papelão maleta (FEFCO 0201; variação abas=sobrepostas = FEFCO 0203). Onda B t = 3,0 mm. Gerador estruturas/E0011_caixa_papelao_0201.py.
  Exemplos: exemplos/E0011_caixa_papelao_0201_200x150x100, _300x200x200, _400x300x250, _300x200x200_abas-sobrepostas (.png/.svg/.pdf/.json).
  Regras: painéis C+t e L+t (último L), altura vinco a vinco A+2t; aba de emenda 30–40 mm colada/grampeada por dentro da Lateral direita;
  abas menores (L+t)/2, maiores (L+t)/2 (0201) ou L (0203); fenda entre abas s = máx(4, t+1) com fundo em V a 135° (chanfro 1 mm).
- E0012 Bandeja aberta de cantos colados (cartão t = 0,4). Variação recorte=nao|dedo (meia-lua na frente e no verso).
  Exemplos: exemplos/E0012_bandeja_cantos_colados_80x80x25, _150x100x30, _250x180x40, _150x100x30_recorte-dedo.
- E0013 Luva / cinta (tubo aberto colado; C = comprimento da cinta, L×A = produto + 1 mm de folga). Variações recorte=nao|meia_lua, visor=nao|retangular|redondo.
  Exemplos: exemplos/E0013_luva_cinta_50x60x25, _80x100x40, _150x160x60, _80x100x40_recorte-meia_lua_visor-retangular.

## Lote B
- E0014 Caixa de tampa encaixada com aba de pendurar (cabide euro). Tampa do topo sai da Frente; fundo sai do Verso. Aba de pendurar = Verso prolongado
  (Hd = 28–40 mm) + 2ª camada dobrada 180° para trás (1 mm mais curta), colada verso com verso, furo euro (ou redondo Ø8) espelhado nas 2 camadas.
  Exemplos: exemplos/E0014_tampa_encaixada_pendurar_50x20x80, _70x30x120, _100x40x160, _70x30x120_furo-redondo.
- X0001 INVENÇÃO "Caixa Vira-Pedestal" (doces; sem cola). Pasta invencoes/X0001_caixa_vira_pedestal/ (gerador .py, PNG/SVG/PDF/JSON 100x100x30, 150x140x35, 200x150x40).
  Ideia: bandeja com 4 paredes; orelhas nas pontas das laterais abraçam a frente/verso por FORA e a lingueta entra numa fenda centrada na altura.
  Tampa no Verso com abas laterais (por dentro das laterais) e aba de fecho (por dentro da frente). Na mesa: soltar as orelhas, girar as paredes 180° para BAIXO
  (viram saia; o fundo com os doces fica elevado), travar de novo nas mesmas fendas, e a tampa vai por baixo como piso.
- X0002 INVENÇÃO "Caixa Presente Porta-Foto" (sem cola). Pasta invencoes/X0002_caixa_porta_foto/ (100x140x30, 110x160x35, 140x200x40).
  Laterais de parede dupla roladas 180° com 2 linguetas no pé (fendas no fundo atravessando o vinco); orelhas da frente/verso presas entre as camadas.
  Tampa no Verso com 4 cortes a 45° (cantoneiras para foto 10x15 ou 9x13 na face interna), abas laterais com "linguetinha" 15×12 na ponta de trás, aba de fecho.
  Modo porta-retrato: tampa em pé, abas laterais deitadas para a frente sobre o topo das laterais, linguetinhas nas fendas sobre o vinco de rolagem (perto do Verso).
  Ponto a avaliar com atenção: as abas laterais da tampa vincam na borda da tampa (x = t) mas descem por dentro de uma parede de 3 camadas (≈1,2 mm).
Obs.: o teste automático (montagem 3D de espessura zero) só verifica o modo CAIXA FECHADA; o modo transformado é com vocês (geometria/medidas).
