/* MOLDERTO – textos em inglês e espanhol (a chave é o texto em português). Carregado só nas páginas /en/ e /es/. */
(function () {
  const L = (document.documentElement.lang || 'pt').slice(0, 2);
  window.MT_LANG = L;
  const D = {
    // site.js
    'Quero assinar (R$ 29,90/mês) – entrar na lista': ['I want to subscribe (R$ 29.90/month) – join the list', 'Quiero suscribirme (R$ 29,90/mes) – entrar en la lista'],
    'Assinar': ['Subscribe', 'Suscribirse'],
    'Entrar na lista de assinantes': ['Join the subscriber list', 'Entrar en la lista de suscriptores'],
    // catálogo
    'Todas': ['All', 'Todas'], 'modelo': ['model', 'modelo'], 'modelos': ['models', 'modelos'], 'estrutura': ['structure', 'estructura'], 'estruturas': ['structures', 'estructuras'],
    'Medida livre': ['Any size', 'Medida libre'],
    'Arte ilustrativa – personalize com a sua marca': ['Illustrative artwork – customize it with your brand', 'Arte ilustrativa – personalízala con tu marca'],
    'Caixa montada com arte ilustrativa': ['Assembled box with illustrative artwork', 'Caja armada con arte ilustrativa'],
    'Caixa': ['Box', 'Caja'],
    'VAZIO': ['Nothing found. Try: <a href="?q=pizza">pizza</a>, <a href="?q=mailer">mailer</a>, <a href="?q=bag">bag</a>, <a href="?q=drawer">drawer</a> – or <a href="/en/custom">request a custom dieline</a>.',
      'No encontramos nada. Pruebe: <a href="?q=pizza">pizza</a>, <a href="?q=mailer">mailer</a>, <a href="?q=bolsa">bolsa</a>, <a href="?q=cajon">cajón</a> – o <a href="/es/a-medida">pida un troquel a medida</a>.'],
    // modelo
    'Modelo não encontrado': ['Model not found', 'Modelo no encontrado'], 'Ver o catálogo': ['See the catalog', 'Ver el catálogo'],
    'faca de embalagem': ['packaging dieline', 'troquel de embalaje'],
    'DESC': ['Dieline for %s with adjustable dimensions. Download SVG and PDF, 1:1 scale, cut and crease separated.', 'Troquel de %s con medidas ajustables. Descargue SVG y PDF, escala 1:1, corte y hendido separados.'],
    'comprimento': ['length', 'largo'], 'largura': ['width', 'ancho'], 'altura': ['height', 'alto'],
    'Medidas internas: ': ['Inside dimensions: ', 'Medidas internas: '], 'igual a C': ['same as C', 'igual a C'],
    'Papelão ondulado: onda E ≈ 1,5 mm · onda B ≈ 3 mm · onda C ≈ 4 mm.': ['Corrugated board: E flute ≈ 1.5 mm · B flute ≈ 3 mm · C flute ≈ 4 mm.', 'Cartón corrugado: onda E ≈ 1,5 mm · onda B ≈ 3 mm · onda C ≈ 4 mm.'],
    'Cartão: 250 g ≈ 0,3 mm · 300 g ≈ 0,4 mm · 350 g ≈ 0,45 mm.': ['Paperboard: 250 gsm ≈ 0.3 mm · 300 gsm ≈ 0.4 mm · 350 gsm ≈ 0.45 mm.', 'Cartulina: 250 g ≈ 0,3 mm · 300 g ≈ 0,4 mm · 350 g ≈ 0,45 mm.'],
    'Outro valor': ['Other value', 'Otro valor'], 'ex.: 3x2': ['e.g. 3x2', 'ej.: 3x2'], 'graus, ': ['degrees, ', 'grados, '], 'valor': ['value', 'valor'],
    'Esta estrutura não tem variações.': ['This structure has no options.', 'Esta estructura no tiene variantes.'],
    'Prévia da faca': ['Dieline preview', 'Vista previa del troquel'],
    'Não foi possível carregar o gerador neste navegador. Atualize a página ou tente outro navegador.': ['Could not load the generator in this browser. Reload the page or try another browser.', 'No se pudo cargar el generador en este navegador. Recargue la página o pruebe otro navegador.'],
    'Não deu para desenhar com essas medidas (falha de geometria). Ajuste um pouco as medidas e tente de novo.': ['Could not draw with these dimensions (geometry failure). Adjust the dimensions a little and try again.', 'No se pudo dibujar con estas medidas (falla de geometría). Ajuste un poco las medidas e intente de nuevo.'],
    'Erro ao carregar o gerador: ': ['Error loading the generator: ', 'Error al cargar el generador: '],
    'mínimo': ['minimum', 'mínimo'],
    'Não deu para desenhar com essas medidas: ': ['Could not draw with these dimensions (message from the engine, in Portuguese): ', 'No se pudo dibujar con estas medidas (mensaje del motor, en portugués): '],
    'Faca planificada de ': ['Flat dieline of ', 'Troquel desplegado de '],
    'Medida interna': ['Inside size', 'Medida interna'], 'Espessura': ['Thickness', 'Espesor'], 'Peça ': ['Piece ', 'Pieza '], 'Planificado': ['Flat size', 'Desplegado'], 'Folha mínima': ['Minimum sheet', 'Hoja mínima'],
    'Preencha as medidas em milímetros, só com números (ex.: 120 ou 120,5).': ['Enter the dimensions in millimetres, numbers only (e.g. 120 or 120.5).', 'Escriba las medidas en milímetros, solo números (ej.: 120 o 120,5).'],
    'Medida acima de 1500 mm. Para peças maiores, peça sob medida.': ['Dimension above 1500 mm. For larger pieces, request a custom dieline.', 'Medida superior a 1500 mm. Para piezas mayores, pida un troquel a medida.'],
    'Espessura acima de 12 mm: confira o valor (use mm, ex.: 0,4 para cartão 300 g).': ['Thickness above 12 mm: check the value (use mm, e.g. 0.4 for 300 gsm board).', 'Espesor superior a 12 mm: revise el valor (use mm, ej.: 0,4 para cartulina 300 g).'],
    'Desenhando a faca…': ['Drawing the dieline…', 'Dibujando el troquel…'],
    'Preparando o gerador… (na primeira vez baixa cerca de 15 MB; depois fica guardado no navegador)': ['Preparing the generator… (the first time it downloads about 15 MB; then it stays cached in your browser)', 'Preparando el generador… (la primera vez descarga unos 15 MB; luego queda guardado en el navegador)'],
    'Carregando geometria…': ['Loading geometry…', 'Cargando geometría…'],
    'Material sugerido': ['Suggested material', 'Material sugerido'],
    // variações
    'Visor (janela)': ['Window', 'Ventana'], 'Trava na lingueta': ['Tuck flap lock', 'Traba en la lengüeta'], 'Recorte': ['Cut-out', 'Recorte'], 'Altura da tampa': ['Lid height', 'Altura de la tapa'],
    'Furo de dedo': ['Thumb notch', 'Muesca para el dedo'], 'Frente': ['Front', 'Frente'], 'Respiro': ['Vents', 'Respiraderos'], 'Abas': ['Flaps', 'Solapas'], 'Furo': ['Hole', 'Agujero'],
    'Fundo': ['Bottom', 'Fondo'], 'Aba de fechar': ['Closing flap', 'Solapa de cierre'], 'Fenda': ['Slot', 'Ranura'], 'Grade (colunas x linhas)': ['Grid (columns x rows)', 'Rejilla (columnas x filas)'],
    'Diâmetro do furo': ['Hole diameter', 'Diámetro del agujero'], 'Bolsos': ['Pockets', 'Bolsillos'], 'Encaixe de cartão': ['Card slots', 'Ranuras para tarjeta'], 'Formato': ['Shape', 'Forma'],
    'Dobrada ao meio': ['Folded in half', 'Doblada a la mitad'], 'Camadas': ['Layers', 'Capas'], 'Borda': ['Edge', 'Borde'], 'Testeira': ['Header', 'Cabecera'], 'Fecho': ['Closure', 'Cierre'],
    'Alça': ['Handle', 'Asa'], 'Topo': ['Top', 'Parte superior'], 'Altura do telhado': ['Roof height', 'Altura del techo'], 'Inclinação das paredes': ['Wall slope', 'Inclinación de las paredes'],
    'Janela (visor)': ['Window', 'Ventana'], 'Boca': ['Opening', 'Boca'], 'Fixação do cartão': ['Card fixing', 'Sujeción de la tarjeta'], 'Cantos': ['Corners', 'Esquinas'], 'Altura do ombro': ['Shoulder height', 'Altura del hombro'], 'Furo do gargalo': ['Neck hole', 'Orificio del cuello'], '4 cantos': ['4 corners', '4 esquinas'], '2 cantos': ['2 corners', '2 esquinas'], 'Reto': ['Square', 'Recto'], 'Pétala (4 pétalas)': ['Petal (4 petals)', 'Pétalo (4 pétalos)'], 'Número de faces': ['Number of sides', 'Número de caras'], 'faces': ['sides', 'caras'],
    'Sim': ['Yes', 'Sí'], 'Não': ['No', 'No'], 'Retangular': ['Rectangular', 'Rectangular'], 'Redondo': ['Round', 'Redondo'], 'Abas se encontram': ['Flaps meet (RSC)', 'Solapas se encuentran'],
    'Abas sobrepostas': ['Full overlap', 'Solapas superpuestas'], 'Abas centrais': ['Center flaps', 'Solapas centrales'], 'Euro (gancho)': ['Euro hole', 'Euro (gancho)'], 'Automático': ['Automatic', 'Automático'],
    'Total (até embaixo)': ['Full depth', 'Total (hasta abajo)'], 'Reta': ['Straight', 'Recta'], 'Reversa': ['Reverse', 'Invertida'], 'Bico': ['Pointed', 'En pico'], 'Moeda': ['Coin', 'Moneda'], 'Nota': ['Banknote', 'Billete'],
    '1 bolso': ['1 pocket', '1 bolsillo'], '2 bolsos': ['2 pockets', '2 bolsillos'], 'Chanfrado': ['Chamfered', 'Biselado'], 'Arredondado': ['Rounded', 'Redondeado'], 'Ilhós': ['Eyelet', 'Ojal'],
    'Furo de 5 mm': ['5 mm hole', 'Agujero de 5 mm'], 'Simples': ['Single', 'Simple'], 'Dupla': ['Double', 'Doble'], 'Só na frente': ['Front only', 'Solo al frente'], 'Nas duas pontas': ['Both ends', 'En ambos extremos'],
    'Dobrada': ['Folded', 'Doblada'], 'Quadrado': ['Square', 'Cuadrado'], 'Meia-lua': ['Half moon', 'Media luna'], 'Recorte de dedo': ['Finger cut-out', 'Recorte para el dedo'], 'Furos (cordão)': ['Holes (cord)', 'Agujeros (cordón)'],
    'Vazada': ['Die-cut', 'Calada'], 'Sem alça': ['No handle', 'Sin asa'], 'Abas (fita)': ['Flaps (tape)', 'Solapas (cinta)'], 'Tampa encaixada': ['Tuck lid', 'Tapa a presión'],
    'Encaixado (tampa + lingueta)': ['Tuck (lid + flap)', 'Encajado (tapa + lengüeta)'], 'Recortada (mais baixa na frente)': ['Cut down (lower at the front)', 'Recortada (más baja al frente)'], 'Inclinada': ['Sloped', 'Inclinada'], 'Ondulada': ['Wavy', 'Ondulada'], 'Escalope (meias-luas)': ['Scalloped', 'Festoneada'],
    // montagem
    'Montagem em português por enquanto.': ['Assembly steps are in Portuguese for now.', 'Pasos de armado en portugués por ahora.']
  };
  const i = L === 'en' ? 0 : L === 'es' ? 1 : -1;
  window.mtT = s => (i < 0 || !D[s]) ? s : D[s][i];
  const R = { en: { '/': '/en/', '/catalogo': '/en/catalog', '/sob-medida': '/en/custom', '/precos': '/en/pricing', '/assinar': '/en/subscribe', '/contato': '/en/contact', '/modelo': '/en/model' },
    es: { '/': '/es/', '/catalogo': '/es/catalogo', '/sob-medida': '/es/a-medida', '/precos': '/es/precios', '/assinar': '/es/suscribirse', '/contato': '/es/contacto', '/modelo': '/es/modelo' } };
  window.mtRota = p => (R[L] && R[L][p]) || p;
  window.mtNome = x => (L === 'en' ? x.en : L === 'es' ? (x.es || x.en) : x.pt) || x.pt;
  window.mtCatNome = c => { const t = window.MT_CATS && window.MT_CATS[c]; return t ? (L === 'en' ? t[0] : t[1]) : c; };
  const MAT = { en: [[/papelão ondulado/gi, 'corrugated board'], [/papelão/gi, 'corrugated board'], [/onda (micro|[A-Z]{1,2})/g, '$1 flute'], [/cartão/gi, 'paperboard'], [/papel/gi, 'paper'], [/ ou /g, ' or '], [/ a /g, ' to '], [/ e /g, ' and '], [/(\d) g\b/g, '$1 gsm'], [/\bcom\b/g, 'with'], [/\bpara\b/g, 'for'], [/\bem\b/g, 'in']],
    es: [[/papelão ondulado/gi, 'cartón corrugado'], [/papelão/gi, 'cartón corrugado'], [/cartão/gi, 'cartulina'], [/ ou /g, ' o '], [/\bcom\b/g, 'con'], [/\bem\b/g, 'en']] };
  window.mtMat = s => { const r = (MAT[L] || []).reduce((a, [r, z]) => a.replace(r, z), s); return r.charAt(0).toUpperCase() + r.slice(1); };
  window.mtFmtL = n => { const s = String(Math.round(n * 100) / 100); return L === 'en' ? s : s.replace('.', ','); };
})();
