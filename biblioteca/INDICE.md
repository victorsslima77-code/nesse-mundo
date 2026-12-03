# Índice da biblioteca 3D — Neste Mundo

Leia este arquivo antes de construir qualquer cena. Ele diz o que já existe, onde fica e como usar. Os scripts (`scripts/`) só precisam ser abertos para criar ou alterar um modelo.

- **Onde está:** PC do Victor `C:\Users\User\Documents\neste_mundo` · GitHub `victorsslima77-code/nesse-mundo` · VM `~/neste_mundo`.
- **Fonte da verdade:** os scripts Python do Blender. Os `.blend`, o GLB e as texturas são gerados e não vão para o Git.
- **Atualizado em:** 03/12/2026 (protagonista + kit de expressões).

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
| `protagonista` | `PERSONAGEM_PROTAGONISTA` | Personagens | Protagonista do canal: avatar de blocos durão, jaqueta laranja aberta com gola abaixada desenhada, camiseta preta, jeans grafite rasgado no joelho, luvas pretas sem dedos, botas pretas, cabelo preto espetado para cima, curativo na bochecha | 3,98 × 1,53 × 5,68 (corpo 5,3; cabelo até 5,68) | `scripts/modelos/protagonista.py` (+ `protagonista_texturas.py`) |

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
