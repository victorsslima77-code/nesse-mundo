"""SETA DO JOGADOR ("O dia que se repete"): marcador amarelo que flutua sobre a cabeça do protagonista (e, no fim, do
alienígena). Aponta para baixo; PONTA na origem (z = 0), frente para -Y. No vídeo: ponta ~0,55 acima do cabelo, girando em Z
e subindo/descendo. Peças: seta_raiz (vazio) e
seta_corpo (peça única, amarela e emissiva). Brilho no three.js: halo suave (sprite aditivo radial de ~4,5 atrás da seta) + PointLight amarela fraca logo abaixo da ponta.
Vermelha piscando: troque cor e emissivo do material seta_corpo."""
import bpy, os, sys, argparse
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "seta_jogador"
NOME_COLECAO = "PROP_SETA_JOGADOR"
CATALOGO = "Props/Jogo"
DESCRICAO = "Seta amarela 3D que marca o personagem do jogador; ponta na origem, aponta para baixo"
TAGS = ("seta", "jogo", "marcador")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)   # EEVEE, AgX, céu HDRI e sol aprovados
C = coll(NOME_COLECAO)


def arredondar(pts, r, n=8):
    """Arredonda os cantos de um polígono 2D (arco tangente aos dois lados)."""
    out = []
    for i, p in enumerate(pts):
        p = Vector(p); a = (Vector(pts[i - 1]) - p).normalized(); b = (Vector(pts[(i + 1) % len(pts)]) - p).normalized()
        meio = a.angle(b) / 2; t = r / math.tan(meio); c = p + (a + b).normalized() * (r / math.sin(meio))
        u = p + a * t - c; v = p + b * t - c
        ang = math.atan2(u.x * v.y - u.y * v.x, u.dot(v))
        for k in range(n + 1):
            w = ang * k / n
            out.append((c.x + u.x * math.cos(w) - u.y * math.sin(w), c.y + u.x * math.sin(w) + u.y * math.cos(w)))
    return out


def construir(C):
    amarelo = mat_flat("seta_corpo", (0.5, 0.37, 0.0), rough=0.5, emit=(1.0, 0.78, 0.0), emit_str=0.8)
    raiz = bpy.data.objects.new("seta_raiz", None); C.objects.link(raiz)
    # (x, z): ponta, ombro, haste
    pts = [(0, -0.12), (1.22, 1.22), (0.56, 1.22), (0.56, 2.5), (-0.56, 2.5), (-0.56, 1.22), (-1.22, 1.22)]
    o = poly_prism("seta_corpo", arredondar(pts, 0.12), -0.34, 0.34, amarelo, C, axis="Y")
    bevel(o, 0.11, 5); o.parent = raiz


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
