# Padrão de Voz do Canal — Preset `4B` (Charon +4,5 st puro)

Documento de referência reutilizável para o tratamento da narração dos episódios do canal **Neste Mundo**, calibrado a partir da análise acústica de referência (*Your Pets Turn Into Ghosts*).

## 1. Geração no Gemini TTS

- **Voz:** `Charon` *(masculina barítona, limpa, seca e estável — F0 natural em ~134 Hz)*.
- **Regra de entrega:** evitar atuação teatral exagerada (sem gritos estourados, sem quedas para sussurro e sem respirações ruidosas). A energia vem da cadência firme e do pitch/formante do pós-processamento.
- **Pausas no roteiro:** sem `<short pause>`, `<breath>` ou reticências (`...`). Usar **uma única** `<long pause>` imediatamente antes da revelação emocional.

### Style sugerido por bloco
- **Abertura / narrativa normal:** `fast, excited, very expressive storyteller, no pauses` *(ou para entrega ainda mais limpa e seca: `calm, steady, matter-of-fact YouTube storyteller, smooth and even volume, clear diction, no whispers, no audible breaths`)*
- **Catástrofe / ação:** `urgent, breathless, fast`
- **Revelação emocional:** `cold, soft, menacing` *(para vilão)* ou `soft, emotional` *(para drama familiar)*
- **Pós-clímax / fecho:** `warm, emotional, hopeful`

---

## 2. Receita de Pós-Processamento — Padrão `4B`

O padrão **`4B`** aplica o efeito de **tom + formante juntos em `+4,5 semitons`** sem usar *phase vocoder* de pitch (`rubberband`), evitando artefatos metálicos e entregando o timbre compacto/jovem ("efeito gás hélio controlado" / estilo CapCut limpo) mantendo o corpo da voz grave original do `Charon`.

### Fórmulas (para qualquer taxa de amostragem de entrada `SR_IN`)
- Fator de `+4,5 semitons`:
  - `F = 2^(4.5 / 12) = 1.29683955`
- Nova taxa no `asetrate`:
  - `NEW_SR = round(SR_IN × 1.29683955)`
  - Para áudio Gemini TTS padrão de **24.000 Hz**: `NEW_SR = 31124`
  - Para áudio de **48.000 Hz**: `NEW_SR = 62248`
- Velocidade final desejada: **`1.12x`** (+12% sobre a gravação original):
  - `ATEMPO = 1.12 / 1.29683955 = 0.863638`

### Cadeia FFmpeg completa (etapa 1: pitch, velocidade, EQ e dinâmica)

```bash
# Exemplo para entrada a 24000 Hz (ajuste asetrate se SR_IN for diferente)
ffmpeg -y -i narracao_original.wav -af "\
asetrate=31124,\
aresample=48000,\
atempo=0.863638,\
highpass=f=100,\
equalizer=f=140:t=q:w=1.0:g=-2.5,\
equalizer=f=2600:t=q:w=1.0:g=2.0,\
highshelf=f=6000:g=-3.5:t=q:w=0.7,\
acompressor=threshold=-22dB:ratio=3.5:attack=4:release=70:makeup=4,\
alimiter=limit=0.92:attack=2:release=40,\
loudnorm=I=-16:LRA=2.5:TP=-1" \
-ar 48000 -ac 1 work/voz_pre_pausas.wav
```

### O que cada etapa faz
1. **`asetrate=31124,aresample=48000`** — sobe **pitch e formantes juntos em +4,5 semitons** de forma puramente linear (zero artefato metálico de vocoder).
2. **`atempo=0.863638`** — corrige o tempo resultante da troca de taxa para pousar exatamente em **1,12×** a velocidade original.
3. **`highpass=f=100`** — remove *rumble* e sub-graves desnecessários.
4. **`equalizer=f=140:g=-2.5`** — limpa o excesso de peso grave do barítono para não embolar no celular.
5. **`equalizer=f=2600:g=+2.0`** — traz inteligibilidade e presença frontal na fala.
6. **`highshelf=f=6000:g=-3.5`** — segura a sibilância e o chiado que sobem junto com o shift de formante.
7. **`acompressor` + `alimiter`** — nivela palavras fortes e fracas (estilo compressão firme de YouTube/podcast) sem ceifar transientes.
8. **`loudnorm=I=-16:LRA=2.5:TP=-1`** — normaliza a trilha de voz limpa antes da mixagem final (onde a mixagem geral com trilha + SFX fecha em **-13,5 LUFS / LRA ≤ 3**).

---

## 3. Compressão Suave de Pausas (etapa 2 obrigatória)

Aplicada sobre `work/voz_pre_pausas.wav` para gerar o arquivo mestre **`work/voz.wav`**:
- Medir envelope RMS em janelas de **10 ms**; silêncio = `> 25 dB` abaixo do percentil 90 da fala por `≥ 0,15 s`.
- **Manter intactos** todos os respiros curtos naturais (`≤ 0,70 s`).
- **Encurtar apenas silêncios `> 0,70 s`** para **`0,35 s`**, com *crossfade* linear de **10 ms** nas emendas.
- **Exceção única:** a pausa imediatamente antes da revelação emocional (`<long pause>`) é mantida em **`0,60 s`**.
- Não cortar silêncios no meio de onomatopeias longas (`BUUUM! TSSSSSSS!`).
- Após essa etapa, `work/voz.wav` passa a ser o relógio mestre do vídeo (alinhamento no `faster-whisper`, planos, render a 60 fps e mixagem).
