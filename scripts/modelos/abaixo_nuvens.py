"""DEBAIXO DAS NUVENS (episódio das casas que flutuam): o chão esquecido sob o mar de nuvens, à noite. Terreno de musgo
ondulado, pedras com musgo, moitas, névoa baixa (no three.js) e o teto de nuvens em z 150. Embaixo de cada ilha, uma escada
vertical de corda e degraus de madeira desce das nuvens até o chão. A escada da Nina (`escada_nina_*`) é a principal, na
origem: degraus ao longo de X a cada 0,95 de altura, frente para -Y; o primeiro degrau (`escada_nina_degrau0`, z 0,4 a 0,8)
tem a face `degrau_nome_face` (UV 0..1, virada para -Y) para o nome riscado no three.js.
Cratera rasa da queda do carro em `vaga_carro_caido`.
Origem: eixo da escada da Nina, chão em z 0. Uso: blender -b --factory-startup --python scripts/modelos/abaixo_nuvens.py"""
import os
NOME, NOME_COLECAO = "abaixo_nuvens", "CENARIO_ABAIXO_NUVENS"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_ceu.py"), encoding="utf-8").read())
CAMS = coll("CAM_ABAIXO_NUVENS")
rnd = random.Random(21)
M_MUSGO = mat_paleta("an_musgo", "forest_floor", (0.04, 0.09, 0.03), (0.26, 0.42, 0.13), rough=0.95, normal=0.9)
M_PEDRA = mat_paleta("an_pedra", "stone_wall", (0.14, 0.15, 0.17), (0.5, 0.51, 0.54), rough=0.85, normal=1.2)
M_PILAR = M_ILHA_ROCHA
M_MOITA = mat_flat("an_moita", (0.03, 0.12, 0.025), rough=0.9)
M_NUVEM_BAIXO = mat_flat("an_nuvem_teto", (0.55, 0.58, 0.66), rough=1.0)
M_TERRA = mat_paleta("an_terra", "forest_floor", (0.06, 0.05, 0.035), (0.3, 0.24, 0.16), rough=0.95, normal=1.0)


def altura(x, y):
    d = math.hypot(x, y)
    h = 3.5 * _nz.fractal(Vector((x * 0.012, y * 0.012, 0.3)), 0.5, 2.0, 4) + 1.2 * _nz.noise(Vector((x * 0.05, y * 0.05, 1.7)))
    return h * min(1.0, max(0.0, (d - 22) / 40))   # plano perto da escada da Nina


# ---------- terreno ----------
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=90, y_segments=90, size=300)
for v in bm.verts:
    v.co.z = altura(v.co.x, v.co.y)
t = mesh_obj("an_terreno", bm, M_MUSGO, C, smooth=True); uv_caixa(t, 9)

# ---------- escadas de corda e madeira penduradas das ilhas ----------
# a da Nina na origem (degraus ao longo de X, frente para -Y); o primeiro degrau é uma tábua maior com o nome riscado
escada_corda("escada_nina", 0, 0, 0.0, 165, rz=0.0, seed=1, balanco=0.4)
for s_ in (-1, 1):   # estacas cravadas no chão segurando as cordas
    cyl(f"escada_nina_estaca_{s_}", s_ * 1.8, -0.6, -0.5, 1.4, 0.22, 0.16, M_DEGRAU_MAD, C, seg=8)
d0 = bloco("escada_nina_degrau0", (-2.4, -0.32, 0.38), (2.4, 0.32, 0.82), M_DEGRAU_MAD, 0.05); uv_caixa(d0, 2)
f = bpy.data.meshes.new("degrau_nome_face")
f.from_pydata([(-2.0, -0.335, 0.42), (2.0, -0.335, 0.42), (2.0, -0.335, 0.78), (-2.0, -0.335, 0.78)], [], [(0, 1, 2, 3)])
fo = bpy.data.objects.new("degrau_nome_face", f); C.objects.link(fo); f.materials.append(M_DEGRAU_MAD)
uv_caixa01(fo, "xz")
for i, (x, y) in enumerate([(-95, 60), (110, 40), (-60, -120), (150, 160), (-170, 170), (60, 200), (-30, 130)]):
    escada_corda(f"escada_{i}", x, y, altura(x, y), 165, rz=rnd.uniform(-0.6, 0.6), seed=i + 5, balanco=rnd.uniform(0.3, 1.0))

# ---------- pedras, moitas e cratera ----------
for i in range(55):
    a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(18, 280)
    x, y = d * math.cos(a), d * math.sin(a)
    if math.hypot(x - 16, y + 12) < 14: continue
    r = rnd.uniform(0.8, 4.5) * (1 if d > 30 else 0.6)
    o = bola(f"an_pedra_{i}", (x, y, altura(x, y) + r * 0.2), r, [M_MUSGO, M_PEDRA], C, escala=(1.2, 1, 0.7), sub=3, amp=0.25, seed=i * 0.7, achatar_base=-0.3)
    o.data.shade_flat(); mat_por_normal(o, 0.55, 0, 1); uv_caixa(o, 4)
for i in range(140):
    a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(12, 260)
    x, y = d * math.cos(a), d * math.sin(a)
    if math.hypot(x - 16, y + 12) < 12: continue
    sphere(f"an_moita_{i}", (x, y, altura(x, y) + 0.4), rnd.uniform(0.7, 2.2), M_MOITA, C, sub=2, scale=(1.2, 1, 0.65))
cr = bpy.data.meshes.new("an_cratera")
bmc = bmesh.new()
bmesh.ops.create_circle(bmc, cap_ends=True, segments=24, radius=7)
for v in bmc.verts:
    d = math.hypot(v.co.x, v.co.y)
    v.co.z = 0.55 if d > 6 else -0.4
bmc.to_mesh(cr); bmc.free()
cro = bpy.data.objects.new("an_cratera", cr); cro.location = (16, -12, 0.05); C.objects.link(cro); cr.materials.append(M_TERRA); uv_caixa(cro, 3)
for i in range(12):   # torrões jogados em volta
    a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(7, 10)
    o = bola(f"an_torrao_{i}", (16 + d * math.cos(a), -12 + d * math.sin(a), 0.3), rnd.uniform(0.3, 0.7), M_TERRA, C, sub=2, amp=0.3, seed=i)
    uv_caixa(o, 2)
empty("vaga_carro_caido", (16, -12, 0.6), math.radians(-28))
empty("slot_leo_acorda", (10, -14, 0.1), math.radians(70))

# ---------- teto de nuvens ----------
plane("an_teto_nuvens", (-400, -400), (400, 400), 158, M_NUVEM_BAIXO, C)
for i in range(120):
    x, y = rnd.uniform(-330, 330), rnd.uniform(-330, 330)
    sphere(f"an_nuvem_{i}", (x, y, rnd.uniform(142, 156)), rnd.uniform(14, 28), M_NUVEM_BAIXO, C, sub=2, scale=(1.5, 1.2, 0.4))

camera("cam_an_chao", (14, -40, 3), (0, 20, 60), 60, CAMS)
camera("cam_an_degrau", (0.6, -5.5, 1.4), (0, 0, 0.6), 50, CAMS)
camera("cam_an_aereo", (-90, -150, 70), (0, 40, 60), 50, CAMS)
fim("Cenarios", "Debaixo das nuvens (noite): chão de musgo ondulado, pedras com musgo, moitas, cratera da queda do carro e escadas verticais de corda e madeira que descem do teto de nuvens; a escada da Nina na origem, com o primeiro degrau para o nome riscado. 600 x 600, teto em z 150.",
    ("ceu", "nuvens", "escada de corda", "musgo", "noite", "cenario"))
