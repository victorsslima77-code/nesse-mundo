"""ROCHA DO REDEMOINHO (prop/cenário, episódio "O único nível F"): rocha preta caída do céu, cravada numa cratera
aberta no piso intertravado da praça. Veios roxos brilham pelas rachaduras (núcleo emissivo por dentro).
Partida em 7 fragmentos (Voronoi) para o CRAAACK: anime cada `rr_frag_<i>` para fora do centro.
Origem no centro da cratera, z = 0 = piso da praça; frente −Y. Na `escola`, encaixe na praça diante dos degraus,
em (0, 76, 0,55) do Blender (three.js: (0, 0,55, −76)).
- `rr_frag_0..6`: fragmentos de rocha (material `rr_rocha`, faces de corte `rr_veio` emissivo roxo).
  Cada um com a origem no próprio centro: mova ao longo de (origem − (0, 0, 3)) para explodir.
- `rr_nucleo`: esfera emissiva roxa por dentro (material `rr_nucleo_luz`: ~4 pulsando; some na explosão).
- `rr_cratera`: anel de terra queimada afundada (r 4..9) + lajotas do piso levantadas `rr_lajotas` (sólido).
Tamanho: rocha ~7 × 6 × 7,5 (acima do piso ~6,5); cratera r 9.
Uso: blender -b --factory-startup --python scripts/modelos/rocha_redemoinho.py"""
NOME, NOME_COLECAO = "rocha_redemoinho", "PROP_ROCHA_REDEMOINHO"
import os, sys, random
_D = os.path.dirname(os.path.abspath(__file__))
_S = _D if os.path.basename(_D) == "scripts" else os.path.dirname(_D)
SAIDA_RASC = os.path.join(os.path.dirname(_S), "biblioteca", NOME + ".blend")
if "--saida" not in sys.argv: sys.argv += ["--", "--saida", SAIDA_RASC] if "--" not in sys.argv else ["--saida", SAIDA_RASC]
exec(open(os.path.join(_S, "modelos", "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
from mathutils import noise, Matrix
random.seed(7)
M_ROCHA = mat_foto("rr_rocha", "dark_rock", rough=0.75, tint=(0.38, 0.36, 0.42), normal=1.2)
M_VEIO = mat_flat("rr_veio", (0.55, 0.15, 0.95), rough=0.4, emit=(0.62, 0.22, 1.0), emit_str=2.2)
M_NUC = mat_flat("rr_nucleo_luz", (0.7, 0.3, 1.0), rough=0.3, emit=(0.75, 0.35, 1.0), emit_str=6.0)
M_TERRA = mat_foto("rr_terra_queimada", "rock_boulder_dry", rough=0.95, tint=(0.22, 0.19, 0.2), normal=1.0)
M_PISO = mat_foto("rr_lajota", "interlocking_concrete_pavers", rough=0.85, tint=(0.85, 0.83, 0.8), normal=1.0)
M_PISO_LADO = mat_flat("rr_lajota_lado", (0.42, 0.4, 0.38), rough=0.9)
CTR = Vector((0, 0, 2.6))           # centro da rocha (enterrada ~1 abaixo do piso)


def rocha_base():
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.0)
    for v in bm.verts:
        p = v.co.copy()
        d = 1.0 + 0.22 * noise.noise(p * 1.3) + 0.08 * noise.noise(p * 3.7 + Vector((5, 1, 2))) + 0.03 * noise.noise(p * 9)
        # facetas: achata um pouco
        v.co = Vector((p.x * 3.5 * d, p.y * 3.1 * d, p.z * 3.9 * d)) + CTR
    # inclina a rocha (caiu torta)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=CTR, matrix=Matrix.Rotation(0.22, 3, "Y") @ Matrix.Rotation(-0.12, 3, "X"))
    return bm


SEEDS = [CTR + Vector(v) for v in ((0, 0, 2.6), (2.0, -1.2, 0.4), (-2.1, -1.0, 0.6), (0.2, 2.0, 0.8), (1.6, 1.4, -1.6), (-1.7, 1.2, -1.4), (0.1, -2.0, -1.5))]


def fragmento(i):
    bm = rocha_base()
    for v in bm.verts: pass
    si = SEEDS[i]
    for j, sj in enumerate(SEEDS):
        if j == i: continue
        n = (sj - si).normalized(); mid = (si + sj) / 2
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=mid, plane_no=n, clear_outer=True)
        edges = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if edges:
            f = bmesh.ops.contextual_create(bm, geom=edges)
            for fc in f["faces"]: fc.material_index = 1
    # faces planas novas (corte) que vieram de fills anteriores podem ter sido cortadas: marca pela normal do plano
    bm.normal_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"rr_frag_{i}"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(f"rr_frag_{i}", me); C.objects.link(ob)
    me.materials.append(M_ROCHA); me.materials.append(M_VEIO)
    # origem no centro do fragmento, encolhe 3,5% para abrir as rachaduras
    cen = sum((v.co for v in me.vertices), Vector()) / max(1, len(me.vertices))
    me.transform(Matrix.Translation(-cen)); me.transform(Matrix.Scale(0.965, 4)); ob.location = cen
    uv_caixa(ob, 3.0)
    for p in me.polygons: p.use_smooth = p.material_index == 0
    return ob


frags = [fragmento(i) for i in range(len(SEEDS))]
nuc = sphere("rr_nucleo", CTR + Vector((0, 0, 0.3)), 2.3, M_NUC, C, sub=3)

# cratera: anel de terra queimada afundado (r 3,6..9), borda levantada em r ~6,5
bm = bmesh.new(); NA, NR = 96, 10
grid = []
for k in range(NR + 1):
    r = 3.3 + (9.2 - 3.3) * k / NR; row = []
    for a in range(NA):
        t = math.tau * a / NA; x, y = r * math.cos(t), r * math.sin(t)
        lip = 0.75 * math.exp(-((r - 6.4) / 1.3) ** 2)
        z = -1.1 * (1 - (r - 3.3) / 5.9) ** 1.6 + lip + 0.18 * abs(noise.noise(Vector((x * 0.6, y * 0.6, 0)))) + 0.04
        if k == NR: z = 0.0
        row.append(bm.verts.new((x, y, z)))
    grid.append(row)
for k in range(NR):
    for a in range(NA):
        b = (a + 1) % NA; bm.faces.new((grid[k][a], grid[k][b], grid[k + 1][b], grid[k + 1][a]))
ctr = bm.verts.new((0, 0, -1.2))
for a in range(NA):
    b = (a + 1) % NA; bm.faces.new((ctr, grid[0][b], grid[0][a]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
cr = mesh_obj("rr_cratera", bm, M_TERRA, C, smooth=True); uv_caixa(cr, 4.0)

# lajotas levantadas na borda da cratera (placas do piso inclinadas para fora)
laj = []
for i in range(26):
    t = math.tau * (i + random.random() * 0.6) / 26; r = 6.0 + random.random() * 2.6
    w, d = 1.4 + random.random() * 1.2, 1.0 + random.random() * 1.0
    o = bloco(f"laj_{i}", (-w / 2, -d / 2, -0.18), (w / 2, d / 2, 0.18), M_PISO, 0.03)
    o.data.materials.append(M_PISO_LADO)
    for p in o.data.polygons:
        if abs(p.normal.z) < 0.6: p.material_index = 1
    uv_caixa(o, 4.0)
    tilt = 0.25 + random.random() * 0.55
    o.data.transform(Matrix.Rotation(tilt, 4, "Y"))
    o.data.transform(Matrix.Rotation(t, 4, "Z"))
    o.data.transform(Matrix.Translation((r * math.cos(t), r * math.sin(t), 0.45 + 0.5 * math.exp(-((r - 6.4) / 1.4) ** 2))))
    laj.append(o)
join(laj, "rr_lajotas")
fim("Props/Cenario", "Rocha preta caída do céu cravada numa cratera no piso intertravado: 7 fragmentos rr_frag_* (faces de corte rr_veio roxas emissivas), "
    "núcleo emissivo rr_nucleo, cratera de terra queimada rr_cratera e lajotas levantadas rr_lajotas. Origem no centro da cratera, z 0 = piso.",
    ("prop", "rocha", "meteoro", "cratera", "redemoinho"))
