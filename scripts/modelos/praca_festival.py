"""PRAÇA DO FESTIVAL ("O roteirista que não morreu"): praça central de uma cidade pequena, 56 x 56 de calçamento de pedra com
chafariz no centro, coreto octogonal ao norte, quatro canteiros com árvores, bancos e postes de luz; rua em volta (asfalto,
meio-fio e calçada); sobrados coloridos de dois andares com lojas nos lados leste, oeste e norte (PADARIA, CORREIO, FARMÁCIA,
SORVETERIA, LIVRARIA, BARBEARIA, MERCADO, CAFÉ) e a PREFEITURA com torre do relógio no centro do lado norte; ao sul, a rua
da escola sai da praça (x -6 a 6, até y -160) entre dois quarteirões. Janelas e vitrines com vidro emissivo `pf_janela`
(noite ~0,8; dia 0,05), lâmpadas `pf_lampada`. Origem no centro do chafariz, chão em z 0."""
import os, random
NOME, NOME_COLECAO = "praca_festival", "CENARIO_PRACA_FESTIVAL"
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "_cab.py") if os.path.exists(os.path.join(_d, "_cab.py")) else os.path.join(os.path.dirname(_d), "modelos", "_cab.py"), encoding="utf-8").read())
R = random.Random(11)
M_PEDRA = mat_pbr("pf_calcamento", "cobblestone_floor_04", tile=5, tint=(0.95, 0.9, 0.85))
M_ASF = mat_pbr("pf_asfalto", "asphalt_02", tile=10)
M_CALC = mat_pbr("pf_calcada", "concrete_pavement", tile=5)
M_GRAMA = mat_pbr("pf_grama", "leafy_grass", tile=8, tint=(0.8, 1.0, 0.6))
M_TERRA = mat_pbr("pf_terra", "brown_mud_dry", tile=6)
M_TELHA = mat_pbr("pf_telha", "red_slate_roof_tiles_01", tile=5, tint=(1.0, 0.55, 0.42), sat=1.3)
M_TIJOLO = mat_pbr("pf_tijolo", "red_brick", tile=4)
M_MAD = mat_pbr("pf_madeira", "wood_planks", tile=3, tint=(0.55, 0.36, 0.22))
M_TRONCO = mat_pbr("pf_tronco", "bark_brown_01", tile=3)
REB = {k: mat_pbr(f"pf_reboco_{k}", "white_plaster_rough_01", tile=6, tint=c, val=1.15) for k, c in {
    "creme": (1.0, 0.84, 0.55), "rosa": (1.0, 0.6, 0.58), "azul": (0.48, 0.7, 0.98), "verde": (0.55, 0.88, 0.6),
    "amarelo": (1.0, 0.8, 0.3), "lilas": (0.78, 0.62, 0.95), "branco": (1.0, 0.98, 0.94), "terracota": (0.95, 0.5, 0.34)}.items()}
M_FRISO = mat_flat("pf_friso", (0.93, 0.92, 0.88), rough=0.6)
M_JANELA = mat_flat("pf_janela", (0.35, 0.45, 0.55), rough=0.15, emit=(1.0, 0.78, 0.45), emit_str=0.6)
M_PORTA = mat_flat("pf_porta", (0.32, 0.18, 0.1), rough=0.6)
M_FERRO = mat_flat("pf_ferro", (0.08, 0.09, 0.1), rough=0.45, metal=0.5)
M_LAMP = mat_flat("pf_lampada", (1, 0.92, 0.75), rough=0.4, emit=(1, 0.85, 0.6), emit_str=1.6)
M_AGUA = mat_flat("pf_agua", (0.25, 0.5, 0.62), rough=0.08)
M_PEDRA_CLARA = mat_flat("pf_pedra_clara", (0.82, 0.79, 0.72), rough=0.7, noise=0.15)
M_COPA = mat_flat("pf_copa", (0.2, 0.42, 0.16), rough=0.85, noise=0.3)
M_COPA2 = mat_flat("pf_copa_clara", (0.32, 0.55, 0.2), rough=0.85, noise=0.3)
M_TOLDOS = [mat_flat(f"pf_toldo_{i}", c, rough=0.75) for i, c in enumerate([(0.75, 0.15, 0.12), (0.12, 0.42, 0.25), (0.15, 0.3, 0.6), (0.85, 0.55, 0.1), (0.5, 0.2, 0.45)])]
M_LETR = mat_flat("pf_letreiro_letra", (0.98, 0.95, 0.85), rough=0.5)
M_RELOGIO = mat_flat("pf_relogio", (0.96, 0.94, 0.86), rough=0.4, emit=(1, 0.95, 0.8), emit_str=0.3)
FONT = sans_font()

# ---------------- chão ----------------
P = 28.0          # praça: x, y em ±28
RUA0, RUA1 = 28.0, 40.0
CAL1 = 43.0
plane("pf_chao_longe", (-260, -260), (260, 260), -0.08, mat_pbr("pf_grama_longe", "grass_ground", tile=12, tint=(0.75, 0.95, 0.55)), C)
bloco("pf_praca", (-P, -P, 0), (P, P, 0.25), M_PEDRA, 0)
for nm, mn, mx in [("n", (-P - .4, P, 0), (P + .4, P + .4, .35)), ("s", (-P - .4, -P - .4, 0), (P + .4, -P, .35)), ("l", (P, -P, 0), (P + .4, P, .35)), ("o", (-P - .4, -P, 0), (-P, P, .35))]:
    bloco(f"pf_meio_fio_{nm}", mn, mx, M_PEDRA_CLARA, .03)
bloco("pf_rua", (-RUA1, -RUA1, -0.05), (RUA1, RUA1, 0.0), M_ASF, 0)
bloco("pf_rua_escola", (-6, -160, -0.05), (6, -RUA1, 0.0), M_ASF, 0)
for nm, mn, mx in [("n", (-CAL1, RUA1, 0), (CAL1, CAL1, .3)), ("l", (RUA1, -CAL1, 0), (CAL1, CAL1, .3)), ("o", (-CAL1, -CAL1, 0), (-RUA1, CAL1, .3)),
                   ("s_l", (6, -CAL1, 0), (CAL1, -RUA1, .3)), ("s_o", (-CAL1, -CAL1, 0), (-6, -RUA1, .3)), ("esc_l", (6, -160, 0), (9, -CAL1, .3)), ("esc_o", (-9, -160, 0), (-6, -CAL1, .3))]:
    bloco(f"pf_calcada_{nm}", mn, mx, M_CALC, .02)
# faixa amarela da rua da escola
for k in range(14):
    y = -48 - k * 8
    bloco(f"pf_faixa_{k}", (-.15, y, 0), (.15, y - 4, .02), mat_flat("pf_faixa", (0.95, 0.78, 0.2), rough=0.6), 0)

# ---------------- canteiros, árvores, bancos, postes ----------------
# árvores detalhadas da biblioteca (scripts/arvores_lib.py): cópias ligadas da mesma malha
exec(open(os.path.join(SCRIPTS, "arvores_lib.py"), encoding="utf-8").read())
_TR = bpy.data.materials.get("tronco") or mat_pbr("tronco", "bark_brown_01", tile=3, val=0.9, bump=0.5)
_TMP = {}
todas(lambda n: _TMP.setdefault(n, bpy.data.collections.new("_T_" + n)), _TR)
def arvore(nome, x, y, s=1.0, tipo=None, longe=False, rz=None):
    tipo = tipo or "abcd"[int(R.random() * 4)]
    src = _TMP[(("arvore_" + tipo) if tipo != "arbusto" else "arbusto") + ("_longe" if longe and tipo != "arbusto" else "")]
    rz = R.random() * math.tau if rz is None else rz
    for o in src.objects:
        n = o.copy(); n.data = o.data; parte = o.name.split("_")[-1].split(".")[0]
        n.name = f"{nome}_{parte}"; C.objects.link(n)
        n.location = (x + o.location.x * s, y + o.location.y * s, o.location.z * s); n.rotation_euler = (0, 0, rz); n.scale = (s, s, s)
for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
    cx, cy = sx * 18, sy * 18
    oval(f"pf_canteiro_borda_{i}", 7.2, 7.2, 0, .7, M_PEDRA_CLARA, r_in=(6.6, 6.6), n=40, bev=.05)
    C.objects[f"pf_canteiro_borda_{i}"].location = (cx, cy, 0)
    cyl(f"pf_canteiro_grama_{i}", cx, cy, 0, .6, 6.7, 6.7, M_GRAMA, C, seg=40)
    arvore(f"pf_arvore_{i}", cx, cy, .78, tipo="ac"[i % 2])
    for k in range(5):
        a = k * 1.26 + i
        arvore(f"pf_arbusto_{i}_{k}", cx + 4.8 * math.cos(a), cy + 4.8 * math.sin(a), .8, tipo="arbusto")
def banco(nome, x, y, rz):
    o = bpy.data.objects.new(nome, None); o.location = (x, y, 0); o.rotation_euler = (0, 0, rz); C.objects.link(o)
    pecas = [bloco(f"{nome}_assento", (-2.4, -.7, 1.7), (2.4, .7, 1.95), M_MAD, .05), bloco(f"{nome}_encosto", (-2.4, .55, 2.4), (2.4, .75, 3.8), M_MAD, .05)]
    for sx in (-2, 2):
        pecas.append(bloco(f"{nome}_pe_{sx}", (sx - .12, -.6, 0), (sx + .12, .7, 1.7), M_FERRO, .03))
    for p in pecas: p.parent = o
for i, (x, y, rz) in enumerate(((-9, 24, 0), (9, 24, 0), (-9, -24, math.pi), (9, -24, math.pi), (24, 9, -math.pi / 2), (24, -9, -math.pi / 2), (-24, 9, math.pi / 2), (-24, -9, math.pi / 2))):
    banco(f"pf_banco_{i}", x, y, rz)
def poste(nome, x, y):
    cyl(f"{nome}_haste", x, y, 0, 9, .2, .14, M_FERRO, C, seg=10)
    cyl(f"{nome}_base", x, y, 0, .8, .4, .3, M_FERRO, C, seg=10)
    sphere(f"{nome}_luz", (x, y, 9.5), .65, M_LAMP, C, sub=2)
    cyl(f"{nome}_chapeu", x, y, 10.05, 10.4, .55, .1, M_FERRO, C, seg=10)
POSTES = [(-26, -26), (26, -26), (-26, 26), (26, 26), (-26, 0), (26, 0), (0, -26), (-12, 26), (12, 26), (-12, -26), (12, -26), (-26, -13), (26, -13), (-26, 13), (26, 13)]
for i, (x, y) in enumerate(POSTES):
    poste(f"pf_poste_{i}", x, y)

# ---------------- chafariz (centro) ----------------
oval("pf_chafariz_borda", 5.2, 5.2, 0, 1.3, M_PEDRA_CLARA, r_in=(4.6, 4.6), n=48, bev=.08)
cyl("pf_chafariz_agua", 0, 0, 0, 1.0, 4.65, 4.65, M_AGUA, C, seg=48)
cyl("pf_chafariz_coluna", 0, 0, 1.0, 3.6, .55, .45, M_PEDRA_CLARA, C, seg=20)
cyl("pf_chafariz_taca", 0, 0, 3.4, 4.0, 1.0, 2.0, M_PEDRA_CLARA, C, seg=28)
cyl("pf_chafariz_topo", 0, 0, 4.0, 5.2, .25, .25, M_PEDRA_CLARA, C, seg=12)
sphere("pf_chafariz_bola", (0, 0, 5.4), .4, M_PEDRA_CLARA, C, sub=2)

# ---------------- coreto (norte da praça) ----------------
CY = 15.0
cyl("pf_coreto_base", 0, CY, 0, 1.4, 6.6, 6.6, M_PEDRA_CLARA, C, seg=8, smooth=False)
cyl("pf_coreto_piso", 0, CY, 1.4, 1.55, 6.4, 6.4, M_MAD, C, seg=8, smooth=False)
for k in range(8):
    a = k * math.pi / 4 + math.pi / 8
    x, y = 5.9 * math.cos(a), CY + 5.9 * math.sin(a)
    cyl(f"pf_coreto_coluna_{k}", x, y, 1.55, 8.2, .22, .22, M_FRISO, C, seg=10)
    if k != 6:  # entrada para o sul
        a2 = (k + 1) * math.pi / 4 + math.pi / 8
        x2, y2 = 5.9 * math.cos(a2), CY + 5.9 * math.sin(a2)
        tube(f"pf_coreto_grade_{k}", [(x, y, 2.9), (x2, y2, 2.9)], .08, M_FERRO, C)
        for j in range(1, 6):
            u = j / 6; tube(f"pf_coreto_balaustre_{k}_{j}", [(x + (x2 - x) * u, y + (y2 - y) * u, 1.55), (x + (x2 - x) * u, y + (y2 - y) * u, 2.9)], .05, M_FERRO, C)
cyl("pf_coreto_beiral", 0, CY, 8.2, 8.6, 7.0, 7.0, M_FRISO, C, seg=8, smooth=False)
cyl("pf_coreto_telhado", 0, CY, 8.6, 12.6, 7.4, .4, M_TELHA, C, seg=8, smooth=False)
cyl("pf_coreto_ponta", 0, CY, 12.6, 13.8, .14, .04, M_FERRO, C, seg=8)
for k in range(3):
    bloco(f"pf_coreto_degrau_{k}", (-2.2, CY - 6.6 - (2 - k) * .7, 0), (2.2, CY - 6.0, .47 * (k + 1)), M_PEDRA_CLARA, .03)

# ---------------- sobrados ----------------
def sobrado(nome, x, y, rz, w, d, h, reb, loja, toldo, telhado=False):
    """frente em y local 0 virada para -Y local; ocupa x local 0..w, y 0..d"""
    o = bpy.data.objects.new(nome, None); o.location = (x, y, 0); o.rotation_euler = (0, 0, rz); C.objects.link(o)
    ps = [bloco(f"{nome}_corpo", (0, 0, 0), (w, d, h), REB[reb], .04)]
    ps.append(bloco(f"{nome}_rodape", (-.05, -.1, 0), (w + .05, .2, .8), M_PEDRA_CLARA, .02))
    ps.append(bloco(f"{nome}_friso_andar", (-.05, -.18, 6.0), (w + .05, .2, 6.35), M_FRISO, .03))
    ps.append(bloco(f"{nome}_cornija", (-.2, -.35, h - .2), (w + .2, d + .2, h + .35), M_FRISO, .05))
    if telhado:
        tl = poly_prism(f"{nome}_telhado", [(-.5, -1.0), (d + .5, -1.0), (d / 2, 4.2)], -.4, w + .4, M_TELHA, C, axis="X"); tl.location = (0, 0, h + .35); ps.append(tl)
    else:
        ps.append(bloco(f"{nome}_platibanda", (0, -.25, h + .35), (w, .15, h + 1.4), REB[reb], .04))
    # térreo: porta + vitrine
    ps.append(bloco(f"{nome}_porta", (w * .12, -.06, .8), (w * .12 + 2.4, .05, 5.0), M_PORTA, .03))
    ps.append(bloco(f"{nome}_porta_moldura", (w * .12 - .2, -.12, .8), (w * .12 + 2.6, -.02, 5.25), M_FRISO, .02))
    vx0 = w * .12 + 3.4
    if vx0 + 2.5 < w - .6:
        ps.append(bloco(f"{nome}_vitrine", (vx0, -.06, 1.3), (w - .9, .05, 4.8), M_JANELA, 0))
        ps.append(bloco(f"{nome}_vitrine_moldura", (vx0 - .2, -.14, 1.1), (w - .7, -.04, 5.0), M_FRISO, .02))
        ps.append(bloco(f"{nome}_vitrine_div", ((vx0 + w - .9) / 2 - .08, -.16, 1.3), ((vx0 + w - .9) / 2 + .08, -.12, 4.8), M_FRISO, 0))
    # toldo e letreiro
    t = poly_prism(f"{nome}_toldo", [(-2.2, 4.7), (0, 5.6), (0, 5.4), (-2.0, 4.55)], -.2 + .3, w - .3, M_TOLDOS[toldo], C, axis="X"); ps.append(t)
    for k in range(int(w / 1.2)):
        ps.append(bloco(f"{nome}_toldo_franja_{k}", (.4 + k * 1.2, -2.25, 4.35), (.9 + k * 1.2, -2.12, 4.7), M_TOLDOS[(toldo + 1) % 5] if k % 2 else M_TOLDOS[toldo], .02))
    ps.append(bloco(f"{nome}_letreiro", (w * .5 - 3.4, -.3, 6.5), (w * .5 + 3.4, -.08, 7.9), M_TOLDOS[toldo], .04))
    tx = text_obj(f"{nome}_letreiro_txt", loja, .95, (w * .5, -.34, 7.2), (math.pi / 2, 0, 0), M_LETR, C, font=FONT, extrude=.03); ps.append(tx)
    # andar de cima: janelas com sacada
    n = max(2, int(w / 4.2))
    for k in range(n):
        cx = (k + .5) * w / n
        ps.append(bloco(f"{nome}_janela_{k}", (cx - 1.0, -.06, 7.6 if h > 11 else 7.2), (cx + 1.0, .05, (7.6 if h > 11 else 7.2) + 3.0), M_JANELA, 0))
        z0 = 7.6 if h > 11 else 7.2
        ps.append(bloco(f"{nome}_janela_moldura_{k}", (cx - 1.25, -.16, z0 - .25), (cx + 1.25, -.04, z0 + 3.25), M_FRISO, .02))
        ps.append(bloco(f"{nome}_janela_cruz_{k}", (cx - .06, -.18, z0), (cx + .06, -.14, z0 + 3.0), M_FRISO, 0))
        ps.append(bloco(f"{nome}_sacada_{k}", (cx - 1.5, -1.0, z0 - .35), (cx + 1.5, 0, z0 - .15), M_PEDRA_CLARA, .02))
        ps.append(bloco(f"{nome}_sacada_grade_{k}", (cx - 1.5, -1.0, z0 - .15), (cx + 1.5, -.92, z0 + 1.0), M_FERRO, .02))
    for p in ps: p.parent = o
    return o
LOJAS = ["PADARIA", "CORREIO", "FARMÁCIA", "SORVETERIA", "LIVRARIA", "BARBEARIA", "MERCADO", "CAFÉ", "PAPELARIA", "QUITANDA", "RELOJOARIA", "FLORICULTURA"]
CORES = list(REB.keys())
li = 0
def fila(lado):
    """sobrados ao longo de um lado da praça, de frente para ela"""
    global li
    if lado == "n": base, rz, ini, fim, livre = (lambda s: (s, CAL1 + 0.0)), math.pi, -CAL1, CAL1, (-14, 14)
    elif lado == "l": base, rz, ini, fim, livre = (lambda s: (CAL1, s)), math.pi / 2, -CAL1, CAL1, None
    elif lado == "o": base, rz, ini, fim, livre = (lambda s: (-CAL1, s)), -math.pi / 2, -CAL1, CAL1, None
    else: base, rz, ini, fim, livre = (lambda s: (s, -CAL1)), 0, -CAL1, CAL1, (-9, 9)
    s = ini
    while s < fim - 6:
        w = R.choice([10, 11, 12, 13, 14]); w = min(w, fim - s)
        if livre and s < livre[1] and s + w > livre[0]:
            s = livre[1]; continue
        x, y = base(s if lado in ("n", "s") else s)
        # posicionamento: a origem local (0,0) é o canto esquerdo da frente; frente para a praça
        if lado == "s": ox, oy = s, -CAL1 - 12 + 12; ox, oy = s + w, -CAL1; rzz = math.pi
        elif lado == "n": ox, oy, rzz = s, CAL1, 0
        elif lado == "l": ox, oy, rzz = CAL1, s + w, -math.pi / 2
        else: ox, oy, rzz = -CAL1, s, math.pi / 2
        h = R.choice([12.5, 13.5, 14.5, 11.5])
        sobrado(f"pf_sobrado_{lado}_{li}", ox, oy, rzz, w, 12, h, CORES[li % len(CORES)], LOJAS[li % len(LOJAS)], li % 5, telhado=(li % 3 == 1))
        li += 1; s += w
for lado in ("n", "l", "o", "s"):
    fila(lado)
# ---------------- prefeitura com torre do relógio (norte, centro) ----------------
pref = bpy.data.objects.new("pf_prefeitura", None); pref.location = (-14, CAL1, 0); C.objects.link(pref)
pp = [bloco("pf_pref_corpo", (0, 0, 0), (28, 16, 15), REB["branco"], .05), bloco("pf_pref_cornija", (-.3, -.4, 14.8), (28.3, 16.3, 15.4), M_FRISO, .05),
      bloco("pf_pref_platibanda", (0, -.3, 15.4), (28, .2, 17), REB["branco"], .04), bloco("pf_pref_escada_0", (9, -3, 0), (19, 0, .5), M_PEDRA_CLARA, .03),
      bloco("pf_pref_escada_1", (9.5, -2, .5), (18.5, 0, 1.0), M_PEDRA_CLARA, .03), bloco("pf_pref_porta", (11.5, -.06, 1.0), (16.5, .05, 8.5), M_PORTA, .03),
      bloco("pf_pref_porta_moldura", (11.2, -.18, 1.0), (16.8, -.04, 8.9), M_FRISO, .03)]
for k, x in enumerate((2, 6, 20, 24)):
    for z0 in (3, 9):
        pp.append(bloco(f"pf_pref_janela_{k}_{z0}", (x - .9, -.06, z0), (x + .9, .05, z0 + 3.4), M_JANELA, 0))
        pp.append(bloco(f"pf_pref_janela_moldura_{k}_{z0}", (x - 1.15, -.16, z0 - .2), (x + 1.15, -.04, z0 + 3.6), M_FRISO, .02))
for x in (9.6, 18.4):
    pp.append(bloco(f"pf_pref_coluna_{x}", (x - .5, -1.2, 1.0), (x + .5, -.2, 11), M_FRISO, .05))
pp.append(bloco("pf_pref_frontao_base", (8.6, -1.4, 11), (19.4, -.1, 11.8), M_FRISO, .04))
tf = poly_prism("pf_pref_frontao", [(8.6, 11.8), (19.4, 11.8), (14, 14.4)], -1.3, -.1, M_FRISO, C, axis="Y"); pp.append(tf)
txp = text_obj("pf_pref_letreiro", "PREFEITURA", 1.05, (14, -1.45, 11.35), (math.pi / 2, 0, 0), M_PORTA, C, font=FONT, extrude=.03); pp.append(txp)
# torre
pp += [bloco("pf_torre_corpo", (10, 4, 15), (18, 12, 30), REB["creme"], .05), bloco("pf_torre_cornija", (9.6, 3.6, 29.8), (18.4, 12.4, 30.6), M_FRISO, .05)]
tt = cyl("pf_torre_telhado", 0, 0, 30.6, 37, 6.2, .3, M_TELHA, C, seg=4, smooth=False); tt.rotation_euler = (0, 0, math.pi / 4); tt.location = (14, 8, 0)
pp.append(tt)
rel = cyl("pf_relogio", 0, 0, -.12, .12, 2.6, 2.6, M_RELOGIO, C, seg=40); rel.rotation_euler = (math.pi / 2, 0, 0); rel.location = (14, 3.85, 24); pp.append(rel)
aro = cyl("pf_relogio_aro", 0, 0, -.1, .1, 2.85, 2.85, M_FERRO, C, seg=40); aro.rotation_euler = (math.pi / 2, 0, 0); aro.location = (14, 3.92, 24); pp.append(aro)
pp.append(bloco("pf_relogio_ponteiro_h", (13.9, 3.6, 24), (14.1, 3.7, 25.5), M_FERRO, .01))
pp.append(bloco("pf_relogio_ponteiro_m", (14, 3.58, 23.9), (16.1, 3.68, 24.1), M_FERRO, .01))
for k in range(12):
    a = k * math.pi / 6
    pp.append(bloco(f"pf_relogio_marca_{k}", (14 + 2.2 * math.cos(a) - .1, 3.62, 24 + 2.2 * math.sin(a) - .1), (14 + 2.2 * math.cos(a) + .1, 3.7, 24 + 2.2 * math.sin(a) + .1), M_FERRO, 0))
for p in pp:
    if p.parent is None: p.parent = pref
# ---------------- fundo: árvores e casas baixas além dos quarteirões ----------------
for i in range(70):
    a = i / 70 * math.tau + R.random() * .05; r = 78 + R.random() * 60
    x, y = r * math.cos(a), r * math.sin(a)
    if abs(x) < 14 and y < 0: continue
    arvore(f"pf_fundo_arv_{i}", x, y, .9 + R.random() * .5, longe=True)
for i in range(24):
    a = i / 24 * math.tau; r = 66
    x, y = r * math.cos(a), r * math.sin(a)
    if abs(x) < 16 and y < 0: continue
    bloco(f"pf_fundo_casa_{i}", (x - 5, y - 5, 0), (x + 5, y + 5, 8 + (i % 3) * 3), REB[CORES[i % len(CORES)]], .05)
    tl = poly_prism(f"pf_fundo_telhado_{i}", [(y - 5.6, 8 + (i % 3) * 3), (y + 5.6, 8 + (i % 3) * 3), (y, 12 + (i % 3) * 3)], x - 5.6, x + 5.6, M_TELHA, C, axis="X")
# rua da escola: casas dos dois lados
for k in range(7):
    for sx in (-1, 1):
        y = -56 - k * 15
        sobrado(f"pf_rua_casa_{'l' if sx > 0 else 'o'}_{k}", (12 if sx > 0 else -12), y + (12 if sx > 0 else 0), (-math.pi / 2 if sx > 0 else math.pi / 2), 12, 10, 10.5 + (k % 2) * 2, CORES[(k * 2 + (sx > 0)) % len(CORES)], LOJAS[(k + 5 + (sx > 0) * 3) % len(LOJAS)], (k + sx) % 5, telhado=True)
for c in _TMP.values():
    for o in list(c.objects):
        if len(o.users_collection) == 1: bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(c)
# ---------------- câmeras ----------------
CC = coll("CAM_PRACA_FESTIVAL")
def cam(nome, loc, alvo, lens=24):
    cd = bpy.data.cameras.new(nome); cd.lens = lens; o = bpy.data.objects.new(nome, cd); CC.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
cam("cam_pf_aerea", (60, -90, 70), (0, 10, 0), 22)
cam("cam_pf_coreto", (10, -14, 5), (0, 15, 7), 22)
cam("cam_pf_rua", (34, -34, 4.5), (0, 30, 8), 22)
cam("cam_pf_saida", (0, -70, 6), (0, 0, 8), 24)
cam("cam_pf_chafariz", (-8, -10, 3), (0, 0, 3), 20)
fim("Cenarios", "Praça do festival: calçamento de pedra 56 x 56 com chafariz no centro, coreto ao norte, canteiros com árvores, bancos e postes; rua em volta; sobrados coloridos com lojas e a prefeitura com torre do relógio; rua da escola saindo ao sul. ~280 x 280.", ("praca", "cidade", "festival", "cenario", "exterior"))
