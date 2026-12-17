"""FAIXA DOURADA (prop de personagem, episódio "O único nível F"): faixa de testa de metal dourado com um emblema
em escudo e a letra S em relevo. É o "projetor" do falso nível S do Rafa: no three.js, a letra S flutuante sobre a
cabeça sai do emblema; quando o vento arranca a faixa, o S apaga.
Feita nas coordenadas do avatar R6 (cabeça cilíndrica padrão: raio 0,74, base z 4,06, topo z 5,30; frente −Y).
Fica ACIMA da zona das sobrancelhas (z ≤ 5,11) e por fora do cabelo `topete` (r ≤ 0,89 na testa).
- `faixa_dourada`: o aro (prenda ao osso `cabeca` com attach). Material `faixa_ouro`.
- `faixa_emblema`: escudo na frente (filho do aro). Material `faixa_ouro_escuro` + borda `faixa_ouro`.
- `faixa_s`: a letra S em relevo (filha do emblema). Material `faixa_s_luz` (emissivo: 0 = apagado, ~3 = aceso).
Solta (arrancada pelo vento): use o mesmo objeto, desprenda do osso (scene.attach) e anime.
Uso: blender -b --factory-startup --python scripts/modelos/faixa_dourada.py"""
NOME, NOME_COLECAO = "faixa_dourada", "PROP_FAIXA_DOURADA"
import os
from mathutils import Matrix
_D = os.path.dirname(os.path.abspath(__file__))
_S = _D if os.path.basename(_D) == "scripts" else os.path.dirname(_D)
SAIDA_RASC = os.path.join(os.path.dirname(_S), "biblioteca", NOME + ".blend")
import sys
if "--saida" not in sys.argv: sys.argv += ["--", "--saida", SAIDA_RASC] if "--" not in sys.argv else ["--saida", SAIDA_RASC]
exec(open(os.path.join(_S, "modelos", "_cab.py"), encoding="utf-8").read())
TAU = math.tau
M_OURO = mat_flat("faixa_ouro", (0.95, 0.68, 0.18), rough=0.32, metal=0.9)
M_OURO_ESC = mat_flat("faixa_ouro_escuro", (0.55, 0.36, 0.08), rough=0.4, metal=0.85)
M_S = mat_flat("faixa_s_luz", (1.0, 0.86, 0.35), rough=0.25, metal=0.6, emit=(1.0, 0.8, 0.3), emit_str=2.5)

Z0, Z1 = 5.12, 5.30           # faixa acima das sobrancelhas
RI, RO = 0.80, 0.86


def aro():
    bm = bmesh.new(); n = 72
    def ring(r, z): return [bm.verts.new((r * math.sin(TAU * i / n), -r * math.cos(TAU * i / n), z)) for i in range(n)]
    # perfil levemente abaulado (meio da faixa 0,015 mais para fora)
    rings = [ring(RO, Z0), ring(RO + 0.015, (Z0 + Z1) / 2), ring(RO, Z1), ring(RI, Z1), ring(RI, Z0)]
    for k in range(len(rings)):
        a, b = rings[k], rings[(k + 1) % len(rings)]
        for i in range(n):
            j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj("faixa_dourada", bm, M_OURO, C, smooth=True)
    # frisos em relevo nas bordas
    fr = []
    for z in (Z0 + 0.018, Z1 - 0.018):
        fr.append(tube(f"friso_{z:.2f}", [(RO + 0.012) * Vector((math.sin(TAU * i / 72), -math.cos(TAU * i / 72), 0)) + Vector((0, 0, z)) for i in range(73)], 0.014, M_OURO_ESC, C, res=3))
    fr = [malha(f) for f in fr]
    return join([o] + fr, "faixa_dourada")


def malha(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); nm = ob.name; mw = ob.matrix_world.copy(); bpy.data.objects.remove(ob)
    me.transform(mw); n = bpy.data.objects.new(nm, me); C.objects.link(n); return n


def escudo(name, w, h, y0, y1, zc, mat):
    """escudo: topo reto, laterais que afinam até uma ponta embaixo (prisma ao longo de Y)."""
    pts = [(-w / 2, zc + h / 2), (w / 2, zc + h / 2), (w / 2, zc - h * 0.05), (w * 0.22, zc - h * 0.38), (0, zc - h / 2),
           (-w * 0.22, zc - h * 0.38), (-w / 2, zc - h * 0.05)]
    bm = bmesh.new()
    fa = [bm.verts.new((x, y0, z)) for x, z in pts]; fb = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(fa); bm.faces.new(fb[::-1])
    for i in range(len(pts)):
        j = (i + 1) % len(pts); bm.faces.new((fa[i], fa[j], fb[j], fb[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, mat, C); bevel(o, 0.012, 2); return o


faixa = aro()
ZC = 5.275
borda = escudo("emb_borda", 0.42, 0.33, -0.975, -0.86, ZC, M_OURO)
miolo = escudo("emb_miolo", 0.34, 0.26, -0.995, -0.97, ZC + 0.005, M_OURO_ESC)
emb = join([borda, miolo], "faixa_emblema")
# letra S em relevo (texto -> malha)
s = text_obj("faixa_s", "S", 0.22, (0, -1.0, ZC + 0.005), (math.pi / 2, 0, 0), M_S, C, font=sans_font(), extrude=0.018)
s = malha(s); s.name = "faixa_s"
for o, par in ((emb, faixa), (s, emb)):
    o.parent = par; o.matrix_parent_inverse = par.matrix_world.inverted()
fim("Props/Personagem", "Faixa de testa dourada com emblema em escudo e letra S em relevo emissiva (faixa_s, material faixa_s_luz). "
    "Coordenadas do avatar R6: na origem do figurante, fica na testa acima das sobrancelhas (z 5,12-5,30), por fora do cabelo topete. "
    "Prenda faixa_dourada ao osso cabeca; para arrancar, desprenda e anime.", ("prop", "faixa", "tiara", "ouro", "nivel S"))
