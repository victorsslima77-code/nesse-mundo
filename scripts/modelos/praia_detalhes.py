# Detalhes da praia (executado de dentro de praia.py): restinga, objetos de praia e mata nos morros.
def tufo(nome, x, y, s=1.0):
    z = h_terreno(x, y) - 0.1
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    for a in (0, math.pi / 3, 2 * math.pi / 3):
        dx, dy = math.cos(a) * 1.6 * s, math.sin(a) * 1.6 * s
        vs = [bm.verts.new((x - dx, y - dy, z)), bm.verts.new((x + dx, y + dy, z)), bm.verts.new((x + dx, y + dy, z + 2.6 * s)), bm.verts.new((x - dx, y - dy, z + 2.6 * s))]
        f = bm.faces.new(vs)
        for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
            l[uv].uv = c
    return bm

# restinga: tufos de capim nas dunas e perto do calçadão (uma malha só)
bmT = bmesh.new()
tufos = []
for k in range(420):
    x = random.uniform(-290, 290); y = random.uniform(-95, -48)
    if random.random() < 0.5 and y > -66:
        continue
    tufos.append(tufo(f"tufo{k}", x, y, random.uniform(0.7, 1.5)))
me_objs = [mesh_obj(f"capim_{k}", b, M_CAPIM, C) for k, b in enumerate(tufos)]
objs.append(join(me_objs, "restinga_capim"))

def cadeira_praia(nome, x, y, rot, mat):
    z = h_terreno(x, y)
    o = [box(nome + "_assento", (-1.2, -1.0, 0.8), (1.2, 1.0, 1.0), mat, C),
         box(nome + "_encosto", (-1.2, 0.9, 1.0), (1.2, 1.1, 3.6), mat, C)]
    for px in (-1.15, 1.15):
        o.append(box(nome + f"_pe{px}", (px - 0.08, -1.1, 0), (px + 0.08, -0.9, 0.9), M_METAL, C))
        o.append(box(nome + f"_pt{px}", (px - 0.08, 0.95, 0), (px + 0.08, 1.15, 3.6), M_METAL, C))
    ob = join(o, nome); ob.location = (x, y, z); ob.rotation_euler.z = rot
    o2 = ob.rotation_euler; ob.rotation_euler = (math.radians(-12), 0, rot)
    return ob

def toalha(nome, x, y, rot, i):
    z = h_terreno(x, y)
    ob = box(nome, (-2.2, -4.0, 0), (2.2, 4.0, 0.08), M_TOALHAS[i % 4], C)
    me = ob.data
    if not me.uv_layers: me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            me.uv_layers.active.data[li].uv = ((co.y + 4) / 8, (co.x + 2.2) / 4.4)
    ob.location = (x, y, z + 0.02); ob.rotation_euler.z = rot
    return ob

def isopor(nome, x, y, rot, cor):
    z = h_terreno(x, y)
    a = box(nome + "_caixa", (-1.4, -0.9, 0), (1.4, 0.9, 1.7), M_ISOPOR, C, bev=0.12)
    b = box(nome + "_tampa", (-1.5, -1.0, 1.7), (1.5, 1.0, 2.0), cor, C, bev=0.1)
    ob = join([a, b], nome); ob.location = (x, y, z - 0.1); ob.rotation_euler.z = rot
    return ob

def prancha(nome, x, y, rot, cor):
    z = h_terreno(x, y)
    ob = sphere(nome, (0, 0, 3.0), 1.0, cor, C, sub=3, scale=(1.1, 0.18, 3.4))
    ob.location = (x, y, z - 0.8); ob.rotation_euler = (math.radians(8), 0, rot)
    return ob

def bola(nome, x, y):
    z = h_terreno(x, y)
    a = sphere(nome + "_a", (0, 0, 0.9), 0.9, M_VERMELHO, C, sub=3, scale=(1, 1, 1))
    b = sphere(nome + "_b", (0, 0, 0.9), 0.905, M_BRANCO, C, sub=3, scale=(1, 0.35, 1))
    ob = join([a, b], nome); ob.location = (x, y, z); return ob

def castelo(nome, x, y):
    z = h_terreno(x, y)
    o = [cyl(nome + "_base", 0, 0, 0, 1.4, 2.4, 2.1, mat=M_MOLHADA, c=C, seg=16)]
    for k in range(4):
        a = math.pi / 2 * k + 0.4
        o.append(cyl(nome + f"_torre{k}", 1.9 * math.cos(a), 1.9 * math.sin(a), 0, 2.6, 0.7, 0.55, mat=M_MOLHADA, c=C, seg=10))
    o.append(cyl(nome + "_meio", 0, 0, 1.4, 3.4, 1.0, 0.6, mat=M_MOLHADA, c=C, seg=12))
    o.append(cyl(nome + "_bandeira", 0, 0, 3.4, 4.6, 0.04, mat=M_BRANCO, c=C, seg=6))
    o.append(box(nome + "_flag", (0, 0, 4.1), (0.9, 0.05, 4.6), M_VERMELHO, C))
    balde = cyl(nome + "_balde", 3.6, -1.2, 0, 1.2, 0.6, 0.75, mat=M_AMARELO, c=C, seg=14)
    o.append(balde)
    ob = join(o, nome); ob.location = (x, y, z - 0.1); return ob

def barco(nome, x, y, rot):
    z = h_terreno(x, y)
    bm = bmesh.new(); n = 12; L, Wd, Hh = 18.0, 5.0, 2.6
    rings = []
    for i in range(n + 1):
        t = i / n; yy = -L / 2 + L * t
        w = Wd / 2 * math.sin(math.pi * (0.08 + 0.84 * t)) ** 0.7
        rings.append([bm.verts.new((sx * w * (1 - 0.6 * (1 - zz)), yy, Hh * zz + 0.8 * (abs(t - 0.5) * 2) ** 3 * zz)) for sx, zz in ((-1, 1), (-1, 0.15), (0, 0), (1, 0.15), (1, 1))])
    for i in range(n):
        for k in range(4):
            bm.faces.new((rings[i][k], rings[i + 1][k], rings[i + 1][k + 1], rings[i][k + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    casco = mesh_obj(nome + "_casco", bm, M_CASCO_BARCO, C, smooth=True)
    casco.modifiers.new("solid", "SOLIDIFY").thickness = 0.25
    banco = box(nome + "_banco", (-2.2, -1, 1.6), (2.2, 1, 1.9), M_TABUA, C)
    remo = box(nome + "_remo", (-0.15, -6, 2.0), (0.15, 4, 2.2), M_TABUA, C)
    faixa = box(nome + "_faixa", (-2.6, -6, 2.0), (2.6, 6, 2.25), M_BRANCO, C) if False else None
    ob = join([casco, banco, remo], nome); ob.location = (x, y, z - 0.3); ob.rotation_euler = (0, math.radians(6), rot)
    return ob

def volei(nome, x, y):
    z = h_terreno(x, y)
    o = [cyl(nome + "_poste1", -13, 0, -1, 8.2, 0.18, mat=M_BRANCO, c=C, seg=10), cyl(nome + "_poste2", 13, 0, -1, 8.2, 0.18, mat=M_BRANCO, c=C, seg=10)]
    o.append(box(nome + "_rede", (-13, -0.05, 5.3), (13, 0.05, 8.0), M_REDE, C))
    o.append(box(nome + "_faixa", (-13, -0.07, 7.8), (13, 0.07, 8.1), M_BRANCO, C))
    ob = join(o, nome); ob.location = (x, y, z); return ob

def mesa_quiosque(nome, x, y):
    z = h_terreno(x, y)
    o = [cyl(nome + "_tampo", 0, 0, 2.6, 2.8, 2.0, mat=M_BRANCO, c=C, seg=20), cyl(nome + "_pe", 0, 0, 0, 2.6, 0.15, mat=M_BRANCO, c=C, seg=8)]
    for k in range(4):
        a = math.pi / 2 * k
        cx, cy = 3.2 * math.cos(a), 3.2 * math.sin(a)
        o.append(box(nome + f"_cad{k}", (cx - 0.9, cy - 0.9, 1.6), (cx + 0.9, cy + 0.9, 1.8), M_VERMELHO if k % 2 else M_AMARELO, C))
        for px, py in ((-0.8, -0.8), (0.8, -0.8), (-0.8, 0.8), (0.8, 0.8)):
            o.append(box(nome + f"_cadpe{k}{px}{py}", (cx + px - 0.07, cy + py - 0.07, 0), (cx + px + 0.07, cy + py + 0.07, 1.6), M_BRANCO, C))
    o.append(cyl(nome + "_sombrinha", 0, 0, 2.8, 8, 0.08, mat=M_BRANCO, c=C, seg=6))
    o.append(cyl(nome + "_lona", 0, 0, 7.4, 8.6, 4.2, 0.2, mat=M_LARANJA, c=C, seg=12))
    ob = join(o, nome); ob.location = (x, y, z); return ob

def bandeira(nome, x, y, mat):
    z = h_terreno(x, y)
    o = [cyl(nome + "_haste", 0, 0, -0.5, 9, 0.1, mat=M_METAL, c=C, seg=6), box(nome + "_pano", (0.1, -0.03, 6.5), (3.4, 0.03, 8.8), mat, C)]
    ob = join(o, nome); ob.location = (x, y, z); return ob

def lixeira(nome, x, y):
    z = h_terreno(x, y)
    o = [cyl(nome + "_corpo", 0, 0, 0, 3.0, 0.9, 1.0, mat=M_LARANJA, c=C, seg=14), cyl(nome + "_poste", 0, -1.1, 0, 3.6, 0.12, mat=M_METAL, c=C, seg=6)]
    ob = join(o, nome); ob.location = (x, y, z); return ob

def chuveiro(nome, x, y):
    z = h_terreno(x, y)
    o = [cyl(nome + "_cano", 0, 0, 0, 9, 0.2, mat=M_METAL, c=C, seg=8), box(nome + "_braco", (0, -0.2, 8.8), (2.0, 0.2, 9.2), M_METAL, C),
         cyl(nome + "_crivo", 2.0, 0, 8.3, 8.8, 0.5, 0.3, mat=M_METAL, c=C, seg=10), box(nome + "_base", (-1.5, -1.5, -0.1), (1.5, 1.5, 0.2), M_TABUA, C)]
    ob = join(o, nome); ob.location = (x, y, z); return ob

CORES_D = [M_VERMELHO, M_AZUL, M_AMARELO, M_VERDE, M_LARANJA, M_ROSA]
for k, (x, y, r) in enumerate(((-26, -15, 0.3), (-8, -24, -0.2), (22, -19, 0.6), (44, -13, 0.1), (62, -27, -0.4), (-52, -21, 0.2), (88, -15, 0.5), (-82, -12, -0.3), (118, -24, 0.0), (-110, -30, 0.4), (130, -40, -0.2))):
    objs.append(toalha(f"toalha{k}", x + 3, y + 2, r, k))
    if k % 2 == 0:
        objs.append(cadeira_praia(f"cadeira{k}", x - 4, y + 1, r + 0.3, CORES_D[k % 6]))
    if k % 3 == 0:
        objs.append(isopor(f"isopor{k}", x + 7, y - 2, r, CORES_D[(k + 2) % 6]))
for k, (x, y) in enumerate(((-36, -36), (72, -44), (-96, -38))):
    objs.append(prancha(f"prancha{k}", x, y, random.uniform(0, 3), CORES_D[(k * 2) % 6]))
for k, (x, y) in enumerate(((5, -10), (-40, -8), (100, -11))):
    objs.append(bola(f"bola{k}", x, y))
objs.append(castelo("castelo_areia", 12, -6))
objs.append(castelo("castelo_areia2", -64, -9))
objs.append(barco("barco_pescador", -150, -12, math.radians(80)))
objs.append(barco("barco_pescador2", -168, -20, math.radians(95)))
objs.append(volei("rede_volei", 60, -58))
for k, (x, y) in enumerate(((-15, -78), (-38, -74), (-5, -66))):
    objs.append(mesa_quiosque(f"mesa{k}", x, y))
for k, (x, y) in enumerate(((128, -6), (172, -4), (-125, -6))):
    objs.append(bandeira(f"bandeira{k}", x, y, M_VERMELHO if k != 1 else M_AMARELO))
for k, x in enumerate(range(-180, 181, 60)):
    objs.append(lixeira(f"lixeira{k}", x + 8, -92))
for k, x in enumerate((-90, 30, 140)):
    objs.append(chuveiro(f"chuveiro{k}", x, -86))
# mata nos morros: copas arredondadas em grupos
bmC = []
for k in range(140):
    cx, cy, r, hh = random.choice(((-235, 40, 130, 70), (245, 60, 140, 80)))
    a = random.random() * math.tau; d = random.random() ** 0.6 * 0.92
    x = cx + math.cos(a) * d * r; y = cy + math.sin(a) * d * r * 1.3
    z = h_terreno(x, y)
    if z < 3:
        continue
    rr = random.uniform(5, 11)
    bmC.append(sphere(f"copa{k}", (x, y, z + rr * 0.5), rr, M_COPA if k % 2 else M_COPA2, C, sub=2, scale=(1, 1, 0.8)))
objs.append(join(bmC, "mata_morros"))
