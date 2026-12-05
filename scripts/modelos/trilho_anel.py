"""TRILHO EM ANEL (episódio do trem): ferrovia circular contínua para o `trem_espacial` (bitola 9: trilhos em r = R ± 4,5).
Origem no centro do anel, topo dos trilhos em z = 0 (o mesmo zero do trem). Raio do eixo R = 160 (circunferência ~1005:
locomotiva + ~15 vagões). Duas versões no mesmo arquivo, para ligar/desligar no three.js:
- ESPAÇO: `anel_trelica` (viga treliçada de aço sob os dormentes) + `anel_luzes` (balizas azuis emissivas a cada ~21);
- PLANETA: `anel_lastro` (leito de brita, base em z = -3,2; apoie no chão do campo).
Comum: `anel_trilhos`, `anel_dormentes` (madeira escura, 1 a cada 2,6), `anel_fixacoes`."""
import os
NOME, NOME_COLECAO = "trilho_anel", "PROP_TRILHO_ANEL"
_D = os.path.dirname(os.path.abspath(__file__))
_CAB = os.path.join(os.path.dirname(_D), "modelos", "_cab.py") if os.path.basename(_D) == "rascunho" else os.path.join(_D, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
exec(open(_CAB, encoding="utf-8").read())

R = 160.0
N = 900                    # segmentos dos perfis varridos
M_TRILHO = mat_flat("anel_trilho_aco", (0.42, 0.40, 0.38), rough=0.42, metal=0.9, noise=0.15)
M_TOPO = mat_flat("anel_trilho_topo", (0.78, 0.78, 0.8), rough=0.22, metal=1.0)
M_DORM = mat_pbr("anel_dormente", "dark_wooden_planks", tile=6.0, tint=(0.42, 0.32, 0.25), tint_fac=0.6, bump=0.8)
M_FIX = mat_flat("anel_fixacao", (0.12, 0.12, 0.13), rough=0.5, metal=0.7)
M_LASTRO = mat_pbr("anel_lastro", "river_small_rocks", tile=2.4, tint=(0.5, 0.49, 0.47), tint_fac=0.7, bump=1.0)
M_TREL = mat_flat("anel_trelica_aco", (0.3, 0.33, 0.37), rough=0.4, metal=0.85, noise=0.12)
M_TREL2 = mat_flat("anel_trelica_escura", (0.13, 0.14, 0.16), rough=0.5, metal=0.7)
M_LUZ = mat_flat("anel_baliza", (0.3, 0.7, 1.0), rough=0.2, emit=(0.35, 0.75, 1.0), emit_str=8.0)


def pol(r, a, z):
    return Vector((r * math.cos(a), r * math.sin(a), z))


def varrer(name, perfil, mat, r0=R, n=N, smooth=False):
    """varre um perfil fechado [(dr, z)] em volta do anel."""
    bm = bmesh.new()
    an = []
    for i in range(n):
        a = 2 * math.pi * i / n
        an.append([bm.verts.new(pol(r0 + dr, a, z)) for dr, z in perfil])
    m = len(perfil)
    for i in range(n):
        A, B = an[i], an[(i + 1) % n]
        for k in range(m):
            f = bm.faces.new((A[k], A[(k + 1) % m], B[(k + 1) % m], B[k])); f.smooth = smooth
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, C)


def caixa_rot(bm, cr, a, z, dr, dt, dz):
    """caixa centrada em raio cr, ângulo a, altura z; tamanhos radial dr, tangencial dt, vertical dz."""
    rad = Vector((math.cos(a), math.sin(a), 0)); tan = Vector((-math.sin(a), math.cos(a), 0)); up = Vector((0, 0, 1))
    c = pol(cr, a, z); vs = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                vs.append(bm.verts.new(c + rad * sx * dr / 2 + tan * sy * dt / 2 + up * sz * dz / 2))
    for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
        bm.faces.new([vs[i] for i in q])


def viga(bm, p0, p1, w, h, up_hint=Vector((0, 0, 1))):
    d = (p1 - p0); L = d.length; d.normalize()
    s = d.cross(up_hint)
    if s.length < 1e-4: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); u = s.cross(d).normalized()
    vs = []
    for t in (0, 1):
        base = p0 + d * L * t
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            vs.append(bm.verts.new(base + s * sx * w / 2 + u * sy * h / 2))
    bm.faces.new(vs[0:4][::-1]); bm.faces.new(vs[4:8])
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((vs[i], vs[j], vs[4 + j], vs[4 + i]))


# ---- trilhos (perfil de trilho real: patim, alma, boleto) ----
def perfil_trilho(c):
    P = [(-0.48, -1.0), (0.48, -1.0), (0.48, -0.86), (0.12, -0.74), (0.12, -0.3), (0.3, -0.22), (0.3, 0.0), (-0.3, 0.0), (-0.3, -0.22), (-0.12, -0.3), (-0.12, -0.74), (-0.48, -0.86)]
    return [(c + x, z) for x, z in P]
tr = [varrer("anel_trilho_int", perfil_trilho(-4.5), M_TRILHO), varrer("anel_trilho_ext", perfil_trilho(4.5), M_TRILHO)]
topo = [varrer("anel_topo_int", [(-4.5 - 0.26, -0.02), (-4.5 + 0.26, -0.02), (-4.5 + 0.26, 0.01), (-4.5 - 0.26, 0.01)], M_TOPO),
        varrer("anel_topo_ext", [(4.5 - 0.26, -0.02), (4.5 + 0.26, -0.02), (4.5 + 0.26, 0.01), (4.5 - 0.26, 0.01)], M_TOPO)]
join(tr + topo, "anel_trilhos")

# ---- dormentes e fixações ----
ND = int(2 * math.pi * R / 2.6)
bm = bmesh.new(); bf = bmesh.new()
rnd = random.Random(7)
for i in range(ND):
    a = 2 * math.pi * i / ND + rnd.uniform(-0.0012, 0.0012)
    caixa_rot(bm, R + rnd.uniform(-0.15, 0.15), a, -1.32, 12.4, 1.45, 0.62)
    for c in (-4.5, 4.5):
        for s in (-1, 1):
            caixa_rot(bf, R + c + s * 0.72, a, -0.92, 0.5, 0.9, 0.2)
            caixa_rot(bf, R + c + s * 0.5, a, -0.82, 0.2, 0.35, 0.26)
dorm = mesh_obj("anel_dormentes", bm, M_DORM, C); bevel(dorm, 0.07, 2)
mesh_obj("anel_fixacoes", bf, M_FIX, C)

# ---- versão PLANETA: lastro de brita ----
varrer("anel_lastro", [(-10.5, -3.2), (10.5, -3.2), (7.6, -1.25), (6.6, -1.05), (-6.6, -1.05), (-7.6, -1.25)], M_LASTRO, n=360)

# ---- versão ESPAÇO: viga treliçada + balizas ----
bt = bmesh.new()
NT = 240                       # nós da treliça (~4,2 entre nós)
zc_sup, zc_inf = -2.2, -7.2
for i in range(NT):
    a0 = 2 * math.pi * i / NT; a1 = 2 * math.pi * (i + 1) / NT
    for c in (-5.6, 5.6):      # banzos superiores (sob as pontas dos dormentes)
        viga(bt, pol(R + c, a0, zc_sup), pol(R + c, a1, zc_sup), 0.9, 0.9)
    viga(bt, pol(R, a0, zc_inf), pol(R, a1, zc_inf), 1.1, 1.1)                    # banzo inferior
    for c in (-5.6, 5.6):      # diagonais em zigue-zague e montantes
        am = a0 if i % 2 == 0 else a1
        viga(bt, pol(R + c, am, zc_sup - 0.3), pol(R, a0 if i % 2 else a1, zc_inf + 0.3), 0.45, 0.45)
        viga(bt, pol(R + c, a0, zc_sup - 0.3), pol(R + c * 0.15, a0, zc_inf + 0.4), 0.35, 0.35) if i % 4 == 0 else None
    if i % 4 == 0:
        viga(bt, pol(R - 5.6, a0, zc_sup), pol(R + 5.6, a0, zc_sup), 0.6, 0.6, up_hint=Vector((0, 0, 1)))   # travessa
trel = mesh_obj("anel_trelica", bt, M_TREL, C); bevel(trel, 0.08, 1)
bp = bmesh.new()   # chapa de piso entre os banzos (passarela de manutenção, grade escura)
for i in range(NT):
    a = 2 * math.pi * (i + 0.5) / NT
    caixa_rot(bp, R, a, -1.75, 11.0, 2 * math.pi * R / NT - 0.25, 0.12)
mesh_obj("anel_chapa", bp, M_TREL2, C)
bl = bmesh.new()
for i in range(0, NT, 5):
    a = 2 * math.pi * i / NT
    for c in (-6.2, 6.2):
        caixa_rot(bl, R + c, a, zc_sup, 0.35, 0.6, 0.35)
mesh_obj("anel_luzes", bl, M_LUZ, C)

fim("Props/Veiculos", "Ferrovia circular de raio 160 para o trem_espacial (bitola 9). Trilhos, dormentes, fixações; versão espaço (treliça de aço + balizas azuis) e versão planeta (lastro de brita). Diâmetro ~342.", ("trilho", "ferrovia", "anel", "trem"))
