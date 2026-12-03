# Índice da biblioteca 3D — Neste Mundo

Leia este arquivo antes de construir qualquer cena. Ele diz o que já existe, onde fica e como usar. Os scripts (`scripts/`) só precisam ser abertos para criar ou alterar um modelo.

- **Onde está:** PC do Victor `C:\Users\User\Documents\neste_mundo` · GitHub `victorsslima77-code/nesse-mundo` · VM `~/neste_mundo`.
- **Fonte da verdade:** os scripts Python do Blender. Os `.blend`, o GLB e as texturas são gerados e não vão para o Git.
- **Atualizado em:** 03/12/2026.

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
- **Personagens:** ainda não existem na biblioteca (próximo item a modelar).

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
| Props/Natureza | `arvore_a`, `arvore_b`, `arvore_c` (grande), `arvore_d` (pequena), `arbusto` |
| Props/Mobiliario | `banco`, `poste` |
| Props/Veiculos | `onibus` (escolar amarelo), `carro0` a `carro4` (vermelho, azul, branco, cinza, verde) |
| Construcoes/Casas | `casa_0` a `casa_7` (sobrado com varanda ou térrea com garagem; 5 cores de madeira) |
| Construcoes/Detalhes | `janela_a`, `janela_b`, `janela_c` |
| Ambiente | `Ceu_Dia_Nuvens` (mundo HDRI) |
| Cenarios/Cameras | `Cameras` |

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
| (nenhum ainda) | | | | | |
