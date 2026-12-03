"""MODELO-BASE de um asset da biblioteca Neste Mundo. Copie para scripts/rascunho/<nome>.py e preencha construir().
Uso: blender -b --factory-startup --python scripts/rascunho/<nome>.py -- [--saida biblioteca/rascunho/<nome>/<nome>.blend]
Regras: construa na ORIGEM, apoiado em z=0, frente virada para -Y; unidades da skill (avatar ~5,3 de altura).
Tudo do asset fica dentro de UMA coleção (NOME_COLECAO), marcada como asset no catálogo certo."""
import bpy, os, sys, argparse
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "exemplo"                       # nome do arquivo: biblioteca/<NOME>.blend
NOME_COLECAO = "PROP_EXEMPLO"          # CENARIO_<X> | PROP_<X> | PERSONAGEM_<X>
CATALOGO = "Props/Mobiliario"          # Cenarios | Props/Natureza | Props/Mobiliario | Props/Veiculos | Construcoes/... | Personagens
DESCRICAO = "O que é, tamanho e de onde veio a referência"
TAGS = ("exemplo",)

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", "rascunho", NOME, NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)   # EEVEE, AgX, céu HDRI e sol aprovados
C = coll(NOME_COLECAO)


def construir(C):
    # Exemplo: troque pelo modelo. Use mat_pbr (textura fotográfica em escala real) no cenário,
    # mat_flat (cor chapada) em objetos pequenos e personagens.
    m = mat_flat("exemplo_metal", (0.2, 0.35, 0.25), rough=0.5)
    box("exemplo_corpo", (-1.2, -1.2, 0), (1.2, 1.2, 3.2), m, C, bev=0.15)


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
