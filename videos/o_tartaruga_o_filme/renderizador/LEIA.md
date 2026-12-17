# O Tartaruga: O Filme — renderizador
1. `node renf.mjs 0` e `node renf.mjs 1` (em paralelo): quadros 1080p em F/c1..c9, retomável. Capítulos em c1.js a c9.js (tempos = segundos do filme).
2. `python beats.py` e `python audio_filme.py`: trilha (mf.wav) e efeitos (sf.wav). A voz tratada é voz.wav.
3. Juntar com ffmpeg. Prévia de quadros: `node st.mjs pasta cenários capítulos L t1 t2`.
Os GLBs vêm de biblioteca/gltf (pasta lib/) e os caminhos estão em render_srv.mjs.
