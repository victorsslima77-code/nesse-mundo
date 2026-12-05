"""VAGÃO FAZENDA por dentro (episódio do trem): a mesma casca dos vagões (56 × 11,2, janelas com o céu falso, teto
abobadado; piso em z = 0). Corredor de tábuas no meio; canteiros de madeira com terra dos dois lados (y −16 a 12) com
alface, cenoura, milho e tomate em estacas; luzes de cultivo rosadas no teto sobre cada canteiro; regador e mangueira.
Ponta de trás (+Y): curral com cerca de madeira e porteira, chão de feno, fardos empilhados, cocho e bebedouro (as vacas
vêm do asset `vaca`; vagas em `cena`). Ponta da frente (−Y): ferramentas na parede, sacos de semente e carrinho de mão.
Origem no centro do piso; frente para −Y."""
import os
NOME, NOME_COLECAO = "vagao_fazenda", "CENARIO_VAGAO_FAZENDA"
_D = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(os.path.dirname(_D), "modelos") if os.path.basename(_D) == "rascunho" else _D
_CAB = os.path.join(_M, "_cab.py")
__file__ = _CAB if os.path.basename(_D) == "rascunho" else __file__
import sys as _sys
_VACAS = "--vacas" in _sys.argv
if _VACAS: _sys.argv.remove("--vacas")
exec(open(_CAB, encoding="utf-8").read())
exec(open(os.path.join(_M, "_vagao.py"), encoding="utf-8").read())
rnd = random.Random(21)

M_PISO = mat_pbr("vf_piso", "plank_flooring", tile=16, tint=(0.85, 0.7, 0.55))
M_TABUA = mat_pbr("vf_tabua", "wood_planks", tile=6, tint=(0.75, 0.55, 0.38), tint_fac=0.7)
M_MAD_ESC = mat_pbr("vf_madeira_escura", "medieval_wood", tile=5, tint=(0.75, 0.6, 0.45), tint_fac=0.5)
M_PAREDE = mat_tex("vf_parede", os.path.join(TXR, "reboco", "verde.png"), rough=0.85)
M_TETO = mat_tex("vf_teto", os.path.join(TXR, "reboco", "creme.png"), rough=0.9)
M_TERRA = mat_pbr("vf_terra", "farm_soil", tile=5, tint=(0.8, 0.65, 0.5), tint_fac=0.5, bump=1.0)
M_FENO = mat_pbr("vf_feno", "thatch_roof_angled", tile=4, tint=(1.0, 0.82, 0.42), tint_fac=0.85, sat=1.2, val=1.6)
M_FERRO = mat_flat("vf_ferro", (0.25, 0.27, 0.29), rough=0.4, metal=0.85)
M_PORTA = mat_flat("vf_porta", (0.62, 0.72, 0.58), rough=0.45)
M_FOLHA = mat_flat("vf_alface", (0.38, 0.7, 0.22), rough=0.7, noise=0.25)
M_FOLHA2 = mat_flat("vf_folha_escura", (0.14, 0.42, 0.13), rough=0.75, noise=0.2)
M_MILHO = mat_flat("vf_milho_folha", (0.32, 0.55, 0.16), rough=0.75)
M_ESPIGA = mat_flat("vf_espiga", (0.95, 0.78, 0.2), rough=0.55)
M_TOMATE = mat_flat("vf_tomate", (0.85, 0.1, 0.06), rough=0.35, coat=0.5)
M_CENOURA = mat_flat("vf_cenoura", (0.95, 0.45, 0.08), rough=0.55)
M_LUZ = mat_flat("vf_luz_cultivo", (1, 0.75, 0.9), rough=0.3, emit=(1, 0.62, 0.85), emit_str=5.0)
M_LUZ2 = mat_flat("vf_luz_branca", (1, 0.95, 0.85), rough=0.3, emit=(1, 0.9, 0.75), emit_str=3.0)
M_SACO = mat_flat("vf_saco", (0.78, 0.68, 0.5), rough=0.95, noise=0.2)
M_REGADOR = mat_flat("vf_regador", (0.2, 0.55, 0.45), rough=0.35, metal=0.6)
M_MANG = mat_flat("vf_mangueira", (0.15, 0.55, 0.2), rough=0.5)
M_AGUA = mat_flat("vf_agua", (0.25, 0.45, 0.55), rough=0.05, coat=1.0)
M_VERM = mat_flat("vf_vermelho", (0.7, 0.12, 0.08), rough=0.45)

casca("vf", M_PISO, M_TABUA, M_PAREDE, M_TETO, M_MAD_ESC, M_MAD_ESC, M_PORTA, M_FERRO, z_baixo=3.0, semente=5)

# ---------------- corredor de tábuas ----------------
for k in range(int(40 / 1.4)):
    y = -17.0 + k * 1.4
    if y > 12.5: break
    bloco("vf_passarela", (-2.2 + rnd.uniform(-0.05, 0.05), y, 0), (2.2 + rnd.uniform(-0.05, 0.05), y + 1.3, 0.22), M_TABUA, 0.06)

# ---------------- canteiros ----------------
Y0, Y1 = -16.0, 12.0
for lado in (1, -1):
    l = "d" if lado > 0 else "e"
    xa, xb = lado * 2.6, lado * 5.4
    xm = (xa + xb) / 2
    # caixa de madeira (4 paredes de tábua) + terra
    for (mn, mx) in (((xa - lado * 0.25, Y0, 0), (xa, Y1, 1.7)), ((xb, Y0, 0), (xb + lado * 0.2, Y1, 1.7)),
                     ((xa, Y0, 0), (xb, Y0 + 0.25, 1.7)), ((xa, Y1 - 0.25, 0), (xb, Y1, 1.7))):
        uv_mundo(bloco(f"vf_canteiro_{l}", mn, mx, M_TABUA, 0.06), 6.0, "auto")
    bloco(f"vf_canteiro_{l}_borda", (xa - lado * 0.32, Y0 - 0.05, 1.7), (xa + lado * 0.05, Y1 + 0.05, 1.85), M_MAD_ESC, 0.04)
    terra = bloco(f"vf_terra_{l}", (xa, Y0 + 0.25, 0), (xb, Y1 - 0.25, 1.5), M_TERRA, 0)
    # sulcos de terra (montinhos ao longo das fileiras)
    for fx in (0.3, 0.7):
        x = xa + (xb - xa) * fx
        bloco(f"vf_leira_{l}", (x - 0.35, Y0 + 0.4, 1.45), (x + 0.35, Y1 - 0.4, 1.68), M_TERRA, 0.2)
    # plantações por trecho: alface | cenoura | tomate | milho
    trechos = [("alface", Y0 + 0.6, -9.0), ("cenoura", -9.0, -2.5), ("tomate", -2.5, 5.0), ("milho", 5.0, Y1 - 0.6)]
    if lado < 0: trechos = [("tomate", Y0 + 0.6, -8.0), ("alface", -8.0, -1.5), ("milho", -1.5, 5.5), ("cenoura", 5.5, Y1 - 0.6)]
    for tipo, ya, yb in trechos:
        n = int((yb - ya) / (1.2 if tipo != "milho" else 1.6))
        partes = []
        for fx in (0.3, 0.7):
            x = xa + (xb - xa) * fx
            for k in range(n):
                y = ya + (k + 0.5) * (yb - ya) / n + rnd.uniform(-0.12, 0.12)
                if tipo == "alface":
                    partes.append(join([sphere("vf_alface", (x + rnd.uniform(-0.1, 0.1), y + rnd.uniform(-0.1, 0.1), 1.95 + j * 0.12), 0.45 - j * 0.1, [M_FOLHA, M_FOLHA2][j % 2], C, sub=2, scale=(1, 1, 0.75)) for j in range(3)], "vf_alface"))
                elif tipo == "cenoura":
                    for j in range(4):
                        a = j * 1.6 + rnd.uniform(0, 0.5)
                        partes.append(tube("vf_cenoura_rama", [(x, y, 1.68), (x + 0.25 * math.cos(a), y + 0.25 * math.sin(a), 2.4), (x + 0.4 * math.cos(a), y + 0.4 * math.sin(a), 2.7)], 0.06, M_FOLHA2, C, res=1))
                    partes.append(cyl("vf_cenoura_topo", x, y, 1.55, 1.78, 0.17, 0.2, M_CENOURA, C, seg=10))
                elif tipo == "tomate":
                    partes.append(cyl("vf_estaca", x, y, 1.5, 5.2, 0.06, 0.06, M_MAD_ESC, C, seg=6))
                    for j in range(6):
                        a = j * 1.1; z = 2.1 + j * 0.5
                        partes.append(sphere("vf_tomateiro", (x + 0.3 * math.cos(a), y + 0.3 * math.sin(a), z), 0.42, M_FOLHA2, C, sub=2, scale=(1, 1, 0.8)))
                        if j % 2 == 0: partes.append(sphere("vf_tomate", (x + 0.48 * math.cos(a + 0.6), y + 0.48 * math.sin(a + 0.6), z - 0.2), 0.19, M_TOMATE, C, sub=2))
                else:
                    partes.append(cyl("vf_milho_talo", x, y, 1.5, 7.2, 0.1, 0.06, M_MILHO, C, seg=8))
                    for j in range(5):
                        a = j * 2.4 + rnd.uniform(0, 0.4); z = 2.4 + j * 0.9
                        partes.append(tube("vf_milho_folha", [(x, y, z), (x + 0.6 * math.cos(a), y + 0.6 * math.sin(a), z + 0.5), (x + 1.0 * math.cos(a), y + 1.0 * math.sin(a), z + 0.1)], 0.09, M_MILHO, C, res=1))
                    partes.append(cyl("vf_espiga", x + 0.14, y, 4.4, 5.3, 0.17, 0.12, M_ESPIGA, C, seg=10))
        if partes: join(partes, f"vf_plantas_{tipo}_{l}")
    # luzes de cultivo sobre o canteiro
    xl = lado * 4.0
    for ys in (-11.0, 1.0):
        bloco(f"vf_luz_cultivo_{l}", (xl - 0.35, ys - 5.5, 11.0), (xl + 0.35, ys + 5.5, 11.25), M_LUZ, 0.06)
        bloco(f"vf_luz_cultivo_{l}_caixa", (xl - 0.45, ys - 5.7, 11.25), (xl + 0.45, ys + 5.7, 11.55), M_FERRO, 0.06)
        for yy in (ys - 5, ys + 5):
            tube(f"vf_luz_cultivo_{l}_cabo", [(xl, yy, 11.55), (xl, yy, ZTOPO + (ZAPICE - ZTOPO) * math.sin(math.acos(min(1, abs(xl) / XI))) - 0.05)], 0.03, M_FERRO, C, res=1)
# mangueira enrolada no começo do canteiro direito
for k in range(5):
    tube("vf_mangueira", [(2.3 + 0.0, Y0 - 1.0 + 0.6 * math.cos(a), 0.3 + 0.05 * k + 0.6 * math.sin(a)) for a in [j * 0.4 for j in range(17)]], 0.07, M_MANG, C, res=1)
# regador
cyl("vf_regador", -2.0, Y0 - 1.2, 0.22, 1.25, 0.45, 0.42, M_REGADOR, C, seg=20)
tube("vf_regador_bico", [(-2.0, Y0 - 1.6, 0.6), (-2.0, Y0 - 2.4, 1.3), (-2.0, Y0 - 2.6, 1.5)], 0.08, M_REGADOR, C, res=2)
tube("vf_regador_alca", [(-2.0, Y0 - 0.85, 1.0), (-2.0, Y0 - 0.65, 1.6), (-2.0, Y0 - 1.2, 1.75), (-2.0, Y0 - 1.6, 1.3)], 0.06, M_REGADOR, C, res=2)
# luzes brancas no corredor
for y in YJ + [-22.0, 22.0]:
    cyl("vf_lum_aro", 0, y, ZAPICE - 0.35, ZAPICE - 0.05, 0.75, 0.75, M_FERRO, C, seg=20)
    sphere("vf_lum_globo", (0, y, ZAPICE - 0.45), 0.6, M_LUZ2, C, sub=2, scale=(1, 1, 0.6))

# ---------------- curral (ponta +Y) ----------------
YC0 = 14.0
bloco("vf_curral_feno_chao", (-XI, YC0, 0), (XI, L2 - 0.05, 0.25), M_FENO, 0.05)
for k in range(18):
    x = rnd.uniform(-5.0, 5.0); y = rnd.uniform(YC0 + 0.5, 27.2); r = rnd.uniform(0.4, 0.9)
    sphere("vf_feno_tufo", (x, y, 0.2), r, M_FENO, C, sub=2, scale=(1.3, 1.1, 0.3))
# cerca com porteira (aberta no meio)
postes, tabuas = [], []
for x in (-5.4, -3.6, -1.9, 1.9, 3.6, 5.4):
    postes.append(bloco("vf_cerca_poste", (x - 0.22, YC0 - 0.22, 0), (x + 0.22, YC0 + 0.22, 4.4), M_MAD_ESC, 0.06))
for (x0, x1) in ((-5.4, -1.9), (1.9, 5.4)):
    for z in (1.2, 2.5, 3.8):
        tabuas.append(bloco("vf_cerca_tabua", (x0, YC0 - 0.12, z - 0.25), (x1, YC0 + 0.12, z + 0.25), M_TABUA, 0.05))
    tabuas.append(poly_prism("vf_cerca_diagonal", [(x0 + 0.2, 1.0), (x0 + 0.6, 1.0), (x1 - 0.2, 3.8), (x1 - 0.6, 3.8)], YC0 - 0.08, YC0 + 0.08, M_TABUA, C, axis="Y"))
join(postes, "vf_cerca_postes"); join(tabuas, "vf_cerca_tabuas")
porteira = [bloco("vf_porteira_tab", (0, -0.1, z - 0.22), (3.6, 0.1, z + 0.22), M_TABUA, 0.04) for z in (1.0, 2.2, 3.4)]
porteira += [bloco("vf_porteira_mont", (0, -0.12, 0.6), (0.3, 0.12, 3.8), M_TABUA, 0.04), bloco("vf_porteira_mont", (3.3, -0.12, 0.6), (3.6, 0.12, 3.8), M_TABUA, 0.04)]
pt = join(porteira, "vf_porteira"); pt.location = (-1.85, YC0, 0); pt.rotation_euler = (0, 0, math.radians(-55))
# fardos de feno empilhados (canto +X do fundo) e soltos
def fardo(nm, x, y, z, rz=0.0):
    f = bloco(nm, (-1.1, -0.65, 0), (1.1, 0.65, 1.2), M_FENO, 0.15); f.location = (x, y, z); f.rotation_euler = (0, 0, rz)
    for s in (-0.5, 0.5):
        c = bloco(nm + "_corda", (s - 0.05, -0.68, -0.02), (s + 0.05, 0.68, 1.22), M_SACO, 0.02); c.location = (x, y, z); c.rotation_euler = (0, 0, rz)
for k, (x, y, z, rz) in enumerate([(4.2, 26.6, 0.25, 0), (4.2, 25.2, 0.25, 0), (2.0, 26.6, 0.25, 0), (4.2, 25.9, 1.45, 0.05), (3.1, 26.4, 1.45, -0.1), (-4.2, 18.2, 0.25, 1.4)]):
    fardo(f"vf_fardo_{k}", x, y, z, rz)
# cocho (madeira com feno) e bebedouro (metal com água)
bloco("vf_cocho", (-5.4, 19.0, 0), (-3.4, 24.0, 1.6), M_MAD_ESC, 0.08)
bloco("vf_cocho_feno", (-5.2, 19.2, 1.2), (-3.6, 23.8, 1.75), M_FENO, 0.2)
bloco("vf_bebedouro", (-5.3, 25.0, 0), (-3.6, 27.4, 1.5), M_FERRO, 0.1)
bloco("vf_bebedouro_agua", (-5.15, 25.15, 1.2), (-3.75, 27.25, 1.38), M_AGUA, 0)
# balde e forcado
cyl("vf_balde", 1.0, 26.9, 0.25, 1.3, 0.5, 0.42, M_FERRO, C, seg=18)
tube("vf_forcado_cabo", [(-1.6, 27.4, 0.3), (-1.6, 27.6, 5.0)], 0.07, M_MAD_ESC, C, res=1)
boxes("vf_forcado_dentes", [((-1.75 + k * 0.1, 27.55, 5.0), (-1.7 + k * 0.1, 27.65, 5.8)) for k in range(4)], M_FERRO, C)

# ---------------- ponta da frente (−Y): ferramentas, sacos, carrinho ----------------
bloco("vf_painel_ferr", (-XI, -26.5, 4.0), (-XI + 0.15, -19.5, 9.0), M_TABUA, 0.04)
for k, (nm, y) in enumerate((("pa", -25.5), ("rastelo", -24.0), ("enxada", -22.5), ("pa", -21.0))):
    x = -XI + 0.35
    tube(f"vf_ferr_cabo_{k}", [(x, y, 2.6), (x, y, 8.6)], 0.08, M_MAD_ESC, C, res=1)
    if nm == "pa": bloco(f"vf_ferr_{nm}_{k}", (x - 0.05, y - 0.45, 1.4), (x + 0.05, y + 0.45, 2.7), M_FERRO, 0.1)
    elif nm == "rastelo": boxes(f"vf_ferr_{nm}_{k}", [((x - 0.05, y - 0.6, 2.4), (x + 0.05, y + 0.6, 2.6))] + [((x - 0.04, y - 0.55 + j * 0.22, 2.0), (x + 0.04, y - 0.5 + j * 0.22, 2.45)) for j in range(6)], M_FERRO, C)
    else: bloco(f"vf_ferr_{nm}_{k}", (x - 0.05, y - 0.4, 2.3), (x + 0.4, y + 0.4, 2.6), M_FERRO, 0.05)
for k, (x, y, z, rz) in enumerate([(3.8, -26.4, 0, 0.1), (4.9, -25.0, 0, -0.2), (4.3, -25.7, 1.6, 0.3), (2.6, -26.6, 0, 0.0)]):
    sc_ = bloco(f"vf_saco_{k}", (-0.7, -0.5, 0), (0.7, 0.5, 1.7), M_SACO, 0.4); sc_.location = (x, y, z); sc_.rotation_euler = (0, 0, rz)
carr = [bloco("vf_carrinho_cacamba", (-1.0, -1.4, 1.2), (1.0, 1.4, 2.4), M_VERM, 0.2), bloco("vf_carrinho_terra", (-0.85, -1.25, 2.2), (0.85, 1.25, 2.5), M_TERRA, 0.2),
        cyl("vf_carrinho_roda", 0, 0, -0.15, 0.15, 0.6, 0.6, M_FERRO, C, seg=20)]
carr[-1].rotation_euler = (0, math.pi / 2, 0); carr[-1].location = (0, -1.7, 0.6)
carr += [tube("vf_carrinho_cabo", [(s * 0.7, 1.2, 1.6), (s * 0.75, 2.8, 2.0)], 0.07, M_MAD_ESC, C, res=1) for s in (-1, 1)]
carr += [tube("vf_carrinho_pe", [(s * 0.7, 1.0, 1.2), (s * 0.7, 1.1, 0.0)], 0.06, M_FERRO, C, res=1) for s in (-1, 1)]
ch = join(carr, "vf_carrinho"); ch.location = (2.9, -21.8, 0); ch.rotation_euler = (0, 0, math.radians(-15))

# ---------------- câmeras e luzes de revisão ----------------
cameras("CAM_VAGAO_FAZENDA", [
    ("cam_fz_corredor", (0, -26.0, 7.0), (0, 8, 4.0), 18),
    ("cam_fz_canteiro", (1.2, -6.0, 4.2), (4.4, 4.0, 2.4), 20),
    ("cam_fz_curral", (0.5, 9.0, 6.5), (0, 24, 2.0), 20),
    ("cam_fz_ferramentas", (2.0, -16.0, 6.0), (-3.0, -24.0, 3.0), 20),
])
luzes_revisao([(0, y, 12.6) for y in YJ + [-22.0, 22.0]] + [(s * 4.0, y, 10.5) for s in (-1, 1) for y in (-11, 1)], energia=800)

if _VACAS:   # vacas da biblioteca só para conferir a escala na revisão (fora da coleção do asset)
    with bpy.data.libraries.load(os.path.join(ROOT, "biblioteca", "vaca.blend"), link=True) as (src, dst):
        dst.collections = ["PERSONAGEM_VACA"]
    for k, (x, y, rz) in enumerate([(1.0, 20.5, 2.6), (-1.2, 25.0, -1.2)]):
        e = instance(f"rev_vaca_{k}", dst.collections[0], (x, y, 0.2), rot_z=rz)

fim("Cenarios", "Vagão fazenda por dentro (episódio do trem): canteiros com alface, cenoura, tomate e milho, luzes de cultivo, curral com feno, fardos, cocho e bebedouro, ferramentas e sacos; mesma casca dos vagões (janelas com céu falso). 12 x 56,8 x 14,6.", ("trem", "vagao", "fazenda", "interior"))
