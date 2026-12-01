# TROIA – Pacdora (pacdora.com/pt) visto pelo Molderto
(30/11/2026 ~20h20, Chrome perfil Teen, conta grátis. Nada baixado, salvo ou comprado. Só referência interna – NADA disto vai para o site. Medidas no DOM/CSS a 1920 px.)

## 1. O "olhinho" 👀 ao lado do título
- É animação **Lottie** (lottie-web, renderer SVG) em `div.pac-ui-lottie-container`, logo depois de "embalagens". Não é CSS.
- Caixa 80 × 94 px, na altura da 1ª linha do H1 (~45–50 px de fonte). Composição 300×300, 2 olhos.
- Olho: elipse branca 128×208 com contorno preto 8 px; pupila preta 64×96. Cartoon preto e branco.
- **NÃO segue o mouse**, nem reage a hover/rolagem. Loop pré-gravado de 20 s (600 frames, 30 fps), autoplay.
  - Piscada: altura 208 → 0 → 208 em ~270 ms, a cada ~3 s.
  - Olhar: esquerda → direita (0,33 s), pausa ~5 s; para baixo, ~6 s; centro; esquerda de novo.
  - Aos ~14,6 s a pupila cresce a 120% e volta (~0,33 s), tipo "uau".
  - Easing ~ease-in-out simétrico; mudanças rápidas (~330 ms), pausas longas.
- Entra junto com o título (fade-up da seção 2).
- **Versão nossa (sugestão):** SVG inline próprio (olhos numa caixinha de papelão?), piscada `scaleY(1→0.05→1)` 250 ms a cada 3–4 s com atraso aleatório; pupila **seguindo o mouse** (mousemove + requestAnimationFrame, limite ~25% do raio) – diferencial; respeitar `prefers-reduced-motion`.

## 2. Rolagem: como os cards aparecem
- Elementos nascem com `.animation-opacity` (opacity 0); ao entrar na tela recebem `.box-animation` + `.opacity`.
- Keyframes: opacity 0 + translateY(30px) → opacity 1 + translateY(0). **1 s, ease**, uma vez só (não reverte). Sem escala/blur.
- Dispara quando o topo do card chega a ~0–30 px da borda de baixo da tela.
- Stagger ~200 ms entre cards, esquerda→direita, linha a linha (fila contínua entre fileiras). 84 elementos animados na home.
- **Para o Molderto:** IntersectionObserver (threshold .1, rootMargin "0px 0px -40px"), `transition: opacity .6s, transform .6s cubic-bezier(.2,.7,.2,1)`, translateY(24px), atraso i*80 ms (máx ~400 ms). Mais ágil que o deles.

## 3. Hover nos cards
- Estilo "neo-brutalista": borda fina escura + sombra dura sem desfoque.
- Cards de categoria (~358×200): fundo #F9F7FC, borda 1px #191919, raio 16 px, sem sombra em repouso; no hover `translate(-4px,-4px)` + `box-shadow: 4px 4px 0 #191919`, transição .15 s. Sem zoom na imagem. Cursor = SVG próprio (mãozinha) no site todo.
- Cards grandes do topo (~488×387): já com sombra dura em repouso; no hover o botão-seta do canto inverte (fundo escuro, seta branca). Card inteiro é `<a>`.
- **Versão nossa:** "levantar" 3–4 px com sombra dura na cor da marca, leve scale(1.03) na miniatura, 150–200 ms. Ideia própria: no hover a caixa 3D do card **abre a tampa** (só o Molderto tem o abrir/fechar em todos os modelos).

## 4. Por dentro: Pacdora × Molderto
**Eles têm:**
- Catálogo "3.000+ dielines" e "5.000+ mockups"; card mostra faca + 3D lado a lado; filtros por uso/tipo (FEFCO, dobráveis, bandeja, expositor, rígidas, envelopes); busca em linguagem natural.
- Editor de dieline: medidas mm/in, **material e espessura** (ex.: onda E), modo de medida (interna/externa/fábrica), legenda sangria/corte/vinco com cotas, marca d'água no grátis, mini-3D com slider abrir/fechar ao vivo; exporta **AI, PDF, DXF, SVG** e "3D mockup"; "Design Online"; compartilhar.
- Mockup: imagem 2K/4K/8K, **vídeo** 720p–2K, código HTML de incorporação, **link de compartilhamento 3D**.
- IA (foco deles): AI Design/Creation/Video/Background/Logo por créditos (50 grátis; 300/3.000/10.000).
- Preços USD anuais (Black Friday −35%): Lite $70/ano ($108), Pro $129/cadeira/ano ($199), Negócios $460/cadeira/ano ($708). Cartão (Stripe), PayPal, PayerMax. **Sem Pix.** Reembolso só se exportou < 3 vezes.
- Prova social: "4,9 ★", "4 milhões de usuários".

**Molderto já é melhor ou pode ser:**
- Pix e preço em R$ (eles: só dólar, cartão/PayPal).
- Português de verdade (o deles mistura pt-PT – "utilizador", "ficheiro" – com inglês).
- Catálogo maior (~6.600 modelos/medidas) e em pt/en/es.
- 3D abrir/fechar: empate; diferencial possível = 3D animado no card.

**Falta no Molderto (prioridades sugeridas):**
1. Exportar faca em **DXF e AI** (gráficas pedem).
2. **Material e espessura** com recálculo da faca (onda E/B, duplex).
3. Legenda/cores de corte/vinco/sangria e cotas na própria faca.
4. **Link para compartilhar o 3D** com o cliente.
5. Mockup em alta resolução e **vídeo curto girando**.
6. Busca por descrição em texto livre.
(IA generativa é o forte deles, mas cara de manter – pode esperar.)

## RESUMO PARA O PAULO
- O olhinho deles é animação pronta em loop (pisca a cada ~3 s, olha para os lados) e NÃO segue o mouse – o nosso pode seguir o cursor, em SVG próprio.
- Ao rolar, cada card sobe 30 px e aparece em 1 s, um a cada 0,2 s – dá para fazer mais rápido (0,6 s / 80 ms).
- Hover: card "levanta" 4 px com sombra preta sólida em 0,15 s – a nossa pode usar a cor Molderto e abrir a tampa da caixa 3D.
- Eles vencem em DXF/AI, material/espessura, link 3D, vídeo e IA; nós em Pix, R$, português e catálogo maior.
- Preço deles: US$ 70 a 460/ano, só cartão/PayPal – plano mensal em R$ com Pix é a nossa brecha.
