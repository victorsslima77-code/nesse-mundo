# Índice da biblioteca 3D — Neste Mundo

Leia este arquivo antes de construir qualquer cena. Ele diz o que já existe, onde fica e como usar. Os scripts (`scripts/`) só precisam ser abertos para criar ou alterar um modelo.

- **Onde está:** PC do Victor `C:\Users\User\Documents\neste_mundo` · GitHub `victorsslima77-code/nesse-mundo` · VM `~/neste_mundo`.
- **Fonte da verdade:** os scripts Python do Blender. Os `.blend`, o GLB e as texturas são gerados e não vão para o Git.
- **Atualizado em:** 18/12/2026 (episódio da cúpula: `cupula_cidade`, `deserto_fora`, `porao_prefeitura`, `estatuas_retrato`, `telao_praca`, `sala_telao`; antes: episódio do roteirista: `praca_festival`, `biblioteca_escola`, `caneta_dourada`, `caderno_registro`, `tobias` e o jaleco `of_medico` em `roupas_oficios`; antes: praia refeita: `praia_detalhada`; antes: árvores detalhadas: `arvore_a..d`, `arbusto` e versões `_longe`; antes: a cidade nas costas da tartaruga: `tartaruga_gigante`, `cidade_casco`, `lanterna_mae`; antes: as casas que flutuam: `ceu_ilhas`, `carro_voador`, `abaixo_nuvens`; antes: a ração do submarino: `submarino_interior`, `submarino_exterior`, `fabrica_racao`, `cabine_capitao`, `dutos_ventilacao`, `capitao`, `itens_submarino`; antes: o único nível F: `faixa_dourada`, `rocha_redemoinho`; antes: o torneio: `arena_torneio`, `bandeiras_paises`, `corda_bandeiras`; antes: a escotilha: `poco_planeta`, `escotilha_gigante`, `guarda_poco`, `colar_chave`, `bilhete_mae`, `galoes_agua`; antes: o ônibus que voou, correção: `onibus_fuga` (variação com 4 rodas), `onibus_remendado` agora em construção sobre cavaletes, `barreira_quebrada`; antes: `cidade_muralha`, `bunker_patio`, `rampa_skate_improvisada`, `onibus_remendado`, `skate`, `placa_contagem`, `itens_bunker`, `zumbi`, `mecanico`; antes: a escola de magia: `escola_bruxaria`, `capa_vilao`, `itens_escola_magia`; antes: o pior anjo da guarda: `anjo_guarda`, `quarto_infantil`, `diario_anjo`, `mochila`, `prato_comida`, `ponte_desabada`; antes: metade chuva metade sol: `cidade_chuva_sol`, `torre_clima`, `prefeito`, `balde_furado`, `guarda_chuva`, `garrafa_agua`; antes: jogador dois: controle de videogame, bandeira de chegada, fase de lava e fase do castelo; antes: cabelos de destaque; antes: o botão de avançar: pai, botão, carrinho e pista de bate-bate, sala de estar, sala de aula, consultório; antes: dois reinos; antes: vila na neve, castelo do rei, montanha nevada, gigante de neve e rei; antes: protagonista + kit de expressões; praia, esportes, figurante e casco de tartaruga).

## Em outro PC (GLBs prontos pelo Git LFS)

Os GLBs de `biblioteca/gltf/` vão no repositório por Git LFS desde 17/12/2026. Instale o Git LFS, rode `git lfs install`, clone e, se um `.glb` tiver só ~130 bytes, rode `git lfs pull`. Os `.blend` e `tex/` não vão: só são necessários para alterar modelos (`fetch_tex.py` e o script de cada modelo os recriam).

## Gerar os arquivos (se não existirem na máquina)

| Arquivo | Comando (na raiz do repositório) | Tempo |
| --- | --- | --- |
| `tex/` (texturas Poly Haven + céu HDRI) | `python3 scripts/fetch_tex.py` | ~1 min |
| `biblioteca/escola.blend` (Blender, com assets marcados) | `blender -b --factory-startup --python scripts/build_library.py` | ~15 s |
| `biblioteca/gltf/escola.glb` + `cena.json` (three.js) | `blender -b --factory-startup --python scripts/export_gltf.py` | ~1 min |
| `videos/<nome>/cena.blend` (vídeo que liga a biblioteca) | `blender -b --python scripts/new_video.py -- --nome <nome>` | segundos |

## Convenções

- **Escala:** unidades da skill. Avatar com cerca de 5,3 de altura; 1 unidade ≈ 0,33 m; porta da escola com 10 de altura.
- **Eixos no Blender:** Z para cima. No GLB e no three.js: Y para cima, com conversão `(x, y, z)_blender → (x, z, −y)_three`. Todas as coordenadas abaixo estão no sistema do **Blender**.
- **Céu e luz (dia):** HDRI `kloofendal_48d_partly_cloudy_puresky` (força 0,9) e sol com energia 4, elevação ~48°, vindo da frente-esquerda (do lado da rua, −Y e −X). No three.js: rotação do HDRI = 0 e parâmetros `tm=agx&sun=2.0&env=0.55&rot=0&sat=1.15&con=1.06` (o `cena.json` traz a direção do sol já em Y-up).
- **Render aprovado no Blender:** EEVEE, 1080×1920, 60 fps, 8 amostras, ray tracing desligado, AgX Punchy.
- **Personagens:** `protagonista` (seção própria abaixo). Rostos de qualquer avatar: kit de expressões em `biblioteca/rosto/` (seção "Kit de expressões").

## Cenário: ESCOLA VALE VERDE (coleção `CENARIO_ESCOLA`)

Escola de tijolos de dois andares com frontão, torre do sino e portão em arco, de frente para uma rua de bairro. Inspirado no visual de "escola americana" das referências, mas com nome e detalhes próprios (bandeira do Brasil, letreiro em português).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Rua principal | ao longo de X, y −12 a 12, z 0 | Asfalto, faixa amarela dupla em y ±0,25–0,6, bordas brancas em y ±10,6–11 |
| Faixa de pedestres | x −6,5 a 6,5, atravessando a rua | 9 listras largas |
| Calçadas | y 12 a 23 (lado da escola) e −23 a −12; topo z 0,55 | Guia de concreto |
| Ruas transversais | x = ±140 (largura 24) | Até a borda do mapa |
| Muro + gradil da escola | y 23,6 a 24,8; de \|x\| 11 até 160 | Muro de tijolo até z 2,4, gradil de ferro até z 8, pilares a cada 24 |
| Portão (abertura) | x −7,5 a 7,5, y ≈ 24 | Pilares de tijolo em x ±(7,5 a 11), altura 11,5 + capa; lanternas acesas; placas de bronze |
| Arco com o nome | sobre o portão, topo z ≈ 20,8 | "ESCOLA VALE VERDE" em letras douradas |
| Caminho de piso intertravado | x −6 a 6, y 24,6 a 92,5 | Praça em frente aos degraus: x −18 a 18, y 83 a 92,5; caminho transversal x −50 a 50, y 62 a 68 |
| Canteiros redondos | centros (±30, 45) r 6,5 e (±30, 82) r 5 | Borda de pedras, terra, flores e arbusto |
| Bancos | (±11, 40) e (±11, 75), virados para o caminho | |
| Mastro com bandeira do Brasil | (−30, 86), altura 44 | Bandeira ondulada |
| Grama 3D (tufos) | x ±6,3 a 48, y 25 a 82 | Só perto do caminho (planos próximos) |
| Prédio principal | x −60 a 60, y 100 a 140, até z 27,4 + cornija | Fachada virada para −Y (para a rua); piso interno em z 2,5 |
| Pavilhão central e frontão | x −18 a 18, frente em y 97; ápice z ≈ 39 | Placa "DESDE 1958" |
| Porta de entrada | x −4,4 a 4,4, z 2,5 a 12,4, em y 97 | Porta dupla azul; letreiro "ESCOLA VALE VERDE" em z ≈ 15; degraus em y 92,5 a 97 |
| Janelas | 2 andares: base em z 4,4 e 17,4 | Caixilho branco, desenhos coloridos colados no vidro |
| Torre do sino | centro (0, 121), base z ≈ 37; topo do cata-vento z ≈ 65 | Telhado verde-cobre, sino dourado, cata-vento |
| Ala dos fundos | x −24 a 24, y 140 a 170 | |
| Estacionamento | x 70 a 150, y 60 a 150 | 2 ônibus e 8 carros |
| Ônibus na rua | (45, 6) e (82, 6), frente para −X | Junto à calçada da escola |
| Bairro | casas na rua da escola em y −40 (viradas para a rua), mais fileiras em y −110/−170/−190/−250…, e para \|x\| > 180 no lado norte | 8 variações de casa, ~1.500 árvores, morros ao fundo |

### Câmeras prontas (coleção `Cameras`)

| Nome | Posição → alvo | FOV vertical | Uso |
| --- | --- | --- | --- |
| `cam_rua` | (0, −8, 6,5) → (0, 100, 19) | 58° | Escola inteira vista da faixa de pedestres |
| `cam_portao` | (6,5, 6, 5,8) → (−1, 40, 10,5) | 62°, inclinação −4° | Pela abertura do portão, arco no topo |
| `cam_aereo` | (10, −70, 75) → (0, 95, 0) | 50° | Estabelecimento aéreo, bairro ao fundo |
| `cam_patio` | (−14, 50, 4,5) → (2, 98, 16) | 64°, inclinação 6° | Fachada em contra-plongée, do pátio |
| `cam_cerca` | (−24, 36, 3,2) → (−6, 22, 7) | 70° | Rente à grama, pilar e gradil, ônibus ao fundo |

Pontos bons para personagens: calçada em frente ao portão (y 14 a 22, z 0,55), caminho (x −5 a 5, y 26 a 90), praça e degraus (y 83 a 97), bancos e canteiros. Sólidos que exigem checagem de colisão: pilares, muro e gradil, degraus, bancos, bordas dos canteiros, mastro, postes, ônibus e paredes do prédio.

## Props avulsos (assets do Blender)

| Catálogo | Assets |
| --- | --- |
| Props/Natureza | `arvore_a` (redonda), `arvore_b` (alta, verde-clara), `arvore_c` (grande e aberta), `arvore_d` (pequena), `arbusto`; versões leves `arvore_a_longe` a `arvore_d_longe` (ver "Árvores detalhadas") |
| Props/Mobiliario | `banco`, `poste` |
| Props/Veiculos | `onibus` (escolar amarelo), `carro0` a `carro4` (vermelho, azul, branco, cinza, verde) |
| Construcoes/Casas | `casa_0` a `casa_7` (sobrado com varanda ou térrea com garagem; 5 cores de madeira) |
| Construcoes/Detalhes | `janela_a`, `janela_b`, `janela_c` |
| Ambiente | `Ceu_Dia_Nuvens` (mundo HDRI) |
| Cenarios/Cameras | `Cameras` |

### Árvores detalhadas (16/12/2026)

Geradas por `scripts/arvores_lib.py` (chamado por `assets.py`). Tronco curvo com raízes e galhos até os tufos; copa em tufos "brócolis" coberta de folhas 3D com nervuras; tons escuros embaixo e claros em cima. Textura própria `biblioteca/texturas/arvores/folhas_atlas.png` (o script a recria se faltar; para mudar cores, edite `PALETAS` e apague o PNG). Forma, altura e densidade de cada uma: dicionário `PLANTAS`.

| Asset | Tamanho (L × P × A) | Triângulos | Versão leve |
| --- | --- | --- | --- |
| `arvore_a` | 15 × 15 × 21 | 20,7 mil | 3,9 mil |
| `arvore_b` | 13 × 12 × 20 | 16,7 mil | 3,2 mil |
| `arvore_c` | 17 × 17 × 22 | 26,0 mil | 4,7 mil |
| `arvore_d` | 12 × 10 × 15 | 15,3 mil | 2,9 mil |
| `arbusto` | 5 × 4 × 3 | 5,3 mil | não tem |

- **Qual usar:** a completa perto da câmera (até ~150 unidades); a `_longe` em fundos e florestas, porque pesa menos que as antigas.
- **Peças:** `arvore_X_tronco`, `arvore_X_copa`; no arbusto, `arbusto_m` (folhas) e `arbusto_galhos`. O tronco serve de sólido para colisão.
- **Trocar num cenário pronto:** `blender -b --factory-startup --python scripts/trocar_arvores.py -- biblioteca/<nome>.blend [--perto X Y0 Y1]` (muda só as malhas das árvores; depois exporte o GLB de novo).
- **Cenários com as novas:** escola (Blender e GLB; fundo do bairro com as leves). Em `cidade_casco`, `cidade_chuva_sol` e `cidade_muralha` também (GLB reexportado em 17/12/2026). `ceu_ilhas` ainda usa as antigas. Os demais têm árvores próprias.

## Como usar

- **No Blender (PC):** a pasta `biblioteca/` está registrada como Asset Library "Neste Mundo". Arraste do Asset Browser com **Link**. Para um vídeo, use `new_video.py`, que liga `CENARIO_ESCOLA` e copia as câmeras.
- **No three.js:** carregue `biblioteca/gltf/escola.glb` + `cena.json` com o visualizador `threejs/index.html`, que já faz HDRI, sol com sombra, junção das malhas por material e o ajuste de cor aprovado. Para colisão, monte a lista de sólidos a partir dos nós do GLB **antes** de juntar as malhas (os nomes seguem esta tabela: `pilar…`, `muro…`, `degraus`, `banco`, `corpo`, `mastro`…).
- **Renderizar um teste:** `python3 threejs/render.py cam_portao` (three.js) ou `blender -b biblioteca/escola.blend --python scripts/render_test.py` (Blender).

## Como acrescentar um modelo novo (skill `modelar-neste-mundo`)

1. **Rascunho:** copie `scripts/modelos/TEMPLATE.py` para `scripts/rascunho/<nome>.py` e preencha `construir()` (na origem, apoiado em z=0, frente para −Y). Rode o script: ele salva `biblioteca/rascunho/<nome>/<nome>.blend`.
2. **Revisão:** `blender -b biblioteca/rascunho/<nome>/<nome>.blend --python scripts/revisao.py -- --colecao <COLECAO> --tipo prop|avatar|cenario` gera 4 vistas e uma folha `revisao_folha.jpg` para avaliação.
3. **Aprovado:** `python3 scripts/promover.py <nome>` move para `biblioteca/<nome>.blend`, move o script para `scripts/modelos/`, exporta `biblioteca/gltf/<nome>.glb` e apaga o rascunho. Depois, registre o asset na tabela abaixo e faça commit.
4. **Reprovado:** `python3 scripts/descartar.py <nome>` apaga o rascunho, o script de rascunho e as referências.

Cada modelo novo tem o seu próprio arquivo `.blend`, para não cair em cima de outro cenário. Nomes de coleção: `CENARIO_<X>`, `PROP_<X>`, `PERSONAGEM_<X>`.

## Modelos avulsos (biblioteca/<nome>.blend)

| Nome | Coleção | Catálogo | O que é | Tamanho (x, y, z) | Script |
| --- | --- | --- | --- | --- | --- |
| `protagonista` | `PERSONAGEM_PROTAGONISTA` | Personagens | Protagonista do canal: avatar de blocos durão, jaqueta laranja aberta com gola abaixada desenhada, camiseta preta, jeans grafite rasgado no joelho, luvas pretas sem dedos, botas pretas, cabelo preto espetado para cima, curativo na bochecha | 3,98 × 1,53 × 5,68 (corpo 5,3; cabelo até 5,68) | `scripts/modelos/protagonista.py` (+ `protagonista_texturas.py`) |
| `figurante` | `PERSONAGEM_FIGURANTE` | Personagens | Aluno/adulto genérico de blocos: camiseta de manga curta e calça de uma cor só, tênis, 3 cabelos trocáveis (`cabelo_curto`, `cabelo_longo`, `cabelo_cacheado`). Mesmos ossos e faixa de rosto do protagonista | 3,98 × 1,24 × 5,37 | `scripts/modelos/figurante.py` |
| `casco_tartaruga` | `PROP_CASCO_TARTARUGA` | Props/Personagem | Casco de tartaruga para as costas (escudos hexagonais desenhados, borda escura). Origem no encaixe das costas | 2,4 × 0,9 × 2,7 | `scripts/modelos/casco_tartaruga.py` |
| `praia` | `CENARIO_PRAIA` | Cenarios | Praia em enseada (seção própria abaixo; câmeras prontas em `gltf/praia.json`: areia, aéreo, mar) | 640 × 490 | `scripts/modelos/praia.py` (+ `praia_detalhes.py`) |
| `praia_detalhada` | `CENARIO_PRAIA_DETALHADA` | Cenarios | **Praia refeita (prefira esta à `praia`)**, com as mesmas coordenadas de areia, mar e calçadão: areia fotográfica pisada, morros de granito com mata 3D, coqueiros com folíolos 3D, quiosque, torre, barcos e cidade à beira-mar (seção própria abaixo) | 880 de praia × 270 (+ serra até y −800 e ilhas até y 900) | `scripts/modelos/praia_detalhada.py` (+ `praia_detalhada_objetos.py`, `praia_detalhada_texturas.py`) |
| `vila_neve` | `CENARIO_VILA_NEVE` | Cenarios | Vila medieval na neve (seção própria abaixo) | 420 × 420 | `scripts/modelos/vila_neve.py` |
| `castelo_rei` | `CENARIO_CASTELO_REI` | Cenarios | Castelo de pedra nevado sobre morro (seção própria abaixo) | 120 × 110, menagem 66 de altura | `scripts/modelos/castelo_rei.py` |
| `montanha_neve` | `CENARIO_MONTANHA_NEVE` | Cenarios | Montanha alpina ao norte da vila, planalto do gigante, cordilheira (seção própria abaixo) | 1240 × 660 (+ cordilheira) | `scripts/modelos/montanha_neve.py` |
| `gigante_neve` | `PERSONAGEM_GIGANTE_NEVE` | Personagens | Gigante de pedra e neve, ~118 de altura, olhos de gelo e pálpebras móveis (seção própria abaixo) | 92 × 40 × 122 | `scripts/modelos/gigante_neve.py` |
| `rei` | `PERSONAGEM_REI` | Personagens | Rei rabugento: barba e cabelo pretos com pontas verdes, sobrancelhas de bloco em V, coroa de ouro com esmeraldas, túnica/manto verdes com pele branca, cetro (objeto `cetro`, osso `braco_d`) | 3,98 × 2,6 × 6,6 | `scripts/modelos/rei.py` |
| `esportes` | `CENARIO_ESPORTES` | Cenarios | Pista de atletismo + piscina da escola (seção própria abaixo; câmeras em `gltf/esportes.json`: pista, piscina) | 560 × 440 | `scripts/modelos/esportes.py` |
| `dois_reinos` | `CENARIO_DOIS_REINOS` | Cenarios | Vale dos dois reinos cortado por uma linha (noite x<0, dia x>0): plantações, vilas, castelos, poço seco, lago, forja, placas da regra, montanha nevada (seção própria abaixo) | 2000 × 1360 (+ montanha até y 2600) | `scripts/modelos/dois_reinos.py` |
| `estatuas_pedra` | `PROP_ESTATUAS_PEDRA` | Props/Cenario | 10 estátuas de pedra cinza com veios brancos (avatares de blocos em poses congeladas) sobre pedestal de rocha com marcas de cinzel e musgo + versão partida ao meio (seção própria abaixo) | ~4,6 × 4,6 × 6,6 cada | `scripts/modelos/estatuas_pedra.py` |
| `estilingues` | `PROP_ESTILINGUES` | Props/Personagem | Estilingues de forquilha natural (dia, noite, puxado em mira), 8 pedras de munição e saco de pedras (seção própria abaixo) | estilingue ~0,8 × 0,4 × 1,9 | `scripts/modelos/estilingues.py` |
| `velha_pedreira` | `CENARIO_VELHA_PEDREIRA` | Cenarios | Pedreira em bancadas da pedra das estátuas, estátuas inacabadas, guindaste, andaime, ferramentas, cancela (seção própria abaixo) | 90 × 70, paredes até 32 | `scripts/modelos/velha_pedreira.py` |
| `ferreiro` | `PERSONAGEM_FERREIRO` | Personagens | Ferreiro grandalhão: careca grisalho, barba castanha, avental de couro, martelo na mão direita (seção própria abaixo) | 4,64 × 1,98 × 5,3 | `scripts/modelos/ferreiro.py` |
| `pai` | `PERSONAGEM_PAI` | Personagens | Pai de blocos, SEM bigode: cabelo castanho curto, camisa xadrez azul/vinho (bolso, botões e gola pintados na peça), jeans escuro, sapato marrom, relógio. Mesmos ossos e faixa de rosto do protagonista. Use em escala 1,1 | 4,0 × 1,8 × 5,6 | `scripts/modelos/pai.py` (+ `scripts/pai_texturas.py`) |
| `botao_avancar` | `PROP_BOTAO_AVANCAR` | Props/Personagem | Botão de avançar do antebraço (design próprio): aro grafite com ranhuras, anel prateado, mostrador escuro com ⏩ ciano emissivo. Peças `botao_aro`, `botao_anel`, `botao_luz`, `botao_tampa`, `botao_icone`. Origem atrás, frente −Y; prenda na face de fora do antebraço, por cima da manga | Ø 0,96 × 0,3 | `scripts/modelos/botao_avancar.py` |
| `carrinho_bate_bate` | `PROP_CARRINHO_BATE_BATE` | Props/Veiculos | Carrinho de bate-bate: base oval de borracha, lataria (`bb_lataria`, troque a cor) com faixas amarelas, cockpit preto, volante, chifres no encosto, antena de contato até z 10,9 | 6,2 × 8,8 × 10,9 | `scripts/modelos/carrinho_bate_bate.py` |
| `pista_bate_bate` | `CENARIO_PISTA_BATE_BATE` | Cenarios | Pavilhão de bate-bate num parque (seção própria abaixo) | 64 × 44 (+ entorno 520 × 520) | `scripts/modelos/pista_bate_bate.py` |
| `sala_estar` | `CENARIO_SALA_ESTAR` | Cenarios | Sala de estar (seção própria abaixo) | 44 × 32 × 14 | `scripts/modelos/sala_estar.py` |
| `sala_aula` | `CENARIO_SALA_AULA` | Cenarios | Sala de aula (seção própria abaixo) | 48 × 40 × 14 | `scripts/modelos/sala_aula.py` |
| `cadeira_dentista` | `CENARIO_CONSULTORIO_DENTISTA` | Cenarios | Canto de consultório de dentista: cadeira azul-clara reclinada (assento z 3, cabeceira em (0, 5,2, 5,3)), refletor, bandeja, cuspideira, armário com pia, azulejo, quadro de dente. Paredes em +Y e +X | 32 × 28 × 14 | `scripts/modelos/cadeira_dentista.py` |
| `cabelos_destaque` | `PROP_CABELOS_DESTAQUE` | Props/Personagem | 8 cabelos de mechas pontudas para antagonistas e coadjuvantes (diferenciam dos figurantes): `cabelo_repicado`, `cabelo_maria_chiquinha`, `cabelo_espetado`, `cabelo_ondulado_flor`, `cabelo_longo_camadas`, `cabelo_topete`, `cabelo_franja_lateral`, `cabelo_coque`. Já no espaço do avatar; nunca cobrem olhos nem sobrancelhas (seção própria abaixo) | ~2,4 × 1,9 × 3,0 (todos juntos; z 2,85 a 5,85) | `scripts/modelos/cabelos_destaque.py` |
| `controle_videogame` | `PROP_CONTROLE_VIDEOGAME` | Props/Jogo | Controle de videogame de design próprio (sem marca): corpo `ctl_corpo` (troque a cor), direcional, 4 botões lisos, 2 analógicos, gatilhos, barra de luz `ctl_luz` (emissivo: apagada 0,3, acesa ~4) e adesivo `ctl_adesivo` "JOGADOR 2". Origem no centro, botões +Z, gatilhos −Y, pegas +Y; cabe entre as mãos do avatar | 3,1 × 1,7 × 0,6 | `scripts/modelos/controle_videogame.py` |
| `seta_jogador` | `PROP_SETA_JOGADOR` | Props/Jogo | Seta 3D toda amarela que marca o personagem do jogador. Peças: `seta_raiz` (vazio) e `seta_corpo` (emissivo; para vermelho piscando, troque cor e emissivo do material `seta_corpo`). PONTA na origem, aponta para baixo, frente −Y; sobre o protagonista, ponta em z 6,25. Glow aprovado: no three.js, sprite aditivo radial de ~5,4 de lado atrás da seta (cor #ffd042, opacidade ~0,75, queda suave) + PointLight amarela fraca logo abaixo da ponta | 2,1 × 0,7 × 2,6 | `scripts/modelos/seta_jogador.py` |
| `roupas_oficios` | `PROP_ROUPAS_OFICIOS` | Props/Personagem | Roupas que vestem o `figurante`, filhas de 3 vazios (posição local = avatar; zere o vazio): `of_padeiro` (x 0: `padeiro_chapeu` → cabeca, `padeiro_avental` → tronco), `of_carteiro` (x 6: `carteiro_bolsa` → tronco, `carteiro_carta` para a mão; boné = `bone_amarelo` de `itens_submarino` recolorido de azul), `of_goleiro` (x 12: `goleiro_luva_e/d` → braco_e/d, `goleiro_numero` → tronco), `of_medico` (x 18: `medico_jaleco` → tronco, com estetoscópio, crachá e caneta; `medico_manga_e/d` → braco_e/d; use com camiseta azul-clara) | vários | `scripts/modelos/roupas_oficios.py` |
| `pao_queimado` | `PROP_PAO_QUEIMADO` | Props/Personagem | Assadeira de ferro (`assadeira`, alças em x ±1,62) com 6 pães carbonizados soltos `pao_0..5`; brasa em `pq_brasa` (emissivo 0,7). Pão normal: clareie `pq_casca` e `pq_pestana` | 3,3 × 2,0 × 0,6 | `scripts/modelos/pao_queimado.py` |
| `cachorro` | `PERSONAGEM_CACHORRO` | Personagens | Vira-lata caramelo de blocos, bravo, coleira azul. Pivôs (vazios): `cachorro`, `cachorro_cabeca`, `cachorro_mandibula`, `cachorro_orelha_e/d`, `cachorro_perna_de/dd/te/td`, `cachorro_rabo`. Frente −Y, patas em z 0 | 1,6 × 4,4 × 3,3 | `scripts/modelos/cachorro.py` |
| `gol_futebol` | `PROP_GOL_FUTEBOL` | Props/Jogo | Gol (boca em y 0, aberta para −Y): `gol_trave`, `gol_rede` (desloque vértices em +Y para balançar), `bola` (raio 0,5, em (0, −6, 0,5)). Sólidos: postes x ±9, travessão z 7,2 | 18,4 × 4,7 × 7,4 | `scripts/modelos/gol_futebol.py` |
| `fim_da_cidade` | `CENARIO_FIM_DA_CIDADE` | Cenarios | Fim da cidade (episódio do dia que se repete): rua de bairro que se desfaz em cubos (asfalto, calçada, grama e terra) até uma borda sobre o vazio, últimas casas e árvores meio desfeitas em cubos flutuando, vidro do tamanho do céu com versão inteira e rachada (seção própria abaixo) | 640 de chão × 480 (vidro 1800 × 950) | `scripts/modelos/fim_da_cidade.py` |
| `alienigena` | `PERSONAGEM_ALIENIGENA` | Personagens | Criança alienígena de design próprio (episódio do dia que se repete): pele lilás, cabeça 25% maior, olhos enormes 3D pretos e brilhantes, antenas com bolinha luminosa, mãos de 4 dedos, pijama azul de estrelas e planetas pintado na peça, pantufas rosa (seção própria abaixo) | 3,98 × 1,9 × 6,5 (corpo 5,3; antenas até 6,5) | `scripts/modelos/alienigena.py` |
| `sala_alienigena` | `CENARIO_SALA_ALIENIGENA` | Cenarios | Sala do alienígena (episódio do dia que se repete): sofá orgânico de bolhas, TV gigante com tela `sa_tela` (UV 0..1), mesinha com lanches, janela com duas luas, porta aberta iluminada, luminárias flutuantes, plantas alienígenas, estante, teto removível (seção própria abaixo) | 44 × 32 × 14 (+ corredor e céu da janela) | `scripts/modelos/sala_alienigena.py` |
| `biblioteca_escola` | `CENARIO_BIBLIOTECA_ESCOLA` | Cenarios | Biblioteca da escola por dentro (episódio do roteirista): estantes altas cheias de livros, corredor entre estantes, mesa de leitura com luminárias verdes (`slot_caderno`), balcão do bibliotecário, porta com trinco e janela de duas folhas que abrem para a rua (seção própria abaixo) | 48 × 36 × 16 (+ rua lá fora) | `scripts/modelos/biblioteca_escola.py` |
| `caneta_dourada` | `PROP_CANETA_DOURADA` | Props/Personagem | Caneta-tinteiro dourada do roteirista do universo: pena com ponta luminosa `caneta_ponta_luz` (emissivo 0,5 guardada, ~6 escrevendo) e estrela emissiva `caneta_estrela` na tampa. Origem na PONTA, corpo ao longo de +Z; vazio `caneta_pega` na empunhadura (prenda ao osso braco_d na altura da mão) | 0,24 × 0,27 × 1,8 | `scripts/modelos/caneta_dourada.py` |
| `caderno_registro` | `PROP_CADERNO_REGISTRO` | Props/Personagem | Livro-registro de couro. ABERTO (origem no centro da lombada, deitado, alto das páginas em +Y): `caderno_pagina_e` e `caderno_pagina_d` são páginas curvas com UV 0..1 (u da esquerda para a direita, v de baixo para cima) para escrever as frases num canvas no three.js; fita `caderno_fita`, cantos de latão. FECHADO: `caderno_fechado_*` centrado em x 8 | aberto 5,1 × 3,5 × 0,6; fechado 2,6 × 3,4 × 0,8 | `scripts/modelos/caderno_registro.py` |
| `tobias` | `PERSONAGEM_TOBIAS` | Personagens | Tobias, o bibliotecário (antagonista do episódio do roteirista): cardigã mostarda aberto com cotoveleiras atrás, camisa creme, gravata-borboleta vinho (`gravata`), calça social cinza, sapatos marrons e óculos redondos dourados (`oculos`, osso cabeca, aros em volta dos olhos do kit). SEM cabelo: use `franja_lateral` grisalho de `cabelos_destaque` (cinza ~(0,55, 0,55, 0,56)). Mesmos ossos (`rig_tobias`) e faixa `rosto` do protagonista. Texturas: `scripts/modelos/tobias_texturas.py` → `biblioteca/texturas/tobias/` | 4,0 × 1,4 × 5,3 | `scripts/modelos/tobias.py` |
| `praca_festival` | `CENARIO_PRACA_FESTIVAL` | Cenarios | Praça central de cidade pequena (episódio do roteirista): calçamento de pedra 56 × 56 com chafariz, coreto, canteiros com as árvores detalhadas, bancos e postes; rua em volta; sobrados coloridos com lojas; prefeitura com torre do relógio; rua da escola saindo ao sul (seção própria abaixo) | ~280 × 280 | `scripts/modelos/praca_festival.py` |
| `bandeira_chegada` | `PROP_BANDEIRA_CHEGADA` | Props/Jogo | Bandeira de chegada de fase: base de pedra, mastro branco com anéis e bola dourados, pano quadriculado `bandeira_pano` (UV 0..1, ondulável no three.js), bandeira para +X | 3,6 × 3,6 × 17 | `scripts/modelos/bandeira_chegada.py` |
| `fase_lava` | `CENARIO_FASE_LAVA` | Cenarios | Fase de lava de videogame (seção própria abaixo) | 520 × 610 | `scripts/modelos/fase_lava.py` |
| `fase_castelo` | `CENARIO_FASE_CASTELO` | Cenarios | Fase do castelo sobre as nuvens (seção própria abaixo) | 320 × 340 | `scripts/modelos/fase_castelo.py` |
| `vagao_sala_aula` | `CENARIO_VAGAO_SALA_AULA` | Cenarios | Vagão sala de aula por dentro (casca `_vagao.py`, seção própria abaixo) | 12 × 56,8 × 14,6 | `scripts/modelos/vagao_sala_aula.py` |
| `vagao_cinema` | `CENARIO_VAGAO_CINEMA` | Cenarios | Vagão cinema por dentro (casca `_vagao.py`, seção própria abaixo) | 12 × 56,8 × 14,6 | `scripts/modelos/vagao_cinema.py` |
| `campo_planeta` | `CENARIO_CAMPO_PLANETA` | Cenarios | Vale verde ensolarado ao redor do `trilho_anel` (R = 160, z = −3): clareira florida, carvalho com balanço, casinhas, lago com píer e barco, moinho, celeiro, bosques e colinas 360° (seção própria abaixo) | 1840 × 1840 | `scripts/modelos/campo_planeta.py` |
| `desenho_vulto` | `PROP_DESENHO_VULTO` | Props/Personagem | Caderno de desenho com espiral e lápis na lateral, arte a lápis de cor do vulto na janela com estrelas ("O VULTO NA JANELA"). Origem na borda inferior central, desenho para −Y | 1,9 × 0,2 × 2,2 | `scripts/modelos/desenho_vulto.py` |
| `trem_espacial` | `PROP_TREM_ESPACIAL` | Props/Veiculos | Trem de passageiros retrô-futurista "EXPRESSO CÍRCULO" (design próprio): locomotiva de bico aerodinâmico + 2 vagões; azul-marinho, faixa creme, frisos dourados, teto cinza (seção própria abaixo) | locomotiva 12 × 72 × 20; vagão 12 × 59,2 (com foles) × 19,7 | `scripts/modelos/trem_espacial.py` |
| `trilho_anel` | `PROP_TRILHO_ANEL` | Props/Veiculos | Ferrovia circular para o `trem_espacial` (bitola 9), versão espaço (treliça + balizas) e versão planeta (lastro de brita) (seção própria abaixo) | Ø ~342 (raio do eixo 160) × z −7,8 a 0 | `scripts/modelos/trilho_anel.py` |
| `fundo_espacial` | `CENARIO_FUNDO_ESPACIAL` | Cenarios | Domo de céu espacial: esfera invertida emissiva com estrelas, Via Láctea, nebulosas roxa/azul/rosa e sol distante (textura `biblioteca/texturas/espaco/ceu_espacial.jpg`, 8192×4096, gerada por `scripts/fundo_espacial_tex.py`). A mesma textura é o céu falso atrás das janelas dos vagões | raio 4000 | `scripts/modelos/fundo_espacial.py` |
| `vagao_residencial` | `CENARIO_VAGAO_RESIDENCIAL` | Cenarios | Vagão de passageiros por dentro, onde as famílias moram (episódio do trem): cabines com bancos estofados, céu falso atrás das janelas, bagageiros com malas, teto abobadado, 2 sirenes; janela `d_4` com estados inteira/rachada/quebrada (seção própria abaixo) | 12 × 56,8 × 14,6 | `scripts/modelos/vagao_residencial.py` |
| `vaca` | `PERSONAGEM_VACA` | Personagens | Vaca de blocos malhada (manchas pintadas na superfície, textura `texturas/trem/vaca_manchas.png` sem emenda), olhos grandes, focinho rosa, chifres, sino de latão. Pivôs (vazios): `vaca` (raiz), `vaca_cabeca` (0, −2,4, 3,6), `vaca_perna_de/dd/te/td` (topo das pernas, z 2,3), `vaca_rabo` (0, 2,6, 3,95), `vaca_sino`. Frente −Y, pés em z 0 | 3,3 × 7,6 × 4,9 (costas a 4,25) | `scripts/modelos/vaca.py` |
| `vagao_fazenda` | `CENARIO_VAGAO_FAZENDA` | Cenarios | Vagão fazenda por dentro (episódio do trem): canteiros com alface, cenoura, tomate e milho, luzes de cultivo, curral com feno, fardos, cocho e bebedouro, ferramentas, sacos e carrinho de mão (seção própria abaixo) | 12 × 56,8 × 14,6 | `scripts/modelos/vagao_fazenda.py` (casca: `_vagao.py`) |
| `prefeito` | `PERSONAGEM_PREFEITO` | Personagens | Prefeito de blocos (R6, mesmos ossos e faixa de rosto do protagonista): terno azul-marinho, camisa branca, gravata vermelha e faixa diagonal verde-dourada pintados na peça; sem cabelo fixo para usar `cabelos_destaque` (ex.: `topete` grisalho-escuro). Use em escala 1,08 | 4,04 × 1,48 × 5,30 | `scripts/modelos/prefeito.py` (+ `prefeito_texturas.py`) |
| `balde_furado` | `PROP_BALDE_FURADO` | Props/Personagem | Balde metálico gasto e amassado com alça de arame, punho de madeira, 3 furos laterais com borda enferrujada e água baixa no fundo. Origem no centro da base (`z = 0`) | 1,56 × 1,53 × 2,21 | `scripts/modelos/balde_furado.py` |
| `guarda_chuva` | `PROP_GUARDA_CHUVA` | Props/Personagem | Guarda-chuva aberto estilizado: cabo curvo em J, haste metálica, varetas e copa octogonal recolorível (`gc_copa`). Origem na empunhadura (`z = 0`) | 4,30 × 4,30 × 3,86 | `scripts/modelos/guarda_chuva.py` |
| `garrafa_agua` | `PROP_GARRAFA_AGUA` | Props/Personagem | Garrafa d'água brilhante (vidro translúcido + água azul emissiva + tampa dourada) na origem + barra e pilha de moedas de ouro ao lado | 3,02 × 0,70 × 1,40 | `scripts/modelos/garrafa_agua.py` |
| `torre_clima` | `CENARIO_TORRE_CLIMA` | Cenarios | Torre do Clima sobre a fronteira (`x = 0`): base com grade frontal e sala dos tubos gigantes + tanques, fachada escalável com escada frontal-esquerda (`x = −5,2`), plataforma de controle no topo (`z = 48`) com alavanca (`tc_alavanca`), botão do alto-falante (`tc_botao_som`), microfone, luz emissiva (`tc_luz_mic`), 4 cornetas, núcleo com engrenagens (`tc_engrenagem_0/1`, `tc_nucleo_esfera`) e antena divisora (seção própria abaixo) | 33 × 23 × 78,5 | `scripts/modelos/torre_clima.py` |
| `cidade_chuva_sol` | `CENARIO_CIDADE_CHUVA_SOL` | Cenarios | Cidade urbana partida ao meio em `x = 0` (`x < 0` Chuva: asfalto molhado, poças, calhas, grama úmida; `x > 0` Sol: asfalto seco, terra rachada, chafariz seco, quiosque de água), fronteira energizada, placa da regra (`ccs_placa_regra_face`), vaga `torre_slot` em `(0, 58, 0)`, casas/árvores/postes/carros da biblioteca e colinas 360° (seção própria abaixo) | 1040 × 1040 | `scripts/modelos/cidade_chuva_sol.py` |
| `anjo_guarda` | `PERSONAGEM_ANJO_GUARDA` | Personagens | Avatar R6 de anjo da guarda (escale para ~0,32× como anjinho no ombro): túnica branca com faixa dourada, auréola articulável (`aureola`), dois pares de asas articuláveis (`asa_grande_e/d` para anjos perfeitos e `asa_pequena_e/d` para a Mila nos ossos `asa_e/d`), mesmos ossos e faixa de rosto do kit (`biblioteca/rosto/`) | 3,98 × 1,5 × 6,0 | `scripts/modelos/anjo_guarda.py` |
| `quarto_infantil` | `CENARIO_QUARTO_INFANTIL` | Cenarios | Quarto infantil do protagonista: piso de tábuas PBR, paredes listradas, cama com vão embaixo (`z 0..1,35`), criado-mudo com abajur solto/tombável (`qi_abajur`), escrivaninha, estante, tapete, pôster, porta `+X` com viga caída (`qi_viga_porta`), janela `−X` inteira/quebrada com árvore tombável (`qi_arvore_queda`) e teto/vigas centrais destacáveis (`qi_teto_desaba_0..2`, `qi_viga_queda_0..1`, `qi_entulho_chao`) | 38 × 32 × 14 | `scripts/modelos/quarto_infantil.py` |
| `diario_anjo` | `PROP_DIARIO_ANJO` | Props/Personagem | Diário minúsculo da anjinha em duas peças alternáveis (`da_fechado` com capa creme/dourada e `da_aberto` com páginas legíveis + manchas de lágrima) + lápis dourado (`da_lapis`) | fechado 1,8 × 2,1 × 0,4; aberto 3,4 × 2,1 × 0,3 | `scripts/modelos/diario_anjo.py` |
| `mochila` | `PROP_MOCHILA` | Props/Personagem | Mochila escolar azul-royal com bolso frontal laranja, zíperes metálicos, alça de mão e alças acolchoadas nas costas. Origem na base, frente `−Y` | 2,3 × 1,7 × 2,7 | `scripts/modelos/mochila.py` |
| `prato_comida` | `PROP_PRATO_COMIDA` | Props/Personagem | Conjunto de almoço: prato fundo fosco off-white (`pc_prato`) com macarrão/almôndegas (`pc_comida`), colher (`pc_colher`), copo de suco (`pc_copo`) e estilhaço separado (`pc_caco_vidro`) | ~3,5 × 2,8 × 1,1 | `scripts/modelos/prato_comida.py` |
| `ponte_desabada` | `CENARIO_PONTE_DESABADA` | Cenarios | Ponte rodoviária de concreto com arcos e pilares sobre ravina rochosa com rio ao fundo, postes, placa de perigo, floresta mista e colinas 360°, com vão central partido (`pd_laje_0/1`, `pd_entulho_*`, vergalhões) para animar desabamento | 840 × 840 | `scripts/modelos/ponte_desabada.py` |
| `escola_bruxaria` | `CENARIO_ESCOLA_BRUXARIA` | Cenarios | Escola de bruxaria gótica (design próprio): claustro de arenito com arcadas ogivais e rendilhado, pátio de calçamento com chafariz de dois níveis, bancos, lanternas e canteiros, salão com portal de arcos escalonados, rosácea roxa, estandartes com estrela, torre alta com agulha de ardósia e sacada, torre redonda, terraço, árvores e montanhas (seção própria abaixo) | 1800 × 1800 (prédios ~112 × 148; torre até z 126) | `scripts/modelos/escola_bruxaria.py` |
| `capa_vilao` | `PROP_CAPA_VILAO` | Props/Personagem | Capa preta longa de bordas rasgadas (forro roxo) com `capuz_erguido` / `capuz_abaixado` e broche, já no espaço do avatar R6 (seção própria abaixo) | 5,7 × 3,2 × 5,5 | `scripts/modelos/capa_vilao.py` |
| `itens_escola_magia` | `PROP_ITENS_ESCOLA_MAGIA` | Props/Personagem | `pulseira_couro` (conta azul emissiva) e `pulseira_preta`, `livro_0..3` (livros gigantes abertos para voar), `lapis` e `lapis_quebrado_a/_b`, `bandeirolas`, `barraca_festival` (seção própria abaixo) | vários | `scripts/modelos/itens_escola_magia.py` |
| `muralha_gigante` | `CENARIO_MURALHA_GIGANTE` | Cenarios | Muralha anelar de pedra antiga em volta da `praca_festival` (mesma origem): 100 acima da cidade, mar de fora em z 92, contrafortes, cornijas, passarela com ameias e lanternas, corda de subida, placa da regra e setor sul em 64 blocos soltos com rachaduras para a enchente (seção própria abaixo) | Ø ~384 × 130 (z −30 a 105) | `scripts/modelos/muralha_gigante.py` |
| `mar_submerso` | `CENARIO_MAR_SUBMERSO` | Cenarios | Mar em volta da `muralha_gigante` (mesma origem): água de referência em z 92 até r 4000, 30 prédios afundados (topos z 100–185) com janelas, telhados equipados e limo na linha d'água, skyline distante e camada `ms_vida_*` (varais, hortas, barracas, lanternas, escadas de corda, pontes de corda, barcos, feira flutuante) para vazio × habitado (seção própria abaixo) | r 186 a 2600 | `scripts/modelos/mar_submerso.py` |
| `cozinha_leo` | `CENARIO_COZINHA_LEO` | Cenarios | Cozinha de casa (episódio "A muralha"): lajota, faixa de azulejo, bancada com pia e fogão, geladeira retrô, guarda-louça alto (topo z 8,5), mesa e 4 cadeiras soltas, vassoura solta, porta para a rua com casas em frente, janela, luminária pendente, teto removível (seção própria abaixo) | 36 × 28 × 16 (+ rua lá fora) | `scripts/modelos/cozinha_leo.py` |
| `itens_enchente` | `PROP_ITENS_ENCHENTE` | Props/Cenario | Objetos que boiam (episódio "A muralha"), um objeto por item com origem no centro da base, em grade 4 × 3 (x 0/10/20/30, y 0/−12/−24; zere a posição ao usar): `ie_porta_madeira` e `ie_porta_azul` (5,2 × 0,8 × 10,3, em pé, frente −Y), `ie_bacia_azul`/`ie_bacia_vermelha` (Ø 5,4 × 1,8), `ie_mesa_plastico` (Ø 6, tampo z 3,3), `ie_mesinha_madeira` (5 × 3,6 × 3,1), `ie_escorregador` (2,9 × 10,8 × 7,6; escada em +Y, rampa desce para −Y), `ie_pneu`, `ie_caixote`, `ie_isopor` (4,8 × 3,2 × 0,6), `ie_boia` (câmara de ar com remendo). Para boiar: deite as portas (gire π/2 em X) e mantenha o topo ~0,3 acima da água | vários | `scripts/modelos/itens_enchente.py` |
| `cidade_muralha` | `CENARIO_CIDADE_MURALHA` | Cenarios | Cidade tomada por zumbis cercada por muro gigante de concreto (seção própria abaixo) | 840 × 980 (+ colinas até r 900) | `scripts/modelos/cidade_muralha.py` |
| `bunker_patio` | `CENARIO_BUNKER_PATIO` | Cenarios | Bunker dos sobreviventes: barricada, abrigo, garagem, horta e pátio (seção própria abaixo); mesmo sistema da `cidade_muralha` | 128 × 128 | `scripts/modelos/bunker_patio.py` |
| `rampa_skate_improvisada` | `PROP_RAMPA_SKATE_IMPROVISADA` | Props/Cenario | Kicker curvo de 38 × 16 × 15 feito de portas, mesas e placas de trânsito (peças soltas `rampa_peca_<i>_<e/d>`, i = 0 no pé a 9 na borda), borda de aço, vigas, caixotes, pneus, tambores. Origem no pé (y −19), sobe para +Y; perfil z = 15·t^2,2 com t = (y+19)/38 | 20 × 38 × 15 | `scripts/modelos/rampa_skate_improvisada.py` |
| `onibus_remendado` | `PROP_ONIBUS_REMENDADO` | Props/Veiculos | Ônibus escolar velho e blindado EM CONSTRUÇÃO (variação do `onibus` da escola): sem rodas, apoiado em 4 cavaletes `obr_cavalete_*`; chapas soldadas, grades, aríete em V, bagageiro, faróis extras `obr_farol_extra_*`. Carroceria OCA: vidros `obr_vidro_*` transparentes, 2 fileiras de bancos (assento z 3,5), motorista em (2,4, −9) com volante. Frente −Y | 10 × 40 × 12,5 | `scripts/modelos/onibus_remendado.py` |
| `onibus_fuga` | `PROP_ONIBUS_FUGA` | Props/Veiculos | O mesmo ônibus remendado PRONTO, com as 4 rodas no chão (`obr_roda*`, `obr_calota*`, eixos em y −12,5 (frente) e 10,5 (trás), raio 1,6) para as cenas de estrada/fuga. Mesmas peças `obr_*`, carroceria oca. Frente −Y | 10 × 40 × 12,5 | `scripts/modelos/onibus_fuga.py` (reaproveita `onibus_remendado.py` com `VARIANTE = "fuga"`) |
| `barreira_quebrada` | `PROP_BARREIRA_QUEBRADA` | Props/Cenario | Trecho leste da barricada do `bunker_patio` (x 63, y −44..−16) depois de derrubado: jerseys `bq_jersey_*` e chapas `bq_chapa_*` tombados para dentro (pivô na base, só giram em Y: anime de 0 até a rotação final), estacas `bq_estaca_*`, 26 sacos `bq_saco_*` e entulho `bq_entulho_*` espalhados; vão aberto em y −37..−23 por onde a horda passa por cima dos blocos. Use no lugar de `bp_barreira_quebra_*` | 12 × 28 × 9 | `scripts/modelos/barreira_quebrada.py` |
| `skate` | `PROP_SKATE` | Props/Personagem | Skate: shape com kick, lixa, chama laranja embaixo, trucks e rodas. Rodas em z 0, bico para −Y | 0,9 × 2,7 × 0,7 | `scripts/modelos/skate.py` |
| `placa_contagem` | `PROP_PLACA_CONTAGEM` | Props/Cenario | Placa de tábuas "dias desde que alguém tentou escalar": faces UV 0..1 `pc_titulo_face` e `pc_numero_face` (quadro-negro) para o texto no three.js; giz e apagador. Encoste a face +Y na parede | 7,6 × 0,8 × 6,5 | `scripts/modelos/placa_contagem.py` |
| `itens_bunker` | `PROP_ITENS_BUNKER` | Props/Personagem | `radio_walkie` (+ `radio_walkie_luz`), `caixa_som` (+ `caixa_som_luz`, em x 4), `panela` (x 8), `chave_inglesa` (x 12) | vários | `scripts/modelos/itens_bunker.py` |
| `zumbi` | `PERSONAGEM_ZUMBI` | Personagens | Zumbi de blocos versão família: pele verde-acinzentada, camisa e calça rasgadas pintadas na peça (texturas claras: a cor do material `zum_pele`, `zum_camisa_*`, `zum_calca`, `zum_cabelo` tinge para variar a horda), cabelo ralo. Mesmos ossos e faixa de rosto do protagonista | 3,98 × 1,3 × 5,4 | `scripts/modelos/zumbi.py` (+ `zumbi_mecanico_texturas.py`) |
| `mecanico` | `PERSONAGEM_MECANICO` | Personagens | Seu Bento, mecânico: macacão azul com zíper, crachá BENTO e graxa pintados na peça, luvas de couro, botas, cinto de ferramentas e rádio de cinto (`mec_radio`, luz `mec_radio_luz`: 0,2 apagado / ~4 chiando). Sem cabelo fixo: no episódio, `cabelo_repicado` grisalho (#a9a9a6). Use em escala 1,06 | 4,3 × 1,5 × 5,3 | `scripts/modelos/mecanico.py` (+ `zumbi_mecanico_texturas.py`) |
| `poco_planeta` | `CENARIO_POCO_PLANETA` | Cenarios | Poço que atravessa o planeta com a cidade nas paredes: núcleo de lava, 12 andares de barracos (pobres), zona do meio com canos e andaimes, grade de ferro com 4 portões, 7 andares de sobrados (ricos), funil com claraboias e gargalo da escotilha (seção própria abaixo) | Ø 220 × 720 (z −60 a 660) | `scripts/modelos/poco_planeta.py` |
| `escotilha_gigante` | `PROP_ESCOTILHA_GIGANTE` | Props/Cenario | Escotilha gigante de aço rebitado: `esc_aro` (aro de aço com rebites), `esc_colar_pedra`, faixa amarela de aviso, `esc_dobradica` (eixo em x 13,4, z 0,9), `esc_tampa` (origem na dobradiça; gire em Y de 0 = fechada a +1,9 = aberta para o céu; em cima ferro enferrujado e alça, embaixo anéis, nervuras radiais e rebites), `esc_fechadura` (latão minúsculo com buraco de chave, filha da tampa, centro da face de baixo em z ≈ −2,5) | Ø 38 × 3,5 (tampa r 12,6) | `scripts/modelos/escotilha_gigante.py` |
| `guarda_poco` | `PERSONAGEM_GUARDA_POCO` | Personagens | Guarda do poço (R6, mesmos ossos e faixa de rosto do protagonista): farda cinza-azulada com distintivo de latão, tarja GUARDA (peito e costas) e emblema do núcleo pintados na peça, calça escura com faixa, botas pretas, `cinto`, `radio_ombro`, `capacete` com aba (osso cabeca; dispensa cabelo) e `lanterna` na mão direita (osso braco_d; lente `gp_lanterna_luz`: emissivo 0,3 apagada / ~6 acesa + SpotLight no three.js apontando para −Y). Sem arma. Use em escala 1,06 | 4,0 × 2,8 × 5,5 | `scripts/modelos/guarda_poco.py` (+ `guarda_poco_texturas.py`) |
| `colar_chave` | `PROP_COLAR_CHAVE` | Props | Colar da mãe: `colar_cordao` (couro marrom, em V no peito; prenda ao osso `tronco`) + `chavinha` de latão (≈0,5; origem no anel; filha do cordão; solte para encaixar na `esc_fechadura` do escotilha_gigante). Feito nas coordenadas do avatar R6: na origem do protagonista, já veste no pescoço | 1,2 × 1,2 × 1,2 | `scripts/modelos/colar_chave.py` |
| `bilhete_mae` | `PROP_BILHETE_MAE` | Props | Bilhete da mãe em dois estados (cada um com origem no centro, deitado): `bilhete_dobrado` (em quatro, 0,8 × 1,0, com `bilhete_fita` adesiva passando da borda) e `bilhete_aberto` (folha de caderno 1,6 × 2,0, vincos em cruz, cantos erguidos; UV 0..1, alto do texto em +Y). A letra vai no three.js: desenhe `biblioteca/texturas/bilhete_mae/papel.png` (1024×1280; pauta em y = 14 % + k·5,3 %, margem em x = 13 %) num canvas, escreva por cima e use como `map` | 1,6 × 2,0 × 0,15 | `scripts/modelos/bilhete_mae.py` (+ `bilhete_mae_texturas.py`) |
| `galoes_agua` | `PROP_GALOES_AGUA` | Props | Galões de água na vara (vendedor de água): `galoes_vara` (vara de madeira de 3,9 ao longo de Y com pano vermelho no ombro direito; prenda ao osso `tronco`) e `galao_frente` / `galao_tras` (galão azul de plástico com água, tampa, alça, rótulo e cordas; origem no nó da vara, balance girando em X; filhos da vara). Feito nas coordenadas do avatar R6: na origem do protagonista, a vara cai no ombro direito (x −1,2, z 4,12) | 0,9 × 4,1 × 3,0 | `scripts/modelos/galoes_agua.py` |
| `submarino_interior` | `CENARIO_SUBMARINO_INTERIOR` | Cenarios | Submarino gigante por dentro: andar dos pobres (chapa, beliches, fila da ração, dutos) e dos ricos (banquete, lustres), átrio com escada e portão, eclusa com a placa da regra, escotilhas com mar falso (seção própria abaixo) | ~58 × 144 × 40 | `scripts/modelos/submarino_interior.py` (+ `submarino_texturas.py`, `_sub.py`) |
| `submarino_exterior` | `CENARIO_SUBMARINO_EXTERIOR` | Cenarios | O mesmo submarino por fora (casco, vela, escotilha do topo, periscópio, lemes, hélice, faróis, janelas acesas) + fundo do mar com pedras, algas, corais e a borda da fossa (seção própria abaixo) | casco 58 × 212; fundo 1200 × 900 | `scripts/modelos/submarino_exterior.py` |
| `fabrica_racao` | `CENARIO_FABRICA_RACAO` | Cenarios | Fábrica de ração secreta: esteira, funil e gaiolas das baratas, moedor com engrenagens, tanques, latas, fogão de luxo, grade do duto que cai (seção própria abaixo) | 36 × 28 × 14 | `scripts/modelos/fabrica_racao.py` |
| `cabine_capitao` | `CENARIO_CABINE_CAPITAO` | Cenarios | Ponte de comando: vigias, console com painel do ar e luz verde, radar, alavanca de subida, periscópio, cadeira, mesa de cartas, grade do duto (seção própria abaixo) | 30 × 24 × 13 | `scripts/modelos/cabine_capitao.py` |
| `dutos_ventilacao` | `CENARIO_DUTOS_VENTILACAO` | Cenarios | Duto de ventilação por dentro (para engatinhar), com grades no piso e luz do cômodo embaixo, curva e grade da ponta | vão 3,6 × 3 × 40 | `scripts/modelos/dutos_ventilacao.py` |
| `capitao` | `PERSONAGEM_CAPITAO` | Personagens | Capitão de blocos (R6, mesmos ossos e rosto do protagonista): farda branca com botões e condecorações pintados, dragonas douradas 3D, calça azul-marinho com faixa, quepe com pala; sem cabelo fixo (use `cabelos_destaque` `franja_lateral` grisalho, na posição original). Escala 1,08 | 4,4 × 1,5 × 6,1 | `scripts/modelos/capitao.py` |
| `itens_submarino` | `PROP_ITENS_SUBMARINO` | Props/Personagem | `bone_amarelo` (nas coordenadas da cabeça do avatar; encaixa em cabeça sem cabelo), `barata` em x 4 (para enxame em InstancedMesh), `racao_tigela` em x 8, banquete em x 16 (`bolo`, `frango_travessa`, `fruteira`, `jarra_suco`, `taca_0/1`) | — | `scripts/modelos/itens_submarino.py` |
| `arena_torneio` | `CENARIO_ARENA_TORNEIO` | Cenarios | Arena do Torneio: coliseu de pedra sobre abismo de névoa, largada ao sul, 7 plataformas suspensas soltas, ponte de 30 tábuas soltas e portão com placa da regra ao norte (seção própria abaixo) | 258 × 258, fachada 47 (+ névoa 2800 e pilares de rocha ao longe) | `scripts/modelos/arena_torneio.py` |
| `bandeiras_paises` | `PROP_BANDEIRAS_PAISES` | Props/Cenario | 8 bandeiras de países fictícios (design próprio): `bandeira_<pais>_mastro` (9 de altura, base z 0) + `bandeira_<pais>_pano` (4,2 × 2,8, subdividido 16 × 10, UV 0..1, origem no topo do mastro, cresce para +X e para baixo; ondule no three.js). Países: `leo` (verde-água/creme, estrela laranja: país do protagonista), `gelo`, `deserto`, `floresta`, `vulcao`, `mar`, `montanha`, `ceu`. Em fileira a cada 8 em X (reposicione). Texturas: `biblioteca/texturas/bandeiras/<pais>.png` (`scripts/modelos/bandeiras_paises_texturas.py`) | 60,5 × 0,5 × 9,4 | `scripts/modelos/bandeiras_paises.py` |
| `corda_bandeiras` | `PROP_CORDA_BANDEIRAS` | Props/Personagem | Corda feita de 8 bandeiras torcidas e amarradas (um material por pano, mesmas texturas das `bandeiras_paises`): `corda_esticada` (x 0 a 30, z 0, raio 0,24; estique em X) com nós `corda_no_1..7` a cada 3,75, e `corda_solta` (em S no chão, y 3..9, nós na malha) | 30 × 9,7 × 1,1 | `scripts/modelos/corda_bandeiras.py` |
| `faixa_dourada` | `PROP_FAIXA_DOURADA` | Props/Personagem | Faixa de testa de metal dourado com frisos, emblema em escudo (`faixa_emblema`) e letra S em relevo emissiva (`faixa_s`, material `faixa_s_luz`: 0 apagado / ~3 aceso). No espaço do avatar R6: na testa, z 5,12–5,30 (acima das sobrancelhas), aro r 0,80–0,89, por fora do cabelo `topete`; escudo na frente (y −1,01, z 5,11–5,44). Prenda `faixa_dourada` ao osso `cabeca`; para o vento arrancar, desprenda e anime (seção própria abaixo) | 1,77 × 1,8 × 0,32 | `scripts/modelos/faixa_dourada.py` |
| `rocha_redemoinho` | `PROP_ROCHA_REDEMOINHO` | Props/Cenario | Rocha preta caída do céu cravada numa cratera no piso: 7 fragmentos Voronoi `rr_frag_0..6` (textura `dark_rock`; faces de corte `rr_veio` roxas emissivas que aparecem como rachaduras brilhantes), núcleo `rr_nucleo` (emissivo roxo), cratera de terra queimada `rr_cratera` (r 9, fundo z −1,2, borda levantada em r 6,4) e lajotas do piso levantadas `rr_lajotas`. Origem no centro da cratera, z 0 = piso (seção própria abaixo) | 18,4 × 18,4 × 7,3 (rocha ~7,5 × 6,5 × 6,5 acima do piso) | `scripts/modelos/rocha_redemoinho.py` |
| `ceu_ilhas` | `CENARIO_CEU_ILHAS` | Cenarios | Céu das ilhas flutuantes (seção própria abaixo): 11 ilhas de moradia no estilo da referência (tampo de grama com beiral arredondado + cone de rocha escura facetada), padaria das nuvens e barbearia flutuante detalhadas, mansão e festa da Nina, escada de corda escondida e mar de nuvens | ~1000 × 1000, ilhas de z 0 a 215 | `scripts/modelos/ceu_ilhas.py` (+ `_ceu.py`, `_lojas_ceu.py`) |
| `carro_voador` | `PROP_CARRO_VOADOR` | Props/Veiculos | Carros da escola sem rodas, com 4 turbinas de flutuação (`cv_jato_luz`, chamas `*_chama_*` com origem no bocal), em 4 cores (`carro_voador_0..3`, x = 0, 20, 40, 60) + `lata_velha` (x 90): verde desbotado com ferrugem, amassados, porta de primer, marcador de combustível (`lv_ponteiro`: gire em X de +0,9 cheio a −0,9 vazio) e luz `lv_alerta` (`lv_alerta_luz`). Frente +X | 14 × 6 × 6 cada | `scripts/modelos/carro_voador.py` |
| `abaixo_nuvens` | `CENARIO_ABAIXO_NUVENS` | Cenarios | Chão sob as nuvens (seção própria abaixo): musgo, pedras, moitas, cratera da queda e escadas verticais de corda e madeira descendo do teto de nuvens (z 150) | 600 × 600 | `scripts/modelos/abaixo_nuvens.py` |
| `tartaruga_gigante` | `CENARIO_TARTARUGA_GIGANTE` | Cenarios | Tartaruga gigante nadando (seção própria abaixo): casco em domo de escudos com faixa de algas e plastrão, pescoço curto caminhável, cabeça com olhos do tamanho de uma casa (pálpebras móveis), nadadeiras, cauda e água de referência transparente | casco 400 × 500 × 75; com cabeça e nadadeiras ≈ 520 × 700 (a água de referência é 3000 × 3000, esconda no three.js) | `scripts/modelos/tartaruga_gigante.py` (+ `_tartaruga.py`) |
| `cidade_casco` | `CENARIO_CIDADE_CASCO` | Cenarios | Cidade de pescadores sobre o casco da `tartaruga_gigante` (mesma origem, seção própria abaixo): 508 casinhas em anéis, ruas radiais, praça com coreto, farol listrado, mureta, portão com a placa da regra, escadaria e escada de corda até o pescoço, postes, árvores, píeres com barcos | 470 × 507 × 116 | `scripts/modelos/cidade_casco.py` (+ `_tartaruga.py`) |
| `lanterna_mae` | `PROP_LANTERNA_MAE` | Props/Personagem | Lanterna antiga de latão e vidro âmbar da mãe: luz interna emissiva `lanterna_luz` (acesa ≈ 5,0, apagada ≈ 0,5), alça em arco; `lanterna_pega` marca a mão. Origem no centro da base | 0,8 × 0,8 × 1,7 | `scripts/modelos/lanterna_mae.py` |
| `seletor_cinto` | `PROP_SELETOR_CINTO` | Props/Personagem | Cinto com seletor de velocidade redondo e digital (episódio do seletor): correia de couro com passadores (`sel_cinto`), base grafite, aro laranja giratório serrilhado `sel_roda` (origem no centro, eixo Y), moldura, tela redonda `sel_tela` (UV 0..1 virada para −Y: o número vai como textura de canvas no three.js), 12 LEDs `sel_led_1..12` (um material por LED: emissivo 0 apagado / ~5 aceso; arco de 300° no sentido horário a partir de baixo-esquerda; 11 e 12 vermelhos) e trava de latão do Léo `sel_trava_a/b` (+ `sel_cadeado`, filho da a; origem no ponto de quebra; esconda na multidão). No espaço do avatar R6: cinto em z 1,98–2,24 (x ±1,03, y ±0,53), seletor na frente com centro (0, −0,6, 2,11), Ø 0,88. Prenda ao osso `quadril` | 2,06 × 1,36 × 1,17 | `scripts/modelos/seletor_cinto.py` |
| `potes_casa` | `PROP_POTES_CASA` | Props/Personagem | 7 potes de vidro com conteúdo e rótulo em português, cada um em 2 peças: `pote_<tipo>` (vidro + conteúdo + rótulo, origem no centro da base) e `tampa_<tipo>` (tampa serrilhada, origem no centro; gire em Z para desenroscar e suba para tirar). Tipos: `picles`, `geleia`, `prego`, `mel`, `azeitona`, `pimenta`, `biscoito`, enfileirados em X a cada 1,3. `bandeja` de madeira com alças em x −5 (2,4 × 1,6). Tamanho exagerado para ler no celular (Ø 0,5–0,72 × 0,72–0,95). Vidro `pote_vidro` transparente (no three.js, opacidade ~0,2) | ~13 × 1,6 × 1,0 | `scripts/modelos/potes_casa.py` |
| `ponte_levadica` | `CENARIO_PONTE_LEVADICA` | Cenarios | Avenida de cidade sobre rio largo com ponte levadiça de duas folhas de aço giráveis, pilares de pedra, 4 torres de tijolo com cabine de vidro, cancelas, semáforos, ~80 prédios com lojas, cais com gradil, postes, árvores, barcos, skyline e morros (seção própria abaixo) | 1400 × 1400 (+ morros r ~900) | `scripts/modelos/ponte_levadica.py` |
| `nilo` | `PERSONAGEM_NILO` | Personagens | Menino franzino de vila antiga, com olhos de fogo: tronco e membros estreitos, túnica cinza-azulada remendada, cinto de corda, botinas; cabelo vinho com pontas em brasa e só duas pontinhas curtas para cima (seção própria abaixo). Use em escala 0,80 | ~3,0 × 1,9 × 5,8 | `scripts/modelos/nilo.py` (+ `nilo_texturas.py`) |
| `demonio` | `PERSONAGEM_DEMONIO` | Personagens | Demônio de pedra vulcânica rachada em brasa, transformação do `nilo`: elmo fechado de cavaleiro com fenda em chamas, chifres enrolados, peito aberto com núcleo em brasa, capa queimada e tridente; armadura em peças soltas (seção própria abaixo). Use em escala 1,9 (~2,7x a altura do herói) | ~6 × 8 × 8,2 (com o tridente na horizontal) | `scripts/modelos/demonio.py` (+ `demonio_texturas.py`; depende de `nilo.py` e `cabelos_destaque.py`) |
| `asas_anjo` | `PROP_ASAS_ANJO` | Props/Personagem | Asas de anjo brancas do herói, penas em 4 camadas com base dourada, no espaço do avatar R6: `asa_e`/`asa_d` com origem na raiz (±0,42, 0,54, 3,50); prenda ao osso `tronco`. Cada asa tem 3 malhas com a MESMA ordem de vértices (`asa_<l>` aberta, `_fechada`, `_batida`): no three.js use as duas últimas como morph targets da primeira e esconda-as. Escudo: forma batida girada ~78° em torno do eixo vertical, para a frente | ~10,5 × 1,5 × 4,5 (abertas) | `scripts/modelos/asas_anjo.py` (+ `asas_anjo_texturas.py`) |
| `padre` | `PERSONAGEM_PADRE` | Personagens | Padre de vila antiga (serve de monge): hábito marrom, capuz abaixado, corda na cintura, crucifixo, sandálias, careca com cabelo branco dos lados. Mesmos ossos e faixa de rosto do protagonista; a saia do hábito é dividida nas pernas (`perna_e/d`) para andar; `livro` no osso `braco_e` (pode esconder). Peças extras: `capuz`, `crucifixo` (tronco), `corda` (quadril) | ~4,2 × 2 × 5,3 | `scripts/modelos/padre.py` (+ `padre_texturas.py`) |
| `espantalho` | `PROP_ESPANTALHO` | Props/Cenario | Espantalho de treino: cabeça de estopa com rosto costurado, camisa xadrez remendada, palha. `espantalho` com origem na base da estaca (gire para balançar ou tombar) e `esp_chapeu` solto (filho) | 5,9 × 3 × 6 | `scripts/modelos/espantalho.py` (+ `espantalho_texturas.py`) |
| `milho` | `PROP_MILHO` | Props/Personagem | `milho_cru` (com palha), `milho_espeto_cru` e `milho_assado` (tostado); origem no ponto de pegada, espiga para +Z (zere a posição X, que vem espaçada) | espiga ~0,6 × 2,2 | `scripts/modelos/milho.py` |
| `rocha_profecia` | `PROP_ROCHA_PROFECIA` | Props/Cenario | Monólito entalhado com a profecia (herói caindo, demônio, vila, textos em português). `rocha_profecia` (material `rp_entalhe`: suba o emissivo de 0 para ~2–3 para acender o texto escondido), `rocha_fixos` (pedras, capim) e tufos soltos `musgo_00`… que tapam o fim do texto (z 3–7,5, face em y −3,5), com origem no próprio centro: encolha e escureça para queimar | ~20 × 13 × 23 | `scripts/modelos/rocha_profecia.py` (+ `rocha_profecia_texturas.py`, `_medieval.py`) |
| `casinha_heroi` | `CENARIO_CASINHA_HEROI` | Cenarios | Casinha de taipa e palha por fora e por dentro (cômodo 20 × 16, piso z 0,5, porta para −Y). Esconder/animar: `cas_teto`, `cas_parede_frente/tras/e/d`, `cas_porta` (origem na dobradiça), `cas_cama_1`, `cas_cama_2` (segunda cama), `cas_riscos` (contagem dos dias na parede de trás), `cas_fogo`, `cas_lareira` (7,2, 6,8), `cas_moveis` (mesa em x 2,6–7,4, y −3,1–0,5), `cas_tapete` (−2, −2,8). Câmeras `cam_cas_fora`, `cam_cas_interior`, `cam_cas_camas`. Sólidos: paredes, camas, móveis, lareira | ~28 × 26 × 23 | `scripts/modelos/casinha_heroi.py` (+ `casinha_heroi_texturas.py`, `_medieval.py`) |
| `vila_profecia` | `CENARIO_VILA_PROFECIA` | Cenarios | Vila medieval verde de dia: praça de pedra, igreja com sino, 18 casas claras de palha, poço, barracas, milharal, colinas e bosques 360° (seção própria abaixo) | 2880 × 2880 (chão plano até r ~150) | `scripts/modelos/vila_profecia.py` (+ `_medieval.py`, `_avatar_r6.py`) |
| `monstro_voador` | `PERSONAGEM_MONSTRO_VOADOR` | Personagens | Gárgula alada gigante (v2, 16/12/2026, substitui a antiga): escultura orgânica musculosa, pele cobre manchada igual na cabeça e no corpo, crânio com 5 cristas, arcada em V, olhos âmbar com fenda, dentes, orelhas longas, espinhos, garras e asas de membrana ocre. Uma malha deformável (pele por pesos), texturas assadas em `biblioteca/texturas/monstro_voador/` (seção própria abaixo) | 39 × 7 × 27 (corpo até z 17,2) | `scripts/modelos/monstro_voador.py` |
| `campo_milho` | `CENARIO_CAMPO_MILHO` | Cenarios | Campo de milho extenso com clareira central gramada, estrada de terra, 1.436 pés de milho altos (7,2–9,2), 1.062 tufos 3D de grama, `espantalho` e 92 árvores + 18 arbustos detalhados reaproveitados da biblioteca (`arvores_lib.py`), celeiro vermelho, silo, moinho, cercas, fardos de feno e colinas verdes 360° (seção própria abaixo) | 1760 × 1760 (miolo plano 300 × 300) | `scripts/modelos/campo_milho.py` |
| `espelho_avo` | `PROP_ESPELHO_AVO` | Props/Personagem | Espelho retangular laranja clássico brasileiro com cantos arredondados e argolinha no topo: vidro refletor plano (`esp_vidro`), 3 arranhões fundos de garra na borda superior direita (`esp_arranhoes`), rachadura no vidro (`esp_rachadura`), fundo de madeira e alças de couro + pega nas costas (`esp_costas_alcas`). Centro em z 1,85, frente refletora −Y | 2,60 × 0,75 × 3,88 | `scripts/modelos/espelho_avo.py` |
| `sala_maquina` | `CENARIO_SALA_MAQUINA` | Cenarios | Sala da máquina na torre velha da ponte: SELETOR MESTRE gigante em forma de tampa de pote, engrenagens, tubos de energia, painel com alavanca, varanda e alçapão com escada (seção própria abaixo) | 32 × 24 × 20 (+ varanda e poço) | `scripts/modelos/sala_maquina.py` |
| `coco_gelado` | `PROP_COCO_GELADO` | Props/Personagem | Coco verde com a tampa cortada, polpa, água, canudo listrado dobrado (`cg_canudo`), sombrinha de papel (`cg_sombrinha`) e gotas. Origem na base; cabe na mão | Ø 1,25 × 2,3 | `scripts/modelos/coco_gelado.py` |
| `cupula_cidade` | `CENARIO_CUPULA_CIDADE` | Cenarios | Cúpula de vidro fumê inteiriça (semiesfera, sem nervuras) sobre a cidade, base de concreto com contrafortes, 15 postes de luz por dentro e portão de aço ao sul. Mesma origem da `praca_festival` (seção própria abaixo) | 355 × 360 × 170 | `scripts/modelos/cupula_cidade.py` |
| `deserto_fora` | `CENARIO_DESERTO_FORA` | Cenarios | Deserto ensolarado em volta da `cupula_cidade` (mesma origem): areia lisa sem pegadas, 18 estátuas + 6 vagas encostadas na cúpula, dunas com capim seco, pedras, rio com margens verdes e acampamento dos sumidos (seção própria abaixo) | 2400 × 2400 × 79 | `scripts/modelos/deserto_fora.py` |
| `porao_prefeitura` | `CENARIO_PORAO_PREFEITURA` | Cenarios | Porão secreto de pedra: salão 60 × 108 com arcos, vigas e lampiões, ~170 estátuas (corredor central, laterais e fundo), oficina do escultor com tablado vazio, porta com escada e boca do duto de ar (seção própria abaixo) | 64 × 112 × 16,5 | `scripts/modelos/porao_prefeitura.py` |
| `estatuas_retrato` | `PROP_ESTATUAS_RETRATO` | Props/Cenario | Duas estátuas-retrato no padrão das `estatuas_pedra`: `estatua_pai` (x 0; cabelo repicado esculpido, rosto triste) e `estatua_leo_inacabada` (x 9; **malha real do cabelo do protagonista** em pedra, curativo, pernas presas num bloco bruto, lascas). Frente −Y, origem no pedestal | 14 × 5,5 × 7 (as duas) | `scripts/modelos/estatuas_retrato.py` (usa o gerador de `estatuas_pedra.py`) |
| `telao_praca` | `PROP_TELAO_PRACA` | Props/Cenario | Telão gigante 16:9 (tela `tp_tela` 24 × 13,5, UV 0..1, base em z 9) em moldura preta com LED, caixas de som e duas torres de treliça atrás. Frente −Y. Na `praca_festival`: (0, 34, 0,25), entre o coreto e a prefeitura | 29 × 5,6 × 23 | `scripts/modelos/telao_praca.py` |
| `sala_telao` | `CENARIO_SALA_TELAO` | Cenarios | Sala de transmissão da prefeitura (seção própria abaixo): púlpito com fundo PREFEITURA, câmera no tripé, mesa com 3 monitores e a alavanca do PORTÃO, refletores, janela, AO VIVO, duto | 16,6 × 12,6 × 6,8 | `scripts/modelos/sala_telao.py` |

## Personagem: PROTAGONISTA (coleção `PERSONAGEM_PROTAGONISTA`)

Avatar R6 no padrão da bíblia de estilo: blocos de cantos arredondados, cabeça cilíndrica (raio 0,74, altura 1,24, bordas 0,2), plástico liso e fosco. Roupa com traços à mão pintados nas próprias peças (atlas 3x2 em `biblioteca/texturas/protagonista/`). De pé na origem, frente para −Y; esquerda do personagem (`_e`) = +X.

| Peça (nome do objeto) | Onde fica (z) | Osso |
| --- | --- | --- |
| `sola_e/d`, `sapato_e/d` (botas pretas) | 0 a 0,56 | `perna_e/d` |
| `perna_e/d` (jeans, rasgo no joelho) | 0,45 a 2,0 | `perna_e/d` |
| `tronco` (jaqueta aberta, gola abaixada desenhada) | 2,0 a 4,0 | `tronco` |
| `braco_e/d` (manga com faixa preta) | 2,42 a 4,0 | `braco_e/d` |
| `mao_e/d` (luva sem dedos + dedos de pele) | 1,96 a 2,46 | `braco_e/d` |
| `pescoco` | 3,96 a 4,12 | `cabeca` |
| `cabeca` | 4,06 a 5,30 | `cabeca` |
| `rosto` (faixa de 150° com UV padrão do kit) | 4,20 a 5,16 | `cabeca` |
| `cabelo` (calota + nuca + mechas, rente à cabeça) | 4,56 a 5,68 | `cabeca` |

- **Esqueleto** `rig_protagonista`: `raiz` → `quadril` → `tronco` → `cabeca` (pivô no pescoço, z 4,0); `braco_e/d` (pivô no ombro, z 3,78); `perna_e/d` (pivô no quadril, z 2,0).
- **Rosto:** material `prot_rosto` em camadas (`scripts/rosto.py`). Camada fixa `marcas` = curativo na bochecha (vale para qualquer expressão). Rosto padrão `protagonista_durao`. Expressões próprias: `protagonista_durao`, `_confiante`, `_bravo`, `_espanto`, `_medo`, `_choro`, `_gargalhada`; ele também aceita qualquer preset do kit.
- **Colisão:** a cabeça passa 0,24 da espessura do tronco; de costas para uma parede, centro a ≥ 0,8 dela.

## Personagem: NILO (coleção `PERSONAGEM_NILO`)

Episódio "Cheguei mil anos cedo demais". Mesmos nomes de ossos, alturas (quadril z 2, ombro z 4, cabeça padrão) e faixa de rosto do protagonista, com corpo estreito: tronco ±0,78, membros de 0,70, pivôs do braço em x ±1,15 e da perna em x ±0,39. Escala 0,80. Peças: `tronco`, `saia`, `cinto` (osso `quadril`), `braco_e/d`, `perna_e/d`, `sapato_e/d`, `pescoco`, `cabeca`, `rosto`, `cabelo`.
- **Olhos de fogo:** monte o rosto com os presets do kit, trocando `camadas/olhos/00NN.png` por `biblioteca/texturas/nilo/olhos/00NN.png` (mesmo número; existem 1–9, 11–19, 21–29, 31 e 41; os fechados 10, 20 e 30 usam o kit).
- **Raiva:** some a camada `biblioteca/texturas/nilo/labaredas.png` (chamas no canto dos olhos) por cima dos olhos e suba o emissivo do material `nil_cabelo` de 0,7 para ~3.
- **Cabelo:** malha única `cabelo`, gradiente por UV (`cabelo.png` + `cabelo_brilho.png`).

## Personagem: DEMÔNIO (coleção `PERSONAGEM_DEMONIO`)

Transformação final do `nilo`. Proporções próprias (não é R6): quadril z 3,2, ombro z 5,75, topo do elmo z ~7,9. Ossos: `raiz`, `quadril`, `tronco`, `cabeca`, `braco_e/d`, `antebraco_e/d`, `perna_e/d`, `canela_e/d`. Mesmos sentidos de giro do protagonista.
- **Armadura solta:** peças `arm_*` (peito, costas, gola, ombreira, braco, manopla, coxa, joelho, greva, pe, abdome_0..2, cinto, saiote_*, costelas, elmo, viseira), mais `chifre_e/d`, com origem no próprio centro: anime cada uma para montar ou quebrar a armadura. Corpo escuro por baixo: `corpo_*`.
- **Elmo:** não tem rosto nem cabelo. `olho_e/d` são as chamas no fundo da fenda (material `dem_olho`). Quando o elmo quebrar, troque pelo asset `nilo`.
- **Peito:** `nucleo` em brasa atrás de `arm_costelas`.
- **Tridente:** objeto `tridente`, osso `antebraco_d`, origem na empunhadura. No repouso fica na horizontal apontando para a frente; com o antebraço a −78° ele fica em pé, ao lado do corpo.
- **Brilho:** suba o emissivo de `dem_rocha` (1,1), `dem_brasa` (1,5) e `dem_capa` (1,4) na transformação.

## Cenário: VILA DA PROFECIA (coleção `CENARIO_VILA_PROFECIA`)

Norte = +Y. Chão em z 0 (praça em z 0,16). Encaixes (empties): `slot_rocha` (0, 6) para `rocha_profecia`; `slot_casinha` (−96, −84, giro 128°) para `casinha_heroi`; `slot_espantalho` (−70, −84) para `espantalho`.
| Parte | Onde fica | Detalhes |
| --- | --- | --- |
| Praça | r 34, centro (0, 0) | `vp_praca`, `vp_meio_fio`; saídas S, O, L e adro ao norte |
| Igreja | torre y 62 a 79, nave até y 123, x ±13 | `vp_igreja` (agulha até z ~78), `vp_sino` (origem no eixo, (0, 70,4, 42,4): balance em X) |
| Casas | anel r ~57 e ao longo das estradas | `casa_dia_0`–`17` |
| Estradas | sul (0, −33)→(−30, −420), oeste (−33, 0)→, leste (33, 2)→, trilha da casinha (−72, −9)→(−82, −64) | fitas `vp_estrada_*`, `vp_trilha_casinha` |
| Praça: objetos | `poco_seco` (−21, −12), `vp_carroca` (21, −15), `vp_barraca_1` (25, 9), `vp_barraca_2` (−25, 10) | |
| Beco | muro baixo `vp_muro_beco` x 26 a 56, y −44 | fardos em (34, −36) |
| Milharal | x −184 a −134, y −136 a −73 | `vp_milharal`, cercas `vp_cerca_*` |
| Árvores | `vp_arvores_perto/meio/longe_N` por setor | |

Câmeras: `cam_vp_aerea`, `cam_vp_praca`, `cam_vp_rua`, `cam_vp_casinha`, `cam_vp_milho`. Sólidos: `casa_dia_*`, `vp_igreja`, `poco_seco`, `vp_carroca`, `vp_barraca_*`, `vp_muro_beco`, `vp_fardos`.

## Prop: CABELOS DE DESTAQUE (coleção `PROP_CABELOS_DESTAQUE`)

Cabelos de mechas pontudas (estilo anime, plástico liso) para a cabeça cilíndrica padrão (raio 0,74, altura 1,24, base z 4,06), a mesma de figurante, protagonista, pai, rei e ferreiro. Use em **antagonistas e coadjuvantes**; os figurantes ficam com os cabelos simples (`cabelo_curto/longo/cacheado`).

- **Uso:** cada cabelo é uma malha já posicionada no espaço do avatar (de pé na origem, frente −Y). No Blender: append/link e parent ao osso `cabeca` mantendo a posição (esconda o cabelo original do personagem). No three.js: ponha o cabelo na raiz do avatar e use `ossoCabeca.attach(cabelo)`.
- **Cores:** um material por estilo (`cab_<estilo>`), troque clonando o material. Padrões: repicado castanho claro, maria-chiquinha loiro, espetado prateado, ondulado loiro-morango (+ `cab_flor` laranja e `cab_flor_miolo`), longo em camadas preto, topete ruivo, franja lateral azul-marinho, coque castanho.
- **Sugestão de papel:** antagonistas → `topete`, `franja_lateral`, `espetado`, `longo_camadas`; coadjuvantes → `repicado`, `maria_chiquinha`, `ondulado_flor`, `coque`.
- **Olhos livres:** a zona dos olhos e sobrancelhas (z 4,66 a 5,04, ±34° da frente, medida nas camadas de `biblioteca/rosto/`) é protegida no script: mechas que entrariam nela terminam acima, e a base do cabelo sobe na testa. Qualquer expressão do kit fica visível.
- **Ombros:** cabelos longos (`ondulado_flor`, `longo_camadas`) e as maria-chiquinhas passam por trás dos ombros (y ≥ 0,6) ou pela frente do peito (y ≤ −0,6), sem atravessar tronco e braços parados; em poses com braço para trás, confira.

## Kit de expressões (qualquer avatar): `biblioteca/rosto/`

Rostos em camadas no formato da **faixa de rosto padrão** (PNG 1024×520 transparente = 150° na frente da cabeça cilíndrica, altura reta + 0,12). Qualquer combinação é só sobrepor PNGs, no Blender ou no three.js. Camadas convertidas do pacote **RbxFacePanelRig v0.1 (MrXen0)**; confira os termos de uso do pacote antes de monetizar.

- **Lista numerada de todas as expressões:** `biblioteca/rosto/previa_numerada.jpg` (82: presets 1–73 e visemas 74–82). Peça ajustes pelo número.
- **Presets** (`expressoes.json` → `presets`): básicas (neutro, sorriso, feliz, gargalhada, sorriso_malandro, confiante, durao, desconfiado, bravo, furioso, triste, choro, espanto, medo, nervoso, entediado, pensativo, olhando_esq, olhando_dir, piscadinha, envergonhado, lingua, olhos_fechados), memes (`meme_*`: sorriso_amarelo, malvado, desconfiado, arregalado, pavor, emburrado, olhos_vazios, raiva, pidao, emocionado, grito, tonto, nocaute), variações (surpreso_feliz, chocado, horrorizado, gritando, chorando_alto, desesperado, nervoso_sorrindo, assustado_lado, determinado, raiva_contida, mal_humorado, concentrado, de_olho, sarcastico, confuso, travesso, orgulhoso, vitorioso, aliviado, timido, beijo, assobiando, decepcionado, cansado, exausto, sonolento, com_frio, nojo, dor, machucado) e as do protagonista (`protagonista_*`).
- **Visemas para fala** (`visemas`, padrão Rhubarb Lip Sync): X repouso, A M/B/P, B K/S/T, C E, D A, E O, F U/W, G F/V, H L.
- **Camadas avulsas** (`camadas/`): `olhos` (58; 10 formatos × pupila: 1–10 sem, 11–20 centro, 21–30 baixo, 31–40 esquerda da imagem, 41–49 direita), `olhos_e`, `olhos_d` (um olho só, para piscar), `sobrancelhas` (6, e `_e`/`_d`), `cilios` (10), `boca` (paradas 31–74), `fala` (74), `extras` (veia_raiva 5, tensao 6, olheira 7, cicatrizes 8–11, corado 21/23, sardas 22, hematoma 19–20, lagrimas…; nomes em `extras_por_nome`), `prontos` (140 rostos inteiros; os 13 `meme_*` vêm daqui).
- **No Blender** (depois do `lib.py`: `exec(open(os.path.join(SCRIPTS, "rosto.py")).read())`):
  - `faixa_rosto("rosto", colecao, z_meio, raio=0.74)` cria a faixa com o UV padrão em qualquer cabeça;
  - `mat = material_rosto("x_rosto", marcas=png_opcional)` cria o material em camadas;
  - `aplicar_expressao(mat, "bravo")` troca o preset (ou recebe um dict de camadas); `falar(mat, "D")` troca só a boca;
  - `animar_rosto(mat, [(quadro, "bravo"), (quadro, "fala:C"), ...])` troca por quadro; `visemas_rhubarb(tsv, fps)` converte a saída do Rhubarb. Chame `registrar_handler_rosto()` ao abrir o `.blend` do vídeo antes de renderizar.
- **No three.js:** o GLB traz a malha `rosto` com o UV padrão, mas não traz as camadas (o exportador não leva a mistura de nós). Monte a textura do rosto num canvas 1024×520 desenhando os PNGs da expressão em ordem (pronto, olhos, cílios, sobrancelhas, boca, extras, marcas) e use-a como `map` da malha `rosto`.
- **Gerar de novo:** `python3 scripts/rosto_kit.py --pacote <pasta do pacote>/textures` (Pillow). Ele refaz `camadas/`, `expressoes.json` e `previa_numerada.jpg`; presets novos entram no dicionário `PRESETS` do script.

## Personagem: FIGURANTE (coleção `PERSONAGEM_FIGURANTE`)

Mesmo R6 do protagonista (tronco 2×1×2, cabeça cilíndrica raio 0,74, faixa de rosto padrão), com roupa lisa de uma cor. Os poderes dos alunos aparecem **nas ações** (voar, esticar o pescoço, correr), nunca pintados no corpo.

- **Cores por material** (troque no three.js clonando o material): `fig_pele`, `fig_camiseta` (manga curta, braço em `fig_pele`), `fig_calca`, `fig_cabelo`, `fig_sapato`. Sem camisa (banhista) = `fig_camiseta` na cor da pele.
- **Cabelos:** malhas `cabelo_curto`, `cabelo_longo` (rabo de cavalo), `cabelo_cacheado`, todas presas ao osso `cabeca`; deixe só uma visível.
- **No visualizador:** aparece como 3 avatares (`PERSONAGEM_FIGURANTE_curto/longo/cacheado`, em `gltf/props/`, com o rosto `sorriso`), gerados por `blender -b biblioteca/figurante.blend --python scripts/exportar_figurante_variantes.py`. Para os vídeos, use o `gltf/figurante.glb` completo (os 3 cabelos juntos).
- **Esqueleto** `rig_figurante`: mesmos nomes e pivôs do protagonista (`raiz`, `quadril`, `tronco`, `cabeca`, `braco_e/d`, `perna_e/d`).
- **Eixos das poses no three.js** (valem para os dois): perna x < 0 = para a frente; braço x < 0 = para a frente/cima (−π = para cima); abrir braço: `braco_e` +z, `braco_d` −z; `tronco` x > 0 = inclina para a frente; `cabeca` x > 0 = olha para baixo, y > 0 = vira para a esquerda do personagem. Frente do avatar = +Z no three.js.
- **Rosto no three.js:** a textura do canvas precisa de `flipY = false` (UV do glTF), senão o rosto sai de cabeça para baixo.
- **Pescoço de girafa:** cilindro extra preso ao osso `tronco` + `cabeca.position.y += n` (ver `videos/poder_tartaruga/renderizador/cast.js`).

## Prop: CASCO DE TARTARUGA (coleção `PROP_CASCO_TARTARUGA`)

No visualizador: `PROP_CASCO_TARTARUGA` (aba Objetos, `gltf/props/`). No three.js: posicione o casco em (0; 3,0; −0,47) no espaço do avatar (Y para cima, costas = −Z) e use `ossoTronco.attach(casco)` para ele acompanhar o tronco.

## Cenário: PRAIA (coleção `CENARIO_PRAIA`)

Enseada brasileira. Sistema do Blender: areia em y < 0, mar em y > 0; a linha d'água é orgânica: `y = costa(x) = 7·sen(0,018x+0,4) + 3·sen(0,061x+1,3) + 1,2·sen(0,17x)`.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Areia seca / molhada | y −95 a −7 / faixa de ~13 junto à linha d'água | Ondulações do vento desenhadas; dunas com restinga (tufos de capim, PNG recortado) em y −95 a −48 |
| Fundo do mar | y > 6 (relativo à costa); z = 0,2 − 0,32·y até y 40, depois −0,04/unidade | Pedras e algas a partir de y ≈ 34. **Embaixo d'água use y ≥ 40 (fundo ≈ −12)**; perto da beira o fundo é raso |
| Água (referência) | plano `agua` em z 0,6 | No three.js é trocado pela água animada (cor por profundidade, raso turquesa → fundo azul) + mar distante |
| Morros com mata | centros (−235, 40) e (245, 60) | Copas arredondadas |
| Coqueiros | fileira em y ≈ −90 (x −200 a 200, a cada 22) e 7 soltos na areia | Folhas recortadas (PNG com transparência: `alphaTest` + `DoubleSide`) |
| Guarda-sóis, toalhas, cadeiras, isopores | 9–11 grupos em y −12 a −40 | |
| Quiosque "COCO GELADO" + 3 mesas | (−25, −62) | |
| Torre do salva-vidas | (150, −18) | Bandeiras vermelhas e amarela na beira |
| Barcos de pescador | (−150, −12) e (−168, −20) | |
| Rede de vôlei | (60, −58) | |
| Castelos de areia | (12, −6) e (−64, −9) | Cuidado com a câmera passando por eles |
| Calçadão de ondas (pedra portuguesa) + mureta | y −112 a −96, topo z 4,9 | Lixeiras e chuveiros na borda |
| Avenida | y −150 a −112, z 4,7 | Ônibus da biblioteca estacionado em (−20, −124) no three.js |

Banhistas, espuma da beira, onda gigante, bolhas e raios de luz embaixo d'água são do renderizador do vídeo (`videos/poder_tartaruga/renderizador/sets.js` e `cast.js`), reaproveitáveis.

## Cenário: ESPORTES (coleção `CENARIO_ESPORTES`)

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Pista de atletismo | retas em x −50 a 50, raio interno 36, 6 raias de 3,6 (y = ±36 a ±58,6) | Linha de chegada em x 20; meio-fio branco; gramado no meio |
| Arquibancada | y 66,6 a 90, x −60 a 60 | 9 degraus com cadeiras coloridas |
| Refletores | (±75, −70) e (±75, 75), altura 46 | |
| Piscina 50×25 | x 95 a 145, y −12,5 a 12,5; fundo z −6; água (plano `agua`) z −0,6 | Azulejo, faixas no fundo, raias de boias, blocos de saída em x ≈ 93, escada |
| Deck de concreto | 10 em volta da piscina, topo z 0,25 | O gramado tem um vão nessa área |
| Banco de fora | x 110 a 126, y −21 a −18,8; assento z 2,2 | De frente para a piscina (+Y) |
| Placa "PISCINA" | (100, −23) | |
| Árvores | anel em volta | |

Sólidos para colisão: `banco_piscina_*`, `placa_piscina_poste`, `bloco_saida*`, `refletor_poste*`, `arquibancada_degrau*`.

## Texturas novas: `biblioteca/texturas/{praia,esportes,casco}/`

Geradas por `scripts/texturas_praia_esportes.py` (Pillow + NumPy, estruturadas, sem granulado): areia seca/molhada, fundo do mar, tronco de coqueiro, tábua, folha de coqueiro e capim (PNG recortado), calçadão de ondas, toalhas, borracha da pista, azulejo, concreto, escudos do casco. Materiais com imagem e UV explícito ficam em `scripts/mat_textura.py` (`mat_tex`, `mat_tex_alpha`, `uv_mundo`, `exportar_glb`); exportam direto para glTF. **Não use `noise` do `mat_flat` em modelos que vão para o three.js**: o nó de ruído não exporta e o material sai branco.

## Compatibilidade

- `scripts/setup.py` aceita Blender 4.2 (`BLENDER_EEVEE_NEXT`) além do 5.x.
- Na VM/nuvem sem Blender instalado: `pip download bpy==4.2.0 --python-version 3.11 --only-binary=:all:` e `python3.11 -m pip install` do arquivo; depois rode os scripts com `python3.11 scripts/modelos/<nome>.py`.

- **Ao exportar um modelo à mão** (sem `promover.py`), registre-o também em `biblioteca/gltf/catalogo.json` (e crie `<cenario>.json` com sol e câmeras), senão ele não aparece no visualizador.

## Inverno: texturas e utilitários (`scripts/inverno_lib.py`)

Texturas fotográficas Poly Haven (CC0) em `tex/` (originais) e `tex/web/` (reduzidas para o GLB): `snow_02`, `snow_03`, `snow_field_aerial`, `rock_face_03` (e `rocha_cinza` = dessaturada e fria), `cliff_side`, `castle_brick_01`, `castle_wall_slates`, `medieval_wood`, `roof_slates_02`, `white_plaster_rough_01`, `wood_planks`, `dark_wooden_planks`, `cobblestone_floor_04`; HDRIs `snowy_field_1k`, `snowy_park_01_1k`, `winter_evening_1k`. O `tex/web/` é gerado reduzindo os originais (Pillow, 1024; 2048 para rocha/neve aérea).
- `mat_foto(nome, prefixo, ...)`: cor + normal map, exporta para glTF. `uv_caixa(ob, tam)`: UV por projeção de caixa em escala real.
- `bola(...)`: pedra/monte orgânico; `tampa_neve(...)`: camada de neve arredondada; `pingentes(...)`; `telhado_duas_aguas(...)`.
- **No three.js:** terrenos de montanha usam `threejs/neve_shader.js` (`aplicarNeve(material, {neve, rocha, cascalho, limiar, suave})`): mistura neve/rocha pela inclinação com projeção triplanar (sem emendas). O material `mon_neve` da montanha é trocado por ele no renderizador.

## Cenário: VILA NA NEVE (coleção `CENARIO_VILA_NEVE`)

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Praça de pedra | centro (0, 0), raio ~22 | Calçamento com manchas de neve; `pinheiro_praca` (34 de altura) no centro, anel de pedras r 7 |
| Rua principal | x −8 a 8, y 18 a 210 (para o norte, rumo à montanha) | Calçamento; lampiões em x ±11 a cada 28 |
| Casas `casa_0`–`casa_7` | anel em volta da praça (raio ~40–50), viradas para o centro | Enxaimel (reboco branco/ocre/rosa + vigas), ardósia com neve, chaminé, janelas com venezianas verdes, pingentes |
| Casas `casa_8`–`casa_25` | rua norte, x ±(22–25), y 40 a 192 a cada 19; frente para a rua | Porta na face voltada para a rua (x ≈ ±16) |
| Placa da regra | (12, −20), rot 0,25, frente −Y | Face `placa_regra_face` (UV 0..1) recebe o texto no three.js; postes e moldura de madeira com neve |
| Pinheiros | ~90 espalhados fora da rua e da praça | Galhos em leque com neve |
| Terreno | 420 × 420; neve mais alta fora da rua e da praça; sobe nas bordas | No three.js, um anel de neve (y 4,2, raio 150–5000) fecha o horizonte |

Materiais que o renderizador controla por cena: `vidro_janela` (emissivo das janelas: dia 0,25, noite 1,0) e `vn_lampiao_luz`. Sólidos para colisão: os nós `casa_N`.

## Cenário: CASTELO DO REI (coleção `CENARIO_CASTELO_REI`)

Origem no centro do pátio, topo do morro (z 0; o morro desce até z ≈ −26). Portão para −Y. No vídeo do rei: posição three.js (−150, 25, −30), rotação Y 1,37 (portão virado para a vila).
- Muralha 84 × 70, altura 22, ameias com neve; 4 torres de canto (r 8,5) com telhado cônico de ardósia nevado e bandeira verde; torres do portão.
- Portão em (0, −35): porta dupla + `portao_grade` (grade levadiça, suba no eixo Z/Y para abrir).
- Torre de menagem x −15 a 15, y −6 a 20, até z 52 + telhado; **sacada do rei** em (0, −9, 29,2) (no three.js local: (0, 29,2, 9)), com balaústres e estandartes verdes com coroa.

## Cenário: MONTANHA NEVADA (coleção `CENARIO_MONTANHA_NEVE`)

Maciço ao norte da vila: pico ~300 em (20, 600), ombros em x ±300, contraforte atrás do gigante em (0, 420). A frente (y < 330) é um **planalto liso** em volta de (0, 300) (altura ≈ 10), onde o gigante fica preso; ela emenda com o chão da vila em y ≈ 200. `cristais_gelo` (material `mon_gelo`) em anel em volta do planalto. `cordilheira` ao fundo (y 820–1300). Use raycast para pôr personagens no chão.

## Personagem: GIGANTE DE NEVE (coleção `PERSONAGEM_GIGANTE_NEVE`)

Blocos orgânicos (superelipsoides com ruído) de rocha cinza com neve em cima. Esqueleto `rig_gigante`: `raiz`, `quadril` (z 50), `tronco`, `cabeca` (pescoço z 96), `braco_e/d` (ombro z 86), `antebraco_e/d` (cotovelo z 62), `mao_e/d` (pulso z 36), `perna_e/d`, `palpebra_e/d`.
- **Olhos:** material `gig_olho` (emissivo; 0 = apagado, ~1,6 = aceso). **Pálpebras:** osso `palpebra_e/d`, rotação X −1,25 abre.
- **Preso na montanha (vídeo do rei):** raiz em (planalto) + (0, −46, 0), monte de neve na cintura, tronco 0,18 para a frente; os braços seguem os mesmos eixos do avatar.
- No ombro cabem personagens: ombro direito no espaço local three.js (−25, 96, 2), esquerdo (25, 96, 2).
- A prisão de gelo (cristais que crescem, casca no rosto e explosão) é do renderizador do vídeo (`videos/rei_natal/renderizador/engine.js`, `criarPrisao`/`prisao`), reaproveitável.

## Personagem: REI (coleção `PERSONAGEM_REI`)

Mesmos ossos e faixa de rosto do protagonista. Barba e cabelo pretos (`rei_barba`) com pontas verdes (`rei_barba_ponta`), sobrancelhas de bloco em V, coroa (`rei_ouro` + `rei_esmeralda`), túnica `rei_tunica`, saia `rei_saia`, manto `rei_manto` com forro vermelho e gola de pele, `cetro` preso ao osso `braco_d` (vara de ouro, garras, esfera de esmeralda).
- **Luz:** no three.js o ouro estoura com facilidade; use `roughness` ~0,58, `metalness` 0,5, `envMapIntensity` 0,45 e cor × 0,82; esmeralda com emissivo ~0,3. Rostos sugeridos: `mal_humorado`, `raiva_contida`, `meme_emburrado`, `meme_malvado`.

## Cenário: DOIS REINOS (coleção `CENARIO_DOIS_REINOS`)

Vale contínuo cortado por uma linha reta em **x = 0**: lado da **noite em x < 0**, lado do **dia em x > 0**. A geometria é uma só; a divisão dia/noite é de luz, feita no renderizador (renderizar a cena com luz de dia e de noite e misturar pela máscara x < 0; o céu também se divide: lua de um lado, sol do outro). Texturas novas: `scripts/fetch_tex_reinos.py`. Script: `scripts/modelos/dois_reinos.py`. Vale 2000 × 1360 (x −1000 a 1000, y −800 a 560) + montanha.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Linha da fronteira | x −0,8 a 0,8, y −800 a 620 | Faixa `linha_fronteira` (material `linha_fronteira`, troque pelo brilho) + `linha_lajes` (lajes talhadas dos dois lados, y −340 a 340) |
| Vagas das estátuas | empties `estatua_slot_00`–`44`, sobre a linha, y −380 a 420 (a cada 15–20) | Rotação alterna 0/180°. Posicione ali o asset `estatuas_pedra` |
| Ponto de encontro (batalha) | (0, −60), raio ~120, plano | Noite: pasto; dia: capim e terra rachada perto da linha; cercas `cerca_linha0–3` em x ±12; placas `placa_regra_dia` (9, −62) e `placa_regra_noite` (−9, −62) com faces `placa_regra_face_dia/_noite` (UV 0..1) para o texto |
| Vila do dia | praça (175, −40), raio 30 | 22 casas `casa_dia_N` (taipa + enxaimel + palha), `poco_seco` no centro, `forja_ferreiro` em (209, −6), `carroca_frutas` |
| Vila da noite | praça (−175, −40), raio 30 | 27 casas `casa_noite_N` (pedra + ardósia, janelas acesas `vidro_janela`), `chafariz_noite` no centro, `carroca_vazia` |
| Castelos | dia (330, 300) e noite (−330, 300), sobre morros (~26) | Muralha 80 × 68, 4 torres cônicas, menagem com estandartes (sol laranja / lua azul), portão para −Y |
| Lago da noite | centro (−300, −260), 95 × 58 | `agua_lago` (material `agua`) em z −2 |
| Lagoa seca do dia | centro (300, −260), 85 × 52 | Terra rachada |
| Estradas | das praças até a linha (param em x ±8), até os castelos, para o sul e para a pedreira | Cascalho |
| Plantações | todo o vale | Retalhos girados (trigo, arado, pasto, palhada, solo, terra seca), sebes `sebes`, `montes_feno` |
| Florestas | `floresta_dia`, `floresta_noite` (~4.800 árvores brócolis; perto da ação com mais polígonos) | Copas mais amarelas no dia |
| Montanha | `montanha` (pico ~700 em (0, 1420), na linha) + `montanha_fundo` (cordilheira e morros laterais) | Neve acima de ~370, rocha nas encostas |
| Velha pedreira | vaga `pedreira_slot` em (360, 600), ao pé da montanha, lado do dia | Asset próprio |

Câmeras (`CAM_DOIS_REINOS`): `cam_aereo_reinos` (0, −980, 330) → (0, 650, 40), 56° (vista da referência); `cam_linha_chao` (0, −150, 6,5) → (0, 200, 14); `cam_vila_dia`; `cam_vila_noite`; `cam_encontro` (−60, −190, 30) → (0, −50, 6).
Sólidos para colisão: `casa_*`, `poco_seco`, `chafariz_noite`, `forja_ferreiro`, `cerca_linha*`, `placa_regra_*`, `carroca_*`, `castelo_*`. Use raycast no `terreno_vale` para pôr personagens no chão (relevo suave; perto das praças e do encontro é quase plano, z ≈ 0,4).
Revisão com o dia e a noite divididos: `blender -b biblioteca/dois_reinos.blend --python scripts/revisao_reinos.py`.

## Prop: ESTÁTUAS DE PEDRA (coleção `PROP_ESTATUAS_PEDRA`)

Objetos `estatua_<pose>`, cada um com origem no centro do pedestal (frente para −Y), enfileirados em X a cada 9 no arquivo: `soldado` (elmo, lança, escudo, capa), `mae_bebe`, `velho_bengala`, `menino_correndo`, `bracos_erguidos`, `mulher_cesto`, `ajoelhado` (capuz), `apontando`, `leitor` (livro), `ferreiro_martelo`. Versão quebrada: `estatua_partida_base` (pedestal + pernas + fratura clara, com o entulho como filhos) e `estatua_partida_cima` (metade de cima caída ao lado).
- Pedra = `marble_rock_01` escurecida (material `est_pedra`, "pedra cinza com riscos brancos da velha pedreira"); fratura mais clara (`est_fratura`); pedestal `quarry_wall` (`est_pedestal`) com sulcos de cinzel na frente.
- Corpo no padrão R6 (cabeça cilíndrica raio 0,74), rosto esculpido em relevo (sem faixa de rosto: não recebe expressões). Altura ~6,6 com pedestal (topo do pedestal z ≈ 0,65).
- No cenário `dois_reinos`, coloque uma estátua em cada `estatua_slot_NN` (varie a pose e a rotação). Sólido para colisão: o objeto inteiro.
- Revisão de assets com várias peças: `blender -b <arquivo> --python scripts/revisao_grade.py -- --colecao <COLECAO>`.

## Prop: ESTILINGUES E PEDRAS (coleção `PROP_ESTILINGUES`)

- `estilingue_dia` (madeira clara) e `estilingue_noite` (madeira escura): forquilha natural com nós e casca na junção, empunhadura de tira de couro em espiral, amarrações de couro nas pontas, elásticos e bolsa de couro costurada. Altura ~1,9. **Origem no centro da empunhadura** (onde a mão segura), forquilha para +Z, bolsa para −Y. No three.js prenda ao osso `braco_d` ou `braco_e` na altura da mão (z ≈ 2,1 no espaço do avatar).
- `estilingue_puxado`: elásticos esticados para trás (+Y) com uma pedra na bolsa (pose de mira).
- `pedra_municao_0`–`7`: seixos de rio (raio 0,18–0,32) para os projéteis da batalha. `saco_pedras`: saco de couro com cordão, cheio de pedras (pendure na cintura).

## Cenário: VELHA PEDREIRA (coleção `CENARIO_VELHA_PEDREIRA`)

Origem no centro do piso (z 0), paredes para +Y, entrada para −Y. Piso 90 × 70; fora dele o terreno sobe (barranco de entulho).
| Parte | Onde fica | Detalhes |
| --- | --- | --- |
| Paredes de corte | bancadas com face em y 22 (z 0–11), 30 (11–21), 38 (21–32); laterais em x ±44/41/38 | Blocos serrados da mesma pedra das estátuas (`vp_corte` = `marble_rock_01`), linhas de serra, fundo `quarry_wall` |
| Estátuas inacabadas | `estatua_inacabada_0` (−16, 6) e `_1` (−10, 9) | Avatar saindo do bloco (cabeça e ombros esculpidos, base bruta com sulcos de ponteiro) |
| Guindaste | (18, 16) | Mastro, lança com roldana, bloco pendurado por cintas, sarilho com manivela |
| Andaime + rampa | x −34 a −18, y 18,5–21,5, plataforma em z 11 | Rampa desce para +X |
| Bancada de ferramentas | (6, −6) | Picareta, marreta, maço, 5 cinzéis, balde, trapo |
| Carrinho de mão | (14, −12) | Com entulho |
| Cancela | y −40, vão x ±7 | Corrente com cadeado; placa com face `placa_pedreira_face` (UV 0..1) para o texto |

Câmeras (`CAM_VELHA_PEDREIRA`): `cam_pedreira_entrada`, `cam_pedreira_aerea`, `cam_estatuas_inacabadas`, `cam_parede_corte`. Sólidos: `bloco_*`, `estatua_inacabada_*`, `guindaste`, `andaime`, `bancada_ferramentas`, `carrinho_mao`, `cancela`, `corte_*`. No cenário `dois_reinos`, a vaga é o empty `pedreira_slot`. Revisão: `blender -b <arquivo> --python scripts/revisao_cams.py -- --colecao CAM_VELHA_PEDREIRA`.

## Personagem: FERREIRO (coleção `PERSONAGEM_FERREIRO`)

Mesmos ossos (`rig_ferreiro`: `raiz`, `quadril`, `tronco`, `cabeca`, `braco_e/d`, `perna_e/d`) e faixa de rosto do protagonista (malha `rosto`, kit de expressões). Peças: `tronco` (camisa de linho), `braco_e/d` (manga arregaçada + antebraço + braçadeira de couro com tiras), `perna_e/d`, `sapato_e/d` (bota com bico de ferro), `pescoco`, `cabeca`, `cabelo_barba` (coroa grisalha nas laterais, barba castanha cheia com mechas grisalhas, bigode e sobrancelhas de bloco), `avental` (couro com bolso, rebites, costura e marca de queimado), `cinto` (fivela, tenaz e bolsinha), `martelo` (osso `braco_d`, cabeça para baixo).
- Rostos sugeridos: `sorriso_malandro`, `meme_malvado`, `raiva_contida`, `bravo`; desmascarado: `meme_sorriso_amarelo`, `chocado`.

## Cenário: PISTA DE BATE-BATE (coleção `CENARIO_PISTA_BATE_BATE`)

Origem no centro da pista, entrada para −Y. Texturas em `biblioteca/texturas/bate_bate/` (chapa, listras, letreiro, regras).
| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Piso de chapa | x ±32, y ±22, z 0,3 | Base de concreto até ±33,5 |
| Mureta | contorno, z 0,3 a 2,6; vão de entrada x ±6 em y −22 | Tábua amarela + faixa de borracha (z 0,8–1,8); pneus empilhados nos 4 cantos |
| Pilares | cantos (±32,7, ±22,7) e meios (0, ±22,7), (±32,7, 0) | Vermelhos/amarelos, até z 13 |
| Teto de grade | z 12,5–13 sobre toda a pista | As antenas dos carrinhos (z 10,9 + piso 0,3) ficam logo abaixo |
| Toldo listrado | pirâmide de z 13 a 20, beiral ±35 × ±25 | Franja vermelha/branca e lâmpadas coloridas (`pbb_lampada_*`, emissivas) |
| Letreiro "BATE-BATE" | x ±12, y −25, z 13,6–19,6 | Emissivo |
| Entrada | portal em arco x ±6, y −26; catraca (0, −24); placa de regras (−9,5, −24) | |
| Vagas dos carrinhos | empties `car_slot_0`–`5` sobre o piso | Instancie `carrinho_bate_bate` em cada uma (cores por `bb_lataria`) |
| Entorno | grama ±260; caminhos; cabine (36, −6); barracas (−34, −52), (30, −54), (−70, −40); bancos, postes e lixeiras em y −34/−40; roda-gigante centro (60, 150, 52) raio 42; ~40 árvores | |
Sólidos: `mureta_*`, `pilar_*`, `pneu_*`, `catraca_base`, `cabine`, `barraca_*`.

## Cenário: SALA DE ESTAR (coleção `CENARIO_SALA_ESTAR`)

Origem no centro do piso; paredes em x ±22, y ±16, pé-direito 14. Paredes de reboco pintado (`biblioteca/texturas/reboco/bege.png`), piso de tábuas.
| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Sofá 3 lugares | centro (0, 12,6), olha para −Y; assento z 3,2 | Almofadas, manta no braço +X; mesinhas laterais em x ±11,8 |
| Poltrona | (15, 4), virada para −X | |
| Mesa de centro + tapete | mesa x ±5, y 0,5–5,5, tampo z 2,6; tapete x ±10, y −4 a 10 | Livros, caneca, controle |
| Rack + TV | rack x ±9, y −16 a −12,8; TV x ±7,5, z 4,4–12,6 | Tela emissiva |
| Estante | x −21,4 a −18,8, y −15 a −7 | Livros |
| Janela | parede −X, y ±9, z 3,5–11,5 | Cortinas, quintal com cerca e árvores, céu emissivo |
| Porta | parede +X, y −2 a 4,5 | Corredor atrás |
| Luzes práticas | pendente (0, 4, z 10), abajur (11, 13, z 7,2) | Use PointLight nesses pontos |
Sólidos: `se_sofa_*`, `se_poltrona_*`, `se_mesa_*`, `se_rack`, `se_estante_*`, `se_mesinha_*`, paredes.

## Cenário: SALA DE AULA (coleção `CENARIO_SALA_AULA`)

Origem no centro; paredes x ±24, y ±20, pé-direito 14. Lousa na parede −Y (alunos olham para −Y), janelas na parede −X, porta na +X (y 8 a 13).
- Carteiras 4 × 4: centro do tampo (x = −13,5 + 8c, y = −6 + 6,2r), tampo z 3,55; vagas `desk_slot_r_c` no assento (z 2,0), 2,8 atrás da carteira.
- Mesa do professor x −12 a −3, y −16 a −12; lousa x ±14, z 4–11,5; relógio na parede +Y (0, 20, 10,5); armário x 8–20 na parede +Y.
Sólidos: `sa_carteira_*`, `sa_cadeira_*`, `sa_mesa_prof`, `sa_armario`, paredes.

## Fases de videogame ("Jogador dois"): cabeçalho `scripts/modelos/_jogo.py`

`_jogo.py` = `_cab.py` + `inverno_lib.py` + `pedra(...)` (rocha flutuante de topo plano caminhável e fundo cônico), `empty(...)` e `camera(...)`. Texturas próprias em `biblioteca/texturas/jogo/` (bandeira quadriculada, adesivo "JOGADOR 2").

### Cenário: FASE DE LAVA (coleção `CENARIO_FASE_LAVA`)

Origem no centro da pedra de início; o caminho vai para +Y.
| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Lava | plano `lava` x ±260, y −140 a 470, z 0 | Material `lava` (emissivo); no three.js troque por lava animada. Crostas escuras `crosta_*` boiando |
| Pedra de início | `pedra_inicio` (0, −6), r 9, topo z 2,2 | Vaga `slot_inicio` |
| Caminho | `pedra_00`–`21`, y 8 a 147 a cada 6,6, x = 9·sen(0,85·i), r 3–4,3, topo z ≈ 2,2 | Topo plano caminhável |
| Campo de pedras | `pedra_campo_*` (70), x ±75, y −20 a 150; 30% no ar (topo z 5–22) | Para a multidão de jogadores |
| Plataforma do botão | `plataforma_botao` centro (0, 164), r 15, topo z 3 | `botao_base` + `botao_pressao` em (−7, 163), topo 3,85 (afunde 0,35 ao pisar); trilha de runas `trilha_botao_*` (`runa_luz`) até a borda (0, 176); vaga `slot_pai` (0, 175,5) |
| Vão do último pulo | y 176 a 196 | `pedra_elevadora` hexagonal em (0, 186), topo z 3 (no GLB, erguida; abaixe 17 e suba quando o botão é pisado) + `runa_elevadora` |
| Plataforma final | `plataforma_final` (0, 210), r 15, topo z 3,5 | Portal de pedra `portal_pilar_*`/`portal_verga` em y ≈ 220, luz `portal_luz` (emissivo); `bandeira_slot` (10,5, 214, 3,5) |
| Paredões | `paredao_e/d_*` em \|x\| 110–135; `paredao_fundo_*` em y ≈ 330 | `lava_cachoeira_*` (emissivo) |
| Vulcão | `vulcao` centro (0, 430), topo z ≈ 160, `vulcao_cratera` | |
Câmeras (`CAM_FASE_LAVA`): `cam_lava_inicio`, `cam_lava_aereo`, `cam_lava_fim`. Sólidos: `pedra_*`, `plataforma_*`, `botao_base`, `pedra_elevadora`, `portal_*`.

### Cenário: FASE DO CASTELO (coleção `CENARIO_FASE_CASTELO`)

Ilhas flutuantes acima das nuvens (sem canos, blocos de "?" nem cogumelos). Origem no centro da ilha de início (topo z 0), caminho para +Y.
| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Ilha de início | `ilha_inicio_*` x ±12, y −12 a 14, topo z 0 | Grama, terra e rocha pendurada; arbustos e flores |
| Blocos flutuantes | `bloco_0`–`4` (5 × 5): (−4, 22, 1,5), (4, 30, 3,5), (−2, 38, 5,5), (6, 46, 4), (0, 70, 5,5) (topos) | Pedra |
| Plataforma suspensa | `plataforma_madeira` x ±5, y 52 a 62, topo z 5; correntes até z 45 | |
| Ilha do castelo | `ilha_castelo_*` x ±32, y 80 a 152, topo z 6 | Lajes do caminho y 86 a 118 |
| Castelo | muralhas x ±18, y 120 a 144, até z 24 + ameias; torres nos cantos (r 4,2) até z 46 + mastro | Portão em arco (0, 120,6), estandartes azuis |
| Bandeira | `bandeira_slot` (8, 104, 6) | Use o asset `bandeira_chegada`; `slot_chegada_primo` (0, 96, 6) |
| Nuvens | `nuvem_*` abaixo (z −45 a −20) e algumas acima | |
Câmeras (`CAM_FASE_CASTELO`): `cam_castelo_inicio`, `cam_castelo_portao`, `cam_castelo_aereo`. Sólidos: `ilha_*`, `bloco_*`, `plataforma_madeira`, `castelo_*`, `torre_*`.


## Prop: TREM ESPACIAL (coleção `PROP_TREM_ESPACIAL`)

Origem no topo do trilho (z = 0), no centro da bitola; frente para −Y. Rodas em x = ±4,5 (bitola 9, raio 1,6). Três vazios-pai, cada um com as suas peças: `locomotiva` (0, 0, 0), `vagao_1` (0, 61,2, 0), `vagao_2` (0, 120,4, 0). Para um trem mais longo, clone `vagao_1` com passo de 59,2 (centro a centro); para curvas, gire cada vazio em torno do centro do anel.

| Parte | Onde fica / nome | Detalhes |
| --- | --- | --- |
| Carroceria | `<carro>_carroceria`, z 4,5 a 19 (largura ±6) | Um material por faixa: azul (`trem_azul`), friso dourado, faixa creme das janelas (z 8,3 a 13,3), teto cinza; no bico da locomotiva, para-brisa contínuo (`trem_vidro`) |
| Janelas (vagão) | 7 por lado, centro z 10,95, y = centro do carro + (0, ±5,15, ±10,3, ±15,5) | `<carro>_tampas` (aço rebitado, visíveis) cobrem `<carro>_vidros`: esconda as tampas para mostrar vidro; `<carro>_molduras` cromadas; `<carro>_rebites` |
| Portas de correr | `<carro>_porta_<d\|e>_<1\|2>`; vagão: y = centro ± 23; locomotiva: só `_1`, y = −18 | Vão de 4,4 × 9,4 (z 5,2 a 14,6), com janelinha e puxador; deslize em Y. Estribo em z 3,4 a 3,9 e corrimãos |
| Locomotiva | bico de y −26 a −40,4; cabine com janela lateral em y −23 | Faróis `locomotiva_farois` (emissivos), farol alto no topo, friso dourado no eixo do bico, limpa-trilhos, crista dorsal, buzinas, 3 venezianas por lado, emblema dourado e letreiro "EXPRESSO CÍRCULO" |
| Vagões | letreiro "VAGÃO 1/2" dourado na saia, ventiladores no teto, calhas | Paredes das pontas com porta de intercomunicação (`_porta_inter`) |
| Truques | `<carro>_truque<n>_*`: vagão em y = centro ± 19,5; locomotiva em y −23,5 e 23,5 | Rodas, frisos, cubos, eixos, molas, caixas de mancal |
| Foles | `<carro>_fole` nas pontas (1,6 cada) | Borracha preta; encostam no fole do carro vizinho |

Materiais para variar no three.js: `trem_azul`, `trem_creme`, `trem_dourado`, `trem_teto`, `trem_tampa`, `trem_vidro`, `trem_farol` (emissivo 6). Sólidos para colisão: `<carro>_carroceria`, `_porta_*` (fechada), `_estribo`, `_truque*_estrutura`, `_limpa_trilhos`.

## Prop: TRILHO EM ANEL (coleção `PROP_TRILHO_ANEL`)

Origem no centro do anel; topo dos trilhos em z = 0 (o mesmo zero do `trem_espacial`). Raio do eixo **R = 160** (trilhos em r = 155,5 e 164,5; circunferência ~1005: locomotiva + ~15 vagões).

| Peça | Versão | Detalhes |
| --- | --- | --- |
| `anel_trilhos` | ambas | Perfil real (patim, alma, boleto), topo polido |
| `anel_dormentes`, `anel_fixacoes` | ambas | 386 dormentes de madeira escura (12,4 × 1,45, topo z −1,0), a cada 2,6; fixações de aço |
| `anel_lastro` | planeta | Leito de brita (`river_small_rocks`), base z −3,2 com 21 de largura: apoie o chão do campo em z ≈ −3 |
| `anel_trelica`, `anel_chapa` | espaço | Viga treliçada de aço sob os dormentes (banzos em z −2,2 e −7,2) e passarela de chapa escura |
| `anel_luzes` | espaço | 96 balizas azuis emissivas (força 8) nas bordas, a cada ~21 |

- **Pôr o trem no anel (three.js):** para um carro de centro no ângulo θ (radianos), posição `(R cos θ, 0, −R sin θ)` em three.js e rotação `y = θ` (com a frente −Y do Blender, o trem anda no sentido horário visto de cima: θ diminui com o tempo). Passo angular entre carros: 59,2 / 160 = 0,37 rad (locomotiva→vagão: 61,2 / 160).
- **Espaço:** esconda `anel_lastro`. **Planeta:** esconda `anel_trelica`, `anel_chapa` e `anel_luzes`.
- Sólidos para colisão: `anel_lastro` (planeta) e `anel_trelica` (espaço); dormentes e trilhos só se um personagem andar sobre a via.

## Cenário: FUNDO ESPACIAL (coleção `CENARIO_FUNDO_ESPACIAL`)

- `ceu_espacial_domo`: esfera invertida (raio 4000, centro na origem), material emissivo `ceu_espacial` (não recebe luz nem projeta sombra). No three.js, use `MeshBasicMaterial` com a textura (`colorSpace = SRGB`), `side: BackSide`, `fog: false` e `depthWrite: false`; ou use a imagem como `scene.background` equirretangular.
- Gire o domo em Z (three.js: Y) para pôr o brilho do sol distante atrás do trem no enquadramento e alinhe a luz direcional com ele. Luz de ambiente fraca e roxa-azulada combina com as nebulosas.
- **Janelas dos vagões:** o painel atrás do vidro usa a mesma `ceu_espacial.jpg` (não há textura pintada à parte).
- Gerar de novo: `python3 scripts/fundo_espacial_tex.py [--w 8192]` (numpy, scipy, Pillow; ~30 s).

## Cenário: VAGÃO RESIDENCIAL (coleção `CENARIO_VAGAO_RESIDENCIAL`)

Origem no centro do piso (z = 0; no `trem_espacial` o piso fica em z 4,5). Paredes laterais com a face interna em x = ±5,6; pontas em y = ±28; teto abobadado de z 11 (paredes) a z 14 (centro). A câmera "de frente" olha para −Y.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Corredor + tapete | x ±2,1, y ±27 | Livre entre os bancos: x de −2,45 a 2,45 (cabe avatar andando de frente) |
| Janelas | 7 por lado em y = 0, ±5,15, ±10,3, ±15,5; vão y ±1,65, z 4,6 a 8,3 | `janela_<d\|e>_<i>_vidro` (i = 1…7 de −Y para +Y; d = lado +X), moldura, peitoril (z 4,3–4,6), cortinas presas, varão |
| Céu falso | `ceu_<d\|e>_<i>` em x = ±6,35 (atrás de cada vidro); `ceu_porta_<l>_<k>` atrás das janelinhas das portas | Recorte da `ceu_espacial.jpg`, emissivo (2,0). Para a revelação, troque ou esconda o painel e mostre o campo do planeta lá fora |
| Janela que quebra | `janela_d_4` (x 5,8, y 0, centro z 6,45) | Estados: `janela_d_4_vidro` (inteira), `janela_d_4_rachado` (rachaduras com transparência), `janela_d_4_cacos` + `cacos_chao` (quebrada: bordas de vidro e cacos no chão, na mesa e nos bancos). Mostre só um estado por vez |
| Cabines | para cada janela: mesa sob a janela (tampo z 3,45–3,62, x de 3,5 a 5,6), bancos em y = janela ± (1,12 a 2,27) | Assento z 2,0 (vaga de sentado), encosto até z 5,85, x de 2,45 a 5,6. Na mesa: livros, caneca e abajur, ou vaso |
| Bagageiros | z 10,1, x de ±3,9 a ±5,3, y ±18 | Tubos de latão, malas coloridas com cintas, 2 vasos pendurados por lado |
| Portas laterais | `porta_<d\|e>_<1\|2>` em y = ∓23, vão 4,4 × 9,4 | Deslize em Y; janelinha com céu falso atrás |
| Portas das pontas | `vr_porta_inter_frente` (y −27,8) e `_tras` (y 27,8), vão 3,8 × 10 | Bom lugar para a placa "NUNCA ABRA" do vídeo |
| Sirenes | `sirene_frente_*` / `sirene_tras_*` sobre as portas das pontas (centro z 11,95) | Cúpula vermelha translúcida, `sirene_<x>_refletor` (gire em Z no three.js), `sirene_<x>_lampada` emissiva (suba a emissão no alarme), caixa de som |
| Luminárias | globos no centro do teto (z 13,5) em cada y de janela e em y ±22 | No three.js, ponha PointLight em (0, y, 12,6) |
| Vestíbulos | y de ±18 a ±28 | Extintor (−4,9, ±26), cabideiro com casaco (x 5,6, y ±26,6), vaso de planta (−4,3, ±22,5) |

Câmeras prontas (coleção `CAM_VAGAO_RESIDENCIAL`): `cam_corredor` (0, −26,5, 7,5) → (0, 10, 5,5), 18 mm; `cam_janela_d4` (0,8, −1,8, 6) → janela d_4, 22 mm; `cam_cabine` (−1,2, 6, 7) → (4,6, −1, 4), 22 mm; `cam_contra` (0,3, −3,6, 1) → (5, 0,6, 7,5), 16 mm; `cam_sirene` (0, 18, 6,5) → sirene de trás, 26 mm.
Sólidos para colisão: `vr_parede_*`, `vr_banco_*`, `vr_mesa_*`, `vr_porta_inter_*`, `porta_*`, `vr_extintor_*`, `vr_vaso_chao_*`, `janela_*_moldura`, `janela_*_peitoril`, `janela_*_cortina*`.

## Casca comum dos vagões: `scripts/modelos/_vagao.py`

`casca(pre, M_PISO, M_BAIXO, M_PAREDE, M_TETO, M_NERV, M_MOLD, M_PORTA, M_METAL, z_baixo=4.0, semente=3)` monta, com prefixo `pre`, a mesma estrutura do `vagao_residencial`: piso (z = 0), paredes com vãos (face interna em x = ±5,6), 7 janelas por lado com vidro e céu falso (`<pre>_ceu_<l>_<i>`), portas laterais `<pre>_porta_<l>_<k>` (y ∓23) e de intercomunicação `<pre>_porta_inter_frente/tras`, teto abobadado e nervuras. Também `cameras(colecao, lista)` e `luzes_revisao(pontos)`. Use em todo vagão novo (exec depois do `_cab.py`).

## Cenário: VAGÃO FAZENDA (coleção `CENARIO_VAGAO_FAZENDA`)

Casca de `_vagao.py` (prefixo `vf`), paredes verde-água, lambri até z 3. Origem no centro do piso.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Passarela | x ±2,2, y −17 a 12,5, topo z 0,22 | Tábuas soltas |
| Canteiros | x ±2,6 a ±5,4, y −16 a 12; terra z 1,5, borda z 1,85 | `vf_plantas_<tipo>_<d\|e>`: alface, cenoura, tomate (estacas até z 5,2), milho (até z 7,2) |
| Luzes de cultivo | x ±4, y −11 e 1 (±5,5), z 11 | Barras emissivas rosadas; globos brancos no centro do teto |
| Curral | y 14 a 28 (cerca em y 14, porteira aberta em x −1,9 a 1,9) | Chão de feno, fardos (canto +X do fundo), cocho (−4,4, 21,5), bebedouro (−4,4, 26,2), balde, forcado. Vagas para vacas: (1, 20,5) e (−1,2, 25) |
| Frente (−Y) | y −28 a −17 | Painel com pá, rastelo e enxada na parede −X; sacos de semente (x 2,6 a 4,9, y ≈ −26); carrinho de mão (2,9, −21,8); regador e mangueira no começo da passarela |

Câmeras (`CAM_VAGAO_FAZENDA`): `cam_fz_corredor`, `cam_fz_canteiro`, `cam_fz_curral`, `cam_fz_ferramentas`. Sólidos: `vf_canteiro_*`, `vf_terra_*`, `vf_cerca_*`, `vf_porteira`, `vf_fardo_*`, `vf_cocho`, `vf_bebedouro`, `vf_saco_*`, `vf_carrinho`, paredes e portas da casca.

## Cenário: VAGÃO SALA DE AULA (coleção `CENARIO_VAGAO_SALA_AULA`)

Casca de `_vagao.py` (prefixo `vs`), piso de ladrilho escolar, barra verde-água até z 4 e parede creme. Origem no centro do piso; alunos olham para −Y.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Lousa frontal | y −19,2, x ±4,6, z 3,6–9,8 | Textura `biblioteca/texturas/trem/lousa_trem.png` (órbita do Expresso Círculo + regra), calha com giz e apagador |
| Mesa do professor | x −5,2 a −1,8, y −16,8 a −14,2, tampo z 3,65 | Globo, pilha de livros, maçã, cadeira atrás (`y −18,5`), mochila em `(−4,8, −13,2)` |
| 10 carteiras e cadeiras | 2 colunas `x = ±3,85` × 5 fileiras `y = −10,5, −4,3, 1,9, 8,1, 14,3` | Corredor central livre `x ±2,4`; tampo z 3,55, assento z 2,0; vagas `vs_desk_slot_<r>_<c>`; cadernos, lápis e estojos |
| Fundo (+Y) | estante `x −5,4 a −2,3, y 25,8–27,6`, mural `x 2,3–5,3`, relógio `(0, 27,6, 11,4)` | Cartazes escolares entre janelas; 5 luminárias fluorescentes no teto (`z 12,7`) |

Câmeras (`CAM_VAGAO_SALA_AULA`): `cam_sa_corredor`, `cam_sa_frente`, `cam_sa_lousa`, `cam_sa_carteiras`. Sólidos: `vs_lousa_*`, `vs_mesa_prof_*`, `vs_carteira_*`, `vs_cadeira_*`, `vs_estante`, `vs_lixo`, `vs_vaso_frente`, `vs_mochila`, paredes e portas da casca.

## Cenário: VAGÃO CINEMA (coleção `CENARIO_VAGAO_CINEMA`)

Casca de `_vagao.py` (prefixo `vc`), carpete bordô com losangos dourados, paredes acústicas escuras, cortinas de veludo entreabertas sobre as janelas espaciais e arandelas douradas. Origem no centro do piso; plateia olha para −Y.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Palco e tela | y −19,2, tela x ±4,5, z 3,1–9,5 | Textura `biblioteca/texturas/trem/tela_cinema.png` (emissivo 1,55), cortinas vermelhas, sanefa dourada, caixas de som |
| 12 poltronas em degraus | 6 fileiras `y = −11,8, −6,4, −1,0, 4,4, 9,8, 15,2` (`z_riser = 0..1,68`), 2 colunas `x = ±3,85` | Corredor central livre `x ±2,35` com frisos iluminados; vagas `vc_seat_slot_<r>_<c>`; copos e baldes de pipoca listrados |
| Fundo (+Y) | projetor `(0, 20,5, 10,9)` no teto, máquina de pipoca `(−3,9, 26,0)`, cartaz `(3,8, 27,4)` | Degraus de descida `y 18,2–20,2` |

Câmeras (`CAM_VAGAO_CINEMA`): `cam_cn_corredor`, `cam_cn_frente`, `cam_cn_poltronas`, `cam_cn_pipoca`. Sólidos: `vc_palco`, `vc_som_*`, `vc_polt_*`, `vc_maq_*`, paredes e portas da casca.

## Cenário: CAMPO DO PLANETA (coleção `CENARIO_CAMPO_PLANETA`)

Vale verde ensolarado ao redor do `trilho_anel` (`R = 160`, base do lastro em `z = −3,2`). Origem no centro do anel; `z = −3,0` na faixa do trilho (`r = 138..184`, limpa de árvores e obstáculos).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Clareira da revelação (θ = 0) | x 172–225, y −45 a 45, z −3 | Logo fora de `janela_d_4`; flores silvestres, tufos de capim, trilha de terra, grande carvalho com balanço `(208, 25)`, banco `(198, −16)`, cerca rústica (`r = 216`) e casinha de campo `(276, 40)` |
| Lago interno | centro `(−36, 28)`, água z −4,35 | Píer de madeira `(4 a −13, 26)`, barco a remo `(−10,5, 19,2)`, vitórias-régias, taboas/juncos e pedras na margem |
| Marcos nas colinas | moinho `(−115, 225)`, celeiro `(268, −132)`, vilarejo nas colinas (`r ≈ 250–330`) | ~330 árvores (frondosas, floridas e pinheiros) e colinas contínuas fechando 360° o horizonte |

Câmeras (`CAM_CAMPO_PLANETA`): `cam_cp_aereo`, `cam_cp_janela`, `cam_cp_trilho`, `cam_cp_vale`. Sólidos: `cp_arvores_troncos`, `cp_cerca_campo`, `cp_banco_clareira`, `cp_balanco_arvore`, `cp_casa_*`, `cp_celeiro`, `cp_moinho`, `cp_pier_lago`, `cp_fardos_feno`.

## Cenário: CIDADE CHUVA & SOL (coleção `CENARIO_CIDADE_CHUVA_SOL`)

Cidade urbana contemporânea partida ao meio em **`x = 0`**: lado da **Chuva (`x < 0`)** com asfalto escuro molhado, poças, canal de drenagem e grama úmida; lado do **Sol (`x > 0`)** com asfalto empoeirado, terra rachada (`mud_cracked_dry_03`), grama seca, chafariz seco `(32, 28)` e quiosque de venda de água `(23, −25)`. Casas (`casa_0..7`), árvores, postes, bancos e carros reaproveitados de `escola.blend`, com colinas 360° fechando o horizonte.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Avenida transversal | `y −16 a 16`, `z 0,12` | Partida em `x = 0` (`ccs_rua_x_chuva` / `_sol`) |
| Avenida da fronteira | `x −14 a 14`, `y −180 a 180`, `z 0,14` | Faixa luminosa `ccs_linha_fronteira` em `x ±0,65` |
| Muro + postes elétricos | `x ±0,75`, muro até `z 2,4`, vão central livre `y −12 a 12` | Postes `ccs_poste_elet_*` com isoladores `ccs_isolador_*` em `y = ±12, ±38, ±64...` |
| Placa da regra | `(6,2, −17,5)`, `z 3,8..8,4`, frente `−Y` | Face `ccs_placa_regra_face` (UV 0..1) para o texto no three.js |
| Quiosque de água | `(23, −25)`, balcão para `+Y` (`tampo z 3,8`) | Barris atrás, letreiro `ccs_placa_quiosque_face` (UV 0..1) |
| Vaga da Torre | empty `torre_slot` em `(0, 58, 0)` | Praça limpa `x ±22, y 36..80, z 0,32` |

Câmeras (`CAM_CIDADE_CHUVA_SOL`): `cam_ccs_aereo`, `cam_ccs_fronteira`, `cam_ccs_quiosque`, `cam_ccs_placa`. Sólidos: `ccs_muro_fronteira`, `ccs_poste_elet_*`, `ccs_placa_*`, `ccs_quiosque_*`, `ccs_barril_*`, `ccs_chafariz_*`, `ccs_casa_*`, `ccs_carro_*`, `ccs_poste_*`, `ccs_banco_*`.

## Cenário: TORRE DO CLIMA (coleção `CENARIO_TORRE_CLIMA`)

Origem no centro da base (`z = 0`), frente para `−Y`. No cenário `cidade_chuva_sol`, posicione em `(0, 58, 0)` (three.js: `(0, 0.32, −58)`).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Base e sala dos tubos | `x ±13, y ±11, z 0..14` | Grade frontal `tc_grade_frontal` em `y −10,5, z 1,8..7,5`; 3 tubos `tc_tubo_chuva_*` + visores `tc_visor_agua_*` + válvulas + 2 tanques `tc_tanque_*`; porta lateral `+X` (`tc_porta_base`) |
| Corpo e escada | `z 14..48` | Escada escalável `tc_escada` na frente-esquerda (`x −5,2, y −9,2, z 0,8..48,8`) |
| Plataforma no topo | `x ±11,6, y ±10,6, piso z 48,0` | Guarda-corpo com vão frontal-direito (`x 1,8..6,2, y −10,3`) |
| Console de controle | `y −6,8, tampo z 51,6` | `tc_alavanca` em `(−2,6, −6,7, 51,6)`, botão vermelho `tc_botao_som` em `(2,7, −6,8, 52,0)`, `tc_microfone` `(1,35, −6,1, 53,4)`, luz emissiva `tc_luz_mic` `(2,7, −5,85, 52,5)` |
| Núcleo e cornetas | centro `(0, 1,8, 55,2)` | `tc_engrenagem_0` / `_1` (giram em Y), esfera `tc_nucleo_esfera` (`tc_nucleo_luz`), 4 cornetas `tc_corneta_0..3` (`z 60,5`), antena até `z 78,5` |

Câmeras (`CAM_TORRE_CLIMA`): `cam_tc_frente`, `cam_tc_grade`, `cam_tc_topo`, `cam_tc_nucleo`. Sólidos: `tc_base_*`, `tc_pilar_base_*`, `tc_corpo_*`, `tc_viga_*`, `tc_painel_*`, `tc_col_topo_*`, `tc_base_nucleo`, `tc_guarda_corpo`.

## Cenário: ESCOLA DE BRUXARIA (coleção `CENARIO_ESCOLA_BRUXARIA`)

Claustro gótico de design próprio (arenito quente `castle_brick_01` em blocos grandes, ardósia `roof_slates_02`, calçamento `cobblestone_floor_04`, lajes `castle_wall_slates`, grama `grass_ground`, montanhas `rock_face_03`; céu `sky_4k.hdr`). Origem no centro do pátio (z 0); o salão fica ao norte (+Y) com o portal virado para o pátio (−Y); portão do claustro ao sul.
| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Pátio | x −32 a 32, y −28 a 30, z 0 | Calçamento + caminhos de lajes em cruz (x ±3 e y ±3) |
| Chafariz | centro (0, 0), borda octogonal r 7,2 (z 0–1,9), degrau r 8,2 | Água `eb_agua` z 1,3; coluna, taça r 3,2 em z 6,3, pináculo e esfera dourada até z 9,5 |
| Bancos de pedra | (±16, 8), (±16, −10) ao longo de X; (±9, 18) ao longo de Y | Assento z 1,9 |
| Lanternas | (±24, −20), (±24, 22), caixa de luz z 9,5–11,3 | `eb_lanterna_luz` emissiva |
| Canteiros | (±27, −23), (±27, 25), r 3,6 | Arbustos; trepadeiras ao pé das arcadas |
| Galerias (arcadas) | leste: arcada em x 32 (y −28 a 30), fundo x 41–43,2; oeste: x −32 / −41; sul: y −28 / −37, arcada x −32 a 32 | Arcos nascem em z 8,6, topo 16,6; piso da galeria z 0,35; teto de madeira z 16,3; telhado de uma água até z 22,7 |
| Portão do claustro | no meio da galeria sul, vão ≈ x −2,9 a 2,9, y −37 a −39,2 | `portao_folha_e/d` (madeira, até z 10,8; gire em Z para abrir); fora: `caminho_portao` e `rampa_portao` descendo até y −90, z −9 |
| Salão principal | x −24 a 24, y 30 a 92, paredes até z 44, cumeeira z 60 | Portal: arcos escalonados (vão x ±6,2, nascem em z 12, ápice ≈ z 22), `portal_folha_e/d`, 3 degraus em y 25,5–30; placa "ESCOLA DE MAGIA" z 24,4; rosácea (0, 29,3, 32,5) r 5,2 `eb_vitral`; estandartes roxos em x ±17 (z 31,5–43) |
| Torre alta | centro (34, 64), 16 × 16, até z 78 + agulha até z 126 | Sacada virada para o pátio em (34, 51,8–56, z 52) com porta escura; 4 torrinhas nos cantos |
| Torre redonda | (−44, 40), r 7,5, até z 52 + telhado até z 78 | |
| Torres de canto | (±41, −37), r 4,6, até z 45 | |
| Terraço e entorno | terraço x −56 a 56, y −48 a 100 (topo z −0,05); terreno z −9 até ±900 | 46 árvores; 18 montanhas a 520–760 do centro |

Câmeras (`CAM_ESCOLA_BRUXARIA`): `cam_patio` (6, −22, 4,2) → portal; `cam_patio_aberto` (−24, −24, 3) → (6, 26, 16); `cam_arcada` (−8, −6, 3,2) → arcada leste; `cam_galeria` dentro da galeria oeste; `cam_torre` → sacada; `cam_portao_fora`; `cam_aereo_escola` (120, −190, 120).
Pontos bons para personagens: o pátio todo (evite r < 8,5 do chafariz), degraus do portal, galerias (piso z 0,35), sacada da torre (z 52), caminho do portão. Sólidos para colisão: `chafariz_*`, `banco_*`, `lanterna_*`, `canteiro_*`, `gal_*_pilar_*`, `gal_*_contraf_*`, `gal_*_canto*`, `gal_*_externa*`, `portal_arco_*`, `portal_degraus_*`, `fachada_contraf_*`, `torre_*`, `salao_*`. Materiais controláveis: `vidro_janela` (emissivo das janelas), `eb_lanterna_luz`, `eb_vitral`.

## Prop: CAPA DO VILÃO (coleção `PROP_CAPA_VILAO`)

Peças no espaço do avatar R6 (de pé na origem, frente −Y; mesma cabeça de figurante/protagonista/pai). No three.js: ponha na raiz do avatar e use `ossoTronco.attach(...)` para `capa_corpo`, `capa_gola`, `capa_fecho`, `capa_fecho_corrente`, `capuz_abaixado`; `ossoCabeca.attach(capuz_erguido)`. Mostre só um capuz por vez (erguido = mistério; abaixado = revelação). O capuz erguido deixa livre a zona do rosto (±52° da frente). Materiais `capa_tecido` (preto-arroxeado fosco) e `capa_forro` (roxo). A capa abre na frente e cobre os ombros (largura 4,4); braços muito abertos podem atravessar a borda: confira na checagem de colisão.

## Prop: ITENS DA ESCOLA DE MAGIA (coleção `PROP_ITENS_ESCOLA_MAGIA`)

| Objeto | Onde fica no arquivo | Uso |
| --- | --- | --- |
| `pulseira_couro` / `pulseira_preta` | (0, 0, 0) / (2, 0, 0); anel horizontal r 0,58, conta em y −0,66 | No antebraço (osso `braco_e/d`, z ≈ 2,75, centro do braço x ±1,5). Contas `pulseira_conta_mat` (azul, emissivo 0,6: suba para ~4 quando esquenta) e `pulseira_conta_preta_mat` |
| `livro_0..3` | x 6, 12, 18, 24 | Livro aberto 4,7 × 3,4 × 0,55 (capas `livro_capa_vermelha/azul/verde/roxa`); um avatar fica de pé ou sentado em cima (topo das páginas z ≈ 0,6) |
| `lapis`, `lapis_quebrado_a/_b` | y −6 e −7,5 | Lápis de 1,5 ao longo de X; nas mãos, escale ~0,6 |
| `bandeirolas` | de (−20, 12, 0) a (20, 12, 0), barriga até z −3 | Pendure entre postes/lanternas; escale em X para outros vãos |
| `barraca_festival` | centro (−16, −10), 8,6 × 6,8 × 10,3 | Lona listrada `barraca_lona_a/_b`, balcão, frascos coloridos; frente −Y |


## Cenário: CIDADE MURALHA (coleção `CENARIO_CIDADE_MURALHA`)

Cidade tomada por zumbis cercada pelo muro do governo. Mesmo sistema de coordenadas do `bunker_patio` (carregue os dois juntos; o bunker ocupa x −64..64, y −104..24).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Muro | y 60..66, x −420..420, altura 42 | Painéis de concreto com juntas (`cm_muro_*`), faixa zebrada na base, passarela e parapeito no topo, arame farpado em espiral, torres de holofote a cada 96 (`cm_torre_*`, luzes `cm_holofote_luz_*`), placas de aviso `cm_placa_aviso_face_0..3` (UV 0..1) |
| Rua do muro | y 26..58 | Asfalto rachado, mato, pneus, sacos de lixo, carros abandonados; onde a horda se junta |
| Cidade abandonada | ruas em x = ±110 e y −160 | Casas, postes, árvores e carros da biblioteca, tábuas pregadas, blocos jersey |
| Carro do alarme | (84, −30) | Piscas `cm_alarme_pisca_0..3` (emissivo) |
| Outro lado | y > 66 | Estrada `cm_estrada_fora` (x −10..10), guard-rail, árvores, lavouras; pouso do ônibus em y 110..170 |

Câmeras (`CAM_CIDADE_MURALHA`): `cam_cm_rua_muro`, `cam_cm_aereo`, `cam_cm_fora`, `cam_cm_alarme`. Sólidos: `cm_muro_*`, `cm_torre_*`, `cm_jersey_*`. No three.js, o concreto do muro fica melhor com a textura em cinza e contraste baixo (a foto original puxa para marrom).

## Cenário: BUNKER E PÁTIO (coleção `CENARIO_BUNKER_PATIO`)

| Parte | Onde fica (x, y) | Detalhes |
| --- | --- | --- |
| Barricada | perímetro x ±63, y −105..21 | Jerseys + chapas onduladas + sacos de areia + estacas, altura ~9; trecho quebrável `bp_barreira_quebra_0..7` em x 63, y −44..−16 |
| Abrigo | x −60..−26, y −100..−62, altura 14 | Porta norte (x −46..−40), beliches, mesa com bancos, prateleiras com latas, lampiões `bp_lampiao_luz_*`; vaga `placa_slot` na parede norte interna (frente −Y); teto destacável `bp_teto_abrigo` |
| Garagem | x −22..22, y −100..−58, altura 18 | Portão de enrolar `bp_portao_garagem` (derrubável, origem na base); bancada, ferramentas, pneus, tambores, guincho; vaga `onibus_slot` (0, −79) com rotação Z = π; luminárias `bp_luz_garagem_*`; teto `bp_teto_garagem` |
| Leste | x 26..60 | Caixa d'água, canteiros, varal, barracas de lona |
| Pátio | y −58..20 | Vaga `rampa_slot` (0, −2), mini rampas de porta, tambor de fogo (−22, −44), postes com lâmpadas, fiação com lâmpadas, bancos |

Sólidos: `bp_barricada_*`, `bp_abrigo_parede_*`, `bp_garagem_*`, `bp_mesa_tampo`, `bp_banco_*`, `bp_beliche_pe_*`, `bp_tambor_fogo`, `bp_poste_*`, `bp_caixa_agua`.

## Cenário: POÇO DO PLANETA (coleção `CENARIO_POCO_PLANETA`)

Buraco vertical que atravessa o planeta; o eixo do poço é o eixo Z, centro (0, 0). Parede de rocha no raio 90 (`pp_parede_nucleo/pobres/ricos`). Casas, árvores e postes são cópias de malhas compartilhadas (fontes na coleção oculta `PP_FONTES`).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Núcleo | lago `pp_lava` (emissivo) em z −6..−4, ilhas `pp_ilhas_rocha`, rachaduras `pp_racha_*` na parede até z ~60 | Luz quente vem daqui |
| Andares dos pobres | plataformas em anel r 72..90, topo em z 30, 54, … 294 (`pp_plat_<z>`) | Barracos de chapa ondulada `pp_casa_<z>_<ang>` (frente para o centro, fundo na parede, r 79..89), lampiões, varais com roupas, guarda-corpo r 72,5 (corrimão z +3,6) |
| Pontes de tábua | `pp_ponte_0..2` em z 78, 174, 246 (ângulos 0,35, 1,3, 2,4 rad), atravessando o poço, barriga de −3 no meio | Cordas `pp_ponte_corda_*` |
| Zona do meio | z 294..410 | Canos em anel z 320/352/384, luminárias, andaimes `pp_andaimes` |
| Grade de ferro | z 410 (vigas até z 408,8), cobre o poço inteiro | `pp_grade_*`; 4 portões `pp_portao_0..3` (origem na dobradiça; rotação local em Z: 0 = aberto, −π/2 = fechado) no topo das escadas, ângulos 28°, 118°, 208°, 298° |
| Placa da regra | ângulo 225°, r 88,8, z 388..396,5, presa por correntes | Face `pp_placa_regra_face` (UV 0..1) recebe o texto no three.js |
| Andares dos ricos | topo em z 430, 454, … 574 | Sobrados de reboco claro com telhado de ardósia, sacadas, floreiras, árvores em vaso, postes com luz |
| Escadas | 4 lances por andar, começando nos ângulos 0°, 90°, 180°, 270° e subindo 28° de arco, degraus r 81..89 | `pp_escada_<z>_<ang>`; da última pobre (294) até a grade e da grade até 430 são lances longos e íngremes |
| Canos verticais | ângulos 50°, 140°, 230°, 320°, r 87,4 (dois por grupo, Ø 2,4 e 1,6), z −10..648 | Abraçadeiras a cada 12: é por eles que se escala por fora dos portões |
| Teto | funil de z 590 (r 90) a z 650 (r 13); claraboias emissivas `pp_claraboias` em r 76/z 609 e r 52/z 627 | Gargalo de aço `pp_gargalo_aro` (r 12,4..17, z 646..652) |
| Vaga da escotilha | centro (0, 0, 660), tampa fechando o gargalo | Use o `escotilha_gigante` com a origem em (0, 0, 660); no three.js a tampa abre girando `esc_tampa` em torno do eixo da dobradiça |

Câmeras (`CAM_POCO_PLANETA`): `cam_pp_fundo` (do meio, olhando para cima), `cam_pp_aereo` (do gargalo para baixo), `cam_pp_andar` (caminho de um andar pobre), `cam_pp_grade` (sob a grade), `cam_pp_escotilha`, `cam_pp_nucleo`.
Pontos bons para personagens: caminho dos andares (r 73..78, no topo da plataforma), degraus das escadas, pontes, sobre a grade (z 410). Sólidos para colisão: `pp_plat_*`, `pp_plat_borda_*`, `pp_gc_*`, `pp_casa_*`, `pp_escada_*`, `pp_cano_*`, `pp_portao_*`, `pp_portao_moldura_*`, `pp_grade_vigas`, `pp_ponte_*`, `pp_poste_*`, `pp_arvore_*`.
No three.js não há luz: use pontos quentes no núcleo e nos andares pobres, luz fria/dia vindo das claraboias para os ricos, e bloom nos emissivos (`pp_lava_mat`, `pp_racha_lava_mat`, `pp_lampada_mat`, `pp_janela_mat`, `pp_claraboia_mat`).

## Cenário: ARENA DO TORNEIO (coleção `CENARIO_ARENA_TORNEIO`)

Origem no centro do abismo; topo do percurso em z 0; largada ao sul (−Y), portão ao norte (+Y). Episódio "Só um termina". Texturas: `castle_brick_01`, `stone_wall`, `cobblestone_floor_04`, `medieval_wood`, `cliff_side` (as mesmas de `dois_reinos`/`fase_lava`).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Abismo | parede `parede_abismo` r 66..80, z −70..0; `nevoa_mar` plano em z −42 (2800 × 2800) | No three.js troque a névoa por plano animado + fog; `pilar_rocha_0..13` saem da névoa a r 230..520 |
| Passarela da borda | `anel_borda` r 66..80, z 0 | Caminho em volta do abismo; `mureta_borda` r 79,2..80,4 (altura 2,4) com `braseiro_0..11` (fogo `braseiro_fogo_*`, emissivo) |
| Arquibancada | `degrau_0..9` r 80,4..124, z 2,4..34,4 (degraus de 4 × 3,2); vão de 70° a 110° (norte) para o portão | Plateia em InstancedMesh no three.js: assento do degrau k em r ≈ 82,4 + 4k, z 5,6 + 3,2k |
| Fachada e galeria | `fachada` r 124..128 até z 46, `cornija`, `galeria_pilares`, `toldo_0..15` (4 cores) | `mastro_topo_0..23` e vagas `slot_bandeira_0..23` (z 60, rotação já virada para fora): pendure os panos das `bandeiras_paises` |
| Largada | `largada` x ±14..18, y −80..−56, z 0; `linha_largada` em y −59 | `largada_coluna_e/d` em (±16, −60) com faixa de corda entre elas |
| Plataformas | `plataforma_0..6` (origem no centro do topo, z 0) em (−7,−48) (7,−38) (−6,−27) (8,−16) (−5,−5) (7,6) (−2,16); raio 5,6 (pares) / 6,2 (ímpares); rocha `plataforma_<i>_rocha` filha | Para desabar: anime a plataforma (o filho vai junto). Vãos de ~5 entre elas |
| Ponte final | cabeceira `ponte_cabeceira_s_piso` y 22,5..27,5; tábuas `ponte_tabua_00..29` y 28..55 (largura x ±2,6, topo ~z 0 com barriga de −0,35; origem no centro de cada tábua) | Corrimãos `ponte_corrimao_e/d` (z ~2,6) e cabos `ponte_cabo_e/d`; postes nas pontas. Para rachar: solte/gire as tábuas uma a uma |
| Terraço e portão | `terraco_portao` y 56..86, z 0; `torre_e/d` (x ±10,5, y 72..82, até z 34) e `muralha_portao_e/d` (x ±15..46, até z 30) | Folhas `portao_folha_e` (dobradiça em x −6) e `portao_folha_d` (dobradiça em x 6), y 72,6, altura 21,4: abra girando em Z (e: −; d: +). Vão escuro atrás (`portao_vao_fundo`) |
| Placa da regra | `placa_regra` sobre o arco; face `placa_regra_face` x −7,6..7,6, z 25,2..30,8, y 70,55, UV 0..1 virada para −Y | Desenhe "SÓ UM TERMINA" no three.js (CanvasTexture). Tochas `tocha_e/d` em (±6,6, 71,6, 13) |

Câmeras (`CAM_ARENA_TORNEIO`): `cam_largada` (na largada olhando o percurso), `cam_aerea`, `cam_ponte` (da cabeceira para o portão), `cam_portao_baixo` (contra-plongée do portão), `cam_plateia`.
Pontos bons para personagens: largada (y −70..−60), topo das plataformas, tábuas da ponte, terraço do portão (y 58..70), passarela da borda. Sólidos para colisão: `plataforma_*`, `ponte_tabua_*`, `ponte_corrimao_*`, `ponte_poste_*`, `largada`, `largada_coluna_*`, `terraco_portao`, `torre_*`, `muralha_portao_*`, `portao_folha_*`, `mureta_borda`, `braseiro_*`, `anel_borda`.

## Prop: FAIXA DOURADA (coleção `PROP_FAIXA_DOURADA`)

Faixa do Rafa (rival nível S de "O único nível F"). É o "projetor" do falso S: no three.js, a letra S flutuante sobre a cabeça nasce do emblema; quando o vento arranca a faixa, o S apaga e aparece a letra verdadeira.
- **Uso no three.js:** ponha `faixa_dourada` (com os filhos `faixa_emblema` e `faixa_s`) na raiz do avatar e faça `ossoCabeca.attach(faixa)`. Para arrancar: `scene.attach(faixa)` e anime posição/rotação. Inclua a faixa na layer 2 (cabeça) e fora de `parts` na colisão.
- **Encaixe:** testada com o cabelo `topete`; com cabelos mais volumosos na testa (`espetado`, `longo_camadas`), confira num render de frente que o escudo fica por fora.

## Prop: ROCHA DO REDEMOINHO (coleção `PROP_ROCHA_REDEMOINHO`)

Rocha preta caída do céu. Na `escola`, encaixe na praça diante dos degraus, centro em (0, 76, 0,55) do Blender (three.js: (0, 0,55, −76)); o piso da praça fica em z 0,55.
| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Fragmentos `rr_frag_0..6` | em volta do centro (0, 0, 2,6), rocha inclinada | Origem no centro de cada fragmento; para o CRAAACK, mova ao longo de (origem − (0, 0, 2,6)) e gire. Encolhidos 3,5% para abrir as rachaduras roxas |
| Núcleo `rr_nucleo` | esfera r 2,3 em (0, 0, 2,9) | Emissivo roxo (`rr_nucleo_luz`, ~4–6 pulsando); esconda depois da explosão |
| Cratera `rr_cratera` | r 3,3 a 9,2; fundo z −1,2; borda levantada r ≈ 6,4 (z até ~0,9) | Terra queimada (`rock_boulder_dry` escurecida); borda externa em z 0 |
| Lajotas `rr_lajotas` | 26 placas em r 6–8,6, inclinadas para fora | Piso intertravado nas faces de cima |

Sólidos para colisão: `rr_frag_*` (enquanto inteiros) e `rr_lajotas`. Materiais controláveis: `rr_veio`, `rr_nucleo_luz` (emissivo).

## Cenário: SUBMARINO INTERIOR (coleção `CENARIO_SUBMARINO_INTERIOR`)

Casco cilíndrico ao longo de Y, eixo em z 12, raio interno 28 (externo 29); anteparas em y ±72. No three.js: (x, y, z) → (x, z, −y), então a eclusa fica em z +72 e as portas estanques em z −72.

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Andar dos pobres | piso z 0, teto (laje) z 13,4 | Beliches de 3 andares `beliche_<d/e>_<i>_*` em x ±17..21,5, y −66..−31 e 32..67; mesas de ferro `mesa_ferro_<j>_<±1>` em x ±13, y −22/−10/2/14; lâmpadas frias `lamp_baixo_*` (z 10,3) |
| Fila da ração | balcão `balcao_racao` x ±8, y 22..24 (tampo z 3,85); dispensador `dispensador_racao` em (0, 27,5), bico `dispensador_bico` z 4 | Tigelas e ração no balcão |
| Andar dos ricos | piso z 14,4 | Mesas de banquete `mesa_banquete_<j>_<±1>` x ±17, y −56..52 (tampo z 18); cadeiras; lustres `lustre_*` (lâmpadas z 28); tapete vermelho em volta do átrio |
| Átrio | vão x ±9, y ±28, guarda-corpo de latão | Escada `escada_atrio_*` x −8,4..−4 subindo de y −8 (z 0) a y −28 (z 14,4); portão `portao_escada` (origem na dobradiça x −4; gire em Z: π/2 aberto, 0 fechado) |
| Eclusa e regra | y −72 | `porta_eclusa` + `porta_eclusa_volante` (gire no eixo Y), faixa de aviso, `placa_regra_face` (UV 0..1, texto no three.js: espelhe em U) |
| Escotilhas | 11 por lado e por andar, y −60..60 a cada 12, z 7 e 23 | `escotilha_vidro_*`; atrás, `mar_fora` (cilindro emissivo; no three.js escale 2× em torno do eixo para caberem peixes) |
| Duto | `duto_baixo_*` x −12,9..−9,1, z 9,4..12,6 ao longo de Y; grades `duto_grade_<k>` em y −40/−8/18/44 | |
| Sirenes | `sirene_*` (+ `_lampada`) nas anteparas e no casco | Suba a emissão no alarme |

Câmeras (`CAM_SUBMARINO_INTERIOR`): `cam_atrio`, `cam_fila_racao`, `cam_banquete`, `cam_balcao_ricos`, `cam_eclusa`, `cam_corredor_baixo`, `cam_escotilha`. Sólidos: `mesa_ferro_*`, `banco_ferro_*`, `balcao_racao`, `dispensador_racao`, `porta_eclusa`, `beliche_*_estrutura`, `caixote_*`, `mesa_banquete_*_toalha`, `vaso_*`, `escada_atrio_longarina_*`.

## Cenário: SUBMARINO EXTERIOR (coleção `CENARIO_SUBMARINO_EXTERIOR`)

Alinhado com o interior (eixo z 12, proa +Y, hélice em y −108). `sub_escotilha_topo_tampa` (dobradiça em y 6,3, z 64,5; gire em X até −1,9), `sub_helice` (gire em Y), `sub_janelas_luz` (emissivo), `sub_farol_*`. Fundo do mar `fundo_mar` em z ≈ −24; a fossa cai a partir de x ≈ 100. No three.js o casco fica melhor em cor chapada azul-aço (sem a textura de ferrugem). Câmeras `CAM_SUBMARINO_EXTERIOR`. Para a superfície: suba o grupo até o topo do casco ficar ~5 acima da água (vela ~33 acima).

## Cenário: FÁBRICA DE RAÇÃO (coleção `CENARIO_FABRICA_RACAO`)

Sala x ±18, y ±14, z 0..14. `esteira_correia` (role o offset em V), `funil_baratas` (−14, 0), `gaiola_<i>_<j>` na parede y −14, `moedor` x 6..11 com `engrenagem_0/1`, `tanque_racao_<k>` + `tanque_nivel_<k>`, `grade_duto_fabrica` (dobradiça x 2, y −8..−5, z 14; gire em Y), fogão e balcão de mármore no canto x 11..17,5, y −13,6..−6. Câmeras `CAM_FABRICA_RACAO`.

## Cenário: CABINE DO CAPITÃO (coleção `CENARIO_CABINE_CAPITAO`)

Sala x ±15, y ±12, z 0..13; vigias na parede y −12. `console` em arco, `painel_ar_face` (UV 0..1; no three.js gire 180° no eixo local para virar para a sala), `luz_ar`, `radar_tela`, `alavanca_subida` (origem (8, −8, 4); gire em X de 0,44 a −0,95), `periscopio` + `periscopio_ocular` (0, 0,9, 5,4), `cadeira_capitao` (0, 4,5), `mesa_cartas`, `grade_duto_cabine` (−9, 11,9, 9,5). Câmeras `CAM_CABINE_CAPITAO`.

## Cenário: DUTOS DE VENTILAÇÃO (coleção `CENARIO_DUTOS_VENTILACAO`)

Vão x ±1,8, z 0..3, reto de y −20 a 20 + curva para +X; grades `duto_grade_<k>` em y −12/0/12 com `duto_luz_baixo_<k>` (z −3), `duto_grade_fim` (20, 22). Avatar engatinhando: gire o grupo ~1,3 rad em X e suba ~1.


## Cenário: CÉU DAS ILHAS (coleção `CENARIO_CEU_ILHAS`)

Cidade de ilhas flutuantes sobre um mar de nuvens: quanto mais rica a família, maior e mais alta a ilha. Ilhas feitas por `ilha_ref()` (`_ceu.py`), no estilo da referência do episódio: tampo plano de grama viva com beiral arredondado, cone de rocha escura facetada (sombreamento chapado), pontas penduradas e moitas no beiral. Texturas recoloridas por paleta (`biblioteca/texturas/ceu_ilhas/`, geradas pelo script). Frente de tudo para −Y.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Ilha do Léo (a menor) | `ilha_leo` centro (0, 0), r 15, topo z 0 | Casinha de madeira 11 × 8 (`leo_casa_*`, porta em (2, −1), janelas `ci_janela_luz`), uma árvore; `vaga_lata_velha` (−5, −7,5); `slot_leo_casa_porta` |
| Ilhas da cidade | `ilha_1`..`ilha_9`: (−72, 70, 22) r 20 → (−152, 382, 190) r 46 | Casas e árvores da escola (escala 0,45–0,62), poste |
| Padaria das nuvens | `ilha_padaria` (−122, 118), r 27, topo z 48 | Sobrado creme com base de tijolo, vitrine quadriculada com prateleiras de pães, croissants e baguetes, bolo, porta de vidro com "ABERTO", toldo listrado com bambinela, letreiro "PADARIA DAS NUVENS", placa redonda do pão, luminárias, mesas bistrô, lousa "PÃO QUENTINHO", vasos, caixotes; `vaga_padaria` (−123, 101, 48) |
| Barbearia flutuante | `ilha_barbearia` (142, 128), r 25, topo z 66 | Fachada azul-marinho com frisos, letreiro vinho "BARBEARIA FLUTUANTE", vitrine com letras douradas, 2 cadeiras de couro, espelhos, frascos, piso xadrez, poste de barbeiro, placa da tesoura, toldo vinho, banco; `vaga_barbearia` (143, 113, 66) |
| Ilha da Nina (a maior) | `ilha_nina` (0, 432), r 75, topo z 215 | Mansão (`mansao_*`, frente em y 440, pórtico com 6 colunas, janelas `ci_janela_luz`), terraço da festa y 388–432 (`festa_mesa_*`, `festa_cordao_*` com `ci_lampada_luz`), mureta na borda da frente com vão; `vaga_mansao_0..3` |
| Escada escondida | `escada_nina_*` na borda da frente (ângulo −96°), de z −60 até 215; `escada_nina_topo` no alto; `slot_nina_borda` | Duas cordas (`ci_corda`) + degraus de madeira a cada 0,95; estacas na borda |
| Mar de nuvens | `mar_nuvens_base` z −48 + `nuvem_*` (z −46 a −26) | |

Câmeras (`CAM_CEU_ILHAS`): `cam_ci_quadro0`, `cam_ci_cidade`, `cam_ci_padaria`, `cam_ci_barbearia`, `cam_ci_festa`, `cam_ci_borda_nina`. Sólidos: `ilha_*` (tampo em z do topo), `*_casa_*`, `mansao_*`, `padaria_*` e `barbearia_*` (prédios), `nina_mureta`, `festa_mesa_*`. À noite, suba o emissivo de `ci_janela_luz`, `ci_lampada_luz` e `lj_luminaria_luz` no three.js.

## Cenário: DEBAIXO DAS NUVENS (coleção `CENARIO_ABAIXO_NUVENS`)

O chão esquecido sob as nuvens, para cenas de noite (lua e névoa no three.js). Origem no pé da escada da Nina, chão em z 0 (plano num raio de ~22, depois ondula ±4).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Terreno de musgo | `an_terreno` 600 × 600 | Textura `forest_floor` recolorida para musgo |
| Escada da Nina | `escada_nina_*` em (0, 0), de z 0 a 165, degraus ao longo de X, frente −Y | Primeiro degrau `escada_nina_degrau0` (z 0,4–0,8) com `degrau_nome_face` (UV 0..1, virada para −Y) para o nome riscado; estacas no chão |
| Outras escadas | `escada_0..6` espalhadas (r 80–230) | Mesma escada de corda, com balanço diferente |
| Cratera da queda | `an_cratera` em (16, −12); `vaga_carro_caido` (16, −12, 0,6); `slot_leo_acorda` (10, −14) | Torrões de terra em volta |
| Pedras e moitas | `an_pedra_*` (musgo em cima), `an_moita_*` | |
| Teto de nuvens | `an_teto_nuvens` z 158 + `an_nuvem_*` (z 142–156) | |

Câmeras (`CAM_ABAIXO_NUVENS`): `cam_an_chao`, `cam_an_degrau`, `cam_an_aereo`. Sólidos: `an_pedra_*`, `escada_*_degraus`, `escada_nina_degrau0`.

## Cenário: TARTARUGA GIGANTE (coleção `CENARIO_TARTARUGA_GIGANTE`)

A tartaruga cega que carrega a cidade ("A cidade nas COSTAS da tartaruga"). Origem no centro do casco, nariz virado para −Y, linha d'água em z 0 (casco sobe até z 75). Casco elíptico de semieixos x 200 e y 250, mais alto na frente (sobre o pescoço). Texturas de escamas em `biblioteca/texturas/tartaruga/`. Cabeçalho comum com a cidade: `scripts/modelos/_tartaruga.py` (domo `dome_z(x, y)`, escamas).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Casco `tg_casco` | elipse 200 × 250, topo z 75 | Escudos, faixa de algas na borda e plastrão claro embaixo; `tg_sulcos` (sulcos entre os escudos) e `tg_cracas` |
| Pescoço `pescoco` | nasce em (0, −180, −6), passa por (0, −278, 8) e chega à cabeça em (0, −345, 26) | Comprimento ≈ 165, caminhável; sai entre a borda do casco e o plastrão |
| Cabeça `cabeca` | centro (0, −367, 30), meia-medida (40, 60, 32) | Bico, boca (`tg_boca_d/e`), narinas (`tg_narina_d/e`) |
| Olhos | `olho_d_pivo` (27,8, −394, 40) e `olho_e_pivo` (−27,8, −394, 40), raio 9 | Leitosos (cegos). `olho_*`, `iris_*`, `pupila_*`, `palpebra_sup_*` e `palpebra_inf_*` presos ao pivô: pálpebra fechada = rotação 0; aberta ≈ −1,15 rad (`palpebra_sup_*`) e 0,9 rad (`palpebra_inf_*`) no eixo do pivô |
| Nadadeiras e cauda | `nadadeira_fd/fe` (frente), `nadadeira_td/te` (trás), `cauda` | Rente à linha d'água (z −5 a −12); anime o remo no three.js |
| Água de referência `agua_ref` | plano 3000 × 3000 em z ≈ 0 | Transparente (alpha 0,28) para ver a barriga; **esconda no three.js**, o vídeo usa a água animada |

Câmeras (`CAM_TARTARUGA_GIGANTE`): `cam_tg_aerea` (−460, −720, 320), `cam_tg_borda` (45, −232, 44) olhando o pescoço, `cam_tg_pescoco` (6, −262, 34), `cam_tg_olho` (61,8, −416, 50) perto do olho direito, `cam_tg_mar` (−380, −330, 6) rente à água, `cam_tg_agua` (−330, −60, 60) olhando para baixo através da água.

Pontos bons para personagens: o pescoço (topo em z ≈ 8 a 26, vindo da escada de corda do patamar em (0, −255, 30,4) até a testa em (0, −345, 26)); a ponta do focinho para o clímax, de frente para o olho. Sólidos para colisão: `tg_casco`, `pescoco`, `cabeca`. Para a luz da lanterna acordar o olho: abra `palpebra_sup_*` e `palpebra_inf_*` e suba o emissivo da íris no three.js.

## Cenário: CIDADE NO CASCO (coleção `CENARIO_CIDADE_CASCO`)

Vila de pescadores que cobre quase todo o casco da `tartaruga_gigante` (carregue os dois juntos, mesma origem; o chão da cidade fica 0,25 acima do domo). 508 casinhas coloridas (`cc_casa`) em anéis, 6 ruas radiais, 72 postes (`cc_poste`), 57 arbustos, árvores da praça. Topo da praça/farol perto de z 74,5.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Praça do topo | em torno de (0, 0, 75) | Coreto (`coreto_*`, 8 colunas), 6 bancos (`cc_banco`), 6 árvores (`cc_arvore_praca`), flores |
| Farol | na praça, topo ≈ z 74,5 + torre | `farol_*`: base, 6 faixas listradas, varanda, parapeito, lanterna, teto |
| Muralha de casas | anéis em 21% a 83,5% do raio do casco | Telhados em ardósia (`cc_telhados*`), molduras, janelas luminosas (`cc_janelas`; suba o emissivo à noite) |
| Mureta `mureta` | borda da cidade (t 0,88) | Com vão no portão |
| Portão | (0, −219,8, 49,9), vão x ±7,5 | `portao_pilar_*`, `portao_folha_d/e` (origem na dobradiça em x ±6,6, y −219,8; fechada = rotação Z 0, gire para abrir), `portao_ripa_*`; placa de madeira `placa_regra` acima |
| Placa da regra `placa_regra_face` | face +Y, lida de dentro da cidade, z 59,8 a 63 | UV 0..1: escreva o texto da regra no three.js (canvas/textura) |
| Escadaria e patamar | do portão até a borda da frente; `patamar` z 30,0; `slot_patamar` (0, −255, 30,4) | Com `corrimao_d/e` |
| Escada de corda `escada_pescoco_*` | de (0, −260,5, 25,5) até o pescoço | `escada_pescoco_corda_d/e` + `escada_pescoco_degraus`; balança no three.js |
| Píeres e barcos | borda da cidade, junto à linha d'água | `piers`, 12 `barco_*` |

Câmeras (`CAM_CIDADE_CASCO`): `cam_cc_aerea` (−330, −520, 260), `cam_cc_praca` (12, −36, 79,3), `cam_cc_rua` (92,3, 68,8, 67,2), `cam_cc_portao` (5, −203,8, 58,9) olhando o portão, `cam_cc_quadro0` (9, −241,8, 51,9) de baixo para o portão. Slots: `slot_portao_dentro` (0, −213,8, 52,1), `slot_patamar` (0, −255, 30,4).

Pontos bons para personagens: ruas radiais e praça (z do chão = `dome_z` + 0,25), diante do portão (y −213 a −225, z ≈ 52), escadaria e patamar. Sólidos para colisão: `cc_casa*`, `cc_telhados*`, `coreto_*`, `farol_*`, `mureta`, `portao_*`, `cc_banco*`, `cc_poste*`. **Peso:** o GLB tem ≈ 69 MB (508 casas); no three.js carregue uma vez e use só as câmeras/regiões necessárias.

## Prop: LANTERNA DA MÃE (coleção `PROP_LANTERNA_MAE`)

Lanterna de latão com vidro âmbar (`lanterna_vidro`), pavio (`lanterna_pavio`), pé, tampa, rebites e alça em arco. Origem no centro da base, altura ≈ 1,7 (avatar ≈ 5,3 de altura: cabe na mão). `lanterna_pega` (0, 0, 1,7) é onde a mão segura. Luz: material `lanterna_luz` (emissivo 5,0 acesa, ≈ 0,5 apagada); no three.js ponha uma `PointLight` âmbar no centro (≈ z 0,8) e anime a intensidade (apagar quando Léo esconde a lanterna).

## Cenário: PONTE LEVADIÇA (coleção `CENARIO_PONTE_LEVADICA`)

Origem no centro da ponte, entre as pontas das folhas; piso da pista em z = 0. Avenida ao longo de Y (sul = −Y, norte = +Y), rio ao longo de X. Dia de sol (luz padrão do `setup.py`).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Rio | x ±700, y −50 a 50, água em z −7 | `plv_agua` (verde-azulado brilhante), leito de pedra embaixo |
| Cais | muro de pedra em y ±(48,5 a 50), z −14 a 0; coroamento z 0–0,5 | Gradil de ferro (`plv_gradil_cais_*`) a 1 da borda, até z 3,6; aberto em \|x\| < 24; escadas de pedra em x −160 e 140 |
| Avenida | pista x ±12 (`plv_pista_s/n`), calçadas x ±12 a ±18 (topo z 0,35), de y ±30 até ±700 | Faixa central tracejada, bordas brancas, faixa de pedestres em y ±62, linha de PARE amarela em y ±57 |
| Folha sul `plv_folha_s` | origem no eixo (0, −30, 0); ponta em y −0,12 | Levante girando em X de 0 a +1,25 rad. Pista x ±12, calçada até ±15, viga-parapeito de aço rebitado x ±15 a ±16,2 (z −3,2 a 3,2, topo 3,5), guarda-corpo de pedestre em x ±14,7 (até z 3), friso zebrado amarelo e preto na ponta |
| Folha norte `plv_folha_n` | origem no eixo (0, 30, 0); ponta em y 0,12 | Levante girando em X de 0 a −1,25 rad |
| Pilares | x ±24, y ±28 a ±50, z −14 a −0,3 | Pedra, bicos quebra-mar em x ±31, cinta escura em z −2; pista fixa sobre o pilar em y ±31,2 a ±50 e junta de aço em y ±30 a ±31,2 |
| Torres | centros (±20, ±38), base 7,2 × 7,2, corpo de tijolo até z 24 | Cabine de vidro z 25,2–30, telhado de 4 águas até z 35,5, luz vermelha no topo (37). Placa "PONTE DO RIO CLARO" na face +X da torre (−20, −38), z 13,6–16,8 |
| Cancelas `plv_cancela_s/n` | postes em (14, −56) e (−14, 56), braço em z 3,65 atravessando a pista | Listras vermelhas e brancas; origem no pivô do poste: levante girando em Y (sul: +1,4 rad; norte: −1,4 rad) |
| Semáforos | x ±15,5, y ±59, caixa z 6,2–9,8 | Lâmpadas `plv_semaforo_luz_<s/n>_<±1>_<0 vermelho/1 amarelo/2 verde>` com material próprio (vermelho aceso por padrão) |
| Placa de aviso | (17,5, −70) e (−17,5, 70), z 7–9,6 | "PONTE MÓVEL / PARE NO SINAL", amarela, virada para quem chega |
| Prédios | ao longo da avenida em x ±(18,5 a ~42), \|y\| 60 a 420; ao longo do cais em y ±(62 a ~84), \|x\| 44 a 330 | `plv_predio_<i>` (6 fachadas: tijolo, reboco creme/azul/verde/rosa), janelas com moldura e peitoril, loja com vitrine e toldo colorido no térreo, cornija e platibanda; alturas 18 a 40 |
| Rua do cais | y ±(52,2 a 61,5), z 0 | Asfalto entre o gradil e os prédios do cais |
| Postes e árvores | postes a cada 20 em x ±13,2 (`plv_postes`, `plv_lampadas`), árvores em x ±16 com canteiro (`plv_arvores_*`, `plv_canteiros`) | 4 postes ornamentais sobre os pilares em (±16, ±44) |
| Fundo | skyline em y ±(440 a 620), morros em r ~820–980 | Barcos `plv_barco_0/1` em (−120, 40) e (150, −42) na água |

### Câmeras prontas (coleção `CAM_PONTE_LEVADICA`)

| Nome | Posição → alvo | Lente | Uso |
| --- | --- | --- | --- |
| `cam_plv_avenida` | (0, −150, 7) → (0, 0, 6) | 30 mm | A avenida reta até a ponte, torres e cancelas ao fundo |
| `cam_plv_aereo` | (−70, −175, 95) → (0, 0, 0) | 26 mm | Estabelecimento: cidade, rio e ponte |
| `cam_plv_rio` | (−120, −6, −3) → (0, 0, 4) | 28 mm | De lado, rente à água: ponte e torres (bom para as folhas subindo) |
| `cam_plv_borda` | (5, −9, 4,5) → (0, 8, −7) | 18 mm | Na ponta da folha sul, olhando para a água |
| `cam_plv_agua` | (8, −18, −5,5) → (0, 0, 6) | 20 mm | Por baixo da folha, de perto da água |

Pontos bons para personagens: pista e calçadas da avenida (z 0 / 0,35), sobre as folhas (z 0 com a ponte fechada; com a folha erguida, a ponta sobe até z ≈ 28), calçada do cais (z 0,5 a 1, atrás do gradil). Sólidos para colisão: `plv_folha_*` (use a OBB de cada peça da viga antes de juntar, ou a caixa da folha inteira), `plv_pilar_*`, `plv_torre_*`, `plv_cancela_*` e postes, `plv_semaforo_*`, `plv_aviso_*`, `plv_gradil_cais_*`, `plv_predio_*`, `plv_postes`, `plv_arvores_tronco`, `plv_canteiros`.

## Personagem: MONSTRO VOADOR (coleção `PERSONAGEM_MONSTRO_VOADOR`)

Gárgula alada gigante (~3,2× a altura do avatar; corpo em pé até z 17,2, asas até z ~27, envergadura ~39). Origem entre os pés em z = 0, frente para −Y. ~245 mil triângulos, GLB 16,5 MB.
- **Malhas com pele (`SkinnedMesh`):** `corpo` (com os ossos das asas), `cabeca`, `garras_dentes`, `olho_e/d`, `asa_membrana_e/d`. Não são peças soltas: anime só os ossos e, ao clonar no three.js, use `SkeletonUtils.clone`.
- **Esqueleto `rig_monstro_voador`:** `raiz` → `quadril` → `barriga` → `tronco` → `pescoco` → `cabeca` → `mandibula`; `braco_e/d` → `antebraco_e/d` → `mao_e/d` → `dedos_e/d`; `perna_e/d` → `canela_e/d` → `pe_e/d`; `asa_e/d` → `asa_ante_e/d` → `asa_d1..4_e/d` (quatro dedos que abrem e fecham a membrana em leque).
- **Poses prontas:** `scripts/revisao_monstro.py` (agachado, voo, mergulho), com giros em eixos do mundo. Boca aberta: `mandibula` +26° em X.
- **Materiais:** `mv_pele`, `mv_cranio`, `mv_asa_membrana` (dupla face), `mv_olho` (emissivo, suba para brilhar nas nuvens), `mv_garra`, `mv_osso`, `mv_dente`, `mv_boca`.
- **Refazer:** o script esculpe e assa as texturas em ~5 min (`--rapido` mostra só a forma em segundos).

## Cenário: CAMPO DE MILHO (coleção `CENARIO_CAMPO_MILHO`)

Campo de milho rural aberto com clareira central e estrada de terra ao longo de Y (origem `(0, 0, 0)` no centro da clareira, chão plano `z = 0` até `r ≈ 140`, frente `−Y`). Reaproveita o `espantalho` de `biblioteca/espantalho.blend` e as árvores/arbustos detalhados de `scripts/arvores_lib.py` (`arvore_a..d`, `_longe`, `arbusto`).

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Clareira central | centro `(0, 0)`, terra `r ≈ 13,5` + anel de grama `r 13,5..22` | `cm_clareira_piso`, `cm_terreno_centro`, `cm_tufos_grama` (1.062 tufos 3D) |
| Estrada de terra | ao longo de Y (`y −220..220`), largura ~10,4 com acostamento de grama | `cm_estrada_principal`, cercas `cm_cercas` em `x ≈ ±9,2`, postes `cm_postes` |
| Espantalho | `(11, 14, 0,15)`, rotação −22° | `slot_espantalho` + `cm_espantalho_pivo` (`espantalho` reaproveitado da biblioteca) |
| Milharal | 4 quadrantes `cm_milharal_ne/no/se/so` até `r ≈ 114` | 1.436 pés de milho altos (`z 7,2..9,2`) com folhas, espigas e pendões |
| Celeiro e silo | celeiro `(-54, 72, 0)` (26 × 32 × 25), silo `(-70,5, 80, 0)` (h 31) | `cm_celeiro`, `cm_silo` |
| Moinho e fardos | moinho `(62, 82, 0)` (h 34), fardos em `(-20, 13)` e `(19, -12,5)` | `cm_moinho`, `cm_fardos` |
| Bosque e colinas | 92 árvores (`arv_*`) + 18 arbustos (`arb_*`) + `cm_colinas` até `r ≈ 880` | Versões completas até `r 155`, `_longe` no fundo |

Câmeras (`CAM_CAMPO_MILHO`): `cam_cm_aerea`, `cam_cm_estrada`, `cam_cm_clareira`, `cam_cm_espantalho`, `cam_cm_ceu`.
Pontos bons para personagens: toda a clareira central (`r < 18`, evitando o espantalho em `(11, 14)`), estrada de terra (`|x| < 5`), pátio diante do celeiro. Sólidos para colisão: `cm_celeiro`, `cm_silo`, `cm_cercas`, `cm_fardos`, `cm_moinho`, `cm_postes`, `cm_espantalho_pivo` (e `espantalho`), `arv_*` (troncos).

## Cenário: PRAIA DETALHADA (coleção `CENARIO_PRAIA_DETALHADA`)

Refação da `praia` para planos 16:9 e 9:16, fechada em 360° (mar e ilhas ao norte, morros nas pontas, cidade e serra ao sul). Mesmo sistema: areia em y < 0, mar em y > 0, linha d'água em `y = costa(x)` (fórmula na seção PRAIA). A altura do chão mudou (berma, areia revolvida e dunas): use raycast em `terreno_areia`.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Areia `terreno_areia` | x ±440, y −130 a 375 | Pisada perto do mar (`pd_areia`), ondulada pelo vento nas dunas a partir de y ≈ −64 (`pd_areia_duna`); fundo do mar como na `praia` (y ≥ 40 para cenas embaixo d'água) |
| `areia_molhada`, `espuma_beira` | faixas que seguem a linha d'água | Transparência suave: no three.js `transparent = true`, `depthWrite = false`, ordem areia molhada → água → espuma |
| `agua` | plano em z 0,6, x ±900, y −8 a 900 | Referência: troque pela água animada |
| Morros | `morro_esquerdo` pico em (−262, 62), z ≈ 158; `morro_direito` picos em (286, 92), z ≈ 122, e (372, 60), z ≈ 176 | Granito com mata `mata_e*`, `mata_d*` |
| Fundo | `serra_fundo` y −800 a −420 (pico maior em (105, −610)); `ilhas` em (−150, 720) e (260, 830) | `mata_serra*`, `mata_ilha*` |
| Coqueiros | fileira `coqueiro_c*` em y ≈ −90 (x −200 a 200); `coqueiro_a*` em (−60, −40), (−42, −30), (70, −45), (95, −32), (140, −50), (−120, −55), (30, −60), (76, −49), (−125, −50) | Peças `_tronco`, `_folhas`, `_cocos`; 5 modelos com malha compartilhada |
| Quiosque "COCO GELADO" | (−25, −64), letreiro dos dois lados | `quiosque_corpo`, `quiosque_telhado`; mesas em (−3, −70), (4, −58), (−46, −72) |
| Torre do salva-vidas | (150, −18), piso em z +10,5 | Escada para −Y, "SALVA-VIDAS" virado para o mar |
| Barcos | (−146, −24) e (−122, −22) | Proa erguida, rede e remos dentro |
| Guarda-sóis, toalhas, cadeiras, isopores | 10 guarda-sóis e 13 grupos em y −12 a −44 | |
| Outros | castelos (12, −6,5) e (−64, −9,5); vôlei (60, −60); pranchas (−36 a −41, −36), (72, −44), (−96, −38), (28, −31); bandeiras (128, −8), (172, −8), (−112, −8) | |
| Calçadão de ondas | y −112 a −96, topo z 4,9 | Mureta com escadas para a areia em x −90, 30 e 140; postes, bancos e lixeiras a cada 44 |
| Avenida | y −151 a −112, z 4,62 | Carros e ônibus `veic*` estacionados; faixas de pedestre em x −90, 30, 140 |
| Cidade | `predio_f*` com a frente em y −164; `predio_t*` (mais altos) em y −232 | Sacadas, janelas, lojas com toldo; frentes para +Y; `amendoeira*` em y −155 |

Câmeras (`CAM_PRAIA_DETALHADA`, posição → alvo): `cam_areia` (−70, −14, 7,5) → (20, 30, 10); `cam_aereo` (−70, −118, 62) → (30, 30, 0); `cam_mar` (40, 96, 26) → (−5, −110, 18); `cam_calcadao` (−64, −105, 11) → (40, −60, 9); `cam_heroi` (14, −42, 4,5) → (2, 60, 30).

Pontos bons para personagens: areia em volta de (10, −31), beira d'água, calçadão (z 4,9), deck do quiosque. Sólidos para colisão: `*_tronco`, `guarda_sol*_poste`, `cadeira*`, `isopor*`, `castelo_*`, `barco_*`, `mesa*`, `quiosque_corpo`, `torre_salva_vidas`, `rede_volei`, `pedra_*`, `calcadao`, `banco*`, `poste*`, `veic*`, `predio_*`.

**Peso:** GLB de ≈ 28 MB e 2,17 milhões de triângulos; junte as malhas por material e desligue a sombra da mata. No Blender do notebook (Intel UHD) o render trava: revise pelo three.js. As texturas de `biblioteca/texturas/praia_d/` estão no Git, derivadas de fotos Poly Haven (CC0) por `praia_detalhada_texturas.py`. A onda gigante não faz parte do cenário.

## Cenário: SALA DA MÁQUINA (coleção `CENARIO_SALA_MAQUINA`)

Interior da torre velha da ponte (episódio "O seletor travado: o filme"). Origem no centro do piso; paredes em x ±16 e y ±12, pé-direito 20. O seletor fica no fundo (+Y), virado para −Y.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Seletor mestre `sm_roda` | centro (0, 7,4, 8,6), raio 5,6 | Origem no centro, gira em Y (Z no three.js); filhos `sm_roda_caneluras`, `sm_roda_pegas`, `sm_roda_marca`. `sm_coroa` (engrenagem r 6,6, y 10,4) gira junto |
| Tela `sm_tela` | (0, 7,1, 8,6), raio 2,5 | UV 0..1 virado para −Y: número em canvas. LEDs `sm_led_1..12` (um material por LED, 11–12 vermelhos) |
| Engrenagens `sm_eng_0..3` | y 10,4; raios 3,4 / 2,2 / 2,6 / 3,8 | Origem no eixo; giram ao contrário da coroa, na razão dos raios |
| Tubos de energia | x ±14,2, y 1 / 4,5 / 8, z 2,3 a 12,9 | Miolo emissivo `sm_tubo_luz_0..5` com origem na base: escale na altura para encher |
| Tablado | x ±8, y 1,4 a 12, topo z 1,6 | 3 degraus a partir de y 0; personagens em y ≈ 5 alcançam o aro |
| Painel `sm_painel` | x −13,2 a −7,2, y −4,6 a −1,6, até z 4,4 | `sm_alavanca` com pivô em (−9,6, −3,3, 3,8): gire em X de −0,6 a 0,6 |
| Varanda `sm_varanda` | x ±5, y −17,5 a −12,8, z 0 | Porta aberta no vão central (x ±3,2); guarda-corpo até z 3,4 |
| Alçapão | vão x 9 a 15, y −10,5 a −4,5 | `sm_degrau_0..8` descem para −X; guarda-corpo em volta |
| Outros | caixotes (5,6, −9,6), (−5,6, −10), (−14, −10,2); barris (−14,6, −6,6), (−12,6, −7,2); contrapesos (−7,2, 0,2) e (7,2, −1,2) a partir de z 9,8 | Lâmpadas `sm_lampada_*` em z 14,25 |

Câmeras (`CAM_SALA_MAQUINA`): `cam_sm_geral`, `cam_sm_frontal`, `cam_sm_tablado`, `cam_sm_varanda`, `cam_sm_alto`. Sólidos: `sm_tablado_*`, `sm_painel`, `sm_roda`, `sm_mancal_*`, `sm_tubo_base_*`, `sm_tubo_vidro_*`, `sm_caixote_*`, `sm_barril_*`, `sm_alcapao_gradil`, `sm_contrapeso_*`, paredes `sm_frente_*`, `sm_lado_*`, `sm_parede_fundo`.

## Cenário: FIM DA CIDADE (coleção `CENARIO_FIM_DA_CIDADE`)

Episódio "O dia que se repete há 100 anos". A rua corre ao longo de **+Y** (o Léo corre para +Y rumo ao vidro). Mesmas medidas da rua da escola: asfalto x ±12 (topo z 0), calçadas 12–23 (topo z 0,55), grama além (z −0,05), faixa amarela dupla em x ±0,25–0,6.

- **Chão inteiro:** y −420 a −20 (`fc_rua`, `fc_calcada_l/o`, `fc_guia_l/o`, `fc_grama_inteira`, `fc_terra_inteira`).
- **Chão em cubos (2 × 2):** y −20 a 60. `fc_cubos_asf/calc/grama` (topo) + `fc_cubos_terra` (terra embaixo, fundo irregular); `fc_soltos_*` são os cubos que já flutuam. Uma "língua" de asfalto em x ±4 segue inteira até a **borda em y ≈ 58** (ponto do soco: Léo em (0, 57, 0)).
- **Casas inteiras** (fachada para a rua): `fc_casa_l1` (x 34, y −150), `fc_casa_l2` (y −110), `fc_casa_o1` (x −34, y −140), `fc_casa_o2` (y −100). Lotes com cerca, caminho e caixa de correio.
- **Casas em cubos (1,5):** `fc_casa_l3` (x 34, y −68, pouco desfeita), `fc_casa_o3` (x −34, y −58, metade), `fc_casa_l4` (x 34, y −28, quase toda solta); peças `<casa>_sid/tel/vid/luz/porta/base` e `<casa>_solto_*` (cubos no ar). Janelas `luz` acendem à noite.
- **Árvores:** 9 inteiras (`fc_arvore_*`) e 2 em cubos (`fc_arvore_cubos_l` em (28, −46), `fc_arvore_cubos_o` em (−28, −32)).
- **Postes:** `fc_poste_0..4` (y −190 a −32, alternando os lados, lâmpada `fc_lampada` emissiva) e `fc_poste_solto` (tombado, flutuando em (9, 22, 7)). **Carro** vermelho em (−9, −42) com a traseira virando cubos (`fc_carro_cubos`). **Placa** "SEM SAÍDA" em (14,2, −24).
- **Vazio:** `fc_vazio` (escuro, z −150) com grade azul luminosa `fc_grade_vazio` (quadrados de 20).
- **Vidro:** `fc_vidro` em **y 64** (x ±900, z −150 a 800; alfa 0,09) + reflexos diagonais `fc_vidro_brilho`. **Rachado:** `fc_rachaduras` (raios e teia luminosos, impacto em (0, 63,9, 4,6)) e `fc_cacos` (14 cacos); para o vidro inteiro, esconda os dois. No three.js, o olho e a sala do alienígena entram atrás do vidro (y > 64).
- **Noite (23h50):** as cores e as luzes são do three.js; as lâmpadas e as janelas `luz` já são emissivas.
- **Câmeras** (`CAM_FIM_DA_CIDADE`): `cam_fc_rua` (0, −125, 7) → (0, 0, 9), 55°; `cam_fc_aerea` (95, −175, 115) → (0, −20, 0); `cam_fc_casas` (−14, −175, 9) → (30, −60, 8), 50°; `cam_fc_casa_cubos` (−6, −48, 4) → (34, −24, 12), 62°; `cam_fc_borda` (−9, 38, 4,5) → (2, 66, 10), 66°; `cam_fc_vidro_baixo` (0,5, 53, 2,4) → (0, 64, 40), 72°; `cam_fc_lado_borda` (28, 50, 6) → (0, 62, 2), 58°.
- **Sólidos para colisão:** `fc_rua`, `fc_calcada_*`, `fc_cubos_*` (piso), corpos das casas (`*_corpo`, `*_sid`, `*_base`), `fc_carro_lataria`, `fc_poste_*`, `fc_placa_haste`, troncos `*_tronco` e `fc_vidro` (parede em y 64).

## Personagem: ALIENÍGENA (coleção `PERSONAGEM_ALIENIGENA`)

Avatar R6 com os ossos do protagonista (`rig_alienigena`: `raiz`, `quadril`, `tronco`, `cabeca`, `braco_e/d`, `perna_e/d`). De pé na origem, frente −Y.

- **Peças:** `tronco`, `braco_e/d` (mangas do pijama), `mao_e/d` (palma + 3 dedos + polegar, osso `braco_e/d`), `perna_e/d`, `sapato_e/d` (pantufa com pompom), `pescoco`, `cabeca` (z 4,06 a 5,61, raio 0,925), `rosto`, `olho_e/d` (centro z 5,08, ±27°), `brilho_olho_e/d` (reflexos emissivos), `antena_e/d` (bolinha emissiva `ali_antena_luz`, até z 6,5). Tudo da cabeça no osso `cabeca`.
- **Rosto:** a faixa `rosto` usa o UV do kit, escalada 1,25× com a cabeça. Use **só a camada `boca`** do kit (e os visemas de fala); sem olhos nem sobrancelhas do kit, porque os olhos são 3D. Piscar: escale `olho_e/d` e `brilho_olho_e/d` em Z (~0,1) por 3 quadros.
- **Olho gigante atrás do vidro:** escale o alienígena (ex.: 60×) atrás do `fc_vidro` do `fim_da_cidade`, com só a cabeça e um olho no quadro.
- **Pele** `ali_pele` (lilás); pijama `ali_pijama_*` (texturas em `biblioteca/texturas/alienigena/`).
- **A mãe** é só silhueta na porta (no three.js), sem modelo.
- **Sentado no sofá da `sala_alienigena`:** quadril no assento (z 2,0), pernas giradas 90°.

## Cenário: SALA DO ALIENÍGENA (coleção `CENARIO_SALA_ALIENIGENA`)

Sala 44 × 32 × 14 com o centro do piso na origem (x −22 a 22, y −16 a 16). Paredes: `sa_parede_fundo` (y 16, com a TV), `sa_parede_frente` (y −16), `sa_parede_janela` (x −22), `sa_parede_porta` (x 22); `sa_teto` em z 14 (esconda para planos de cima). Lambri e rodapé roxos.

- **TV:** `sa_tv_moldura` + **`sa_tela`** (24 × 13,5, face para −Y em y 14,95, centro z 8,2; UV 0..1, 16:9). No three.js, troque o `map`/emissivo da tela pelo canvas do jogo (o Léo com a seta). `sa_tv_led` embaixo, rack `sa_rack` com `sa_console` e `sa_console_luz`. A imagem `texturas/sala_alienigena/tela_jogo.jpg` é só provisória.
- **Sofá:** `sa_sofa` (bolhas, virado para +Y), **assento z 2,0**, centro do assento em y −4, largura x ±9; encosto em y ≈ −7, braços em x ±10. Almofadas `sa_almofadas`. Alienígena sentado: raiz em (x, −4, 0), quadril no assento, pernas giradas 90°.
- **Mesinha** `sa_mesinha` em (0, 4), tampo z 1,95: `sa_tigela` + `sa_lanches` (verdes, emissivos fracos), `sa_copo_0/1` com `sa_suco_*` e `sa_canudo_*`, `sa_pacote`, `sa_farelos`.
- **Janela** (x −22, y −9 a 5, z 4,2 a 11,4): `sa_janela_moldura`, `sa_janela_vidro`, céu `sa_ceu` (em x −52) e luas `sa_lua_grande` (verde) e `sa_lua_pequena` (rosa), emissivas.
- **Porta** (x 22, y −12 a −5, até z 10,2): `sa_batente`, folha `sa_porta` aberta para dentro, corredor `sa_corredor_*` com `sa_corredor_luz` (emissiva quente) e o facho no chão `sa_facho_porta`. A mãe é uma silhueta no vão da porta (three.js).
- **Detalhes:** tapete oval `sa_tapete`, luminárias flutuantes `sa_luminaria_0..2` (+ chapéu), plantas `sa_planta_0..2` em vasos, estante `sa_estante` (x −18) com cartuchos, troféu, globo e pelúcia, pôster `sa_poster` (x 14 a 19).
- **Câmeras** (`CAM_SALA_ALIENIGENA`): `cam_sa_tela` (0, 13,5, 6,5) → (0, −6, 4,5), 62° (o "outro lado do vidro"); `cam_sa_aberta` (14, 14, 22) → (−2, −3, 2), sem teto; `cam_sa_sofa_costas` (−3, −14,5, 10,5) → (0, 14, 6,5); `cam_sa_janela` (8, 2, 6,5) → (−22, −2, 9); `cam_sa_porta` (−8, 4, 5,5) → (22, −8,5, 5,5).
- **Luz no three.js:** sem luz própria no modelo; use a TV (luz azulada forte vinda de +Y), a porta (quente, de +X) e as luminárias. Paredes em reboco verde-água (textura `concrete` tingida).
- **Sólidos para colisão:** paredes `sa_parede_*`, `sa_sofa`, `sa_mesinha`, `sa_rack`, `sa_estante`, `sa_vaso_*`, `sa_porta`.


## Cenário: BIBLIOTECA DA ESCOLA (coleção `CENARIO_BIBLIOTECA_ESCOLA`)

Sala 48 × 36 × 16 com o centro do piso na origem (x −24 a 24, y −18 a 18). Lambri de madeira até z 4 e reboco creme acima; piso de tábuas PBR; teto `bib_teto` (z 16) e vigas `bib_viga_*` (esconda os dois nos planos de cima). Parede da frente (−Y) separada: `bib_parede_frente_*`, com `bib_quadro_avisos`, `bib_aviso_*` e a placa `bib_placa_silencio` ("SILÊNCIO"); esconda para filmar de −Y.

| Parte | Onde fica | Detalhes |
| --- | --- | --- |
| Estante do fundo | x −22 a 22, y 16,4 a 18, até z 12,4 | `bib_estante_fundo` (6 prateleiras), escada de rodinhas em x 8 a 10 (`bib_escada_*`) no trilho `bib_escada_trilho` (z 12,6), relógio `bib_relogio` em z 14 |
| Estantes da parede da janela (−X) | y −17 a −4,5 e 8,5 a 16,5, x −24 a −22,4 | `bib_estante_janela_a/b` |
| Estante da parede da porta (+X) | y 4 a 16, x 22,4 a 24 | `bib_estante_porta` |
| Estantes soltas (costas com costas em y 9) | x −13 a −2 e 2 a 13, y 7,35 a 10,65, até z 10,2 | `bib_estante_solta_e/d_a/b`; corredor central livre em x −2 a 2 |
| Livros | em todas as estantes | `bib_livros_0..8` (uma malha por cor) e `bib_livros_dourado` (faixas nas lombadas) |
| Mesa de leitura | x −8 a 8, y −6,2 a −1,8, tampo z 3,6 | `bib_mesa_*`; 6 cadeiras `bib_cadeira_*_{s,n}{0,1,2}` (assento z 2,0) em x −5, 0, 5 e y −7,6 (sul) e −0,4 (norte); luminárias verdes `bib_lampada_mesa_*` em x ±5,5; **`slot_caderno` (0, −4, 3,6)** |
| Balcão do bibliotecário | L: frente x 14,5 a 15,7, y −7,5 a 1,5; lado y 1,5 a 2,7, x 14,5 a 21,5; tampo z 4,45 | carimbo, fichário, livros, luminária verde; cadeira `bib_cadeira_bib_*` em (18,6, −2,4), assento z 2,4. Tobias fica entre x 16 e 21 |
| Porta | vão y −14 a −9 em x 24, até z 10,6 | `bib_porta` (origem na dobradiça em (24, −14, 0); fechada = rotação Z 0; abre para dentro com rotação Z negativa), `bib_trinco`, `bib_macaneta`, letreiro "BIBLIOTECA" acima |
| Janela | x −24, y −2 a 6, z 3,2 a 11,2 | Folhas `bib_janela_folha_e` (dobradiça em y −2) e `bib_janela_folha_d` (dobradiça em y 6), origem na dobradiça, x −24,3; abrem para fora girando em Z (e: negativo, d: positivo). Cortinas `bib_cortina_*` e varão |
| Canto de leitura | x −21 a −12, y −16 a −9 | tapete, poltrona vermelha `bib_poltrona_*`, mesinha; planta em vaso em (−20,5, −3,4) |
| Luminárias pendentes | (±8, −4), (±8, 6), (0, 13,5), z 11,6 a 12,5 | `bib_pendente_*`, lâmpada emissiva `bib_pendente_luz_*` (material `bib_lampada`) |
| Lá fora (janela) | x < −24,6 | calçada `bib_fora_calcada` (z −0,5), grama, 5 árvores, poste com luz em (−36, 12), céu `bib_ceu` em x −160 (emissivo; à noite troque a cor para azul-escuro e baixe o emissivo) |

Câmeras (`CAM_BIBLIOTECA_ESCOLA`): `cam_bib_geral` (14, −16, 11) → (−4, 6, 3), 20 mm; `cam_bib_mesa` (3, −9, 7,5) → (0, −4, 3,6); `cam_bib_porta` (8, −6, 5) → (24, −11,5, 5); `cam_bib_janela` (−10, 0, 5) → (−24, 2, 7); `cam_bib_corredor` (0, 2,5, 5,5) → (0, 16, 6,5).

- **Luz no three.js (interior à noite):** sem luzes no modelo. Use as 5 pendentes (`PointLight` quente ~(1, 0,85, 0,6), só a da mesa com sombra), as luminárias verdes da mesa e do balcão (pontos fracos) e o luar/poste entrando pela janela. Com AgX, comece com exposição baixa: a madeira clara e o reboco estouram fácil.
- **Revisão de interiores:** `blender -b <arquivo> --python scripts/revisao_interior.py -- --cams=CAM_X --esconder=prefixos --luzes=x,y,z;... --escala=x,y --cima=x,y,largura` (luzes e bloco de escala só para a captura).
- **Sólidos para colisão:** paredes `bib_parede_*`, `bib_estante_*`, `bib_mesa_tampo`, `bib_mesa_pe_*`, `bib_cadeira_*`, `bib_balcao_*`, `bib_porta`, `bib_janela_folha_*` (fechadas), `bib_poltrona_*`, `bib_mesinha_*`, `bib_vaso`, `bib_escada_lateral_*`.


## Cenário: PRAÇA DO FESTIVAL (coleção `CENARIO_PRACA_FESTIVAL`)

Origem no centro do chafariz, chão da praça em z 0,25 (calçamento `pf_praca`), rua em z 0, calçadas em z 0,3. Norte = +Y. No three.js: (x, z, −y).

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Praça | x, y em ±28 | Calçamento de pedra, meio-fio `pf_meio_fio_*` |
| Chafariz | centro, r 5,2 | `pf_chafariz_*`, água `pf_agua` em z 1,0 |
| Coreto | (0, 15), r 6,6, piso z 1,55, telhado até z 13,8 | 8 colunas, gradil, entrada com degraus para o sul (y 7 a 9) |
| Canteiros | centros (±18, ±18), r 7,2 | Borda de pedra, grama, árvore detalhada (`arvore_a`/`arvore_c` a 0,78) e 5 arbustos |
| Bancos | (±9, ±24) e (±24, ±9) | `pf_banco_*` (assento z 1,95) |
| Postes | 15 em volta da praça, lâmpada z 9,5 | `pf_poste_*_luz` (material `pf_lampada`, emissivo) |
| Rua em volta | anel de 28 a 40 | Asfalto `pf_rua`; calçadas de 40 a 43 |
| Sobrados | quarteirões a partir de 43, nos lados N, L, O e S (deixando a saída sul em x ±9) | `pf_sobrado_<lado>_<n>`: lojas (PADARIA, CORREIO, FARMÁCIA, SORVETERIA, LIVRARIA, BARBEARIA, MERCADO, CAFÉ, PAPELARIA, QUITANDA, RELOJOARIA, FLORICULTURA), toldos, letreiros, vitrines e janelas `pf_janela` (emissivo: noite ~0,8, dia ~0,05), sacadas |
| Prefeitura | x −14 a 14, y 43 a 59 | Frontão com "PREFEITURA", escadaria; torre do relógio (x 10 a 18, y 47 a 55) até z 37, relógio na face sul em z 24 |
| Rua da escola | x −6 a 6, de y −40 a −160 | Faixa amarela tracejada, calçadas e 14 casas com lojas dos dois lados (`pf_rua_casa_*`) |
| Fundo | anel de 66 a 140 | Casas baixas e árvores detalhadas leves (`_longe`) |

Câmeras (`CAM_PRACA_FESTIVAL`): `cam_pf_aerea` (60, −90, 70) → (0, 10, 0); `cam_pf_coreto` (10, −14, 5) → (0, 15, 7); `cam_pf_rua` (34, −34, 4,5) → (0, 30, 8); `cam_pf_saida` (0, −70, 6) → (0, 0, 8); `cam_pf_chafariz` (−8, −10, 3) → (0, 0, 3).

- **Pontos bons para personagens:** a praça inteira (z 0,25), a frente das lojas nas calçadas, a rua da escola (para a corrida até a escola).
- **Sólidos para colisão:** `pf_chafariz_borda`, `pf_coreto_base`, `pf_coreto_coluna_*`, `pf_canteiro_borda_*`, troncos das árvores, `pf_banco_*`, `pf_poste_*_haste`, corpos dos sobrados (`*_corpo`), `pf_pref_corpo`.

## Cenário: CÚPULA DA CIDADE (coleção `CENARIO_CUPULA_CIDADE`)

Episódio "Não acredite nas estátuas". Semiesfera de vidro fumê com centro na **mesma origem da `praca_festival`** (carregue as duas juntas: a cidade inteira, até o anel de fundo em 140, fica dentro). No three.js: (x, z, −y).

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Vidro `cup_vidro` | semiesfera raio 170, topo z 170 | Uma peça só (96 × 32 gomos lisos), material `cup_vidro` (fumê quase preto, alfa 0,62, clearcoat). Vão do portão recortado em azimute −90° ±5°, z < 34. No three.js: `transparent`, `depthWrite=false`, `side=DoubleSide`, desenhe por último |
| Base `cup_base` | anel r 167,5–173, z 0–7 + 48 contrafortes em r 175 | Concreto (`cup_concreto`) |
| Portão (vestíbulo) `cup_portico` | x ±17–19, y −161 a −180, até z 38 | Paredes de concreto, verga com faixa zebrada (`cup_faixa_fundo`, `cup_faixa_preta`) na face externa |
| Folhas `cup_porta_folha_e/d` | dobradiças em (∓11, −178,5, 0) | Origem na dobradiça; folha de 11 × 25,5. Abrir: gire em Z (three.js: Y) até ±1,4 rad, para fora (−Y) |
| Placa da regra `cup_placa_porta_face` | (0, −160,8), z 30–35, frente +Y (para dentro) | UV 0..1 para o texto ("NUNCA CHEGUE PERTO DA PORTA") |
| Postes `cup_poste_k` + `cup_luz_k` | anel r 164, lâmpada z 12,6 | 15 postes (sem o do portão), lâmpada emissiva |

Câmeras (`CAM_CUPULA_CIDADE`): `cam_cup_aerea_fora` (−260, −330, 170) → (0, 0, 35); `cam_cup_praca_olhando_cima` (−6, −40, 3) → (0, 40, 120), 18 mm; `cam_cup_porta_dentro` (0, −120, 5) → (0, −170, 18); `cam_cup_porta_fora` (12, −235, 6) → (0, −175, 16); `cam_cup_coroa` (−30, −20, 6) → (0, 0, 170).

- **Pontos bons para personagens:** a praça (da `praca_festival`), a rua sul até o portão (x ±9, y −40 a −158), a frente do portão por fora (y < −182).
- **Sólidos para colisão:** `cup_base`, `cup_portico`, `cup_porta_folha_e/d`, `cup_poste_*`. O vidro só importa para câmeras de fora: não atravesse r 170.

## Cenário: DESERTO DO LADO DE FORA (coleção `CENARIO_DESERTO_FORA`)

Mesma origem da `cupula_cidade` e da `praca_festival` (carregue as três juntas). Terreno de ±1200 com buraco sob a cidade (r < 145). No three.js: (x, z, −y). Altura do terreno: função `altura(x, y)` no script (plano z ≈ 0 até r 230; dunas depois).

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Areia `df_terreno` | ±1200, plana (z 0) até r 230 | `dense_sand` aquecida, lisa (sem pegadas); material 2 = leito de pedrinhas sob o rio |
| Estátuas | arco r 188, azimute −138° a −42° (pulando ±8° do portão) | `df_estatua_slot_00..23` (vazios, de frente para o centro); 18 com `df_estatua_NN` (poses da `estatuas_pedra`). **Vagas livres:** slots 04, 09, 13, 16, 20, 23 (estátua do pai, novas estátuas) |
| Capim e pedras | r 235–1000 | `df_capim` (tufos secos), `df_pedras` |
| Rio | ao longo de x, `y = −405 + 22·sen(x/95) + 10·sen(x/37 + 1,3)` | Água `df_rio_agua` em z −0,9 (largura 48, alfa 0,78); margens `df_grama_margens` (21 a ~50 de cada lado) com árvores `df_arvore_*` |
| Acampamento dos sumidos | centro (35, −320) | Gramado r ~50, fogueira `df_fogo` (emissivo) + `df_fogueira_pedras/lenha`, 7 tendas `df_tenda_k` em roda (r 16), `df_bancos_tronco` (r 7), varal (65, −312), horta (−5, −350), 4 árvores + arbustos |

Câmeras (`CAM_DESERTO_FORA`): `cam_df_estatuas` (−8, −222, 3,2) → (−96, −163, 5); `cam_df_aerea` (420, −760, 260) → (0, −300, 0); `cam_df_saida_portao` (0, −186, 5) → (30, −470, 4); `cam_df_acampamento` (65, −280, 6) → (35, −320, 2); `cam_df_rio` (−35, rio, 4) ao longo do rio.

- **Pontos bons para personagens:** frente do portão (y −182 a −230), fileira das estátuas, caminho reto do portão ao acampamento (x 0..35, y −190 a −300), roda da fogueira.
- **Sólidos para colisão:** `df_estatua_*`, `df_tenda_*`, `df_tenda_*_vara_*`, `df_bancos_tronco`, `df_fogueira_pedras`, `df_varal_poste_*`, troncos `*_tronco`, `df_pedras`.

## Cenário: PORÃO DA PREFEITURA (coleção `CENARIO_PORAO_PREFEITURA`)

Origem no centro do piso (z 0). Entrada (porta + escada subindo) ao sul (−Y), oficina ao norte (+Y). Fechado: luz só dos lampiões.

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Salão | x −30..30, y −44..64, pé-direito 15 | Paredes `stone_wall`, piso de paralelepípedo, teto de tijolo com vigas `pp_vigas` |
| Pilares e arcos | fileiras em x ±11, a cada 12 em y (de −36 a 60) | `pp_pilares`, `pp_arcos` (aduelas de pedra, longitudinais e transversais) |
| Estátuas | corredor central x ±6,2 (de frente para o meio); laterais x ±15,5/20,5/25,5; fundo y 46–62 | `pp_estatua_NNN` (~170, poses da `estatuas_pedra`) |
| Oficina | tablado `pp_tablado` em (0, 36), topo z 0,5 | Vazio `pp_estatua_trabalho_slot` para a `estatua_leo_inacabada`; `pp_bancada_ferramentas` (6, 42), andaime (−5, 33,5), `pp_lascas`, `pp_po_monte`, 3 estátuas cobertas por lona |
| Porta | vão x ±4,4 em y −44 | `pp_porta_folha` (aberta, encostada), batente, `pp_escada` descendo de y −47 |
| Saída do duto | parede oeste x −30, y −30..−26, z 10,2–13,2 | `pp_duto_boca` + fundo preto; grade caída no chão em (−26, −28) |
| Lampiões | paredes (z 7,5) e corredor central (z 10,5, com corrente) | `pp_lampiao_k_*` (chama emissiva) + `pp_luz_k` (ponto, quente) |

Câmeras (`CAM_PORAO_PREFEITURA`): `cam_pp_duto` (−28,5, −28, 11,5) → (10, 10, 2), 18 mm; `cam_pp_corredor` (0, −36, 4,5) → (0, 40, 4); `cam_pp_fileira` (−13, −20, 3,5) → (−24, 30, 3); `cam_pp_oficina` (4, 26, 4) → (0, 36, 4,5); `cam_pp_porta` (0, 26, 5) → (0, −44, 5).

- **Pontos bons para personagens:** corredor central (x ±4), frente do tablado (0, 28–31), porta (0, −40), chão sob o duto (−26, −28).
- **Sólidos para colisão:** `pp_paredes`, `pp_pilares`, `pp_estatua_*`, `pp_tablado`, `pp_bancada_ferramentas`, `pp_andaime`, `pp_estatua_coberta_*`, `pp_porta_folha`, `pp_escada`.

## Cenário: SALA DO TELÃO (coleção `CENARIO_SALA_TELAO`)

Sala no alto da torre da prefeitura. Origem no centro do piso; paredes em x ±8, y ±6, pé-direito 6,5. Janela para a praça em −Y.

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Janela | parede −Y, x ±5,5, z 1,6–5,6 | `st_janela_vidro` (alfa 0,18) + caixilho; ponha a praça/cúpula atrás no three.js |
| Púlpito e fundo | fundo `st_fundo` na parede +Y (x ±3,6, z 0,8–5,4) com "PREFEITURA"; púlpito (0, 3,1) com microfone | Onde o prefeito grava |
| Câmera | tripé em (0, −0,5); corpo z 3–3,75, lente para +Y | `st_camera_corpo`, `st_camera_lente`, luz vermelha `st_camera_luz`, visor `st_camera_visor` (UV 0..1) |
| Mesa de controle | parede oeste, x −7,8..−5,4, y −3,5..4, tampo z 2,6 | 3 monitores `st_monitor_0..2` (UV 0..1, viradas para +X), botões vermelhos |
| Alavanca do portão | `st_alavanca_portao`, pivô em (−6,5, 2,8, 2,9) | Gire em Y de −35° (fechado) a +35° (aberto); placa "PORTÃO" |
| Porta e AO VIVO | parede leste, y 1–3,6 | `st_ao_vivo_texto` (emissivo vermelho) acima da porta |
| Duto | parede +Y, x −6,5..−4,5, z 5–6,2 | `st_duto_boca` + fundo preto (por onde o Léo entra) |
| Luzes | refletores em (±3, −2), z 4,6–5,4 | `st_luz_0/1` (spot no púlpito), `st_luz_teto` (área) |

Câmeras (`CAM_SALA_TELAO`): `cam_st_geral` (6,5, −5, 4,5) → (−3, 3, 2); `cam_st_duto` (−5,5, 5,2, 5,6) → (2, −3, 1,5), 16 mm; `cam_st_alavanca` (−4,5, 1,2, 3,6) → (−7, 2,8, 3,2); `cam_st_camera` (1,5, −3,5, 3,6) → (0, 5, 3).

- **Pontos bons para personagens:** frente da mesa (x −4,5, y 0–3), atrás do púlpito (0, 4,2), chão sob o duto (−5,5, 4,5).
- **Sólidos para colisão:** `st_paredes`, `st_mesa`, `st_pulpito`, `st_tripe_perna_*`, `st_camera_corpo`, `st_refletor_*_haste`, `st_porta`.

## Cenário: MURALHA GIGANTE (coleção `CENARIO_MURALHA_GIGANTE`)

Anel de pedra antiga (`castle_brick_01` em blocos grandes) em volta da cidade, para o episódio "A muralha". **Mesma origem da `praca_festival`**: carregue as duas juntas; a rua da escola (x ±6) termina no pé da muralha. Por fora fica o mar, com nível em **z 92** (só 8 abaixo do topo): a cidade está muito abaixo do mar. No three.js: (x, z, −y).

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Parede | anel; face de dentro r = 168 + 4·t, face de fora r = 192 − 8·t, com t = (z + 30)/130; base z −30, topo z 100 | `mg_anel`. Materiais por faixa: `mg_pedra` (comum), `mg_pedra_musgo` (dentro, z 0–8), `mg_pedra_limo` (fora, abaixo de z 80, submersa), `mg_pedra_molhada` (fora, linha d'água z 80–96) |
| Cornijas e contrafortes | cornijas em z 30, 62 e 90 (por fora só acima do mar); 48 contrafortes por dentro a cada 7,5°, em 3 degraus até z 88 | `mg_cornijas` (`stone_wall`) |
| Topo | passarela em z 100 (largura ~12); parapeito de dentro até z 103,2; de fora até 102,6 com ameias até z 105,4 a cada ~5 | `mg_topo`; 24 lanternas em postes (`mg_lanterna_poste`, luz `mg_lanterna_luz` emissiva, em z ~110) |
| **Setor sul (desaba)** | az −90° ± 20° (de x ≈ −60 a 60, em y ≈ −170 a −192) | `mg_bloco_<col>_<lin>`: col 0–7 (5° cada, de oeste para leste), lin 0–7 (16,25 de altura cada, de z −30 a 100). Origem no centro de cada bloco: anime caindo para dentro da cidade (−r) e girando. Juntos formam a parede inteira |
| Rachaduras | setor sul, faces de dentro e de fora | `mg_racha_dentro_0..2` (do topo até a base) e `mg_racha_fora_0..2`. Esconda para a muralha inteira; mostre para a rachada |
| Jatos d'água | 6 vazios `mg_jato_0..5` sobre as rachaduras de dentro, z ~2 a 25 | Eixo local +X aponta para o centro da cidade: origem dos jatos/partículas da enchente |
| Corda de subida | az −78°: pé em (34,8, −163,5, 0), gancho no parapeito em z ~103 | `mg_corda` (pendurada, afastada da pedra), `mg_gancho`, `mg_corda_rolo` no chão |
| Placa da regra | fim da rua da escola, postes em (8,5 / 17,5, −152), face em z 4,8–8,8, frente +Y (para a cidade) | `mg_placa_face` UV 0..1 para o texto no three.js; `mg_placa_moldura` |
| Chão | anel r 138 até o pé do muro, z 0,02 | `mg_chao` (grama rala), trilha de terra `mg_trilha` (9 de largura junto ao muro), `mg_pedras_pe` (entulho) |

Câmeras (`CAM_MURALHA_GIGANTE`): `cam_mg_aerea` (−330, −420, 230) → (0, −40, 30); `cam_mg_rua` (4, −40, 4) → (0, −175, 55), a rua da escola terminando na muralha; `cam_mg_base_cima` (6, −120, 3) contra-plongée; `cam_mg_topo_mar` no topo do setor sul olhando o mar; `cam_mg_topo_cidade` no topo olhando a cidade; `cam_mg_racha` (detalhe das rachaduras); `cam_mg_corda`.

- **Pontos bons para personagens:** topo da passarela (z 100, entre r 173,4 e 182,5), pé da corda, fim da rua da escola diante da placa.
- **Sólidos para colisão:** `mg_anel`, `mg_bloco_*`, `mg_topo`, `mg_cornijas` (contrafortes), `mg_placa_poste_*`, `mg_lanterna_poste`.
- **Revisão com contexto:** `scripts/revisao_cenas.py` (linka outros cenários com `--link arquivo:COLECAO`, põe avatares-bloco de 5,3 com `--boneco x,y,z` e um mar de teste com `--agua z`, e renderiza as câmeras de `--cam CAM_X`).

## Cenário: MAR SUBMERSO (coleção `CENARIO_MAR_SUBMERSO`)

O lado de fora da `muralha_gigante` (episódio "A muralha"). **Mesma origem** da muralha e da `praca_festival`. Cidade antiga afundada: só os andares de cima dos prédios ficam fora d'água.

| Parte | Onde fica (Blender) | Detalhes |
| --- | --- | --- |
| Água | `ms_agua`: anel z 92, de r 186 (encostado na muralha) até r 4000 | Só referência: no three.js troque pela água animada (normal map) e pela neblina do horizonte |
| Grupo sul (resgate e feira) | `ms_predio_0..11` em 3 fileiras: y ≈ −250/−262, −325/−340 e −405/−420, x de −150 a 160 | Topos z 112–150; a feira fica no meio do grupo |
| Prédios espalhados | `ms_predio_12..29`, r 270 a 1300 | Topos z 100–185; uns inclinados, uns com canto do telhado desabado |
| Cada prédio | pé em z 40 (submerso) | Materiais: `ms_limo` (até z 86), `ms_molhado` (z 86–95), fachada (`ms_fachada_concreto/reboco/tijolo/azul/vidro`), `ms_janela` e `ms_janela_luz` (≈40% das janelas; emissivo 0 = apagado, ~2,5 = aceso), `ms_telhado`, `ms_borda` (peitoris, cornija, parapeito), `ms_metal` (caixa d'água, antena). Telhado com parapeito, casa de máquinas e caixa d'água |
| Skyline | `ms_skyline`, r 1500–2600 | Caixas simples (`ms_longe`) |
| **Vida (versão habitada)** | `ms_vida_predio_<i>` (prédios do sul e os a menos de 700 do centro), `ms_vida_pontes`, `ms_vida_feira` | Varal com roupas, horta em caixotes, barraca de lona, fio de lanternas (`ms_vida_lanterna`: 0,5 apagado / ~4 aceso), escada de corda e corda simples descendo até a água na face virada para a muralha, barco amarrado; 9 pontes de corda entre telhados do grupo sul; feira = 9 balsas com bancas e toldos num anel em volta de (−40, −300) e 10 barcos soltos |

**Versões:** *vazio* = esconda `ms_vida_*` e deixe `ms_janela_luz` e `ms_vida_lanterna` apagados (o mundo "acabou"). *Habitado* = mostre `ms_vida_*` e acenda as luzes. As luzes "acendendo uma por uma" do roteiro saem do emissivo de `ms_janela_luz` (clone o material por prédio para acender em sequência).

Câmeras (`CAM_MAR_SUBMERSO`): `cam_ms_topo_muralha` (4, −178, 107) → (0, −500, 90), a vista de quem subiu na muralha; `cam_ms_rasante` (−10, −200, 95), rasante entre os prédios; `cam_ms_feira` (60, −250, 104) → feira; `cam_ms_telhado` (−60, −285, 122); `cam_ms_aerea` (380, −700, 320).

- **Pontos bons para personagens:** telhados (z = topo + 0,85; cada `ms_predio_<i>` tem o próprio), balsas da feira (z 92,5), barcos (z ~92,3).
- **Sólidos para colisão:** `ms_predio_*`; boias e balsas de `ms_vida_feira`.

## Cenário: COZINHA DO LÉO (coleção `CENARIO_COZINHA_LEO`)

Origem no centro do piso; paredes em x ±18 e y ±14, pé-direito 16 (teto `cz_teto`, esconda para filmar de cima). Paredes creme lisas, piso de lajota.

| Parte | Onde fica (x, y, z) | Detalhes |
| --- | --- | --- |
| Porta para a rua | parede −Y, vão x 6–12, até z 10,5 | `cz_porta`: origem na dobradiça (12, −13,65), aberta encostada na parede; feche girando −π em Z. A enchente entra por aqui |
| Bancada | parede +Y, x −14 a 8, tampo z 3,75 | Armários verde-água, tampo de granito, cuba (x −6,5 a −2,5), torneira, azulejos z 4–9, prateleira com potes (z 10,5), barra com panelas (x 1–7) |
| Fogão / geladeira | fogão x 8,4–12,4; geladeira x 12,8–17,6 (até z 11,5) | |
| Guarda-louça alto | parede −X, x −17,8 a −14,4, y −5 a 5; topo `cz_armario_alto_topo` em z 8,85 | **Onde o Tobias fica** (sentado ou agachado no topo: a cabeça não pode passar de z 16) |
| Mesa (solta) | `cz_mesa`, origem no chão em (−2, −1); tampo z 3,2–3,6, 9 × 5,6 | Para virar: gire π em X ou Y e suba o tampo para a linha d'água. Toalha, fruteira e frutas soltas por cima (`cz_toalha`, `cz_fruteira`, `cz_fruta_*`) |
| Cadeiras (soltas) | `cz_cadeira_0..3` em (−4/0, −5,2) e (−4/0, 3,2); assento z 2,3 | Boiam na enchente |
| Vassoura (solta) | `cz_vassoura`, origem no pé (2, −12,4), encostada na parede −Y | Cabo de z 1,2 a 8,2; Léo rema com ela |
| Janela | parede +X, y −5 a 5, z 5–11,5 | Quintal com grama e muro, céu pintado |
| Luzes práticas | pendente sobre a mesa (−2, −1, z 10,9) | Use PointLight ali |
| Lá fora | y < −14,6 | Calçada, rua (y −28 a −52), casas em frente e céu (`cz_ceu_frente`) |

Câmeras (`CAM_COZINHA_LEO`): `cam_cz_porta` (da porta para dentro), `cam_cz_armario` (para o guarda-louça), `cam_cz_mesa`, `cam_cz_bancada`, `cam_cz_fora` (da rua para a porta).

- **Sólidos para colisão:** `cz_parede_*`, `cz_bancada_base`, `cz_fogao`, `cz_geladeira`, `cz_armario_alto`, `cz_mesa`, `cz_cadeira_*`, `cz_porta`.
