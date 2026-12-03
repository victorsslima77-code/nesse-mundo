# Neste Mundo — cenários 3D e pipeline de shorts

Cenários, personagens e scripts de render para os shorts do formato "Neste Mundo" (skill em `skills/neste-mundo-shorts`).
Tudo é **gerado por código**: os scripts são a fonte da verdade; arquivos `.blend` e texturas não vão para o Git.

## Estrutura
| Pasta | O que tem |
| --- | --- |
| `scripts/` | Geradores do cenário (`lib.py`, `setup.py`, `street.py`, `assets.py`, `school.py`, `houses.py`, `vehicles.py`, `grass.py`, `cams.py`) e utilitários |
| `biblioteca/` | **`INDICE.md` (leia primeiro)**, `escola.blend` e `gltf/` (gerados), `blender_assets.cats.txt` |
| `videos/<nome>/` | Um vídeo por pasta: `cena.blend` liga a biblioteca; quadros e áudio ficam fora do Git |
| `skills/` | Skill neste-mundo-shorts (copiar para `~/.claude/skills`) |
| `tex/` | Texturas do Poly Haven (CC0), baixadas por `fetch_tex.py` |

## Comandos
```bash
python3 scripts/fetch_tex.py                                       # texturas e céu (uma vez)
blender -b --python scripts/build_library.py                       # (re)gera biblioteca/escola.blend
blender -b --python scripts/new_video.py -- --nome 2026-12-teste   # cria videos/<nome>/cena.blend ligado à biblioteca
blender -b biblioteca/escola.blend --python scripts/render_test.py # mede 1 quadro e confere se a GPU NVIDIA está em uso
blender -b videos/<nome>/cena.blend --python scripts/render_frames.py -- --out videos/<nome>/frames   # render retomável
```

## Como reutilizar
- **Melhorar o cenário:** edite os scripts e rode `build_library.py`. Todo vídeo que liga a biblioteca recebe a melhoria.
- **Usar no Blender (PC):** Preferências → File Paths → Asset Libraries → adicione `biblioteca/`. O cenário, as árvores, casas, veículos e o céu aparecem no Asset Browser. Arraste com **Link** (não Append) para manter a ligação.
- **Personagens:** entram em `videos/<nome>/` com Library Override (cada vídeo anima o seu sem mexer no original).

## Visualizar no navegador
```bash
python threejs/abrir_visualizador.py      # abre http://localhost:8765/threejs/visualizar.html
```
Menu com Cenários, Avatares e Objetos (lidos de `biblioteca/gltf/catalogo.json`, gerado pelo `export_gltf.py`), câmeras prontas, quadro 9:16, escala de avatar, sombras e exposição.
