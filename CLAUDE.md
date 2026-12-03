# Projeto Neste Mundo — VM de render

Você está numa VM Linux (Google Cloud, g2-standard-4, GPU NVIDIA L4) sem tela. O usuário é o Victor; responda em português do Brasil.

## O que existe aqui
- `scripts/`: geram o cenário da escola "ESCOLA VALE VERDE" (prédio de tijolos com frontão e torre do sino, portão com arco, gradil, canteiros, rua com faixa de pedestres, bairro com casas de madeira, ônibus, árvores estilo brócolis, tufos de grama). Unidades da skill (avatar ~5,3 de altura).
  - `lib.py` (materiais, caixas, instâncias), `setup.py` (EEVEE, AgX Punchy, HDRI, sol), `street.py`, `assets.py`, `school.py`, `houses.py`, `vehicles.py`, `grass.py`, `cams.py`.
  - `build_library.py` recria tudo e salva a biblioteca `biblioteca/escola.blend` (coleção CENARIO_ESCOLA + props + céu marcados como assets, caminhos relativos).
  - `new_video.py -- --nome X` cria `videos/X/cena.blend` que LIGA a biblioteca (não copia). Trabalhe cada vídeo no seu arquivo.
  - `render_test.py` mede 1 quadro; `render_frames.py` renderiza sequências e retoma de onde parou.
  - `fetch_tex.py` baixa as texturas do Poly Haven para `tex/`.
- `skills/neste-mundo-shorts`: a skill do formato (também copiada para `~/.claude/skills`). Siga-a para roteiro, narração, legenda, mixagem e checagens.

## Como trabalhar
- Para mudar o cenário, edite os scripts e rode `build_library.py` de novo (os scripts são a fonte da verdade; .blend e texturas não vão para o Git).
- Versione as mudanças com git (commits pequenos e em português) e faça push, para o PC do Victor receber com `git pull`.
- Para ver o resultado, renderize um quadro com `blender -b biblioteca/escola.blend --python <script>` e abra a imagem com a ferramenta Read.
- O EEVEE precisa usar a NVIDIA via EGL (`export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json`, já no ~/.bashrc). `scripts/render_test.py` mostra o renderizador: se aparecer `llvmpipe`, está em software (lento) e precisa corrigir antes de qualquer render longo.
- Configuração de render aprovada: EEVEE, 1080x1920, 60 fps, 8 amostras, ray tracing desligado (sem diferença visível nesta cena).
- Renders longos: rode dentro do `tmux` e use `render_frames.py` (retomável). A VM pode ser Spot: se reiniciar, relance o mesmo comando.
- Ao terminar, lembre o Victor de desligar a VM (cobrança por hora).

## Próximo passo combinado (03/12/2026)
Modelar os personagens (avatar R6 com cabeça cilíndrica arredondada, rosto com traço à mão, roupas pintadas na peça) seguindo a Bíblia de estilo da skill, e depois fazer o teste de 10 s a 60 fps nesse cenário.
