"""CIDADE MURALHA (cenário reutilizável): cidade tomada por zumbis, cercada pelo muro gigante do governo.
Mesmo sistema de coordenadas do `bunker_patio` (carregue os dois juntos): o bunker ocupa x −64..64, y −104..24 (área vazia aqui).
- Muro: y 60..66, x −420..420, altura 42; painéis de concreto com juntas, faixa zebrada na base, passarela, arame farpado em
  espiral e torres de holofote a cada 96 (`cm_holofote_luz_*`, emissivo). Sólidos: `cm_muro_*`.
- Rua do muro: y 26..58 (asfalto rachado), entre a barricada do bunker e o muro — é onde a horda se junta.
- Cidade abandonada ao sul e aos lados: ruas em x = ±110 e y = −160, casas/postes/árvores/carros da biblioteca, carcaças,
  barricadas de rua, pilhas de pneus, sacos de lixo, mato. Carro do alarme `cm_carro_alarme` em (84, −30) com piscas `cm_alarme_pisca_*`.
- Outro lado (y > 66): estrada livre `cm_estrada_fora` (x −10..10) rumo ao norte, campo, árvores, colinas; pouso do ônibus em y 110..170.
- Colinas 360° fechando o horizonte.
Uso: blender -b --factory-startup --python scripts/modelos/cidade_muralha.py"""
NOME, NOME_COLECAO = "cidade_muralha", "CENARIO_CIDADE_MURALHA"
import os, random
from mathutils import Matrix
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
rnd = random.Random(11)
M_ASF = mat_foto("cm_asfalto", "asphalt_02", rough=0.85, tint=(0.80, 0.80, 0.82), normal=0.9)
M_CALC = mat_foto("cm_calcada", "concrete_pavement", rough=0.85, tint=(0.82, 0.80, 0.76), normal=0.8)
M_MATO = mat_foto("cm_mato", "withered_grass", rough=0.9, tint=(0.82, 0.86, 0.62), normal=0.9)
M_TERRA = mat_foto("cm_terra", "brown_mud_dry", rough=0.92, tint=(0.9, 0.82, 0.7), normal=0.9)
M_GRAMA_FORA = mat_foto("cm_grama_fora", "leafy_grass", rough=0.8, tint=(0.85, 0.95, 0.75), normal=0.8)
M_ESTRADA = mat_foto("cm_estrada", "asphalt_02", rough=0.8, tint=(0.72, 0.72, 0.74), normal=0.9)
M_CASCALHO = mat_foto("cm_cascalho", "gravel_road", rough=0.9, tint=(0.9, 0.86, 0.8), normal=0.9)
M_MURO = [mat_foto(f"cm_muro_{k}", "concrete", rough=0.85, tint=t, normal=1.0) for k, t in
          enumerate(((0.95, 0.94, 0.92), (0.86, 0.86, 0.85), (1.0, 0.97, 0.92)))]
M_MORRO = mat_foto("cm_morro", "aerial_grass_rock", rough=0.85, tint=(0.75, 0.8, 0.7), normal=0.9)
M_TIJ = mat_foto("cm_tijolo", "red_brick", rough=0.85, tint=(0.85, 0.78, 0.72), normal=0.9)
M_MAD = mat_foto("cm_madeira", "dark_wooden_planks", rough=0.85, tint=(0.85, 0.75, 0.65), normal=0.8)
M_ZEBRA_A = mat_flat("cm_zebra_amarelo", (0.88, 0.66, 0.06), rough=0.6, noise=0.12, noise_scale=0.2)
M_ZEBRA_P = mat_flat("cm_zebra_preto", (0.06, 0.06, 0.06), rough=0.6)
M_ACO = mat_flat("cm_aco", (0.30, 0.31, 0.33), rough=0.4, metal=0.85)
M_ARAME = mat_flat("cm_arame", (0.55, 0.56, 0.58), rough=0.35, metal=0.9)
M_HOLO = mat_flat("cm_holofote_luz_mat", (1, 0.97, 0.88), rough=0.1, emit=(1, 0.96, 0.85), emit_str=2.5)
M_FAIXA = mat_flat("cm_faixa", (0.82, 0.78, 0.6), rough=0.7, noise=0.15, noise_scale=0.3)
M_RACHA = mat_flat("cm_rachadura", (0.05, 0.05, 0.05), rough=0.9)
M_PNEU = mat_flat("cm_pneu", (0.05, 0.05, 0.05), rough=0.85)
M_LIXO = mat_flat("cm_saco_lixo", (0.06, 0.07, 0.08), rough=0.35)
M_JERSEY = mat_foto("cm_jersey", "concrete", rough=0.8, tint=(0.82, 0.8, 0.76), normal=0.8)
M_FERRUGEM = mat_flat("cm_ferrugem", (0.36, 0.2, 0.11), rough=0.8, noise=0.25, noise_scale=0.5)
M_ESCORRIDO = mat_flat("cm_escorrido", (0.38, 0.38, 0.37), rough=0.85)
M_JUNTA = mat_flat("cm_junta", (0.30, 0.30, 0.29), rough=0.9)
M_PISCA = mat_flat("cm_alarme_pisca_mat", (1.0, 0.55, 0.05), rough=0.2, emit=(1.0, 0.5, 0.05), emit_str=0.3)
M_PLACA_AV = mat_flat("cm_placa_aviso_face_mat", (0.92, 0.85, 0.2), rough=0.6)

def bx(name, mn, mx, mat, bev=0.05, uv=None):
    o = box(name, mn, mx, mat, C, bev=bev, seg=2)
    if uv: uv_caixa(o, uv)
    return o

# ---------------- 1. CHÃO ----------------
bx("cm_chao_dentro", (-460, -460, -1.0), (460, 26, 0.0), M_MATO, 0, uv=30)
bx("cm_chao_fora", (-460, 66, -1.0), (460, 520, 0.0), M_GRAMA_FORA, 0, uv=30)
bx("cm_rua_muro", (-420, 26, 0.0), (420, 58, 0.1), M_ASF, 0, uv=14)
bx("cm_calcada_muro", (-420, 56, 0.0), (420, 60, 0.4), M_CALC, 0.04, uv=8)
for x in (-110, 110):
    bx(f"cm_rua_ns_{x}", (x - 12, -420, 0.0), (x + 12, 26, 0.1), M_ASF, 0, uv=14)
    bx(f"cm_calc_ns_{x}_e", (x - 17, -420, 0.0), (x - 12, 24, 0.45), M_CALC, 0.04, uv=8)
    bx(f"cm_calc_ns_{x}_d", (x + 12, -420, 0.0), (x + 17, 24, 0.45), M_CALC, 0.04, uv=8)
bx("cm_rua_lo", (-420, -172, 0.0), (420, -148, 0.1), M_ASF, 0, uv=14)
bx("cm_terra_bunker_sul", (-70, -146, 0.0), (70, -106, 0.06), M_TERRA, 0, uv=14)
# faixas apagadas e rachaduras no asfalto
fx = []
for x in range(-400, 401, 16):
    if rnd.random() < 0.3: continue
    fx.append(bx(f"cm_fx_{x}", (x - 4, 41.6, 0.1), (x + 4, 42.4, 0.14), M_FAIXA, 0))
join(fx, "cm_faixas")
rc = []
for k in range(70):
    x = rnd.uniform(-400, 400); y = rnd.choice((rnd.uniform(28, 56), rnd.uniform(-420, 20)))
    if abs(x) > 98 and abs(abs(x) - 110) > 11 and not (-172 < y < -148) and y < 26: continue
    L = rnd.uniform(3, 9); a = rnd.uniform(0, math.pi)
    o = bx(f"cm_racha_{k}", (-L / 2, -0.12, 0.1), (L / 2, 0.12, 0.13), M_RACHA, 0)
    o.rotation_euler = (0, 0, a); o.location = (x, y, 0)
    rc.append(o)
join(rc, "cm_rachaduras")
# manchas de mato invadindo as ruas
for k in range(26):
    x = rnd.uniform(-400, 400); y = rnd.uniform(28, 55)
    if abs(x) < 70: continue
    rodar(oval(f"cm_mato_rua_{k}", rnd.uniform(3, 8), rnd.uniform(2, 5), 0.05, 0.16, M_MATO, n=14, bev=0), rz=rnd.uniform(0, 3), loc=(x, y, 0))

# ---------------- 2. O MURO ----------------
MY0, MY1, MH = 60.0, 66.0, 42.0
pan = []
for i, x in enumerate(range(-420, 420, 12)):
    o = bx(f"cm_muro_painel_{i}", (x + 0.15, MY0, 0.0), (x + 11.85, MY1, MH), M_MURO[rnd.randrange(3)], 0.08, uv=10)
    pan.append(o)
# juntas mais escuras entre painéis (ligeiramente recuadas)
bx("cm_muro_juntas", (-420, MY0 + 0.3, 0.0), (420, MY1 - 0.3, MH - 0.2), M_JUNTA, 0)
for k in range(len(pan) // 20 + 1):
    join(pan[k * 20:(k + 1) * 20], f"cm_muro_{k}") if pan[k * 20:(k + 1) * 20] else None
# faixa de reforço horizontal e faixa zebrada na base (lado de dentro, −Y)
bx("cm_muro_cinta", (-420, MY0 - 0.5, 20.0), (420, MY0, 21.2), M_MURO[1], 0.05, uv=10)
zb = []
for i, x in enumerate(range(-420, 420, 4)):
    zb.append(bx(f"cm_zebra_{i}", (x, MY0 - 0.12, 0.3), (x + 4, MY0, 3.2), M_ZEBRA_A if i % 2 else M_ZEBRA_P, 0))
za = [z for z in zb if z.data.materials[0] == M_ZEBRA_A]; zp = [z for z in zb if z not in za]
join(za, "cm_zebra_a"); join(zp, "cm_zebra_p")
# topo: passarela + parapeito + postes e arame farpado em espiral
bx("cm_muro_topo", (-420, MY0 - 1.2, MH), (420, MY1 + 1.2, MH + 1.0), M_MURO[2], 0.06, uv=10)
bx("cm_muro_parapeito", (-420, MY1 + 0.4, MH + 1.0), (420, MY1 + 1.2, MH + 3.0), M_MURO[2], 0.05, uv=10)
pst = []
for x in range(-418, 420, 8):
    pst.append(bx(f"cm_arame_poste_{x}", (x - 0.12, MY0 - 0.4, MH + 1.0), (x + 0.12, MY0 - 0.15, MH + 5.0), M_ACO, 0))
join(pst, "cm_arame_postes")
for k, (z, yy) in enumerate(((MH + 2.4, MY0 - 0.3), (MH + 4.2, MY0 - 0.3))):
    for seg in range(14):
        xa = -420 + seg * 60
        pts = [(xa + t * 0.25, yy + 0.9 * math.sin(t * 0.5), z + 0.9 * math.cos(t * 0.5)) for t in range(0, 241)]
        tube(f"cm_arame_espiral_{k}_{seg}", pts, 0.05, M_ARAME, C)
# torres de holofote a cada 96 (no topo, viradas para dentro)
for i, x in enumerate(range(-384, 385, 96)):
    bx(f"cm_torre_{i}", (x - 2.2, MY0 - 2.2, 0.0), (x + 2.2, MY0, MH + 1.0), M_MURO[0], 0.1, uv=8)
    bx(f"cm_torre_cab_{i}", (x - 3.0, MY0 - 3.0, MH + 1.0), (x + 3.0, MY1, MH + 6.0), M_MURO[1], 0.1, uv=8)
    bx(f"cm_torre_teto_{i}", (x - 3.6, MY0 - 3.6, MH + 6.0), (x + 3.6, MY1 + 0.6, MH + 6.8), M_ACO, 0.05)
    for sx in (-1.5, 1.5):
        cx = x + sx
        rodar(cyl(f"cm_holofote_caixa_{i}_{sx}", 0, 0, -0.6, 0.6, 0.95, mat=M_ACO, c=C, seg=16), rx=math.radians(70), loc=(cx, MY0 - 3.6, MH + 4.0))
        rodar(cyl(f"cm_holofote_luz_{i}_{sx}", 0, 0, -0.05, 0.05, 0.8, mat=M_HOLO, c=C, seg=16), rx=math.radians(70), loc=(cx, MY0 - 4.2, MH + 3.8))
# placas de aviso no muro (faces UV 0..1 para texto no three.js)
for k, x in enumerate((-40, 48, -160, 180)):
    bx(f"cm_placa_aviso_mold_{k}", (x - 5.4, MY0 - 0.35, 9.6), (x + 5.4, MY0, 15.4), M_ACO, 0.05)
    f = bx(f"cm_placa_aviso_face_{k}", (x - 5.0, MY0 - 0.42, 10.0), (x + 5.0, MY0 - 0.34, 15.0), M_PLACA_AV, 0)
    uv_caixa01(f, "xz")
# manchas de escorrido no muro (faixas verticais escuras)
esc = []
for k in range(28):
    x = rnd.uniform(-410, 410); h = rnd.uniform(5, 14); z1 = MH - rnd.uniform(0, 4)
    esc.append(bx(f"cm_escorrido_{k}", (x - rnd.uniform(0.2, 0.6), MY0 - 0.04, z1 - h), (x + rnd.uniform(0.2, 0.6), MY0 - 0.01, z1), M_ESCORRIDO, 0))
join(esc, "cm_escorridos")

# ---------------- 3. CIDADE ABANDONADA (biblioteca) ----------------
ESCOLA = os.path.join(ROOT, "biblioteca", "escola.blend")
want = [f"casa_{i}" for i in range(8)] + ["arvore_a", "arvore_b", "arvore_c", "arvore_d", "arbusto", "poste"] + [f"carro{i}" for i in range(5)]
with bpy.data.libraries.load(ESCOLA, link=False) as (df, dt):
    dt.collections = [c for c in want if c in df.collections]
loaded = {c.name: c for c in dt.collections if c}

def instanciar(cn, nome, loc, rz=0.0, scale=1.0, tilt=(0, 0)):
    col = loaded.get(cn)
    if not col: return []
    meshes = [o for o in col.all_objects if o.type in ("MESH", "FONT")]
    pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    cx = 0.5 * (min(p.x for p in pts) + max(p.x for p in pts)); cy = 0.5 * (min(p.y for p in pts) + max(p.y for p in pts)); mz = min(p.z for p in pts)
    Mt = (Matrix.Translation(Vector(loc)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(tilt[0], 4, "X") @ Matrix.Rotation(tilt[1], 4, "Y")
          @ Matrix.Scale(scale, 4) @ Matrix.Translation(Vector((-cx, -cy, -mz))))
    out = []
    for o in meshes:
        n = o.copy(); n.data = o.data; C.objects.link(n); n.matrix_world = Mt @ o.matrix_world; n.name = f"{nome}_{o.name}"; out.append(n)
    return out

casas = []
for x in range(-380, 381, 36):
    for y, rz in ((-20, 0), (-136, math.pi), (-196, 0), (-312, math.pi), (-372, 0)):
        if abs(abs(x) - 110) < 26: continue
        if -86 < x < 86 and y > -150: continue
        casas.append((x, y, rz))
for i, (x, y, rz) in enumerate(casas):
    instanciar(f"casa_{rnd.randrange(8)}", f"cm_casa_{i}", (x, y, 0.0), rz=rz)
# tábuas pregadas e lixo na frente das casas mais próximas (abandonadas)
tb = []
for i, (x, y, rz) in enumerate(casas):
    if abs(y) > 140: continue
    fy = y + (12 if rz == 0 else -12) * (-1 if rz == 0 else 1)
    for k in range(2):
        o = bx(f"cm_tabua_{i}_{k}", (-3.2, -0.15, -0.35), (3.2, 0.15, 0.35), M_MAD, 0.03)
        o.rotation_euler = (0, (0.6 if k else -0.6), 0); o.location = (x + rnd.uniform(-6, 6), fy, 5.0 + rnd.uniform(-1, 1))
        tb.append(o)
join(tb, "cm_tabuas_pregadas")
for k, x in enumerate(range(-380, 381, 44)):
    if abs(x) < 80: continue
    instanciar("poste", f"cm_poste_{k}", (x, 27.5, 0.1), rz=0, tilt=(rnd.choice((0, 0, 0.22)), 0))
for k in range(90):
    x = rnd.uniform(-420, 420); y = rnd.uniform(-420, -30)
    if abs(x) < 80 and y > -150: continue
    if abs(abs(x) - 110) < 16 or -176 < y < -144: continue
    instanciar(("arvore_a", "arvore_b", "arvore_c", "arvore_d", "arbusto")[k % 5], f"cm_arv_{k}", (x, y, 0), rz=rnd.uniform(0, 6.28), scale=rnd.uniform(0.8, 1.2))
# carros abandonados (alguns tombados) na rua do muro e nas ruas
carros = [(-150, 34, 0.2, (0, 0)), (-230, 50, 2.9, (0, 0)), (160, 48, 1.4, (0, 0)), (250, 32, 3.3, (0, 0.0)),
          (-110, -40, 1.57, (0, 0)), (110, -90, -1.5, (0, 0)), (-300, 44, 0.6, (0, 1.57)), (-110, -230, 1.6, (0, 0))]
for k, (x, y, rz, tl) in enumerate(carros):
    instanciar(f"carro{k % 5}", f"cm_carro_{k}", (x, y, 0.1 if tl == (0, 0) else 3.0), rz=rz, tilt=tl)
# carro do alarme (encostado na barricada leste do bunker) + piscas
instanciar("carro0", "cm_carro_alarme", (84, -30, 0.1), rz=math.pi / 2)
for k, (dx, dy) in enumerate(((-2.1, 7.05), (2.1, 7.05), (-2.1, -7.05), (2.1, -7.05))):
    bx(f"cm_alarme_pisca_{k}", (84 + dx - 0.55, -30 + dy - 0.08, 2.45), (84 + dx + 0.55, -30 + dy + 0.08, 3.05), M_PISCA, 0)
# barricadas de rua: blocos jersey, pneus, sacos de lixo
def jersey(nome, x, y, rz):
    o = poly_prism(nome, [(-1.2, 0), (1.2, 0), (0.5, 1.2), (0.4, 2.8), (-0.4, 2.8), (-0.5, 1.2)], -3.0, 3.0, M_JERSEY, C, axis="X")
    uv_caixa(o, 4); o.rotation_euler = (0, 0, rz); o.location = (x, y, 0.1); return o
for k, (x, y, rz) in enumerate(((-110, 0, 0), (-104, 2, 0.3), (110, 4, 0), (116, 1, -0.3), (-200, 30, 1.57), (-200, 37, 1.4),
                                 (220, 52, 1.6), (-110, -162, 0.1), (110, -158, 0.0), (300, 40, 1.2))):
    jersey(f"cm_jersey_{k}", x, y, rz)
for k in range(24):
    x = rnd.uniform(-400, 400); y = rnd.uniform(28, 56)
    if abs(x) < 70: continue
    for j in range(rnd.randint(1, 3)):
        cyl(f"cm_pneu_{k}_{j}", x + rnd.uniform(-0.3, 0.3), y, j * 0.8, j * 0.8 + 0.75, 1.3, mat=M_PNEU, c=C, seg=16)
lx = []
for k in range(50):
    x = rnd.uniform(-400, 400); y = rnd.choice((rnd.uniform(28, 34), rnd.uniform(52, 58)))
    if abs(x) < 70: continue
    lx.append(bola(f"cm_lixo_{k}", (x, y, 0.7), 1.0, M_LIXO, C, escala=(1.1, 0.9, 0.8), sub=2, amp=0.25, seed=k))
join(lx, "cm_sacos_lixo")

for col in list(loaded.values()):
    for o in list(col.objects):
        if o.name not in C.objects: bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(col)

# ---------------- 4. O OUTRO LADO ----------------
bx("cm_estrada_fora", (-10, 66, 0.0), (10, 520, 0.12), M_ESTRADA, 0, uv=14)
for s in (-1, 1):
    bx(f"cm_acost_{s}", (s * 10 - (3 if s < 0 else 0), 66, 0.0), (s * 10 + (3 if s > 0 else 0), 520, 0.1), M_CASCALHO, 0, uv=8)
fxo = [bx(f"cm_fxo_{y}", (-0.4, y, 0.12), (0.4, y + 6, 0.16), M_FAIXA, 0) for y in range(70, 520, 14)]
join(fxo, "cm_faixas_fora")
# guard-rail e postes de km
gr = []
for s in (-1, 1):
    for y in range(74, 520, 8):
        gr.append(bx(f"cm_gr_poste_{s}_{y}", (s * 13.5 - 0.15, y - 0.15, 0), (s * 13.5 + 0.15, y + 0.15, 2.2), M_ACO, 0))
    gr.append(bx(f"cm_gr_lamina_{s}", (s * 13.5 - 0.1 - 0.15 * s, 72, 1.4), (s * 13.5 + 0.1 - 0.15 * s, 520, 2.1), M_ACO, 0))
join(gr, "cm_guard_rail")
# árvores e plantação do lado de fora (precisa da biblioteca de novo)
with bpy.data.libraries.load(ESCOLA, link=False) as (df, dt):
    dt.collections = [c for c in ("arvore_a", "arvore_b", "arvore_c", "arvore_d", "arbusto") if c in df.collections]
loaded = {c.name: c for c in dt.collections if c}
for k in range(70):
    x = rnd.uniform(-420, 420); y = rnd.uniform(90, 480)
    if abs(x) < 24: continue
    instanciar(list(loaded)[k % len(loaded)], f"cm_arv_fora_{k}", (x, y, 0), rz=rnd.uniform(0, 6.28), scale=rnd.uniform(0.9, 1.4))
for col in list(loaded.values()):
    for o in list(col.objects):
        if o.name not in C.objects: bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(col)
for k in range(6):   # faixas de lavoura
    x0 = rnd.choice((-1, 1)) * rnd.uniform(40, 200)
    bx(f"cm_lavoura_{k}", (x0, 140 + k * 50, -0.02), (x0 + rnd.uniform(40, 90) * (1 if x0 > 0 else -1), 180 + k * 50, 0.08), M_TERRA, 0, uv=12)

# ---------------- 5. COLINAS 360 ----------------
bm = bmesh.new(); raios = [470, 540, 640, 760, 900]; na = 72; rings = []
for ri, r in enumerate(raios):
    ring = []
    for ai in range(na):
        a = math.tau * ai / na; x, y = r * math.cos(a), r * math.sin(a)
        z = -1.0 if ri == 0 else (ri / 4) * 90 * (0.6 + 0.6 * abs(ruido(Vector((x * 0.006, y * 0.006, 2.1)), 1.0, 3, 2.1)))
        ring.append(bm.verts.new((x, y, z)))
    rings.append(ring)
for ri in range(len(raios) - 1):
    for ai in range(na):
        j = (ai + 1) % na; bm.faces.new((rings[ri][ai], rings[ri][j], rings[ri + 1][j], rings[ri + 1][ai]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
uv_caixa(mesh_obj("cm_colinas", bm, M_MORRO, C, smooth=True), 70)

# ---------------- câmeras de revisão ----------------
CC = coll("CAM_CIDADE_MURALHA")
def add_cam(name, loc, alvo, fov=60):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov)
    co = bpy.data.objects.new(name, cd); CC.objects.link(co); co.location = Vector(loc)
    co.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
add_cam("cam_cm_rua_muro", (-30, 30, 4), (30, 62, 26), 64)
add_cam("cam_cm_aereo", (0, -260, 120), (0, 40, 10), 58)
add_cam("cam_cm_fora", (6, 200, 8), (0, 66, 24), 60)
add_cam("cam_cm_alarme", (100, -50, 5), (84, -30, 3), 58)
fim("Cenarios", "Cidade tomada por zumbis cercada por muro gigante de concreto (y 60..66, altura 42) com arame farpado e holofotes; rua do muro, cidade abandonada, carro do alarme e o outro lado com estrada livre. Usa o mesmo sistema do bunker_patio.", ("cenario", "cidade", "muro", "zumbi", "apocalipse"))
