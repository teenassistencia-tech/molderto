/* MOLDERTO – vitrine: "marcas fictícias" inventadas (IA) e desenho da arte na faca plana.
   Tudo em código (canvas): paletas, padrões, ícones vetoriais simples, fontes livres (OFL, @fontsource).
   Nenhuma marca real: os nomes são inventados e genéricos. */
(function () {
  // ---------- temas por uso (palavras do nome do modelo) ----------
  const TEMAS = [
    ['pizza', /pizza|calzone|esfiha/],
    ['saude', /medicament|remédio|remedio|suplement|whey|conta.gotas|farmác|farmac|vitamina|cápsulas? de|termômetro|curativo/],
    ['pet', /\bpet\b|ração|racao|petisco|\bgatos?\b|coleira|para cães|cachorro de pelúcia/],
    ['lanche', /hamb|burger|batata|pipoca|lanche|porç|camar|frit|cachorro.quente|hot ?dog|nugget|delivery|marmit|salgad|coxinha|pastel|crepe|churro|barca|pão de queijo|esfirra|tapioca/],
    ['festa', /chá de bebê|chá de revelação|chá revelação|festa|infantil|aniversár|surpresa|explosão|explosao|lembranc|lembranç|batizado|casamento|padrinho|madrinha|convite|\bfotos?\b|maternidade|formatura/],
    ['bebida', /vinho|garraf|cachaça|cerveja|bebida|drink|licor|whisky|azeite|suco|long ?neck|espumante|\bgin\b|kombucha|\btaças?\b/],
    ['cafe', /caf[eé]|(^|[^a-zà-ú])chás?($|[^a-zà-ú])|sachê|capsul|cápsula|\bgrãos?\b|infus/],
    ['choco', /chocolate|bombo[mn]|trufa|páscoa|pascoa|\bovos? de|cacau|barra de choc|tablete/],
    ['doce', /doces?\b|brigadeir|macaron|cupcake|bolo|cookie|biscoit|bolacha|confeit|bem.casad|donut|sonho|torta|pão de mel|pao de mel|alfajor|forminha|beijinho|panetone|brownie|pudim|geleia|\bmel\b|açúcar|balas?\b|pirulito|marshmallow|paçoca/],
    ['natal', /natal|natalin|noel|enfeite|árvore|ano novo/],
    ['joia', /joia|jóia|\bcolar\b|\bcolares\b|\banel\b|\banéis\b|aliança|relógio|relogio|pulseira|semijoia|óculos|oculos|bijuter|brinco|pingente/],
    ['cosm', /bato[mn]|frasco|cosmét|cosmet|perfum|esmalte|creme|sabonete|maquiag|pincé|\bvelas?\b|incenso|aromat|shampoo|hidrat|óleo|oleo|rollon|roll.on|beleza|skin|sérum|serum|difusor|\bspa\b|pasta de dente|escova|rímel|blush|base líquida|protetor/],
    ['moda', /camiseta|roupa|sapato|\bmeias?\b(?!-lua)|moda|lingerie|cueca|tênis|tenis|bolsa|boné|calç|vestido|gravata|biquíni|chinelo|cinto|lenço|camisa|pijama|sandália/],
    ['horta', /verdura|fruta|orgânic|organic|semente|horta|legume|\bovos\b|morango|planta|\bmudas?\b|flores|buquê|cachepô|cachepo|jardim|suculent|feira/],
    ['brinquedo', /brinquedo|pelúcia|quebra.cabeça|baralho|tarô|taro\b|\bgiz\b|carrinho|boneca|jogo|dados\b|lego|massinha/],
    ['casa', /guardanapo|caneca|\bcopos?\b(?! de)|panela|talher|sabão|fósforo|parafuso|\bpilhas?\b|utensíl|organizador|vaso|toalha|porta.retrato|ferrament/],
    ['mercearia', /pães|cereal|macarrão|massa\b|granola|molho|conserva|sushi|\bpão\b|snack|biscoito salgado|tempero|farinha|arroz|feijão|grão de bico|castanha|amendoim|mix de/],
    ['tech', /eletr|celular|fone|\bcabo\b|carregador|tech|gadget|mouse|teclado|pendrive|lâmpada|lampada|luminária|luminaria|\bled\b|bateria/],
    ['papel', /lápis|lapis|caneta|\bpasta\b|cartão|cartao|\btags?\b|envelope|papel\b|papelaria|caderno|adesivo|livro|carta\b|divisória|divisoria|folder|cupom|gift|fidelidade|cofrinho|ingresso|escolar/],
    ['envio', /e-commerce|ecommerce|envio|correio|mailer|mudança|mudanca|arquivo|reforçad|reforcad|papelão|papelao|transporte|estoque|loja|pedido|maleta/],
  ];
  // ---------- kits de marca (nomes inventados) ----------
  // [nome, slogan, fonte do nome, fonte do texto, ícone, padrões, paletas: [fundo, tinta, destaque, destaque2, etiqueta]]
  const K = {
    doce: [
      ['Quindim da Praça', 'doces de vó', 'Lobster', 'Quicksand', 'coracao', ['escamas', 'bolinhas'], [['#FFE45E', '#5C2E00', '#FF6392', '#7FC8F8', '#FFFFFF'], ['#FFF1C1', '#6B3E26', '#FF8C42', '#FFC09F', '#FFFFFF']]],
      ['Cereja no Pote', 'sobremesas e bolos', 'Fredoka', 'Poppins', 'estrela', ['bolinhas', 'listras'], [['#D7263D', '#FFFFFF', '#FFD6E0', '#F4E285', '#FFF5F7'], ['#FFD6E0', '#7A1C2E', '#D7263D', '#8FC0A9', '#FFFFFF']]],
      ['Bendito Caramelo', 'brigadeiros e trufas', 'DM Serif Display', 'Josefin Sans', 'brigadeiro', ['losangos', 'bolinhas'], [['#E9C46A', '#3D2B1F', '#A0522D', '#FFF1D6', '#FFF9EE'], ['#2A1A12', '#F6E7CB', '#E9A86B', '#C97C5D', '#FAF1E4']]],
      ['Doce Lírio', 'confeitaria artesanal', 'Pacifico', 'Quicksand', 'cupcake', ['confete', 'bolinhas'], [['#F7C6D0', '#6B2737', '#E86A92', '#FFE8A3', '#FFF8F1'], ['#FFE3EC', '#7A1F3D', '#F49AC1', '#9AD5CA', '#FFFFFF']]],
      ['Mimo de Açúcar', 'doces finos feitos à mão', 'Great Vibes', 'Josefin Sans', 'coracao', ['xadrez', 'escamas'], [['#B8E0D2', '#3D405B', '#F2CC8F', '#E07A5F', '#FFFDF6'], ['#FCE1E4', '#5E3A4A', '#DAA0B4', '#BFD8BD', '#FFFFFF']]],
      ['Brisa de Calda', 'brigaderia gourmet', 'Lobster', 'Poppins', 'brigadeiro', ['bolinhas', 'ondas'], [['#5C3A2E', '#FFF1E0', '#E8A87C', '#F6D6AD', '#FFF6EA'], ['#3E2723', '#FCE4EC', '#F48FB1', '#FFCC80', '#FFF8F0']]],
      ['Forno Cantiga', 'biscoitos e bolos caseiros', 'Fredoka', 'Quicksand', 'estrela', ['listras', 'confete'], [['#FFD6A5', '#6D4C41', '#FF8C61', '#CAFFBF', '#FFFBF2'], ['#FDFFB6', '#4E4637', '#FFADAD', '#A0C4FF', '#FFFFFF']]],
      ['Nuvem de Confeito', 'pâtisserie de bairro', 'DM Serif Display', 'Josefin Sans', 'macaron', ['escamas', 'losangos'], [['#E4D9FF', '#2E2A5A', '#FF9EBB', '#B5EAD7', '#FFFFFF'], ['#D4F1F4', '#1F4E5F', '#F7A9A8', '#FCEFB4', '#FFFFFF']]],
    ],
    choco: [
      ['Cacau do Vale Fundo', 'chocolate de origem', 'Playfair Display', 'Montserrat', 'cacau', ['losangos', 'listras'], [['#3B2418', '#F3E3C3', '#C8963E', '#8C4A2F', '#F7EBD3'], ['#4A1C1C', '#FBE9D0', '#D4A373', '#E9C46A', '#FFF5E6']]],
      ['Bombonier Lua Cheia', 'bombons recheados', 'Cinzel', 'Josefin Sans', 'lua', ['estrelas', 'bolinhas'], [['#1D2A44', '#F5E6C8', '#D9A441', '#7B5E3B', '#FFF7E8'], ['#2B193D', '#F8E1C2', '#C59D5F', '#9A6F8A', '#FFF6EC']]],
      ['Trufa & Prosa', 'trufas artesanais', 'Sacramento', 'Poppins', 'coracao', ['xadrez', 'ondas'], [['#6F4E37', '#FFF4E6', '#F4A6A6', '#C9A66B', '#FFF9F0'], ['#2F1B12', '#FCEBD5', '#E07A5F', '#81B29A', '#FFF7EC']]],
    ],
    pizza: [
      ['Forno Ventura', 'pizza de fermentação lenta', 'Abril Fatface', 'Oswald', 'pizza', ['xadrez', 'listras'], [['#F4EBD9', '#B3261E', '#2E7D32', '#F2A541', '#FFFFFF'], ['#FFF3E0', '#1B5E20', '#C62828', '#FFB300', '#FFFFFF']]],
      ['Pizzaria Lenha Mansa', 'forno a lenha desde sempre', 'Righteous', 'Oswald', 'pizza', ['ondas', 'bolinhas'], [['#1F1F1F', '#F9E0B0', '#E4572E', '#F3A712', '#FFF4DE'], ['#2D3A2E', '#F7EBD3', '#E85D3F', '#E9C46A', '#FFF8EA']]],
      ['Nona Tereza Pizzas', 'receita de família', 'Lobster', 'Josefin Sans', 'folha', ['xadrez', 'losangos'], [['#FAF3E3', '#8E1B1B', '#3A7D44', '#E9B44C', '#FFFFFF']]],
    ],
    lanche: [
      ['Tacho Quente', 'salgados na hora', 'Archivo Black', 'Poppins', 'batata', ['bolinhas', 'zigue'], [['#FF7F11', '#1F1300', '#FFE8C2', '#2B9348', '#FFF7EB'], ['#FFE8C2', '#3A1F04', '#FF7F11', '#D62828', '#FFFFFF']]],
      ['Brasa da Esquina', 'burger na chapa', 'Bebas Neue', 'Oswald', 'burger', ['zigue', 'bolinhas'], [['#FFC93C', '#2B2B2B', '#E8442E', '#FFFFFF', '#FFF8E1'], ['#E8442E', '#FFF3D6', '#FFC93C', '#2B2B2B', '#FFF8E7']]],
      ['Lanche do Quintal', 'porções e petiscos', 'Fredoka', 'Poppins', 'batata', ['listras', 'confete'], [['#FFE066', '#3D2C2E', '#F25F5C', '#247BA0', '#FFFDF0'], ['#70C1B3', '#1B2D2A', '#FFE066', '#F25F5C', '#FFFFFF']]],
      ['Pipoca Faísca', 'estoura de alegria', 'Righteous', 'Quicksand', 'estrela', ['listras', 'estrelas'], [['#D7263D', '#FFFFFF', '#FFD23F', '#1B998B', '#FFFDF5'], ['#2E86AB', '#FFFFFF', '#F6AE2D', '#F26419', '#FFFDF5']]],
      ['Chapa Norte', 'sanduíches e fritas', 'Archivo Black', 'Space Grotesk', 'burger', ['xadrez', 'zigue'], [['#1E1E24', '#F4F1DE', '#F2A541', '#E4572E', '#FAF6EA']]],
    ],
    cafe: [
      ['Café Aurora Rasa', 'torra clara, manhã calma', 'DM Serif Display', 'Josefin Sans', 'xicara', ['ondas', 'graos'], [['#E9DCC9', '#3E2C23', '#B5651D', '#7F9172', '#FFFAF2'], ['#2F3E46', '#F1E3CF', '#D4A373', '#84A98C', '#FAF4EA']]],
      ['Grão do Morro Alto', 'cafés especiais', 'Cinzel', 'Montserrat', 'grao', ['graos', 'losangos'], [['#1B4332', '#F1FAEE', '#D9B26F', '#95D5B2', '#F8F4E8'], ['#5A3E36', '#F5EBDD', '#E3B23C', '#A7C4A0', '#FFF8EE']]],
      ['Folha Lenta', 'chás e infusões', 'Sacramento', 'Quicksand', 'folha', ['folhas', 'bolinhas'], [['#DDE5B6', '#283618', '#BC6C25', '#A98467', '#FEFAE0'], ['#CDE7E1', '#1F3B37', '#E9A178', '#F6D186', '#FFFFFF']]],
    ],
    cosm: [
      ['Argila & Alecrim', 'sabonetes artesanais', 'Josefin Sans', 'Quicksand', 'folha', ['folhas', 'linhas'], [['#E3D5CA', '#3E4A3D', '#8A9A5B', '#D5BDAF', '#FFFFFF'], ['#C9D6C3', '#2F3E2E', '#F2E8CF', '#A68A64', '#FFFFFF']]],
      ['Amêndoa Calma', 'cosmética natural', 'Playfair Display', 'Josefin Sans', 'flor', ['folhas', 'arcos'], [['#F3E5DC', '#4A3B35', '#C9A27E', '#A3B18A', '#FFFCF8'], ['#E8D5E0', '#3F2E3E', '#B48291', '#DCC7AA', '#FFFFFF']]],
      ['Orvalho Nove', 'cuidado diário', 'Josefin Sans', 'Quicksand', 'gota', ['arcos', 'listras'], [['#DCEBF2', '#1E3A4C', '#7FB3D5', '#F4D6CC', '#FFFFFF'], ['#F6EEE3', '#2E2E2E', '#D8A48F', '#B5C9C3', '#FFFFFF']]],
      ['Casa Malva Velas', 'velas e aromas', 'Cinzel', 'Montserrat', 'chama', ['losangos', 'arcos'], [['#5E4B56', '#F7EDE2', '#E0B1CB', '#BE95C4', '#FBF5EF'], ['#2D3142', '#F4EBDC', '#E0A458', '#BFC0C0', '#FAF6EF']]],
      ['Pétala Ruiva', 'maquiagem e beleza', 'Great Vibes', 'Poppins', 'brilho', ['bolinhas', 'arcos'], [['#F9D5D3', '#5B1A2A', '#D1495B', '#EDAE49', '#FFFFFF'], ['#1C1C1C', '#F5E6E8', '#D4A5A5', '#C9A227', '#FAF3F0']]],
    ],
    joia: [
      ['Ourivesaria Pedra d’Água', 'peças feitas à mão', 'Playfair Display', 'Montserrat', 'gema', ['arcos', 'linhas'], [['#F5EFE6', '#2C2C2C', '#B5838D', '#E5989B', '#FFFFFF'], ['#0B3D2E', '#F4EFE3', '#D4AF37', '#7CA982', '#FBF8F1']]],
      ['Atelier Seixo', 'joias autorais', 'Cinzel', 'Montserrat', 'gema', ['losangos', 'linhas'], [['#14213D', '#F5F0E6', '#C9A227', '#8D99AE', '#FBF8F1'], ['#F2EDE4', '#2B2B2B', '#B08D57', '#D6CFC4', '#FFFFFF']]],
      ['Lua Prateada', 'semijoias e presentes', 'Playfair Display', 'Josefin Sans', 'brilho', ['linhas', 'estrelas'], [['#2E3440', '#ECEFF4', '#B48EAD', '#D8DEE9', '#F8F9FB'], ['#EADCD2', '#3B2F2F', '#A47148', '#FFFFFF', '#FFFFFF']]],
    ],
    moda: [
      ['Linho & Lua', 'roupas leves', 'DM Serif Display', 'Space Grotesk', 'lua', ['linhas', 'arcos'], [['#EFE7DA', '#2F2F2F', '#C47F5A', '#7D8F69', '#FFFFFF'], ['#22333B', '#EAE0D5', '#C6AC8F', '#5E503F', '#F6F1EA']]],
      ['Ventania Moda', 'moda que se move', 'Bebas Neue', 'Montserrat', 'onda', ['zigue', 'listras'], [['#F25C54', '#FFFFFF', '#F7B267', '#355070', '#FFF7F0'], ['#355070', '#FFFFFF', '#EAAC8B', '#E56B6F', '#F7F4EF']]],
      ['Sola de Ipê', 'calçados e acessórios', 'Archivo Black', 'Poppins', 'estrela', ['xadrez', 'bolinhas'], [['#FFD166', '#073B4C', '#EF476F', '#06D6A0', '#FFFBF0']]],
    ],
    festa: [
      ['Confete Mirim', 'festas que ficam na memória', 'Fredoka', 'Quicksand', 'balao', ['confete', 'estrelas'], [['#A0E7E5', '#2D3047', '#FF6F91', '#FFC75F', '#FFFFFF'], ['#FFC6FF', '#3A0CA3', '#4CC9F0', '#FFD60A', '#FFFFFF']]],
      ['Festa no Varal', 'lembrancinhas personalizadas', 'Amatic SC', 'Poppins', 'bandeirinha', ['bandeiras', 'bolinhas'], [['#FFF1D0', '#2B2D42', '#EF233C', '#06AED5', '#FFFFFF'], ['#CAF0F8', '#03045E', '#FB8500', '#FFB703', '#FFFFFF']]],
      ['Laço de Fita Azul', 'presentes com carinho', 'Dancing Script', 'Josefin Sans', 'presente', ['listras', 'confete'], [['#E63946', '#FFFFFF', '#F1FAEE', '#A8DADC', '#FFF6F6'], ['#2A9D8F', '#FFFFFF', '#E9C46A', '#F4A261', '#FFFBF2']]],
    ],
    natal: [
      ['Sino de Neve', 'fim de ano em família', 'Dancing Script', 'Josefin Sans', 'arvore', ['flocos', 'xadrez'], [['#F8F4EC', '#7F1D1D', '#15803D', '#D4AF37', '#FFFFFF']]],
      ['Noite de Pinho', 'presentes de fim de ano', 'Cinzel', 'Josefin Sans', 'arvore', ['estrelas', 'flocos'], [['#14532D', '#FEF3C7', '#DC2626', '#FBBF24', '#FFFBEB'], ['#7F1D1D', '#FEF3C7', '#FBBF24', '#16A34A', '#FFF8EA']]],
      ['Estrela do Sótão', 'feito para o Natal', 'Great Vibes', 'Montserrat', 'estrela', ['flocos', 'listras'], [['#1E3A5F', '#F8F1E5', '#D4AF37', '#B91C1C', '#FFFBF3']]],
    ],
    bebida: [
      ['Adega Pedra Lisa', 'vinhos de pequenos produtores', 'Playfair Display', 'Montserrat', 'uva', ['linhas', 'losangos'], [['#4A0E1F', '#F3E9DC', '#C9A227', '#8C2F39', '#FAF3EA'], ['#1F2421', '#EDE6D6', '#B08D57', '#5C2A35', '#F6F1E6']]],
      ['Alambique Ipê Branco', 'cachaça envelhecida', 'Abril Fatface', 'Oswald', 'folha', ['listras', 'linhas'], [['#E9DFC8', '#2E2A24', '#A0522D', '#556B2F', '#FFFAF0']]],
      ['Lúpulo da Ladeira', 'cerveja artesanal', 'Bebas Neue', 'Space Grotesk', 'garrafa', ['zigue', 'bolinhas'], [['#F2B134', '#1D1D1B', '#ED553B', '#FFFFFF', '#FFF8E6'], ['#2F4858', '#F6F1E9', '#F6AE2D', '#86BBD8', '#FBF7F0']]],
    ],
    horta: [
      ['Horta Vizinha', 'do pé direto pra você', 'Amatic SC', 'Quicksand', 'folha', ['folhas', 'bolinhas'], [['#C7E9B0', '#1B4332', '#F28C28', '#FFD166', '#FFFDF5'], ['#FFF3B0', '#335C67', '#E09F3E', '#9E2A2B', '#FFFFFF']]],
      ['Sítio Capim Doce', 'orgânicos da serra', 'Caveat', 'Poppins', 'sol', ['listras', 'folhas'], [['#E9F5DB', '#344E41', '#A3B18A', '#F4A259', '#FFFFFF']]],
      ['Jardim Quintal Lilás', 'plantas e flores', 'Dancing Script', 'Josefin Sans', 'flor', ['folhas', 'arcos'], [['#FFE5EC', '#2D6A4F', '#FB6F92', '#95D5B2', '#FFFFFF']]],
    ],
    pet: [
      ['Bigode & Rabo', 'mimos para pets', 'Righteous', 'Poppins', 'pata', ['bolinhas', 'zigue'], [['#FFE066', '#2B2D42', '#EF476F', '#118AB2', '#FFFFFF']]],
      ['Focinho Bom', 'petiscos naturais', 'Fredoka', 'Quicksand', 'pata', ['patas', 'bolinhas'], [['#FFB4A2', '#3D405B', '#81B29A', '#F2CC8F', '#FFFFFF'], ['#90E0EF', '#023E8A', '#FFB703', '#FB8500', '#FFFFFF']]],
    ],
    papel: [
      ['Papel Pardo Estúdio', 'impressos com afeto', 'DM Serif Display', 'Space Grotesk', 'lapis', ['linhas', 'arcos'], [['#E9DCC9', '#2F2A24', '#D1495B', '#00798C', '#FFFFFF'], ['#00798C', '#FFFFFF', '#EDAE49', '#D1495B', '#F4FBFC']]],
      ['Papelaria Lápis Torto', 'papelaria afetiva', 'Caveat', 'Quicksand', 'lapis', ['xadrez', 'linhas'], [['#FFF3C4', '#2E3A59', '#FF7B54', '#4D96FF', '#FFFFFF'], ['#D3F8E2', '#22223B', '#F694C1', '#EDE7B1', '#FFFFFF']]],
      ['Bloco Tinteiro', 'cartões e convites', 'Josefin Sans', 'Space Grotesk', 'estrela', ['bolinhas', 'zigue'], [['#E4C1F9', '#2B2D42', '#FF99C8', '#A9DEF9', '#FFFFFF'], ['#FCF6BD', '#3D348B', '#F18701', '#7678ED', '#FFFFFF']]],
    ],
    tech: [
      ['Circuito Quieto', 'acessórios eletrônicos', 'Space Grotesk', 'Montserrat', 'raio', ['grade', 'linhas'], [['#0F172A', '#E2E8F0', '#22D3EE', '#A78BFA', '#F1F5F9'], ['#E2E8F0', '#0F172A', '#2563EB', '#10B981', '#FFFFFF']]],
      ['Volta Clara', 'luz e energia', 'Righteous', 'Poppins', 'lampada', ['grade', 'arcos'], [['#FDE68A', '#1F2937', '#F97316', '#3B82F6', '#FFFDF2']]],
    ],
    envio: [
      ['Caixote Azul', 'sua loja online', 'Archivo Black', 'Space Grotesk', 'caixa', ['setas', 'listras'], [['#3A86FF', '#FFFFFF', '#FFBE0B', '#FB5607', '#F5F8FF'], ['#FFBE0B', '#1D1D1D', '#3A86FF', '#FFFFFF', '#FFFCF0']]],
      ['Entrega Colibri', 'chegou com carinho', 'Righteous', 'Quicksand', 'passaro', ['ondas', 'bolinhas'], [['#06D6A0', '#073B4C', '#FFD166', '#EF476F', '#F2FFF9'], ['#FF6B6B', '#FFFFFF', '#FFE66D', '#4ECDC4', '#FFF6F6']]],
      ['Oficina Prumo', 'feito para durar', 'Bebas Neue', 'Oswald', 'caixa', ['zigue', 'grade'], [['#C9A27A', '#1E1E1E', '#E63946', '#F1FAEE', '#F3E8DA']]],
      ['Mercadinho Vento Sul', 'do nosso estoque pra sua casa', 'Fredoka', 'Poppins', 'sol', ['listras', 'setas'], [['#FFFFFF', '#2B2D42', '#EF233C', '#8D99AE', '#FFFFFF'], ['#264653', '#FFFFFF', '#E9C46A', '#E76F51', '#F7F7F2']]],
    ],
    saude: [
      ['Farmácia Ponte Verde', 'cuidado de bairro', 'Quicksand', 'Montserrat', 'gota', ['linhas', 'bolinhas'], [['#E8F4F0', '#14532D', '#2BAE66', '#A7D7C5', '#FFFFFF'], ['#EEF4FB', '#1E3A5F', '#3B82F6', '#A5C8F0', '#FFFFFF']]],
      ['Vitalis do Cerrado', 'suplementos naturais', 'Space Grotesk', 'Poppins', 'folha', ['arcos', 'grade'], [['#FFF4E0', '#3D2C1E', '#E07A2F', '#7FB069', '#FFFFFF'], ['#1F2937', '#F9FAFB', '#34D399', '#FBBF24', '#F3F4F6']]],
    ],
    brinquedo: [
      ['Pião Colorido', 'brinquedos que duram', 'Fredoka', 'Quicksand', 'estrela', ['confete', 'xadrez'], [['#FFD23F', '#1B1B3A', '#EE4266', '#3BCEAC', '#FFFFFF'], ['#3BCEAC', '#1B1B3A', '#FFD23F', '#EE4266', '#FFFFFF']]],
      ['Caixola de Jogos', 'diversão de mesa', 'Righteous', 'Poppins', 'balao', ['zigue', 'bolinhas'], [['#5B5F97', '#FFFFFF', '#FFC145', '#FF6B6C', '#F8F7FF'], ['#FF6B6C', '#FFFFFF', '#FFC145', '#5B5F97', '#FFF6F6']]],
    ],
    casa: [
      ['Casa Tamarindo', 'artigos para casa', 'DM Serif Display', 'Josefin Sans', 'folha', ['arcos', 'losangos'], [['#F4A261', '#264653', '#2A9D8F', '#E9C46A', '#FFF8F0'], ['#E9EDC9', '#3A5A40', '#D4A373', '#CCD5AE', '#FFFFFF']]],
      ['Varanda Clara', 'utilidades do dia a dia', 'Josefin Sans', 'Quicksand', 'sol', ['listras', 'grade'], [['#F1FAEE', '#1D3557', '#E63946', '#A8DADC', '#FFFFFF'], ['#FFE8D6', '#3F3A36', '#CB997E', '#A5A58D', '#FFFFFF']]],
      ['Prumo & Prego', 'ferragens e reparos', 'Bebas Neue', 'Oswald', 'caixa', ['zigue', 'grade'], [['#F2C14E', '#1E1E1E', '#2D3142', '#FFFFFF', '#FFF8E1']]],
    ],
    mercearia: [
      ['Empório Cantareira', 'mercearia fina', 'Abril Fatface', 'Josefin Sans', 'grao', ['listras', 'losangos'], [['#F3E9D2', '#3B2F2F', '#C1121F', '#669BBC', '#FFFFFF'], ['#264653', '#FFF8E7', '#E9C46A', '#E76F51', '#FFFBF2']]],
      ['Armazém Rio Manso', 'do campo para a mesa', 'Amatic SC', 'Poppins', 'folha', ['xadrez', 'listras'], [['#FEFAE0', '#283618', '#BC6C25', '#DDA15E', '#FFFFFF'], ['#C1121F', '#FFF3E0', '#FDF0D5', '#003049', '#FFF8F0']]],
      ['Sabor de Vila', 'feito como antigamente', 'Lobster', 'Quicksand', 'sol', ['bolinhas', 'ondas'], [['#FFE5B4', '#5C3D2E', '#E07A5F', '#81B29A', '#FFFFFF']]],
    ],
    geral: [
      ['Embrulho Bom', 'presentes e utilidades', 'Dancing Script', 'Poppins', 'presente', ['bolinhas', 'listras'], [['#F1C0E8', '#3D2C8D', '#90DBF4', '#FBF8CC', '#FFFFFF'], ['#CFBAF0', '#2B2D42', '#FFCFD2', '#98F5E1', '#FFFFFF']]],
      ['Loja Sete Ventos', 'variedades', 'Righteous', 'Quicksand', 'estrela', ['zigue', 'confete'], [['#8ECAE6', '#023047', '#FB8500', '#FFB703', '#FFFFFF']]],
      ['Ateliê Ponto Cruz', 'feito à mão com calma', 'Sacramento', 'Josefin Sans', 'coracao', ['xadrez', 'bolinhas'], [['#FAE1DD', '#5E3023', '#C08497', '#B0C4B1', '#FFFFFF']]],
    ],
  };
  function hash(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function rng(seed) { let a = seed || 1; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function tema(nome, cat) {
    const n = (nome || '').toLowerCase();
    for (const [t, re] of TEMAS) if (re.test(n)) return t;
    const porCat = { 'Caixas de envio': 'envio', 'Papelão ondulado': 'envio', 'Alimentos': 'mercearia', 'Envelopes': 'papel', 'Caixa surpresa': 'festa',
      'Sacolas': 'moda', 'Gaveta': 'joia', 'Travesseiro': 'festa' };
    return porCat[cat] || 'geral';
  }
  const AFIN = [[/vinho|taça/, 'Adega Pedra Lisa'], [/cachaça|licor|whisky/, 'Alambique Ipê Branco'], [/cerveja|long ?neck|chopp/, 'Lúpulo da Ladeira'], [/pipoca/, 'Pipoca Faísca'],
    [/(^|[^a-zà-ú])chás?($|[^a-zà-ú])|infus|sachê/, 'Folha Lenta'], [/\bvelas?\b|aromat|difusor|incenso/, 'Casa Malva Velas'], [/bato[mn]|maquiag|rímel|blush|pincé/, 'Pétala Ruiva'], [/sabonete/, 'Argila & Alecrim'],
    [/brigadeir|trufa/, 'Bendito Caramelo'], [/hamb|burger/, 'Chapa Norte'], [/salgad|coxinha|pastel/, 'Tacho Quente'], [/flores|buquê|planta|suculent|muda/, 'Jardim Quintal Lilás'], [/semente|orgânic|verdura|legume|feira/, 'Horta Vizinha']];
  window.MtKit = function (id, nome, cat, forcar) {
    const t = forcar || tema(nome, cat), lista = K[t] || K.geral, h = hash(id + '|' + nome), n = (nome || '').toLowerCase();
    const af = AFIN.find(([re, nm]) => re.test(n) && lista.some(x => x[0] === nm));
    const k = af ? lista.find(x => x[0] === af[1]) : lista[h % lista.length], pal = k[6][(h >>> 8) % k[6].length], r = rng(h);
    return { tema: t, nome: k[0], slogan: k[1], f1: k[2], f2: k[3], icone: k[4], padrao: k[5][(h >>> 4) % k[5].length],
      bg: pal[0], tinta: pal[1], d1: pal[2], d2: pal[3], et: pal[4], seed: h, r,
      estilo: ['selo', 'faixa', 'centro', 'canto'][(h >>> 12) % 4] };
  };
  window.MtKitsTodos = K;

  // ---------- ícones (vetor simples, caixa 100×100 centrada em 0,0) ----------
  const ICO = {
    cupcake(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(-30, 0); c.lineTo(30, 0); c.lineTo(22, 40); c.lineTo(-22, 40); c.closePath(); c.fill();
      c.fillStyle = k.et; c.beginPath(); c.arc(-15, -5, 18, 0, 7); c.arc(15, -5, 18, 0, 7); c.arc(0, -22, 20, 0, 7); c.fill(); c.fillStyle = k.d2; c.beginPath(); c.arc(0, -42, 7, 0, 7); c.fill(); },
    coracao(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(0, 35); c.bezierCurveTo(-60, -5, -30, -50, 0, -20); c.bezierCurveTo(30, -50, 60, -5, 0, 35); c.fill(); },
    brigadeiro(c, k) { c.fillStyle = k.d2; c.beginPath(); c.moveTo(-36, 10); c.lineTo(36, 10); c.lineTo(26, 38); c.lineTo(-26, 38); c.fill(); c.fillStyle = k.d1; c.beginPath(); c.arc(0, -6, 30, 0, 7); c.fill();
      c.fillStyle = k.et; for (let i = 0; i < 9; i++) { const a = i * 2.3; c.fillRect(Math.cos(a) * 18 - 2, -6 + Math.sin(a) * 18 - 5, 4, 9); } },
    estrela(c, k) { c.fillStyle = k.d1; c.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 18 : 42, a = -Math.PI / 2 + i * Math.PI / 5; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.fill(); },
    macaron(c, k) { c.fillStyle = k.d1; c.beginPath(); c.ellipse(0, -14, 40, 16, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(0, 16, 40, 16, 0, 0, 7); c.fill(); c.fillStyle = k.et; c.fillRect(-36, -4, 72, 10); },
    cacau(c, k) { c.fillStyle = k.d1; c.beginPath(); c.ellipse(0, 0, 24, 44, 0.5, 0, 7); c.fill(); c.strokeStyle = k.et; c.lineWidth = 3; for (let i = -2; i <= 2; i++) { c.beginPath(); c.ellipse(0, 0, 8 + Math.abs(i) * 6, 40, 0.5, -1.2, 1.2); c.stroke(); } },
    lua(c, k) { c.fillStyle = k.d1; c.beginPath(); c.arc(0, 0, 40, 0.35 * Math.PI, 1.65 * Math.PI, false); c.arc(18, -12, 34, -0.42 * Math.PI, 0.86 * Math.PI, true); c.closePath(); c.fill(); },
    pizza(c, k) { c.fillStyle = k.d2; c.beginPath(); c.moveTo(0, 44); c.lineTo(-38, -30); c.quadraticCurveTo(0, -50, 38, -30); c.closePath(); c.fill(); c.fillStyle = k.d1; [[-10, -18], [12, -10], [0, 12], [-14, 2]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 7, 0, 7); c.fill(); }); },
    folha(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(0, 44); c.bezierCurveTo(-50, 0, -20, -40, 0, -46); c.bezierCurveTo(20, -40, 50, 0, 0, 44); c.fill(); c.strokeStyle = k.et; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 44); c.lineTo(0, -40); c.stroke(); },
    burger(c, k) { c.fillStyle = k.d2; c.beginPath(); c.arc(0, -6, 40, Math.PI, 0); c.fill(); c.fillStyle = k.d1; c.fillRect(-42, -2, 84, 12); c.fillStyle = '#7A4A2A'; c.fillRect(-40, 12, 80, 12); c.fillStyle = k.d2; c.fillRect(-40, 26, 80, 12); },
    batata(c, k) { c.fillStyle = k.d2; for (let i = -3; i <= 3; i++) c.fillRect(i * 9 - 3, -40 + Math.abs(i) * 5, 7, 50); c.fillStyle = k.d1; c.beginPath(); c.moveTo(-32, -2); c.lineTo(32, -2); c.lineTo(24, 42); c.lineTo(-24, 42); c.fill(); },
    xicara(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(-34, -14); c.lineTo(26, -14); c.lineTo(20, 30); c.lineTo(-28, 30); c.fill(); c.strokeStyle = k.d1; c.lineWidth = 7; c.beginPath(); c.arc(30, 4, 11, -1.4, 1.6); c.stroke();
      c.strokeStyle = k.d2; c.lineWidth = 4; [-14, 0, 14].forEach(x => { c.beginPath(); c.moveTo(x - 4, -22); c.bezierCurveTo(x + 6, -32, x - 8, -38, x + 2, -48); c.stroke(); }); },
    grao(c, k) { c.fillStyle = k.d1; c.beginPath(); c.ellipse(0, 0, 28, 40, 0.4, 0, 7); c.fill(); c.strokeStyle = k.et; c.lineWidth = 4; c.beginPath(); c.moveTo(-8, -34); c.bezierCurveTo(14, -10, -14, 10, 8, 34); c.stroke(); },
    flor(c, k) { c.fillStyle = k.d1; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; c.beginPath(); c.ellipse(Math.cos(a) * 22, Math.sin(a) * 22, 16, 10, a, 0, 7); c.fill(); } c.fillStyle = k.d2; c.beginPath(); c.arc(0, 0, 11, 0, 7); c.fill(); },
    gota(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(0, -46); c.bezierCurveTo(30, -10, 34, 10, 30, 18); c.arc(0, 18, 30, 0, Math.PI); c.bezierCurveTo(-34, 10, -30, -10, 0, -46); c.fill(); },
    chama(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(0, -46); c.bezierCurveTo(34, -6, 26, 40, 0, 40); c.bezierCurveTo(-26, 40, -34, -6, 0, -46); c.fill(); c.fillStyle = k.d2; c.beginPath(); c.moveTo(0, -10); c.bezierCurveTo(14, 8, 12, 32, 0, 32); c.bezierCurveTo(-12, 32, -14, 8, 0, -10); c.fill(); },
    brilho(c, k) { c.fillStyle = k.d1; const st = (x, y, r) => { c.beginPath(); c.moveTo(x, y - r); c.quadraticCurveTo(x, y, x + r, y); c.quadraticCurveTo(x, y, x, y + r); c.quadraticCurveTo(x, y, x - r, y); c.quadraticCurveTo(x, y, x, y - r); c.fill(); }; st(-6, 4, 38); c.fillStyle = k.d2; st(28, -28, 16); },
    gema(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(-40, -12); c.lineTo(-22, -34); c.lineTo(22, -34); c.lineTo(40, -12); c.lineTo(0, 40); c.closePath(); c.fill(); c.strokeStyle = k.et; c.lineWidth = 3; c.beginPath(); c.moveTo(-40, -12); c.lineTo(40, -12); c.moveTo(-14, -12); c.lineTo(0, 40); c.lineTo(14, -12); c.stroke(); },
    onda(c, k) { c.strokeStyle = k.d1; c.lineWidth = 9; c.lineCap = 'round'; [-16, 4, 24].forEach(y => { c.beginPath(); c.moveTo(-40, y); c.bezierCurveTo(-20, y - 18, 0, y + 18, 20, y); c.quadraticCurveTo(30, y - 9, 40, y); c.stroke(); }); },
    balao(c, k) { c.strokeStyle = k.tinta; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 18); c.quadraticCurveTo(8, 34, 0, 48); c.stroke(); c.fillStyle = k.d1; c.beginPath(); c.ellipse(-14, -12, 22, 28, -0.2, 0, 7); c.fill(); c.fillStyle = k.d2; c.beginPath(); c.ellipse(16, -6, 20, 26, 0.25, 0, 7); c.fill(); },
    bandeirinha(c, k) { c.strokeStyle = k.tinta; c.lineWidth = 2; c.beginPath(); c.moveTo(-46, -24); c.quadraticCurveTo(0, -6, 46, -24); c.stroke(); [k.d1, k.d2, k.d1, k.d2].forEach((col, i) => { const x = -36 + i * 24; c.fillStyle = col; c.beginPath(); c.moveTo(x - 10, -18 + (i % 3 ? 4 : 0)); c.lineTo(x + 10, -18 + (i % 3 ? 4 : 0)); c.lineTo(x, 16); c.fill(); }); },
    presente(c, k) { c.fillStyle = k.d1; c.fillRect(-34, -10, 68, 48); c.fillStyle = k.d2; c.fillRect(-38, -22, 76, 14); c.fillRect(-6, -22, 12, 60); c.strokeStyle = k.d2; c.lineWidth = 6; c.beginPath(); c.ellipse(-12, -30, 12, 7, 0.4, 0, 7); c.ellipse(12, -30, 12, 7, -0.4, 0, 7); c.stroke(); },
    arvore(c, k) { c.fillStyle = k.d2; c.fillRect(-6, 26, 12, 16); c.fillStyle = k.tinta; c.beginPath(); c.moveTo(0, -44); c.lineTo(34, 28); c.lineTo(-34, 28); c.fill(); c.fillStyle = k.d1; [[-8, 0], [10, 12], [-14, 18], [4, -16]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 4.5, 0, 7); c.fill(); }); },
    uva(c, k) { c.fillStyle = k.d1; [[0, 30], [-10, 14], [10, 14], [-20, -2], [0, -2], [20, -2], [-10, -18], [10, -18]].forEach(([x, y]) => { c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill(); }); c.fillStyle = k.d2; c.beginPath(); c.ellipse(10, -36, 14, 7, -0.5, 0, 7); c.fill(); },
    garrafa(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(-6, -46); c.lineTo(6, -46); c.lineTo(6, -24); c.quadraticCurveTo(18, -16, 18, -2); c.lineTo(18, 44); c.lineTo(-18, 44); c.lineTo(-18, -2); c.quadraticCurveTo(-18, -16, -6, -24); c.fill(); c.fillStyle = k.d2; c.fillRect(-18, 4, 36, 20); },
    sol(c, k) { c.fillStyle = k.d1; c.beginPath(); c.arc(0, 0, 20, 0, 7); c.fill(); c.strokeStyle = k.d1; c.lineWidth = 6; c.lineCap = 'round'; for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; c.beginPath(); c.moveTo(Math.cos(a) * 30, Math.sin(a) * 30); c.lineTo(Math.cos(a) * 42, Math.sin(a) * 42); c.stroke(); } },
    pata(c, k) { c.fillStyle = k.d1; c.beginPath(); c.ellipse(0, 14, 22, 18, 0, 0, 7); c.fill(); [[-26, -10], [-10, -26], [10, -26], [26, -10]].forEach(([x, y]) => { c.beginPath(); c.ellipse(x, y, 8, 11, x / 60, 0, 7); c.fill(); }); },
    lapis(c, k) { c.save(); c.rotate(-0.7); c.fillStyle = k.d1; c.fillRect(-12, -36, 24, 58); c.fillStyle = k.d2; c.fillRect(-12, -46, 24, 10); c.fillStyle = '#F2D2A9'; c.beginPath(); c.moveTo(-12, 22); c.lineTo(12, 22); c.lineTo(0, 46); c.fill(); c.fillStyle = k.tinta; c.beginPath(); c.moveTo(-4, 38); c.lineTo(4, 38); c.lineTo(0, 46); c.fill(); c.restore(); },
    raio(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(8, -46); c.lineTo(-26, 6); c.lineTo(-2, 6); c.lineTo(-10, 46); c.lineTo(26, -8); c.lineTo(2, -8); c.closePath(); c.fill(); },
    lampada(c, k) { c.fillStyle = k.d1; c.beginPath(); c.arc(0, -10, 28, Math.PI * 0.8, Math.PI * 2.2); c.lineTo(10, 24); c.lineTo(-10, 24); c.fill(); c.fillStyle = k.tinta; c.fillRect(-10, 26, 20, 6); c.fillRect(-8, 34, 16, 5); },
    caixa(c, k) { c.fillStyle = k.d1; c.beginPath(); c.moveTo(0, -40); c.lineTo(38, -20); c.lineTo(0, 0); c.lineTo(-38, -20); c.fill(); c.fillStyle = k.d2; c.beginPath(); c.moveTo(-38, -20); c.lineTo(0, 0); c.lineTo(0, 44); c.lineTo(-38, 24); c.fill(); c.fillStyle = k.tinta; c.globalAlpha = .75; c.beginPath(); c.moveTo(38, -20); c.lineTo(0, 0); c.lineTo(0, 44); c.lineTo(38, 24); c.fill(); c.globalAlpha = 1; },
    passaro(c, k) { c.fillStyle = k.d1; c.beginPath(); c.ellipse(0, 6, 28, 18, -0.3, 0, 7); c.fill(); c.beginPath(); c.arc(22, -10, 12, 0, 7); c.fill(); c.fillStyle = k.d2; c.beginPath(); c.moveTo(32, -12); c.lineTo(50, -16); c.lineTo(32, -6); c.fill(); c.beginPath(); c.moveTo(-6, 0); c.quadraticCurveTo(-30, -40, 6, -30); c.fill(); },
  };
  // ---------- padrões de fundo ----------
  function padrao(c, k, W, H, u) {   // u = tamanho do módulo em px
    const r = rng(k.seed ^ 77); c.save();
    const cor = (a) => { c.globalAlpha = a; };
    switch (k.padrao) {
      case 'bolinhas': c.fillStyle = k.d1; cor(.35); for (let y = 0, j = 0; y < H + u; y += u, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { c.beginPath(); c.arc(x, y, u * .13, 0, 7); c.fill(); } break;
      case 'confete': { const cs = [k.d1, k.d2, k.et]; const n = W * H / (u * u) * 1.4; for (let i = 0; i < n; i++) { c.fillStyle = cs[i % 3]; cor(.8); c.save(); c.translate(r() * W, r() * H); c.rotate(r() * 6); c.fillRect(-u * .12, -u * .04, u * .24, u * .08); c.restore(); } break; }
      case 'listras': c.fillStyle = k.d1; cor(.28); for (let x = -H; x < W + H; x += u) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + u * .4, 0); c.lineTo(x + u * .4 + H, H); c.lineTo(x + H, H); c.fill(); } break;
      case 'xadrez': c.fillStyle = k.d1; cor(.18); for (let y = 0; y < H; y += u) c.fillRect(0, y, W, u / 2); for (let x = 0; x < W; x += u) c.fillRect(x, 0, u / 2, H); break;
      case 'escamas': c.strokeStyle = k.d1; c.lineWidth = u * .06; cor(.4); for (let y = 0, j = 0; y < H + u; y += u / 2, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { c.beginPath(); c.arc(x, y, u / 2, 0, Math.PI); c.stroke(); } break;
      case 'ondas': c.strokeStyle = k.d1; c.lineWidth = u * .08; cor(.35); for (let y = 0; y < H + u; y += u * .6) { c.beginPath(); for (let x = 0; x <= W + u; x += u / 4) c.lineTo(x, y + Math.sin(x / u * Math.PI * 2) * u * .12); c.stroke(); } break;
      case 'losangos': c.strokeStyle = k.d1; c.lineWidth = u * .05; cor(.35); for (let x = -H; x < W + H; x += u) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + H, H); c.moveTo(x + H, 0); c.lineTo(x, H); c.stroke(); } break;
      case 'linhas': c.strokeStyle = k.d1; c.lineWidth = u * .03; cor(.45); for (let y = 0; y < H; y += u * .5) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); } break;
      case 'zigue': c.strokeStyle = k.d1; c.lineWidth = u * .1; cor(.3); for (let y = 0; y < H + u; y += u * .8) { c.beginPath(); for (let x = 0, i = 0; x <= W + u; x += u / 2, i++) c.lineTo(x, y + (i % 2 ? u * .2 : 0)); c.stroke(); } break;
      case 'estrelas': c.fillStyle = k.d1; cor(.5); for (let y = 0, j = 0; y < H + u; y += u, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { c.save(); c.translate(x, y); c.scale(u / 260, u / 260); ICO.estrela(c, { d1: k.d1 }); c.restore(); } break;
      case 'flocos': c.strokeStyle = k.et; c.lineWidth = u * .03; cor(.55); for (let y = 0, j = 0; y < H + u; y += u, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { for (let a = 0; a < 3; a++) { c.beginPath(); c.moveTo(x + Math.cos(a) * u * .16, y + Math.sin(a) * u * .16); c.lineTo(x - Math.cos(a) * u * .16, y - Math.sin(a) * u * .16); c.stroke(); } } break;
      case 'folhas': for (let y = 0, j = 0; y < H + u; y += u, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { cor(.4); c.save(); c.translate(x, y); c.rotate((j + x / u) % 2 ? .6 : -.6); c.scale(u / 220, u / 220); ICO.folha(c, { d1: k.d1, et: k.bg }); c.restore(); } break;
      case 'graos': for (let y = 0, j = 0; y < H + u; y += u * .8, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { cor(.35); c.save(); c.translate(x, y); c.rotate(j % 2 ? .7 : -.4); c.scale(u / 260, u / 260); ICO.grao(c, { d1: k.d1, et: k.bg }); c.restore(); } break;
      case 'arcos': c.strokeStyle = k.d1; c.lineWidth = u * .05; cor(.35); for (let y = 0, j = 0; y < H + u; y += u, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { for (let s = 1; s <= 3; s++) { c.beginPath(); c.arc(x, y, u * .12 * s, Math.PI, 0); c.stroke(); } } break;
      case 'bandeiras': for (let y = u * .3, j = 0; y < H + u; y += u * 1.2, j++) { c.strokeStyle = k.tinta; c.lineWidth = u * .02; cor(.5); c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); for (let x = 0, i = 0; x < W; x += u * .4, i++) { c.fillStyle = [k.d1, k.d2, k.et][i % 3]; cor(.85); c.beginPath(); c.moveTo(x, y); c.lineTo(x + u * .3, y); c.lineTo(x + u * .15, y + u * .35); c.fill(); } } break;
      case 'patas': for (let y = 0, j = 0; y < H + u; y += u, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { cor(.3); c.save(); c.translate(x, y); c.rotate(j % 2 ? .4 : -.3); c.scale(u / 300, u / 300); ICO.pata(c, { d1: k.d1 }); c.restore(); } break;
      case 'grade': c.strokeStyle = k.d1; c.lineWidth = u * .025; cor(.35); for (let y = 0; y < H; y += u / 2) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); } for (let x = 0; x < W; x += u / 2) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); } c.fillStyle = k.d1; cor(.6); for (let y = 0; y < H; y += u) for (let x = 0; x < W; x += u) { c.beginPath(); c.arc(x, y, u * .05, 0, 7); c.fill(); } break;
      case 'setas': c.strokeStyle = k.d1; c.lineWidth = u * .07; cor(.3); for (let y = 0, j = 0; y < H + u; y += u * .7, j++) for (let x = (j % 2) * u / 2; x < W + u; x += u) { c.beginPath(); c.moveTo(x - u * .15, y - u * .12); c.lineTo(x, y); c.lineTo(x - u * .15, y + u * .12); c.stroke(); } break;
    }
    c.restore();
  }
  window.MtIcone = ICO; window.MtPadrao = padrao;
})();
