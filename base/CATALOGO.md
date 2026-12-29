# Catálogo da base — Mercadão de Carnes

> **REGRAS DA DONA (25/11/2026) — valem para todas as rotinas até ela mudar:**
> 1. **Todos os vídeos saem SEM SOM** (stories e reels): remover o áudio com `ffmpeg -an`.
> 2. **Imagens sempre as mais bonitas, mesmo que sejam da internet.** O feed tem que encantar. Se o material próprio não estiver à altura, use banco de imagens livre (Unsplash/Pexels) sem hesitar. Nada de produto embalado/congelado, carne crua em sacola, prato descartável, grama ou fundo bagunçado no feed. Preferir comida servida na tábua e close na brasa (ex.: frames das tábuas do video-30).
>    Foto da internet não pode ser apresentada como foto da casa ("nossa vitrine", "casa cheia hoje", "saiu agora da nossa brasa"). Nesses casos, usar material próprio.

> 3. **SÁBADO FECHA ÀS 19H30 (dona, 28/11).** Nada de story/post no sábado à noite chamando pra casa. Último story de sábado no máximo ~16h30 ("aberto até 19h30").
> 4. **Não repetir o mesmo tipo de story do sábado anterior** (ex.: música/roda no deck, mesma foto no mesmo horário). Conferir o sábado anterior no historico.md antes de montar.

> 6. **EXCEÇÃO À REGRA 1 (dona, 18/12): vídeos de CASA CHEIA / MÚSICA da noite (story 19h30, salão/deck cheio) saem COM SOM ambiente** (manter o áudio original, AAC). Todos os outros vídeos continuam SEM SOM.

> 5. **CAMPANHA CARDÁPIO DE NATAL 2026 (dona, 04/12) — de 05/12 até 23/12.** Exceção à regra "sem preço": o cardápio de Natal PODE sair com os preços, porque é material oficial aprovado pela dona. Detalhes, preços e grade em `base/campanhas/natal-2026/CAMPANHA.md`. Fora dessa campanha, continua valendo NADA DE PREÇO.

> 7. **NATAL 2026 (dona, 24/12):** 24/12 e 25/12 a casa abre só até **13h** (não 13h30). Sem espetinho em 24/12. Em 25/12 seguir a grade de feriado, mas falar "aberto até 13h" e não publicar nada depois das 12h.

> 8. **FIM DE ANO 2026 (dona, 28/12):** 31/12 (quinta) abre só até **13h**. A casa FECHA de 01/01 a 03/01 e volta em **04/01 (segunda)**. Em 31/12: grade de feriado (tudo de manhã, "aberto até 13h", nada depois das 12h). De 01/01 a 03/01: não chamar ninguém pra casa — no máximo um story de "fechados, voltamos dia 04/01". Avisar o fechamento nos stories de 29/12 a 31/12. **Arte pronta (aprovada para uso diário a pedido da dona):** `base/campanhas/fim-de-ano-2026/horario-fim-de-ano-story.jpg` (1080x1920) e `horario-fim-de-ano-feed.jpg` (1080x1350). Publicar 1 story por dia com ela de 28/12 a 03/01, no slot da manhã, além dos stories normais. De 01/01 a 03/01 usar a versão `horario-fim-de-ano-pos-virada-story.jpg` / `-pos-virada-feed.jpg` (sem "garanta até 31/12"), podendo publicar só ela (casa fechada). A partir de 04/01: não usar mais. **Ajuste (dona, 29/12): só republicar o story de horário quando o anterior SUMIR (24 h depois da última publicação dele) — conferir no historico.md/horário do commit em que ele saiu e agendar para logo depois que expirar, não no slot fixo da manhã.**

Material bruto para stories, feed e reels. Fotos em `base/fotos/`, vídeos em `base/videos/`.
Ao usar um item, registre em `historico.md` (data, formato, arquivo). Não repita o mesmo
item em menos de 7 dias.

## Fotos

| Arquivo | Conteúdo | Tipo | Uso |
|---|---|---|---|
| foto-03 | Espetinhos de carne e frango na brasa | foto crua | story/feed espetinho |
| foto-12, foto-37 | Espetinhos na tábua com farofa e maionese | foto crua | story espetinho / almoço |
| foto-17, foto-39 | Espetinho de carne na mão (grama ao fundo) | foto crua | story espetinho |
| foto-19, foto-30 | Espetinhos na tábua, cliente segurando | foto crua | prova social / espetinho |
| foto-27, foto-36 | Espetinhos de frango e coração na churrasqueira | foto crua | story espetinho (brasa) |
| foto-11 | Espetinho de Denver cru (marmoreio) | foto crua | apetite / produto |
| foto-16, foto-31 | Carne fatiada na brasa com sal grosso | foto crua | apetite |
| foto-05, foto-13, foto-34, foto-35, foto-38, foto-40 | Carne assada com farofa e rúcula na tábua | foto crua | apetite / assados de fim de semana |
| foto-07 | Frango assado com farofa | foto crua | assados de fim de semana |
| foto-21, foto-41 | Bandejas gratinadas (acompanhamento) | foto crua | fim de semana / encomenda |
| foto-26 | Bifes de ancho crus + cervejas | foto crua | feed corte nobre (precisa preço) |
| foto-02, foto-32 | Peça de ancho embalada na mão, fachada ao fundo | foto crua | produto / corte nobre |
| foto-10 | Hambúrguer ("Quinta-feira de frio…") | arte pronta | story quinta |
| foto-15, foto-20 | Copo de chopp com logo do Mercadão | foto crua | happy hour / sextou |
| foto-08, foto-14, foto-33 | Vinho Angelica Zapata (Austral Co.) | foto crua | SÓ venda cruzada "tem na loja" — não usar como conteúdo principal |
| foto-22 | Cartão de visita do Mercadão | foto crua | institucional |
| foto-01 | Arte "Amigos, cerveja & espetinho" / happy hour | arte pronta | story happy hour |
| foto-04 | Arte "Espetinho de Denver" | arte pronta | story |
| foto-09 | Arte Happy Hour 16h30 (espetinhos, hambúrguer, chopp) | arte pronta | story happy hour |
| foto-23 | Arte "Hoje espetinho na hora do almoço R$ 9,00" | arte pronta | story almoço — confirmar se preço ainda vale |
| foto-06, 18, 24, 25, 28, 29 | Capas de destaque (Assados, A Loja, Como Pedir, Horários, Espetinhos, Churrasco) | arte pronta | destaques / story informativo |

## Vídeos

Pasta `base/videos/`. Stories: 3 a 60 s, MP4/MOV, até 100 MB. Reels: 3 s a 15 min.
Todos já em MP4 H.264. Na hora de usar: enquadrar em 1080x1920 (crop/pad), manter o áudio
ambiente da brasa quando houver.

| Arquivo | Duração | Conteúdo | Uso |
|---|---|---|---|
| video-01-espetinhos-hamburguer-churrasqueira | 23 s | Churrasqueira com fileira de espetinhos (frango, carne) e hambúrgueres | story espetinho / reels brasa |
| video-02-gratinado-saindo-do-forno | 9 s | Bandeja de gratinado borbulhando saindo do forno (1080p) | story fim de semana / apetite |
| video-03-espetinhos-na-brasa-curto | 7 s | Espetinhos variados na brasa, carvão vermelho | story espetinho rápido / abertura de reels |
| video-04-espetinhos-frango-carne-brasa-close | 19 s | Close de espetinhos de frango e carne virando na brasa | story espetinho / reels |
| video-05-carne-assada-farofa-agriao | 9 s | Carne assada com capa de gordura, farofa e agrião na tábua | apetite / assados |
| video-06-fatiando-carne-assada-tabua | 20 s | Fatiando carne assada na tábua, gordura dourada | apetite / reels "dá água na boca" |

Mais vídeos a caminho (ver também `claude/banco-videos-mercadao.md` do projeto, lista antiga).

## Fotos adicionadas em 10/11/2026

| Arquivo | Conteúdo | Uso |
|---|---|---|
| foto-42 a foto-47 | Pacotes de espetinhos congelados (frango c/ bacon, tilápia, panceta, camarão, medalhão de frango, kafta c/ queijo) | story "leva pra casa" / carrossel de sabores |
| foto-48 a foto-52 | Espetinhos congelados Romeu e Julieta e medalhão de provolone (bacon) | story / carrossel de sabores |
| foto-53, foto-54, foto-67 | Peça de Denver crua, marmorizada | feed corte da semana / carrossel "da peça ao ponto" |
| foto-65 | Bandeja de carnes temperadas com ervas | bastidor / story |
| foto-72 | Espetinho Denver cru na mão (arte pronta 3/6) | carrossel Denver |
| foto-55 a 60, 62, 64, 66, 68–71 | Artes prontas já postadas (sabores congelados, saiu da brasa, enquete carne x frango, chopp + espetinho, no ponto certo, espetinho de Denver, saindo da brasa) | NÃO repostar igual; usar como referência de estilo |
| foto-61, foto-73, foto-74, foto-75 | Artes datadas (horário até 13h, feriadão 7/8 set, dia do açougueiro 9/out) | NÃO usar — datas passadas |

## Vídeos adicionados (video-18 a video-53)

Brutos: panceta e carne recheada fatiando (18, 19, 22), bastidor carnes temperadas (20, 46, 48), balcão
com texto (21), maionese/acompanhamentos (23, 35, 50, 52), frangos no forno (24, 41, 43), deck/música
ao vivo/salão cheio/clientes (25, 27, 28, 31, 33), costela (26, 42; 29 = costelinha de porco na churrasqueira giratória, NÃO é fogo de chão), espetinhos na brasa (30, 53),
assados no espeto giratório (44).
Editados prontos (EDITADO no nome): 32 depoimentos/tour, 36 story carnes, 37 reels "um dia no
Mercadão", 39 frango recheado com fala, 40 espetinho Denver, 45 assados, 49 balcão/ossobuco.

ATENÇÃO (17/11): video-14 NÃO é Denver cru — é editado COM PREÇO (R$ 9,00) a partir de ~6 s. Não usar.

Versões SEM-PRECO (10/11): video-15 reels espetinho/panceta, video-38 story prontinhos/acompanhamentos,
video-51 story acompanhamentos — trechos com preço removidos, liberados para uso.
Removidos da base: clipes brutos de lasanha com etiqueta de preço (o preço era o assunto do vídeo).
video-33 = cliente com espetinhos no deck (noite); video-34 = fachada e deck de dia.
Outros editados: conferir frames antes de usar, caso apareça preço.
@makinadaoficial aparece em 27/28/31: marcar o perfil se usar.

ATENÇÃO (27/11, dona): o Mercadão NÃO vende "tábua de espetinho". As fotos de espetinhos na tábua (foto-12, 19, 30, 37 e frames de tábua do video-30) foram só para o lançamento. Pode usar a imagem do espetinho, mas nunca anunciar/oferecer "tábua", "monta a tábua" ou tábua como produto.

## Adicionados em 29/11/2026 (dona)

| Arquivo | Conteúdo | Uso |
|---|---|---|
| foto-76 | Bifes grossos com capa de gordura na grelha, brasa viva e fumaça (1449x2576, ótima qualidade) | feed/story apetite, ponto da carne, "na brasa", capa de carrossel |
| video-54-panceta-pururuca-espeto-rua | 13 s, 1080x1920. Panceta pururuca no espeto em close; ao fundo rua/calçada com carros (fundo bagunçado — usar close/recortes, evitar no feed) | story happy hour panceta (qui/sex/sáb), abertura de reels |

## Adicionados em 10/12/2026 (dona)

| Arquivo | Conteúdo | Uso |
|---|---|---|
| foto-77 | Deck no fim de tarde: mesa branca vazia em primeiro plano, mesas ocupadas sob o toldo com varal de luzinhas acesas ao fundo (960x1280, vertical). Rostos de clientes nítidos à esquerda | story happy hour / "tem mesa te esperando" — evitar em anúncio pago sem recorte |
| foto-78 | Fachada com letreiro MERCADÃO DE CARNES legível, deck lotado, parede vermelha com máquinas de bala, céu azul e árvores (1280x960, horizontal) | **melhor foto institucional**: "onde nos achar", localização, capa de destaque "A Loja". Para feed, recortar 1:1 centrando letreiro + deck; para story, fundo #121212 + card do endereço |

## Adicionados em 24/12/2026 (dona)

| Arquivo | Conteúdo | Uso |
|---|---|---|
| foto-79 | Pernil assado inteiro com osso, casquinha dourada, segurado com luva preta; fundo de cozinha/bancada inox (900x1600, vertical) | story apetite / assados pra levar / bastidor. Para feed, recortar fechado no pernil (fundo de bancada) |

## Vídeos adicionados em 24/12/2026 (dona — bastidores da ceia de Natal)

| Arquivo | Duração | Conteúdo | Uso |
|---|---|---|---|
| video-56-pernil-pururuca-assado-papel | 4 s | Close de peça de porco assada com pururuca brilhante + pedaço com casquinha, sobre papel (576x1024) | **apetite forte**: story assados, abertura de reels, capa (sem embalagem ✅) |
| video-57-pernil-assado-bandeja-aluminio | 5 s | Pernil assado com cortes na capa, dourado, na bandeja de alumínio; balança aparece no fim (576x1024) | story assados / "a gente assa pra você" / reels (sem embalagem ✅; cortar antes da balança) |
| video-58-encomendas-ceia-aluminio-etiquetas | 11 s | Bandejas da ceia fechadas no papel-alumínio com etiquetas, prontas para retirada (464x832) | bastidor/prova social "encomendas prontas". Etiquetas podem ter nome de cliente: não usar frame parado com etiqueta legível |
| video-59-encomendas-ceia-embaladas-papel | 6 s | Pedidos embalados no papel do açougue + bandejas no alumínio, sobre a mesa (464x832) | prova social "saiu muita ceia daqui"; uso secundário (embalado, fundo de toalha) |
