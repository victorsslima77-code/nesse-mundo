# Cabeçalho comum dos modelos do submarino (exec depois do _cab.py). Casco: cilindro ao longo de Y, eixo em z = ZC.
import random
from mathutils import Matrix
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
ZC, RI, RE = 12.0, 28.0, 29.0          # eixo do casco, raio interno, raio externo
LY = 72.0                               # anteparas das pontas em y = ±72
Z2 = 14.4                               # piso do andar de cima (ricos); o de baixo (pobres) é z = 0
TXS = os.path.join(ROOT, "biblioteca", "texturas", "submarino")
YESC = [-60 + 12 * k for k in range(11)]  # escotilhas ao longo de Y
ZESC = (7.0, 23.0)                        # altura das escotilhas (baixo, cima)
def xw(z, r=RI): return math.sqrt(max(0.0, r * r - (z - ZC) ** 2))
def arco(r, a0, a1, n=48):
    return [(r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), ZC + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def anel_prisma(name, r0, r1, a0, a1, y0, y1, mat, n=48):
    """faixa do casco (anel) entre os ângulos a0..a1 (graus, 0 = +X, 90 = topo), extrudada em Y."""
    return poly_prism(name, arco(r1, a0, a1, n) + arco(r0, a1, a0, n), y0, y1, mat, C, axis="Y")
def ang(z, r=RI): return math.degrees(math.asin(max(-1, min(1, (z - ZC) / r))))
def cil_y(name, x, z, y0, y1, r, mat, seg=24):
    o = cyl(name, 0, 0, y0, y1, r, mat=mat, c=C, seg=seg); o.data.transform(Matrix.Rotation(-math.pi / 2, 4, "X")); o.location = (x, 0, z); return o
def cil_x(name, y, z, x0, x1, r, mat, seg=24):
    o = cyl(name, 0, 0, x0, x1, r, mat=mat, c=C, seg=seg); o.data.transform(Matrix.Rotation(math.pi / 2, 4, "Y")); o.location = (0, y, z); return o
def disco_normal(name, centro, normal, r, esp, mat, seg=32, r_in=None):
    """cilindro (ou anel) curto com o eixo na direção 'normal'."""
    if r_in: o = oval(name, r, r, 0, esp, mat, r_in=(r_in, r_in), n=seg, bev=0)
    else: o = cyl(name, 0, 0, 0, esp, r, mat=mat, c=C, seg=seg)
    q = Vector((0, 0, 1)).rotation_difference(Vector(normal).normalized())
    o.data.transform(q.to_matrix().to_4x4()); o.data.transform(Matrix.Translation(Vector(centro))); return o
def volante(name, centro, normal, r, mat):
    """volante de porta estanque (aro + 4 raios), eixo na normal."""
    pe = [disco_normal(name + "_aro", centro, normal, r, 0.18, mat, 32, r - 0.16), disco_normal(name + "_cubo", centro, normal, 0.2, 0.3, mat, 16)]
    n = Vector(normal).normalized(); a = n.orthogonal().normalized(); b = n.cross(a)
    for k, v in enumerate((a, b)):
        pe.append(disco_normal(f"{name}_raio{k}", Vector(centro) - v * (r - 0.1), v, 0.07, 2 * (r - 0.1), mat, 8))
    return pe
def torno(name, prof, mat, steps=64, z=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new((r, 0, zz)) for r, zz in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=steps, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, z))
    return mesh_obj(name, bm, mat, C, smooth=True)
def cameras(nome_col, lista):
    CC = coll(nome_col)
    for nome, p, t, lente in lista:
        cd = bpy.data.cameras.new(nome); cd.lens = lente; cd.clip_end = 2000; ob = bpy.data.objects.new(nome, cd); CC.objects.link(ob)
        ob.location = p; ob.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
def luzes_revisao(pontos, energia=900, cor=(1, 0.88, 0.7), tipo="POINT"):
    LZ = coll("LUZES_REVISAO")
    for k, p in enumerate(pontos):
        ld = bpy.data.lights.new(f"luz_rev_{k}", tipo); ld.energy = energia; ld.color = cor; ld.shadow_soft_size = 1.5
        lo = bpy.data.objects.new(f"luz_rev_{k}", ld); lo.location = p; LZ.objects.link(lo)
def mat_img(name, file, rough=0.6, emit=0.0):
    m = mat_tex(name, os.path.join(TXS, file), rough=rough)
    if emit:
        b = principled(m); t = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"][0]
        m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m
def sem_mundo():
    """interior: céu do HDRI apagado (luz vem das lâmpadas)."""
    w = bpy.context.scene.world
    for n in w.node_tree.nodes:
        if n.type == "BACKGROUND": n.inputs["Strength"].default_value = 0.05
    s = bpy.data.objects.get("Sol")
    if s: s.data.energy = 0.0
# materiais comuns
M_CASCO_BAIXO = mat_foto("sb_casco_baixo", "rusty_metal_02", rough=0.75, tint=(0.62, 0.6, 0.58), normal=1.0)
M_CHAPA = mat_foto("sb_chapa", "metal_plate", rough=0.6, tint=(0.55, 0.58, 0.6), normal=1.0)
M_CHAPA_VERDE = mat_foto("sb_chapa_verde", "green_metal_rust", rough=0.7, tint=(0.8, 0.85, 0.8), normal=1.0)
M_PISO_GRADE = mat_foto("sb_piso_chapa", "metal_plate", rough=0.7, tint=(0.42, 0.42, 0.42), normal=1.0)
M_TABUA = mat_foto("sb_assoalho", "plank_flooring", rough=0.55, tint=(0.85, 0.62, 0.42), normal=0.8)
M_MADEIRA = mat_foto("sb_lambri", "dark_wooden_planks", rough=0.6, tint=(0.9, 0.7, 0.55), normal=0.8)
M_REBOCO = mat_foto("sb_reboco", "white_plaster_rough_01", rough=0.85, tint=(0.97, 0.92, 0.82), normal=0.6)
M_ACO = mat_flat("sb_aco", (0.30, 0.32, 0.34), rough=0.45, metal=0.8)
M_ACO_ESC = mat_flat("sb_aco_escuro", (0.12, 0.13, 0.14), rough=0.5, metal=0.7)
M_LATAO = mat_flat("sb_latao", (0.78, 0.58, 0.24), rough=0.32, metal=0.9)
M_CANO = [mat_flat(f"sb_cano_{k}", c, rough=0.5, metal=0.6) for k, c in enumerate(((0.55, 0.3, 0.18), (0.35, 0.42, 0.36), (0.6, 0.6, 0.62), (0.7, 0.55, 0.2)))]
M_VERMELHO = mat_flat("sb_vermelho", (0.65, 0.08, 0.06), rough=0.5)
M_SIRENE = mat_flat("sb_sirene_cupula", (0.95, 0.12, 0.08), rough=0.2, alpha=0.75, emit=(1, 0.1, 0.05), emit_str=0.3)
M_SIRENE_LAMP = mat_flat("sb_sirene_lampada_mat", (1, 0.2, 0.1), rough=0.3, emit=(1, 0.15, 0.05), emit_str=0.6)
M_LAMP_FRIA = mat_flat("sb_lampada_fria_mat", (0.9, 0.95, 1.0), rough=0.3, emit=(0.85, 0.93, 1.0), emit_str=3.0)
M_LAMP_QUENTE = mat_flat("sb_lampada_quente_mat", (1.0, 0.85, 0.6), rough=0.3, emit=(1.0, 0.78, 0.45), emit_str=3.0)
M_VIDRO = mat_flat("sb_vidro", (0.7, 0.85, 0.95), rough=0.03, alpha=0.12, spec=0.4)
M_MAR = mat_img("sb_mar_fora", "mar_escotilha.png", rough=1.0, emit=1.2)
M_AVISO = mat_img("sb_faixa_aviso", "faixa_aviso.png", rough=0.6)
M_PLACA = mat_flat("sb_placa_face_mat", (0.93, 0.88, 0.74), rough=0.8)
M_BORRACHA = mat_flat("sb_borracha", (0.06, 0.06, 0.06), rough=0.8)
def sirene(name, base, normal):
    """sirene de parede: caixa + cúpula vermelha + lâmpada (suba a emissão no alarme; gire o refletor em Z no three.js)."""
    n = Vector(normal).normalized(); b = Vector(base)
    disco_normal(name + "_base", b, n, 0.55, 0.3, M_ACO_ESC)
    sphere(name + "_lampada", tuple(b + n * 0.55), 0.22, M_SIRENE_LAMP, C, 2)
    o = sphere(name, tuple(b + n * 0.55), 0.48, M_SIRENE, C, 3, (1, 1, 1.15))
    return o
def mar_fora(name, y0, y1, r=RE + 1.5):
    """mar falso atrás das escotilhas: cilindro aberto com o mar pintado (emissivo). Só aparece pelas escotilhas."""
    bm = bmesh.new(); n = 64
    lay = bm.loops.layers.uv.new("UVMap")
    vs = [[bm.verts.new((r * math.cos(math.tau * i / n), y, ZC + r * math.sin(math.tau * i / n))) for i in range(n + 1)] for y in (y0, y1)]
    for i in range(n):
        f = bm.faces.new((vs[0][i], vs[0][i + 1], vs[1][i + 1], vs[1][i]))
        for l in f.loops:
            k = vs[0].index(l.vert) if l.vert in vs[0] else vs[1].index(l.vert); yy = 0 if l.vert in vs[0] else 1
            l[lay].uv = (yy * 4.0, 0.5 + 0.5 * math.sin(math.tau * k / n))
    bm.normal_update(); bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return mesh_obj(name, bm, M_MAR, C)
