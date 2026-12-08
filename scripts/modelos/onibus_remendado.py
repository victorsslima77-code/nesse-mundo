"""ÔNIBUS REMENDADO do Seu Bento: variação do `onibus` escolar da biblioteca (escola.blend), envelhecido e blindado:
amarelo desbotado com manchas, chapas de aço soldadas nas laterais (`obr_chapa_*`), grade no para-brisa e nas janelas da frente,
para-choque aríete em V (`obr_ariete`), bagageiro no teto com estepe e galões, barra de 4 faróis extras no teto (`obr_farol_extra`,
emissivo ~3 aceso), escapamento vertical. Mesmo tamanho do original (34 × 9 × ~11,5 com o bagageiro).
Frente para −Y (convenção da biblioteca), rodas em z = 0. Carroceria OCA (casca, vidros `obr_vidro_*` transparentes, 2 fileiras de bancos,
banco do motorista em (2,4, −9) com volante): dá para filmar e pôr personagens dentro (assento z 3,5; piso z 2,0).
Uso: blender -b --factory-startup --python scripts/modelos/onibus_remendado.py"""
# variação: este arquivo gera o ônibus EM CONSTRUÇÃO (sem rodas, apoiado em cavaletes); `onibus_fuga.py` reaproveita o script
# com VARIANTE = "fuga" e gera o mesmo ônibus pronto, com as 4 rodas, para as cenas da fuga.
VARIANTE = globals().get("VARIANTE", "construcao")
NOME, NOME_COLECAO = ("onibus_fuga", "PROP_ONIBUS_FUGA") if VARIANTE == "fuga" else ("onibus_remendado", "PROP_ONIBUS_REMENDADO")
import os, random
from mathutils import Matrix
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
ESCOLA = os.path.join(ROOT, "biblioteca", "escola.blend")
with bpy.data.libraries.load(ESCOLA, link=False) as (df, dt):
    dt.collections = ["onibus"]
src = dt.collections[0]
# liga a coleção à cena e avalia: só assim a matrix_world de todos (inclusive filhos e peças posicionadas por .location) fica certa
bpy.context.scene.collection.children.link(src); bpy.context.view_layer.update()
MW = {o.name: o.matrix_world.copy() for o in src.all_objects}
R = Matrix.Rotation(-math.pi / 2, 4, "Z")      # frente +X -> -Y
M_AMAR = mat_flat("obr_amarelo", (0.86, 0.56, 0.06), rough=0.55, coat=0.1, noise=0.14, noise_scale=0.35)
for o in list(src.all_objects):
    n = o.copy()
    if o.data: n.data = o.data.copy()
    C.objects.link(n); n.parent = None
    n.matrix_world = R @ MW[o.name]
    n.name = "obr_" + o.name
    if n.type in ("MESH", "FONT") and n.data.materials:
        for i, m in enumerate(n.data.materials):
            if m and m.name.startswith("onibus_amarelo"):
                n.data.materials[i] = M_AMAR
for o in list(src.objects):
    bpy.data.objects.remove(o, do_unlink=True)
bpy.context.scene.collection.children.unlink(src) if src.name in bpy.context.scene.collection.children else None
bpy.data.collections.remove(src)
# ---- carroceria OCA (para câmeras e personagens dentro): remove os blocos maciços e monta casca, vidros e bancos ----
for nm in ("obr_carroceria", "obr_janelas", "obr_parabrisa", "obr_porta_vid"):
    for o in [o for o in C.objects if o.name.startswith(nm)]:
        bpy.data.objects.remove(o, do_unlink=True)
for o in [o for o in C.objects if o.name.startswith(("obr_colunas", "obr_frisos"))]:
    bpy.data.objects.remove(o, do_unlink=True)
# frisos pretos só por fora das laterais (no original eram caixas de lado a lado e cortavam o interior)
M_FRISO = bpy.data.materials.get("borracha") or mat_flat("borracha", (0.02, 0.02, 0.02), rough=0.8)
for sx in (-1, 1):
    for z in (3.0, 4.6, 5.65):
        x0, x1 = sorted((sx * 4.5, sx * 4.62))
        bloco(f"obr_friso_{sx}_{z}", (x0, -17.0, z), (x1, 16.7, z + 0.28), M_FRISO, 0.0)
M_VIDRO = mat_flat("obr_vidro", (0.55, 0.68, 0.72), rough=0.05, alpha=0.22, spec=0.8)
M_INT = mat_flat("obr_interior", (0.78, 0.76, 0.70), rough=0.8)
M_PISO_BUS = mat_flat("obr_piso", (0.22, 0.23, 0.25), rough=0.85)
M_BANCO = mat_flat("obr_banco", (0.16, 0.30, 0.55), rough=0.7)
M_PRETO_B = mat_flat("obr_preto", (0.05, 0.05, 0.05), rough=0.6)
Y0, Y1, XW = -12.0, 17.0, 4.5
casca = [bloco("obr_casca_piso", (-XW, Y0, 1.4), (XW, Y1, 2.0), M_PISO_BUS, 0.05),
         bloco("obr_casca_teto", (-XW, Y0, 9.6), (XW, Y1, 10.2), M_AMAR, 0.5),
         bloco("obr_casca_tras", (-XW, Y1 - 0.35, 1.4), (XW, Y1, 10.0), M_AMAR, 0.3),
         bloco("obr_casca_frente_baixo", (-XW, Y0, 1.4), (XW, Y0 + 0.3, 5.8), M_AMAR, 0.2),
         bloco("obr_casca_frente_cima", (-XW, Y0, 9.3), (XW, Y0 + 0.3, 9.7), M_AMAR, 0.1)]
for sx in (-1, 1):
    x0, x1 = sorted((sx * XW, sx * (XW - 0.3)))
    casca += [bloco(f"obr_casca_lado_baixo_{sx}", (x0, Y0, 1.4), (x1, Y1, 6.0), M_AMAR, 0.2),
              bloco(f"obr_casca_lado_cima_{sx}", (x0, Y0, 9.0), (x1, Y1, 9.7), M_AMAR, 0.1)]
    y = Y0 + 1.2
    while y < Y1 - 0.5:   # colunas entre as janelas, só nas laterais
        casca.append(bloco(f"obr_coluna_{sx}_{y:.1f}", (min(x0, x1) - 0.08, y - 0.25, 6.0), (max(x0, x1) + 0.08, y + 0.25, 9.0), M_AMAR, 0.03))
        y += 3.05
    bloco(f"obr_vidro_lado_{sx}", (sx * (XW - 0.12) - 0.03, Y0 + 0.3, 6.0), (sx * (XW - 0.12) + 0.03, Y1 - 0.4, 9.0), M_VIDRO, 0)
bloco("obr_vidro_frente", (-XW + 0.4, Y0 + 0.08, 5.8), (XW - 0.4, Y0 + 0.14, 9.3), M_VIDRO, 0)
bloco("obr_vidro_tras", (-XW + 0.6, Y1 - 0.42, 6.2), (XW - 0.6, Y1 - 0.38, 8.8), M_VIDRO, 0)
for o in casca: pass
# revestimento claro por dentro das laterais e do teto
bloco("obr_int_teto", (-XW + 0.3, Y0 + 0.3, 9.45), (XW - 0.3, Y1 - 0.35, 9.6), M_INT, 0)
# bancos (2 fileiras) e banco do motorista com volante (motorista em x +2,4, y −9; porta do lado x −)
for k in range(8):
    y = -6.5 + k * 2.9
    for sx in (-1, 1):
        xa, xb = sorted((sx * 0.9, sx * 4.1))
        bloco(f"obr_banco_{sx}_{k}", (xa, y - 0.8, 3.0), (xb, y + 0.8, 3.5), M_BANCO, 0.12)
        bloco(f"obr_encosto_{sx}_{k}", (xa, y + 0.6, 3.5), (xb, y + 1.0, 6.0), M_BANCO, 0.12)
        bloco(f"obr_banco_pe_{sx}_{k}", ((xa + xb) / 2 - 0.15, y - 0.15, 2.0), ((xa + xb) / 2 + 0.15, y + 0.15, 3.0), M_PRETO_B, 0.02)
bloco("obr_banco_motorista", (1.3, -9.8, 3.0), (3.5, -8.2, 3.5), M_BANCO, 0.12)
bloco("obr_encosto_motorista", (1.3, -8.4, 3.5), (3.5, -8.0, 6.2), M_BANCO, 0.12)
bloco("obr_painel", (-XW + 0.3, -11.9, 4.3), (XW - 0.3, -10.9, 5.6), M_PRETO_B, 0.1)
v = oval("obr_volante", 0.75, 0.75, -0.06, 0.06, M_PRETO_B, r_in=(0.6, 0.6), n=32, bev=0)
rodar(v, rx=math.radians(55), loc=(2.4, -10.6, 5.6))
rnd = random.Random(5)
M_CHAPA = [mat_flat(f"obr_chapa_{k}", c, rough=0.5, metal=0.6, noise=0.2, noise_scale=0.6) for k, c in
           enumerate(((0.42, 0.43, 0.44), (0.48, 0.36, 0.26), (0.36, 0.38, 0.36)))]
M_ACO = mat_flat("obr_aco", (0.25, 0.26, 0.28), rough=0.35, metal=0.9)
M_REB = mat_flat("obr_rebite", (0.6, 0.6, 0.62), rough=0.3, metal=0.9)
M_PNEU = mat_flat("obr_pneu", (0.04, 0.04, 0.04), rough=0.85)
M_GALAO = mat_flat("obr_galao", (0.7, 0.12, 0.08), rough=0.5)
M_FAROL = mat_flat("obr_farol_luz", (1, 0.97, 0.85), rough=0.1, emit=(1, 0.95, 0.8), emit_str=0.6)
# chapas soldadas nas laterais (x = ±4,5), na faixa baixa e entre as janelas
for sx in (-1, 1):
    for k, (y0, y1, z0, z1) in enumerate(((-8, -1, 1.6, 4.4), (2, 10, 1.9, 5.2), (11, 16, 1.5, 3.8), (-10.5, -6, 6.1, 8.9), (5, 8.2, 6.1, 8.9))):
        x0 = sx * 4.5; x1 = x0 + sx * 0.12
        p = bloco(f"obr_chapa_{sx}_{k}", (min(x0, x1), y0, z0), (max(x0, x1), y1, z1), M_CHAPA[(k + (sx > 0)) % 3], 0.03)
        p.rotation_euler = (rnd.uniform(-0.03, 0.03), 0, 0)
        for yy in (y0 + 0.4, y1 - 0.4):
            for zz in (z0 + 0.35, z1 - 0.35):
                rodar(cyl(f"obr_reb_{sx}_{k}_{yy}_{zz}", 0, 0, -0.06, 0.06, 0.12, mat=M_REB, c=C, seg=8), ry=math.pi / 2, loc=(x1 + sx * 0.04, yy, zz))
# grade no para-brisa (y ≈ −12) e nas duas primeiras janelas
gr = []
for k in range(7):
    x = -3.6 + k * 1.2
    gr.append(box(f"obr_grade_v{k}", (x - 0.08, -12.6, 5.7), (x + 0.08, -12.4, 9.4), M_ACO, C))
for z in (6.6, 8.4):
    gr.append(box(f"obr_grade_h{z}", (-3.9, -12.65, z - 0.1), (3.9, -12.35, z + 0.1), M_ACO, C))
for sx in (-1, 1):
    for k in range(5):
        y = -11.0 + k * 1.1
        gr.append(box(f"obr_gj_{sx}_{k}", (sx * 4.6 - 0.08, y - 0.08, 6.0), (sx * 4.6 + 0.08, y + 0.08, 9.0), M_ACO, C))
join(gr, "obr_grades")
# para-choque aríete em V na frente (y ≈ −17)
ar = [poly_prism("obr_ariete", [(-5.0, -17.4), (0, -20.2), (5.0, -17.4), (5.0, -16.8), (0, -19.4), (-5.0, -16.8)], 0.7, 3.4, M_ACO, C)]
for k in range(5):
    x = -4 + k * 2
    ar.append(box(f"obr_ariete_b{k}", (x - 0.15, -19.6 + abs(x) * 0.55, 0.8), (x + 0.15, -17.0, 3.3), M_ACO, C))
join(ar, "obr_ariete")
# bagageiro no teto (z 10,2): grade + estepe + galões
bg = [box("obr_bag_base", (-4.0, -6, 10.2), (4.0, 12, 10.45), M_ACO, C)]
for sx in (-1, 1):
    bg.append(box(f"obr_bag_l{sx}", (sx * 4.0 - 0.15, -6, 10.4), (sx * 4.0 + 0.15, 12, 11.3), M_ACO, C))
for y in range(-6, 13, 3):
    bg.append(box(f"obr_bag_p{y}", (-4.0, y - 0.1, 10.4), (4.0, y + 0.1, 10.6), M_ACO, C))
join(bg, "obr_bagageiro")
cyl("obr_estepe", 0, 0, -0.6, 0.6, 1.6, mat=M_PNEU, c=C, seg=24).location = (0, 0, 0)
rodar(C.objects["obr_estepe"], loc=(-1.5, 7.5, 11.1))
for k, y in enumerate((-4, -2, 0)):
    bloco(f"obr_galao_{k}", (1.0, y, 10.45), (2.6, y + 1.4, 12.2), M_GALAO, 0.12)
# barra de faróis extras na frente do teto
box("obr_barra_farois", (-4.2, -11.6, 10.3), (4.2, -11.2, 10.6), M_ACO, C)
for k in range(4):
    x = -3.0 + k * 2.0
    cyl(f"obr_farol_caixa_{k}", 0, 0, -0.35, 0.35, 0.55, mat=M_ACO, c=C, seg=16)
    rodar(C.objects[f"obr_farol_caixa_{k}"], rx=math.pi / 2, loc=(x, -11.6, 11.15))
    cyl(f"obr_farol_extra_{k}", 0, 0, -0.05, 0.05, 0.45, mat=M_FAROL, c=C, seg=16)
    rodar(C.objects[f"obr_farol_extra_{k}"], rx=math.pi / 2, loc=(x, -12.0, 11.15))
# escapamento vertical atrás à direita
cyl("obr_escape", -4.3, 15.5, 2.0, 12.4, 0.25, mat=M_ACO, c=C, seg=12)
if VARIANTE != "fuga":
    # em construção: tira rodas e calotas e apoia os eixos em cavaletes de aço
    for o in [o for o in C.objects if o.name.startswith(("obr_roda", "obr_calota"))]:
        bpy.data.objects.remove(o, do_unlink=True)
    for k, (sx, yy) in enumerate(((-1, -8.5), (1, -8.5), (-1, 10.5), (1, 10.5))):
        cv = [box(f"obr_cav_{k}_b", (sx * 3.6 - 0.9, yy - 0.9, 0), (sx * 3.6 + 0.9, yy + 0.9, 0.2), M_ACO, C),
              box(f"obr_cav_{k}_c", (sx * 3.6 - 0.25, yy - 0.25, 0.2), (sx * 3.6 + 0.25, yy + 0.25, 1.45), M_ACO, C),
              box(f"obr_cav_{k}_t", (sx * 3.6 - 0.6, yy - 0.4, 1.45), (sx * 3.6 + 0.6, yy + 0.4, 1.6), M_ACO, C)]
        join(cv, f"obr_cavalete_{k}")
    fim("Props/Veiculos", "Ônibus escolar velho e remendado do Seu Bento EM CONSTRUÇÃO (variação do onibus da escola): sem rodas, sobre cavaletes; chapas soldadas, grades, aríete em V, bagageiro, faróis extras. Frente -Y.", ("onibus", "veiculo", "remendado", "bento", "construcao"))
else:
    fim("Props/Veiculos", "Ônibus do Seu Bento PRONTO PARA A FUGA (variação do onibus_remendado): as 4 rodas no chão (z 0), chapas soldadas, grades, aríete em V, bagageiro com estepe e galões, faróis extras. Frente -Y.", ("onibus", "veiculo", "fuga", "bento"))
