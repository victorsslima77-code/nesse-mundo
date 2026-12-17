# Episódio "O dia que se repete há 100 anos": estado em 17/12/2026 (tarde)

Skill: `neste-mundo-shorts`. Para continuar em outro PC ou conta: leia este arquivo e siga de "Falta fazer".

## Pronto
- **Roteiro aprovado:** `roteiro.txt` (Léo é o narrador e protagonista; Bia é a irmã).
- **Narração tratada:** `voz.flac` = `voz.wav` mestre (Charon, padrão `4B`, pausas comprimidas), 85,98 s = 5.159 quadros a 60 fps.
  NÃO tratar de novo. Converta com `ffmpeg -i voz.flac voz.wav`.
- **Tempos por palavra:** `words.json` (Whisper casado com o roteiro). O "BUUUUM!" (69,28 s) saiu curto na voz: reforçar com efeito sonoro.
- **Lista de modelagem aprovada.** Modelos novos aprovados e já na biblioteca: `seta_jogador`, `roupas_oficios`, `pao_queimado`, `cachorro`, `gol_futebol`.

## Reaproveitado (aprovado)
- `escola` (rua, bairro, degrau do tombo; dia e noite), `ceu_ilhas` (só o prédio `padaria_*`, letreiro trocado para "PADARIA"), `esportes` (gramado e arquibancada).
- `figurante`: alunos, pedestres, padeiro, carteiro, goleiro (camisa ROXA, para não confundir com a jaqueta do Léo). Boné do carteiro: `bone_amarelo` de `itens_submarino`, azul.
- Bia: `figurante` + cabelo de destaque `maria_chiquinha` castanho-escuro, camiseta amarela.
- `controle_videogame` (outra cor, sem o adesivo "JOGADOR 2"), kit de rosto, `protagonista`.

## Falta fazer
1. ~~Modelar `fim_da_cidade`, `alienigena`, `sala_alienigena`~~ — feitos e aprovados em 17/12/2026, já na biblioteca (GLB + INDICE.md + commit).
2. Plano de filmagem (`beats.json`) sobre `words.json`, checagem dos quadros-chave e aprovação do quadro 0.
3. Render, trilha e efeitos, mixagem, checagem final e entrega (MP4, .srt, título, descrição, hashtags, comentário fixado).

## Decisões
- A seta tem halo suave (sprite aditivo + PointLight; ver `INDICE.md`). Fica vermelha e pisca na corrida.
- Cubos se soltando e a mão da Bia sumindo são efeitos no three.js.
- Final aprovado: depois de "recomeçar", aparece a seta amarela em cima da cabeça do alienígena, e o Short emenda no começo. São ~16 s depois do BUUUUM, acima do limite de 8 s da skill, de propósito.
- Na biblioteca, "Léo" também é o dono de `ilha_leo` (episódio das casas que flutuam); é o mesmo protagonista.
