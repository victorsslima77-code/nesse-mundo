"""CABELOS DE DESTAQUE: 8 cabelos de mechas pontudas (estilo anime) para antagonistas e coadjuvantes,
diferentes dos cabelos simples do figurante. Feitos para a cabeça cilíndrica padrão (raio 0,74, altura 1,24, base z 4,06).
Cada cabelo é UMA malha, já no espaço do avatar (de pé na origem, frente −Y): basta prender ao osso `cabeca`
(no three.js: posicione na raiz do avatar e use ossoCabeca.attach(cabelo)). Cor por material `cab_<estilo>`.
Estilos: repicado, maria_chiquinha, espetado, ondulado_flor, longo_camadas, topete, franja_lateral, coque.
Uso: blender -b --factory-startup --python scripts/rascunho/cabelos_destaque.py -- [--saida ...]"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector, Matrix
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())

NOME = "cabelos_destaque"
NOME_COLECAO = "PROP_CABELOS_DESTAQUE"
CATALOGO = "Props/Personagem"
DESCRICAO = ("8 cabelos de mechas pontudas para antagonistas e coadjuvantes (repicado, maria-chiquinha, espetado, "
             "ondulado com flor, longo em camadas, topete, franja lateral, coque). No espaço do avatar; prender ao osso cabeca.")
TAGS = ("cabelo", "personagem", "antagonista", "coadjuvante", "acessorio")

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")

bpy.ops.wm.read_factory_settings(use_empty=False)
g = {"LIB": LIB, "SKY_ROT": 0, "__name__": "nm"}
exec(open(os.path.join(SCRIPTS, "setup.py"), encoding="utf-8").read(), g)
C = coll(NOME_COLECAO)

# cabeça padrão (igual a figurante/protagonista/pai)
Z0, R, H, ARR = 4.06, 0.74, 1.24, 0.2
TOP = Z0 + H
Z_OMBRO = 4.0
# zona dos olhos medida nas camadas de biblioteca/rosto (olhos z 4,72–5,00 e ±31°; sobrancelhas até ~5,01)
Z_OLHO, A_OLHO = (4.66, 5.04), 34.0
rad = math.radians


# ---------------- geometria base ----------------
def catmull(pts, n=5):
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (3 * p1 - p0 - 3 * p2 + p3) * t3))
    out.append(pts[-1].copy())
    return out


def fora_da_cabeca(p, folga):
    r = math.hypot(p.x, p.y)
    zc = min(max(p.z, Z0 + ARR), TOP - ARR)
    dr, dz = max(r - (R - ARR), 0.0), p.z - zc
    L = math.hypot(dr, dz); alvo = ARR + folga
    if p.z < Z0 - folga or L >= alvo:
        return p
    if L < 1e-6:
        dr, dz, L = 1.0, 0.0, 1.0
    s = alvo / L
    nr = (R - ARR) + dr * s if dr > 0 else r
    q = Vector((p.x, p.y, zc + dz * s))
    if r > 1e-6 and dr > 0:
        q.x, q.y = p.x * nr / r, p.y * nr / r
    return q


def fora_do_corpo(p, folga):
    """tronco + braços (caixa |x|<2, |y|<0,52, z<4) e pescoço."""
    m = folga
    if abs(p.x) < 2.0 + m and abs(p.y) < 0.52 + m and p.z < Z_OMBRO + m:
        dy = (0.52 + m) - abs(p.y); dz = (Z_OMBRO + m) - p.z
        q = p.copy()
        if dz < dy:
            q.z = Z_OMBRO + m
        else:
            q.y = math.copysign(0.52 + m, p.y if abs(p.y) > 1e-4 else 1)
        return q
    return p


def mecha(bm, pts, larg, esp, cresc=0.3, raiz=0.55, dens=5, nsec=8, ponta=0.7):
    """mecha pontuda: seção em lente levemente curvada, larga na raiz e fina na ponta."""
    sp = catmull([Vector(p) for p in pts], dens)
    Ls = [0.0]
    for i in range(1, len(sp)):
        Ls.append(Ls[-1] + (sp[i] - sp[i - 1]).length)
    tot = max(Ls[-1], 1e-6)
    ts = [l / tot for l in Ls]
    W = [larg * min(1.0, raiz + (1 - raiz) * t / 0.18) * (1 - t) ** ponta * 1.12 for t in ts]
    E = [esp * (0.4 + 0.6 * (1 - t)) for t in ts]
    for _ in range(2):
        sp = [fora_do_corpo(fora_da_cabeca(p, E[i] * 0.5 + 0.02), E[i] * 0.5 + 0.02) for i, p in enumerate(sp)]
    # trava dos olhos: a mecha termina antes de entrar na zona dos olhos/sobrancelhas
    for i, p in enumerate(sp):
        if p.y < 0 and Z_OLHO[0] < p.z < Z_OLHO[1] and math.hypot(p.x, p.y) < 1.15:
            meia = math.degrees(W[i] * 0.5 / max(0.6, math.hypot(p.x, p.y)))
            if abs(math.degrees(math.atan2(p.x, -p.y))) < A_OLHO + meia:
                if i < 4:
                    return False
                sp = sp[:i]
                Ls = [0.0]
                for j in range(1, len(sp)):
                    Ls.append(Ls[-1] + (sp[j] - sp[j - 1]).length)
                tot = max(Ls[-1], 1e-6); ts = [l / tot for l in Ls]
                W = [larg * min(1.0, raiz + (1 - raiz) * t / 0.18) * (1 - t) ** ponta * 1.12 for t in ts]
                E = [esp * (0.4 + 0.6 * (1 - t)) for t in ts]
                break
    n = len(sp); rings = []; Bprev = None
    for i in range(n):
        T = (sp[min(i + 1, n - 1)] - sp[max(i - 1, 0)]).normalized()
        c = Vector((0, 0, min(max(sp[i].z, 4.45), 4.95)))
        N0 = sp[i] - c
        if N0.length < 1e-5:
            N0 = Vector((0, 0, 1))
        B = T.cross(N0)
        if B.length < 1e-5:
            B = Bprev or Vector((1, 0, 0))
        B.normalize()
        if Bprev is not None and B.dot(Bprev) < 0:
            B = -B
        Nn = B.cross(T).normalized()
        if Nn.dot(N0) < 0:
            Nn = -Nn
        Bprev = B
        if i == n - 1:
            rings.append([bm.verts.new(sp[i])]); continue
        w, e = W[i], E[i]; ring = []
        for k in range(nsec):
            th = math.tau * k / nsec; u, v = math.cos(th), math.sin(th)
            v = math.copysign(abs(v) ** 0.8, v)
            off = B * (u * w * 0.5) + Nn * (v * e * 0.5 + cresc * w * (0.15 - 0.4 * u * u))
            ring.append(bm.verts.new(sp[i] + off))
        rings.append(ring)
    bm.faces.new(list(reversed(rings[0])))
    for i in range(n - 2):
        A, Bq = rings[i], rings[i + 1]
        for k in range(nsec):
            bm.faces.new((A[k], A[(k + 1) % nsec], Bq[(k + 1) % nsec], Bq[k]))
    tip = rings[-1][0]; A = rings[-2]
    for k in range(nsec):
        bm.faces.new((A[k], A[(k + 1) % nsec], tip))
    return True


def perfil(a, z_fim, off=0.08, r0=0.12, flick=0.0, torcao=0.0, top_extra=0.0, lift=0.0):
    """caminho da coroa até a lateral da cabeça no ângulo a (graus; 0 = frente −Y, 90 = esquerda +X)."""
    Rc, Ro = R - ARR, ARR + off
    p2 = [(r0, TOP + off + top_extra), ((r0 + Rc) / 2, TOP + off + top_extra * 0.6)]
    for ang in (60, 30, 0):
        p2.append((Rc + Ro * math.cos(rad(ang)), TOP - ARR + Ro * math.sin(rad(ang))))
    zs = TOP - ARR
    if z_fim < zs:
        for j in (1, 2, 3):
            s = j / 3; z = zs + (z_fim - zs) * s
            p2.append((R + off + flick * s * s, z + lift * s * s))
    else:
        while len(p2) > 2 and p2[-1][1] < z_fim:
            p2.pop()
    out = []
    for i, (r, z) in enumerate(p2):
        aa = rad(a + torcao * i / (len(p2) - 1))
        out.append(Vector((r * math.sin(aa), -r * math.cos(aa), z)))
    return out


def torno(name, prof, mat, steps=48):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, C, smooth=True)


def calota(name, z_borda, mat, f=0.06, z_frente=5.07, a_frente=48.0, a_trans=28.0, n=64):
    """casca da base do cabelo. Na frente (±a_frente) a borda sobe até z_frente para deixar olhos e sobrancelhas livres."""
    bm = bmesh.new(); cols = []
    for i in range(n):
        a = 360.0 * i / n; ad = abs((a + 180) % 360 - 180)
        t = min(1.0, max(0.0, (ad - a_frente) / a_trans)); t = t * t * (3 - 2 * t)
        zb = min(z_frente + (z_borda - z_frente) * t, TOP - ARR) if z_borda < z_frente else z_borda
        prof = []
        if zb < TOP - ARR:
            for k in range(3):
                prof.append((R + f, zb + (TOP - ARR - zb) * k / 3))
        for k in range(0, 9):
            g = rad(90 * k / 8)
            prof.append((R - ARR + (ARR + f) * math.cos(g), TOP - ARR + (ARR + f) * math.sin(g)))
        if zb >= TOP - ARR:
            prof = [q for q in prof if q[1] >= zb - 1e-6] or prof[-2:]
        while len(prof) < 12:
            prof.insert(0, prof[0])
        prof = prof[-12:]
        ar = rad(a)
        cols.append([bm.verts.new((r * math.sin(ar), -r * math.cos(ar), z)) for r, z in prof])
    top = bm.verts.new((0, 0, TOP + f))
    for i in range(n):
        A, B = cols[i], cols[(i + 1) % n]
        for k in range(len(A) - 1):
            vs = [A[k], B[k], B[k + 1], A[k + 1]]
            if len(set(vs)) == 4:
                try: bm.faces.new(vs)
                except ValueError: pass
        bm.faces.new((A[-1], B[-1], top))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat, C, smooth=True)


def nuca(name, a0, a1, z0, z1, mat, f=0.07, n=36):
    bm = bmesh.new(); rings = []
    for i in range(n + 1):
        a = rad(a0 + (a1 - a0) * i / n); s, c = math.sin(a), -math.cos(a)
        rings.append([bm.verts.new((r * s, r * c, z)) for r, z in ((R - 0.02, z0), (R + f, z0), (R + f, z1), (R - 0.02, z1))])
    for i in range(n):
        A, B = rings[i], rings[i + 1]
        for k in range(4):
            bm.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(name, bm, mat, C, smooth=True); bevel(ob, 0.03, 2, harden=False)
    return ob


def fecha(nome, bm, extras, mat):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = mesh_obj(nome + "_mechas", bm, mat, C, smooth=True)
    ob = join([ob] + extras, nome)
    for md in list(ob.modifiers):
        pass
    return ob


def J(rnd, v):
    return rnd.uniform(-v, v)


def lado_ang(a):
    return 1 if math.sin(rad(a)) >= 0 else -1


def onda(pts, a, amp, freq, fase, z_ini):
    """ondula os pontos abaixo de z_ini na direção tangente à cabeça."""
    t = Vector((math.cos(rad(a)), math.sin(rad(a)), 0))
    out = []
    for p in pts:
        if p.z < z_ini:
            k = min(1.0, (z_ini - p.z) / 0.4)
            p = p + t * (amp * k * math.sin(p.z * freq + fase))
        out.append(p)
    return out


def cauda_costas(p, z_fim, rnd, passo=0.28):
    """continua uma mecha da lateral/nuca para baixo, por trás dos ombros."""
    x = max(-0.98, min(0.98, p.x * 1.05))
    y = max(p.y, 0.25)
    pts = [Vector((x, max(y, 0.58), 4.12))]
    z = 3.95
    while z > z_fim + 0.05:
        pts.append(Vector((x * 0.97, max(y, 0.66) + 0.04, z))); z -= passo
    pts.append(Vector((x * 0.92 + J(rnd, 0.05), max(y, 0.66) + 0.08, z_fim)))
    return pts


def cauda_frente(s, z_fim, rnd, x=0.8, passo=0.28):
    pts = [Vector((s * x, -0.48, 4.12)), Vector((s * x * 0.98, -0.63, 3.92))]
    z = 3.7
    while z > z_fim + 0.05:
        pts.append(Vector((s * x * 0.97, -0.64, z))); z -= passo
    pts.append(Vector((s * x * 0.94 + J(rnd, 0.04), -0.62, z_fim)))
    return pts


# ---------------- estilos ----------------
def repicado(m):
    rnd = random.Random(1); bm = bmesh.new()
    for a in range(-60, 61, 12):
        mecha(bm, perfil(a + J(rnd, 3), 4.98 + rnd.uniform(0, 0.08), off=0.07 + J(rnd, 0.02), torcao=J(rnd, 8), flick=0.02), 0.27, 0.07)
    for s in (1, -1):
        for a in range(72, 113, 13):
            mecha(bm, perfil(s * (a + J(rnd, 4)), 4.38 + rnd.uniform(0, 0.12), off=0.07, flick=0.14 + J(rnd, 0.04), torcao=s * J(rnd, 6)), 0.3, 0.08)
    for a in range(120, 241, 15):
        mecha(bm, perfil(a + J(rnd, 4), 4.2 + rnd.uniform(0, 0.15), off=0.07, flick=0.1 + J(rnd, 0.04)), 0.32, 0.08)
    for a in range(15, 360, 30):
        zf = 5.0 + rnd.uniform(0, 0.06) if (a < 60 or a > 300) else 4.55 + rnd.uniform(0, 0.15)
        mecha(bm, perfil(a, zf, off=0.15, flick=0.09, top_extra=0.04, torcao=J(rnd, 8)), 0.34, 0.09)
    return fecha("cabelo_repicado", bm, [calota("rp_calota", TOP - 0.55, m)], m)


def maria_chiquinha(m):
    rnd = random.Random(2); bm = bmesh.new()
    for a in range(-55, 56, 10):
        mecha(bm, perfil(a + J(rnd, 2), 5.0 + rnd.uniform(0, 0.04), off=0.07, torcao=J(rnd, 4)), 0.27, 0.07, cresc=0.25)
    for s in (1, -1):
        for a in range(65, 116, 12):
            mecha(bm, perfil(s * a, 4.5 + rnd.uniform(0, 0.1), off=0.07, flick=0.06), 0.3, 0.08)
    for a in range(125, 236, 14):
        mecha(bm, perfil(a + J(rnd, 3), 4.32 + rnd.uniform(0, 0.08), off=0.07, flick=0.05), 0.32, 0.08)
    for a in range(0, 360, 36):
        mecha(bm, perfil(a + 18, 5.04 if (a < 60 or a > 300) else 4.7, off=0.13, top_extra=0.03, flick=0.04), 0.34, 0.08)
    extras = [calota("mc_calota", TOP - 0.55, m), nuca("mc_nuca", 75, 285, 4.3, TOP - 0.2, m)]
    for s in (1, -1):
        extras.append(sphere(f"mc_no_{s}", (s * 0.76, 0.22, 5.03), 0.14, m, C, sub=3, scale=(0.8, 1, 1)))
        base = [(s * 0.74, 0.22, 5.05), (s * 0.98, 0.32, 5.07), (s * 1.16, 0.55, 4.75), (s * 1.18, 0.78, 4.25), (s * 1.1, 0.82, 3.72)]
        for k in range(10):
            pts = [Vector(base[0]) + Vector((0, J(rnd, 0.05), J(rnd, 0.05)))]
            for j, b in enumerate(base[1:], 1):
                sc = 0.06 + 0.04 * j
                pts.append(Vector(b) + Vector((J(rnd, sc), J(rnd, sc), J(rnd, 0.06))))
            pts[-1].z += rnd.uniform(0, 0.3)
            mecha(bm, pts, 0.22, 0.09, cresc=0.2, raiz=0.8)
    return fecha("cabelo_maria_chiquinha", bm, extras, m)


def espetado(m):
    rnd = random.Random(3); bm = bmesh.new()
    for a in range(-50, 51, 10):
        mecha(bm, perfil(a + J(rnd, 3), 4.96 + rnd.uniform(0, 0.1), off=0.08, torcao=J(rnd, 12), flick=0.05), 0.23, 0.07)
    for a in range(60, 301, 14):
        mecha(bm, perfil(a + J(rnd, 5), 4.3 + rnd.uniform(0, 0.25), off=0.08, flick=0.18 + rnd.uniform(0, 0.12), lift=0.08, torcao=J(rnd, 10)), 0.26, 0.08)
    for a in range(50, 311, 18):
        mecha(bm, perfil(a + J(rnd, 6), 4.55 + rnd.uniform(0, 0.25), off=0.2, flick=0.28 + rnd.uniform(0, 0.1), top_extra=0.08, lift=0.12, torcao=J(rnd, 14)), 0.3, 0.09)
    for a in range(-35, 36, 14):
        mecha(bm, perfil(a, 5.03 + rnd.uniform(0, 0.05), off=0.17, top_extra=0.1, flick=0.12, torcao=J(rnd, 15)), 0.3, 0.09)
    for k in range(6):
        ang = rnd.uniform(0, math.tau); d = Vector((math.sin(ang), -math.cos(ang) * 0.6 + 0.4, 0))
        p0 = Vector((0, 0.05, TOP + 0.12))
        mecha(bm, [p0, p0 + d * 0.15 + Vector((0, 0, 0.18)), p0 + d * 0.38 + Vector((0, 0, 0.3)), p0 + d * 0.62 + Vector((0, 0, 0.22))], 0.22, 0.08, raiz=0.7)
    return fecha("cabelo_espetado", bm, [calota("es_calota", TOP - 0.5, m)], m)


def flor(mat_p, mat_m, centro, normal):
    bm = bmesh.new()
    for k in range(5):
        ang = math.tau * k / 5
        geo = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        vs = geo["verts"]
        Mt = Matrix.Rotation(ang, 4, "Z") @ Matrix.Translation((0.14, 0, 0.01)) @ Matrix.Diagonal((0.15, 0.1, 0.03, 1))
        bmesh.ops.transform(bm, matrix=Mt, verts=vs)
    for f in bm.faces:
        f.material_index = 0
    geo = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    bmesh.ops.transform(bm, matrix=Matrix.Translation((0, 0, 0.04)) @ Matrix.Diagonal((0.06, 0.06, 0.05, 1)), verts=geo["verts"])
    for f in {f for v in geo["verts"] for f in v.link_faces}:
        f.material_index = 1
    geo = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.018, radius2=0.012, depth=0.16)
    bmesh.ops.transform(bm, matrix=Matrix.Translation((0, -0.03, 0.12)) @ Matrix.Rotation(rad(-25), 4, "X"), verts=geo["verts"])
    for f in {f for v in geo["verts"] for f in v.link_faces}:
        f.material_index = 1
    ob = mesh_obj("flor", bm, [mat_p, mat_m], C, smooth=True)
    z = Vector(normal).normalized()
    ob.matrix_world = Matrix.Translation(centro) @ z.to_track_quat("Z", "Y").to_matrix().to_4x4()
    bpy.context.view_layer.update()
    return ob


def ondulado_flor(m):
    rnd = random.Random(4); bm = bmesh.new()
    for camada, (off, passo, a_ini) in enumerate(((0.07, 10, 30), (0.14, 14, 37))):
        for a in range(a_ini, 331, passo):
            s = lado_ang(a); aa = a + J(rnd, 3)
            parte = Vector((0.02 * s, -math.cos(rad(aa)) * 0.5, TOP + off + 0.03))
            fase = rnd.uniform(0, math.tau)
            if 36 <= a < 54 or 306 < a <= 324:      # cortina que emoldura o rosto
                pts = [parte] + perfil(aa, 4.42 + rnd.uniform(0, 0.1), off=off, r0=0.45, flick=0.06)
            elif 54 <= a <= 80 or 280 <= a <= 306:   # mechas da frente, por cima do peito
                pr = perfil(aa, 4.32, off=off, r0=0.45)
                pts = [parte] + pr + cauda_frente(s, 3.25 + rnd.uniform(0, 0.25) + camada * 0.2, rnd, x=0.78 + J(rnd, 0.05))
            else:                                     # caimento atrás dos ombros
                pr = perfil(aa, 4.32, off=off, r0=0.45)
                pts = [parte] + pr + cauda_costas(pr[-1], 2.85 + rnd.uniform(0, 0.25) + camada * 0.25, rnd)
            pts = onda(pts, aa, 0.08, 6.0, fase, 4.4)
            mecha(bm, pts, 0.25, 0.07, cresc=0.22, dens=4)
    mp = mat_flat("cab_flor", (0.98, 0.42, 0.06), rough=0.55)
    mm = mat_flat("cab_flor_miolo", (1.0, 0.78, 0.15), rough=0.5)
    a = rad(62); n = Vector((math.sin(a), -math.cos(a), 0.25))
    fl = flor(mp, mm, Vector((0.86 * math.sin(a), -0.86 * math.cos(a), 5.1)), n)
    return fecha("cabelo_ondulado_flor", bm, [calota("on_calota", TOP - 0.5, m), nuca("on_nuca", 80, 280, 4.2, TOP - 0.2, m), fl], m)


def longo_camadas(m):
    rnd = random.Random(5); bm = bmesh.new()
    for a in range(-50, 51, 9):
        mecha(bm, perfil(a + J(rnd, 2), 4.95 + (0.1 if (a // 9) % 2 else 0) + J(rnd, 0.03), off=0.07, torcao=J(rnd, 6)), 0.25, 0.07)
    for a in (-7, 6):
        mecha(bm, perfil(a, 4.86, off=0.08, torcao=a), 0.15, 0.06)
    for camada, off in enumerate((0.07, 0.13)):
        for a in range(55, 306, 10 if camada == 0 else 14):
            s = lado_ang(a); aa = a + J(rnd, 3) + camada * 5
            if 55 <= aa <= 78 or 282 <= aa <= 305:
                pr = perfil(aa, 4.32, off=off)
                pts = pr + cauda_frente(s, 3.5 + rnd.uniform(0, 0.25) + camada * 0.25, rnd, x=0.8)
            else:
                pr = perfil(aa, 4.32, off=off)
                pts = pr + cauda_costas(pr[-1], 2.95 + rnd.uniform(0, 0.4) + camada * 0.35, rnd)
            mecha(bm, pts, 0.24, 0.07, cresc=0.2, dens=4)
    for a in range(70, 291, 20):
        mecha(bm, perfil(a + J(rnd, 5), 4.4 + rnd.uniform(0, 0.15), off=0.2, flick=0.22, lift=0.1, top_extra=0.04), 0.3, 0.08)
    for k, s in enumerate((1, -1)):
        p0 = Vector((0.02 * s, 0.05, TOP + 0.08))
        mecha(bm, [p0, p0 + Vector((0.04 * s, -0.04, 0.3)), p0 + Vector((0.1 * s, -0.25, 0.45 - 0.08 * k)), p0 + Vector((0.14 * s, -0.42, 0.32 - 0.08 * k))], 0.11, 0.05, raiz=0.8)
    return fecha("cabelo_longo_camadas", bm, [calota("lc_calota", TOP - 0.5, m), nuca("lc_nuca", 75, 285, 4.2, TOP - 0.2, m)], m)


def topete(m):
    rnd = random.Random(6); bm = bmesh.new()
    for a in range(70, 291, 12):
        tor = 18 if a < 180 else -18
        mecha(bm, perfil(a + J(rnd, 3), 4.5 + rnd.uniform(0, 0.08), off=0.05, torcao=tor, flick=0.03), 0.24, 0.05, cresc=0.15)
    for i in range(9):
        x = -0.45 + 0.9 * i / 8; jz = J(rnd, 0.04)
        pts = [(x * 0.9, -0.62, 5.0), (x, -0.86, 5.3 + jz), (x * 0.95, -0.8, 5.62 + jz), (x * 0.85, -0.42, 5.74 + jz),
               (x * 0.7, 0.1, 5.62), (x * 0.6, 0.5, 5.42), (x * 0.5, 0.72, 5.18)]
        mecha(bm, pts, 0.27, 0.13, cresc=0.2, raiz=0.9, ponta=0.5)
    for i in range(7):
        x = -0.36 + 0.72 * i / 6
        mecha(bm, [(x, -0.6, 5.12), (x, -0.72, 5.42), (x, -0.42, 5.56), (x * 0.9, 0.1, 5.46), (x * 0.8, 0.55, 5.24)], 0.27, 0.12, raiz=0.9)
    for x in (0.12, -0.05):
        mecha(bm, [(x, -0.75, 5.58), (x + 0.03, -0.97, 5.5), (x + 0.06, -1.04, 5.3)], 0.2, 0.08, raiz=0.9)
    return fecha("cabelo_topete", bm, [calota("tp_calota", TOP - 0.75, m, f=0.045), nuca("tp_nuca", 80, 280, 4.42, TOP - 0.3, m, f=0.05)], m)


def franja_lateral(m):
    rnd = random.Random(7); bm = bmesh.new()
    for a in range(70, 291, 13):
        mecha(bm, perfil(a + J(rnd, 4), 4.2 + rnd.uniform(0, 0.15), off=0.07, flick=0.17 + J(rnd, 0.05), torcao=J(rnd, 8)), 0.3, 0.08)
    for a in range(80, 281, 20):
        mecha(bm, perfil(a + 10, 4.5 + rnd.uniform(0, 0.15), off=0.15, flick=0.15, top_extra=0.03), 0.32, 0.08)
    for a in (22, 38, 54):
        mecha(bm, perfil(a, 5.06, off=0.07, torcao=25), 0.26, 0.07)
    for i in range(9):               # franja jogada de lado: passa pela testa e desce pela lateral do rosto
        y0 = -0.5 + 0.5 * i / 8; k = i / 8
        zf = 4.45 + rnd.uniform(0, 0.15) + 0.12 * k
        pts = [(0.4, y0 + 0.3, TOP + 0.1), (0.12, -0.5, TOP + 0.1), (-0.22, -0.8, 5.12 + 0.03 * k),
               (-0.56 - 0.04 * k, -0.56, 5.0 + 0.04 * k), (-0.7 - 0.03 * k, -0.3 + 0.05 * k, zf)]
        mecha(bm, pts, 0.3, 0.08, cresc=0.3, raiz=0.7)
    for a in range(120, 241, 30):
        mecha(bm, [(0.4, 0.1, TOP + 0.13)] + perfil(a, 4.85, off=0.14)[2:], 0.34, 0.08)
    return fecha("cabelo_franja_lateral", bm, [calota("fl_calota", TOP - 0.55, m), nuca("fl_nuca", 75, 285, 4.3, TOP - 0.2, m)], m)


def coque(m):
    rnd = random.Random(8); bm = bmesh.new()
    COQ = Vector((0, 0.12, TOP + 0.33))
    for a in range(55, 306, 10):     # cabelo puxado para cima, da nuca até o coque
        zl = 4.32 if 100 < a < 260 else 4.55
        pr = list(reversed(perfil(a + J(rnd, 3), zl, off=0.06, r0=0.3)))
        mecha(bm, pr + [COQ + Vector((J(rnd, 0.1), J(rnd, 0.1), -0.15))], 0.3, 0.07, raiz=0.3, ponta=0.4)
    for s in (1, -1):                # franja repartida no meio
        for k in range(5):
            a = s * (14 + 9 * k); zf = 4.94 + 0.03 * k + J(rnd, 0.02)
            mecha(bm, [(0.02 * s, -0.42, TOP + 0.09)] + perfil(a, zf, off=0.08, r0=0.4, torcao=s * 18)[1:], 0.28, 0.07, cresc=0.3)
    mecha(bm, [(0.02, -0.4, TOP + 0.1)] + perfil(-24, 4.8, off=0.1, r0=0.4, torcao=-30)[1:], 0.26, 0.07, cresc=0.3)
    for s in (1, -1):                # mechas soltas ao lado do rosto
        for k in range(3):
            a = s * (62 + 8 * k)
            mecha(bm, perfil(a, 4.18 + 0.06 * k, off=0.08, flick=0.16, lift=0.05, torcao=s * J(rnd, 8)), 0.17, 0.05, cresc=0.2)
    extras = [calota("cq_calota", TOP - 0.42, m), nuca("cq_nuca", 80, 280, 4.3, TOP - 0.2, m),
              sphere("cq_coque", tuple(COQ), 0.34, m, C, sub=3, scale=(1, 0.95, 0.78))]
    for k in range(12):              # voltas do coque
        ax = Vector((J(rnd, 1), J(rnd, 1), rnd.uniform(0.6, 1.5))).normalized()
        u = ax.orthogonal().normalized(); v = ax.cross(u)
        r = 0.36 + J(rnd, 0.03); a0 = rnd.uniform(0, math.tau); arco = rnd.uniform(2.0, 3.6)
        pts = [COQ + (u * math.cos(a0 + arco * t / 6) + v * math.sin(a0 + arco * t / 6)) * r * 1.0 for t in range(7)]
        mecha(bm, pts, 0.2, 0.08, raiz=0.6, ponta=0.5)
    for k in range(4):               # pontas soltas saindo do coque
        d = Vector((J(rnd, 1), J(rnd, 1), 0.4)).normalized()
        mecha(bm, [COQ + d * 0.25, COQ + d * 0.42 + Vector((0, 0, 0.05)), COQ + d * 0.58 + Vector((0, 0, -0.02))], 0.13, 0.05)
    return fecha("cabelo_coque", bm, extras, m)


ESTILOS = [
    ("repicado", repicado, (0.36, 0.2, 0.1)),
    ("maria_chiquinha", maria_chiquinha, (0.86, 0.72, 0.42)),
    ("espetado", espetado, (0.6, 0.62, 0.66)),
    ("ondulado_flor", ondulado_flor, (0.86, 0.6, 0.42)),
    ("longo_camadas", longo_camadas, (0.03, 0.03, 0.035)),
    ("topete", topete, (0.5, 0.13, 0.05)),
    ("franja_lateral", franja_lateral, (0.05, 0.06, 0.13)),
    ("coque", coque, (0.3, 0.2, 0.13)),
]


def construir(C):
    for nome, fn, cor in ESTILOS:
        m = mat_flat(f"cab_{nome}", cor, rough=0.55, spec=0.6)
        ob = fn(m)
        ob.name = f"cabelo_{nome}"
        print("[cabelo]", ob.name, "vértices:", len(ob.data.vertices))


construir(C)
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
