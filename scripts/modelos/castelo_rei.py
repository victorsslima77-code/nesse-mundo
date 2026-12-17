"""CASTELO DO REI: castelo de pedra (castle_wall_slates + castle_brick_01) sobre um morro rochoso nevado.
Muralha quadrada 84 x 70 com ameias e passarela, 4 torres redondas com telhado cônico de ardósia nevado,
torre de menagem central (30 x 26, 52 de altura) com sacada e janelas acesas, portão em arco com porta de
madeira e grade levadiça ('portao_grade', sobe no eixo Z), estandartes verdes do rei, pingentes e neve nas ameias.
Origem no centro do pátio, no topo do morro (z = 0); o morro desce até z ≈ -26. Frente (portão) para -Y.
Uso: python3.11 scripts/modelos/castelo_rei.py"""
import bpy, bmesh, os, sys, math, random, argparse
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = D if os.path.basename(D) == "scripts" else os.path.dirname(D)
LIB = os.path.join(SCRIPTS, "lib.py")
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "mat_textura.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())

NOME = "castelo_rei"
NOME_COLECAO = "CENARIO_CASTELO_REI"
CATALOGO = "Cenarios"
DESCRICAO = "Castelo de pedra nevado sobre morro: muralha com ameias, 4 torres cônicas, torre de menagem com sacada, portão com grade levadiça, estandartes verdes."
TAGS = ("cenario", "castelo", "rei", "neve", "medieval", "inverno")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--saida")
SAIDA = ap.parse_args(argv).saida or os.path.join(ROOT, "biblioteca", NOME + ".blend")
bpy.ops.wm.read_factory_settings(use_empty=True)
C = coll(NOME_COLECAO)
rnd = random.Random(3)

M_PEDRA = mat_foto("cr_pedra", "castle_wall_slates", rough=0.85, tint=(0.82, 0.84, 0.9))
M_TIJOLO = mat_foto("cr_pedra_lisa", "castle_brick_01", rough=0.85, tint=(0.8, 0.8, 0.85))
M_ARDOSIA = mat_foto("cr_ardosia", "roof_slates_02", rough=0.7, tint=(0.55, 0.62, 0.7))
M_NEVE = mat_foto("cr_neve", "snow_02", rough=0.75, tint=(0.95, 0.97, 1.0), normal=0.8)
M_MADEIRA = mat_foto("cr_madeira", "dark_wooden_planks", rough=0.75, tint=(0.7, 0.55, 0.42))
M_ROCHA = mat_foto("cr_rocha", "rocha_cinza", rough=0.85, tint=(0.8, 0.82, 0.88), normal=1.2)
M_FERRO = mat_flat("cr_ferro", (0.06, 0.06, 0.07), rough=0.45, metal=0.8)
M_VIDRO = mat_flat("vidro_janela", (0.9, 0.62, 0.3), rough=0.35, emit=(1.0, 0.62, 0.28), emit_str=1.2)
M_ESTANDARTE = mat_flat("cr_estandarte", (0.03, 0.3, 0.12), rough=0.7)
M_OURO = mat_flat("cr_ouro", (0.85, 0.62, 0.18), rough=0.35, metal=0.85)
M_GELO = mat_flat("cr_gelo", (0.75, 0.88, 0.98), rough=0.08, alpha=0.75)

HX, HY, HM = 42.0, 35.0, 22.0   # muralha (meia largura, meia profundidade, altura)


def cx(name, mn, mx, mat, bev=0.08, uv=6.0):
    o = box(name, mn, mx, mat, C, bev=bev, seg=2)
    uv_caixa(o, uv)
    return o


def ameias(name, x0, y0, x1, y1, z, esp=2.4):
    L = math.hypot(x1 - x0, y1 - y0); n = int(L / 4.2)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    for k in range(n):
        if k % 2:
            continue
        cxp = x0 + ux * (k + 0.5) * L / n; cyp = y0 + uy * (k + 0.5) * L / n
        w = L / n / 2
        o = cx(f"{name}{k}", (-w, -esp / 2, 0), (w, esp / 2, 3.6), M_PEDRA, uv=6)
        tn = tampa_neve(f"{name}{k}_neve", (-w, -esp / 2, 3.6), (w, esp / 2, 0), 0.6, M_NEVE, C, sobra=0.15)
        uv_caixa(tn, 8)
        for ob in (o, tn):
            ob.location = (cxp, cyp, z); ob.rotation_euler = (0, 0, math.atan2(uy, ux))


def muro(name, x0, y0, x1, y1):
    L = math.hypot(x1 - x0, y1 - y0)
    o = cx(name, (-L / 2, -2.4, -2), (L / 2, 2.4, HM), M_PEDRA, uv=7)
    o.location = ((x0 + x1) / 2, (y0 + y1) / 2, 0); o.rotation_euler = (0, 0, math.atan2(y1 - y0, x1 - x0))
    n = tampa_neve(name + "_neve", (-L / 2, -2.4, HM), (L / 2, 2.4, 0), 0.5, M_NEVE, C, sobra=0.1)
    uv_caixa(n, 8)
    n.location = o.location; n.rotation_euler = o.rotation_euler
    ameias(name + "_ameia", x0, y0, x1, y1, HM + 0.5)


def torre(name, x, y, r, h, telhado=True):
    o = cyl(name, x, y, -3, h, r, r, M_PEDRA, C, seg=32); uv_caixa(o, 7)
    cyl(name + "_cinta", x, y, h - 1.2, h + 0.8, r + 0.9, r + 0.9, M_TIJOLO, C, seg=32)
    uv_caixa(bpy.data.objects[name + "_cinta"], 5)
    for k in range(12):                 # ameias em anel
        if k % 2: continue
        a = math.tau * k / 12
        b = cx(f"{name}_am{k}", (-1.6, -1.1, 0), (1.6, 1.1, 3.0), M_PEDRA, uv=6)
        b.location = (x + (r + 0.3) * math.cos(a), y + (r + 0.3) * math.sin(a), h + 0.8); b.rotation_euler = (0, 0, a + math.pi / 2)
    if telhado:
        t = cyl(name + "_telhado", x, y, h + 1.5, h + 1.5 + r * 2.6, r + 1.6, 0.25, M_ARDOSIA, C, seg=32); uv_caixa(t, 6)
        nv = cyl(name + "_telhado_neve", x, y, h + 2.2 + r * 0.5, h + 1.5 + r * 2.62, (r + 1.6) * 0.82, 0.2, M_NEVE, C, seg=32)
        nv.scale = (1.02, 1.02, 1.0); uv_caixa(nv, 8)
        cyl(name + "_mastro", x, y, h + 1.5 + r * 2.6, h + 8 + r * 2.6, 0.18, 0.18, M_FERRO, C, seg=8)
        f = cx(name + "_bandeira", (0, -0.08, 0), (5.5, 0.08, 3.2), M_ESTANDARTE, bev=0.0)
        f.location = (x + 0.15, y, h + 4.6 + r * 2.6)
    # janelas estreitas
    for k in range(3):
        a = math.radians(-90 + (k - 1) * 40)
        j = cx(f"{name}_jan{k}", (-0.6, -0.4, 0), (0.6, 0.4, 3.2), M_VIDRO, bev=0.0)
        j.location = (x + r * math.cos(a), y + r * math.sin(a), h * 0.55 + k * 0.0); j.rotation_euler = (0, 0, a + math.pi / 2)


def construir():
    # morro rochoso com neve por baixo do castelo
    for k in range(22):
        a = rnd.uniform(0, math.tau); rr = rnd.uniform(0, 48)
        x, y = rr * math.cos(a) * 1.1, rr * math.sin(a)
        R = rnd.uniform(16, 30)
        ob = bola(f"morro_{k}", (x, y, -6 - rr * 0.35), R, [M_NEVE, M_ROCHA], C, escala=(1.2, 1.1, 0.75), sub=4, amp=0.22, seed=k)
        mat_por_normal(ob, 0.55); uv_caixa(ob, 24)
    plat = cx("patio_neve", (-HX, -HY, -1.0), (HX, HY, 0.0), M_NEVE, bev=0.3, uv=12)
    # muralha
    muro("muro_frente_e", -HX, -HY, -9, -HY); muro("muro_frente_d", 9, -HY, HX, -HY)
    muro("muro_fundo", -HX, HY, HX, HY); muro("muro_esq", -HX, -HY, -HX, HY); muro("muro_dir", HX, -HY, HX, HY)
    # portão: torres do portão + arco + porta + grade
    for s in (-1, 1):
        torre(f"torre_portao_{'e' if s > 0 else 'd'}", s * 12.5, -HY - 1, 6.0, HM + 8, telhado=False)
    arco = cx("portao_verga", (-9, -HY - 2.6, 14), (9, -HY + 2.6, HM + 6), M_PEDRA, uv=7)
    cx("portao_porta_e", (-6.5, -HY + 1.2, 0), (0, -HY + 1.8, 14), M_MADEIRA, uv=5)
    cx("portao_porta_d", (0, -HY + 1.2, 0), (6.5, -HY + 1.8, 14), M_MADEIRA, uv=5)
    grade = []
    for k in range(9):
        grade.append(cx(f"grade_v{k}", (-6.4 + k * 1.6 - 0.18, -HY - 1.0, 0), (-6.4 + k * 1.6 + 0.18, -HY - 0.6, 14), M_FERRO, bev=0.0))
    for k in range(6):
        grade.append(cx(f"grade_h{k}", (-6.6, -HY - 1.05, 1 + k * 2.4), (6.6, -HY - 0.55, 1.3 + k * 2.4), M_FERRO, bev=0.0))
    join(grade, "portao_grade")
    ameias("portao_ameia", -9, -HY, 9, -HY, HM + 6.5)
    # 4 torres de canto
    for (x, y) in ((-HX, -HY), (HX, -HY), (-HX, HY), (HX, HY)):
        torre(f"torre_{'n' if y > 0 else 's'}{'l' if x > 0 else 'o'}", x, y, 8.5, HM + 16)
    # torre de menagem
    km = cx("menagem", (-15, -6, 0), (15, 20, 52), M_PEDRA, uv=8)
    cx("menagem_cinta", (-16, -7, 50), (16, 21, 52.8), M_TIJOLO, uv=5)
    tel = telhado_duas_aguas("menagem_telhado", -15, 15, -6, 20, 52.8, 14, 1.5, M_ARDOSIA, C, esp=0.6); uv_caixa(tel, 6)
    nv = telhado_duas_aguas("menagem_telhado_neve", -14.9, 14.9, -5.8, 19.8, 53.4, 14, 1.4, M_NEVE, C, esp=1.0); uv_caixa(nv, 8)
    for xs in (-15, 15):
        emp = poly_prism("menagem_empena", [(-6, 52.8), (20, 52.8), (7, 66.8)], xs - 0.3, xs + 0.3, M_PEDRA, C, axis="X"); uv_caixa(emp, 8)
    pingentes("menagem_ping", -16, 16, -7.4, 51.2, M_GELO, C, n=34, comp=(0.6, 2.4), raio=0.2, seed=8)
    # janelas da menagem (frente), arco simples
    for k, (xx, zz) in enumerate([(-9, 18), (0, 18), (9, 18), (-9, 32), (9, 32), (-9, 43), (0, 43), (9, 43)]):
        cx(f"menagem_jan{k}", (xx - 1.4, -6.5, zz), (xx + 1.4, -5.8, zz + 4.6), M_VIDRO, bev=0.0)
        cx(f"menagem_jan{k}_moldura", (xx - 2.0, -6.9, zz - 0.6), (xx + 2.0, -6.2, zz), M_TIJOLO, uv=4)
        tampa_neve(f"menagem_jan{k}_neve", (xx - 2.0, -6.9, zz), (xx + 2.0, -6.2, 0), 0.4, M_NEVE, C, sobra=0.1)
    # sacada do rei (onde ele aparece) + porta da sacada + estandartes
    cx("sacada_piso", (-6, -12, 28), (6, -6, 29.2), M_TIJOLO, uv=4)
    tampa_neve("sacada_neve", (-6, -12, 29.2), (6, -6, 0), 0.4, M_NEVE, C, sobra=0.05)
    for k in range(7):
        cyl(f"sacada_balaustre{k}", -5.4 + k * 1.8, -11.5, 29.2, 31.6, 0.32, 0.32, M_TIJOLO, C, seg=10)
    cx("sacada_parapeito", (-6.2, -12.2, 31.6), (6.2, -10.8, 32.4), M_TIJOLO, uv=4)
    tampa_neve("sacada_parapeito_neve", (-6.2, -12.2, 32.4), (6.2, -10.8, 0), 0.45, M_NEVE, C, sobra=0.05)
    cx("sacada_porta", (-2.6, -6.4, 29.2), (2.6, -5.8, 37.5), M_MADEIRA, uv=4)
    for s in (-1, 1):
        e = cx(f"estandarte_{s}", (-2.4, -0.1, 0), (2.4, 0.1, 14), M_ESTANDARTE, bev=0.0)
        e.location = (s * 10.5, -6.2, 26)
        cx(f"estandarte_{s}_vara", (-2.8, -0.35, 13.8), (2.8, 0.15, 14.3), M_OURO, bev=0.0).location = (s * 10.5, -6.2, 26)
        cx(f"estandarte_{s}_coroa", (-1.0, -0.2, 0), (1.0, -0.12, 1.6), M_OURO, bev=0.0).location = (s * 10.5, -6.2, 34)
    # caminho de pedra com neve descendo do portão
    for k in range(10):
        st = cx(f"rampa_{k}", (-7, -4, -1), (7, 0, 0.0), M_TIJOLO, uv=5)
        st.location = (0, -HY - 4 - k * 4, -k * 2.4)
        tampa_neve(f"rampa_{k}_neve", (-7.2, -4, 0), (-4.5, 0, 0), 0.5, M_NEVE, C, sobra=0.0).location = (0, -HY - 4 - k * 4, -k * 2.4)


construir()
mark_asset(C, CATALOGO, DESCRICAO, TAGS)
save_library(SAIDA)
exportar_glb(C, os.path.join(ROOT, "biblioteca", "gltf", NOME + ".glb"))
print("[modelo] salvo", SAIDA, "objetos:", len(C.all_objects))
