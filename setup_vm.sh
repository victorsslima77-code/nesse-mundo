#!/usr/bin/env bash
# Setup da VM de render (Ubuntu 24.04 + NVIDIA L4) para o projeto Neste Mundo.
# Rode de dentro da pasta do repositório clonado:   bash setup_vm.sh
# Na primeira vez a VM reinicia depois de instalar o driver: reconecte e rode o MESMO comando de novo.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BL_VER="5.3.0"; BL_SER="5.3"
cd "$ROOT"
log(){ echo -e "\n==== $* ===="; }

log "1/7 Pacotes do sistema"
sudo apt-get update -y
sudo apt-get install -y curl wget xz-utils python3 python3-pip unzip ffmpeg tmux \
  libegl1 libgl1 libglvnd0 libxi6 libxrender1 libxkbcommon0 libsm6 libxxf86vm1 libxfixes3 libxext6 \
  fonts-dejavu-core fonts-liberation

log "2/7 Driver NVIDIA"
if ! command -v nvidia-smi >/dev/null || ! nvidia-smi >/dev/null 2>&1; then
  curl -fSsL https://storage.googleapis.com/compute-gpu-installation-us/installer/latest/cuda_installer.pyz -o /tmp/cuda_installer.pyz
  echo ">> Instalando o driver. A VM VAI REINICIAR. Depois reconecte e rode: bash setup_vm.sh"
  sudo python3 /tmp/cuda_installer.pyz install_driver
  exit 0
fi
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv

log "3/7 Blender $BL_VER"
if [ ! -x "$HOME/blender/blender" ]; then
  wget -q --show-progress "https://download.blender.org/release/Blender${BL_SER}/blender-${BL_VER}-linux-x64.tar.xz" -O /tmp/blender.tar.xz
  mkdir -p "$HOME/blender" && tar -xf /tmp/blender.tar.xz -C "$HOME/blender" --strip-components=1
  sudo ln -sf "$HOME/blender/blender" /usr/local/bin/blender
fi
blender --version | head -1

log "4/7 Texturas e céu (Poly Haven)"
python3 scripts/fetch_tex.py

log "5/7 Gerando a biblioteca (biblioteca/escola.blend)"
blender -b --python scripts/build_library.py 2>&1 | grep -E "^\[lib\]|Error|Traceback" || true
test -f "$ROOT/biblioteca/escola.blend"

log "6/7 Teste do EEVEE na GPU (1 quadro 1080x1920)"
# força o EGL da NVIDIA (sem isso o Blender pode cair no renderizador de software, muito lento)
NVJSON=/usr/share/glvnd/egl_vendor.d/10_nvidia.json
if [ -f "$NVJSON" ]; then
  export __EGL_VENDOR_LIBRARY_FILENAMES="$NVJSON"
  grep -q __EGL_VENDOR_LIBRARY_FILENAMES ~/.bashrc || echo "export __EGL_VENDOR_LIBRARY_FILENAMES=$NVJSON" >> ~/.bashrc
else
  echo ">> Aviso: $NVJSON não existe (driver sem a parte gráfica?). Ver Problemas comuns no guia."
fi
set +e
blender -b "$ROOT/biblioteca/escola.blend" --python scripts/render_test.py 2>&1 | grep -E "^\[teste\]|EGL|Error|GPU"
RC=${PIPESTATUS[0]}
set -e
if [ "$RC" != "0" ]; then
  echo ">> ATENÇÃO: o EEVEE não renderizou certo nesta VM (veja a linha [teste] acima). Abra o Claude Code e peça para investigar."
fi

log "7/7 Claude Code, skill e dependências de vídeo"
pip3 install --break-system-packages -q pillow numpy faster-whisper opencv-python-headless librosa || true
mkdir -p "$HOME/.claude/skills"
cp -r "$ROOT/skills/neste-mundo-shorts" "$HOME/.claude/skills/"
if ! command -v claude >/dev/null; then
  curl -fsSL https://claude.ai/install.sh | bash
fi
echo
echo "Pronto. Próximo passo:  cd $ROOT && tmux new -s claude  e depois  claude"
