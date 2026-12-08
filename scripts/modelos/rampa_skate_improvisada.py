"""RAMPA DE SKATE IMPROVISADA (a maior rampa do Léo): kicker curvo de 38 de comprimento, 16 de largura e 15 de altura na borda,
grande o bastante para o ônibus. Superfície feita de peças soltas (para estalar/ranger e voar no three.js):
`rampa_peca_<i>_<e|d>` (i = 0 no pé até 9 na borda; tipos: porta, mesa, placa de trânsito), borda de aço `rampa_borda`.
Estrutura: vigas `rampa_viga_*`, travessas, caixotes, pneus e tambores embaixo (sólidos para colisão: `rampa_*`).
Origem no centro do pé no chão; sobe para +Y (pé em y −19, borda em y +19, z 15). Ângulo da borda ≈ 41°.
Função do perfil (Blender): z(y) = 15 · t^2,2, com t = (y + 19) / 38.
Uso: blender -b --factory-startup --python scripts/modelos/rampa_skate_improvisada.py"""
NOME, NOME_COLECAO = "rampa_skate_improvisada", "PROP_RAMPA_SKATE_IMPROVISADA"
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
Y0, LR, HR, LARG, N = -19.0, 38.0, 15.0, 16.0, 10
zf = lambda y: HR * max(0.0, (y - Y0) / LR) ** 2.2
rnd = random.Random(7)
M_MAD = mat_foto("rp_madeira", "wood_planks", rough=0.8, tint=(0.95, 0.85, 0.7), normal=0.8)
M_MAD_ESC = mat_foto("rp_madeira_esc", "dark_wooden_planks", rough=0.8, tint=(0.9, 0.8, 0.7), normal=0.8)
M_VIGA = mat_foto("rp_viga", "bark_brown_01", rough=0.85, tint=(0.85, 0.75, 0.62), normal=0.6)
PORTAS = [mat_flat(f"rp_porta_{k}", c, rough=0.6) for k, c in enumerate(((0.62, 0.15, 0.12), (0.18, 0.42, 0.55), (0.88, 0.85, 0.78), (0.25, 0.5, 0.28)))]
M_PLACA_AM = mat_flat("rp_placa_amarela", (0.95, 0.75, 0.05), rough=0.45)
M_PLACA_AZ = mat_flat("rp_placa_azul", (0.08, 0.28, 0.65), rough=0.45)
M_FAIXA = mat_flat("rp_faixa_preta", (0.04, 0.04, 0.04), rough=0.5)
M_ACO = mat_flat("rp_aco", (0.42, 0.44, 0.47), rough=0.35, metal=0.85)
M_MACANETA = mat_flat("rp_macaneta", (0.8, 0.68, 0.3), rough=0.3, metal=0.9)
M_PNEU = mat_flat("rp_pneu", (0.05, 0.05, 0.05), rough=0.85)
M_TAMBOR = mat_flat("rp_tambor", (0.15, 0.32, 0.6), rough=0.45, metal=0.3)
M_CAIXOTE = mat_foto("rp_caixote", "plank_flooring", rough=0.85, tint=(1.0, 0.85, 0.62), normal=0.7)

def painel(nome, y0, y1, x0, x1, tipo, k):
    """peça da superfície entre y0 e y1 (acompanha a curva), construída em coordenadas locais e girada"""
    z0, z1 = zf(y0), zf(y1)
    comp = math.hypot(y1 - y0, z1 - z0) + 0.15; w = x1 - x0; esp = 0.32
    partes = []
    if tipo == "porta":
        partes.append(box(nome, (-w / 2, -comp / 2, -esp), (w / 2, comp / 2, 0), PORTAS[k % 4], C, bev=0.05))
        for i, (a, b) in enumerate(((-0.4, -0.05), (0.05, 0.4))):          # almofadas da porta (relevo)
            partes.append(box(nome + f"_alm{i}", (-w * 0.38, comp * a, 0), (w * 0.38, comp * b, 0.07), PORTAS[k % 4], C, bev=0.03))
        partes.append(box(nome + "_mac", (w * 0.38, -0.25, 0), (w * 0.46, 0.25, 0.22), M_MACANETA, C, bev=0.03))
    elif tipo == "mesa":
        o = box(nome, (-w / 2, -comp / 2, -esp - 0.05), (w / 2, comp / 2, 0), M_MAD, C, bev=0.06); uv_caixa(o, 4); partes.append(o)
        for sx in (-1, 1):                                               # pés de mesa serrados aparecendo
            partes.append(box(nome + f"_pe{sx}", (sx * w * 0.42 - 0.25, -0.25, -1.1), (sx * w * 0.42 + 0.25, 0.25, -esp), M_MAD_ESC, C, bev=0.04))
    else:  # placa de trânsito (chapa amarela ou azul com faixas pretas)
        m = M_PLACA_AM if k % 2 == 0 else M_PLACA_AZ
        partes.append(box(nome, (-w / 2, -comp / 2, -0.16), (w / 2, comp / 2, 0), m, C, bev=0.04))
        for i in range(3):
            yy = -comp / 2 + comp * (0.2 + 0.3 * i)
            partes.append(box(nome + f"_f{i}", (-w * 0.4, yy, 0), (w * 0.4, yy + comp * 0.08, 0.02), M_FAIXA if m is M_PLACA_AM else M_PLACA_AM, C))
        for sx in (-1, 1):
            for sy in (-1, 1):
                partes.append(box(nome + f"_r{sx}{sy}", (sx * w * 0.44 - 0.1, sy * comp * 0.42 - 0.1, 0), (sx * w * 0.44 + 0.1, sy * comp * 0.42 + 0.1, 0.06), M_ACO, C))
    ob = join(partes, nome) if len(partes) > 1 else partes[0]
    ob.rotation_euler = (math.atan2(z1 - z0, y1 - y0) + rnd.uniform(-0.015, 0.015), rnd.uniform(-0.02, 0.02), rnd.uniform(-0.02, 0.02))
    ob.location = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2 + 0.02)
    return ob

tipos = ["placa", "mesa", "porta", "placa", "mesa", "porta", "mesa", "porta", "placa", "mesa"]
for i in range(N):
    y0 = Y0 + LR * i / N; y1 = Y0 + LR * (i + 1) / N
    painel(f"rampa_peca_{i}_e", y0, y1, 0.08, LARG / 2, tipos[i], i)
    painel(f"rampa_peca_{i}_d", y0, y1, -LARG / 2, -0.08, tipos[(i + 4) % N], i + 1)
# borda de aço no lábio
yb = Y0 + LR; zb = zf(yb)
b = box("rampa_borda", (-LARG / 2 - 0.2, -0.35, -0.35), (LARG / 2 + 0.2, 0.35, 0.35), M_ACO, C, bev=0.06)
b.location = (0, yb - 0.2, zb + 0.1)
# estrutura: vigas verticais em cada junta, travessas e contraventamento
vigas = []
for i in range(1, N + 1):
    y = Y0 + LR * i / N; z = zf(y) - 0.4
    if z < 0.6: continue
    for x in (-LARG / 2 + 0.6, -2.5, 2.5, LARG / 2 - 0.6):
        vigas.append(box(f"rampa_viga_{i}_{x}", (x - 0.35, y - 0.35, 0), (x + 0.35, y + 0.35, z), M_VIGA, C, bev=0.05))
    vigas.append(box(f"rampa_trav_{i}", (-LARG / 2 + 0.2, y - 0.25, z - 0.6), (LARG / 2 - 0.2, y + 0.25, z - 0.1), M_VIGA, C, bev=0.04))
for o in vigas: uv_caixa(o, 3)
join(vigas, "rampa_estrutura")
lat = []
for sx in (-1, 1):   # tábuas diagonais nas laterais
    for i in range(3, N, 2):
        ya, yb2 = Y0 + LR * (i - 1) / N, Y0 + LR * (i + 1) / N
        za, zb2 = 0.4, zf(yb2) - 0.8
        o = box(f"rampa_diag_{sx}_{i}", (-0.12, -math.hypot(yb2 - ya, zb2 - za) / 2, -0.3), (0.12, math.hypot(yb2 - ya, zb2 - za) / 2, 0.3), M_MAD_ESC, C, bev=0.03)
        o.rotation_euler = (math.atan2(zb2 - za, yb2 - ya), 0, 0); o.location = (sx * (LARG / 2 - 0.2), (ya + yb2) / 2, (za + zb2) / 2)
        lat.append(o)
join(lat, "rampa_diagonais")
# entulho embaixo e ao lado: caixotes, pneus, tambores
for k in range(8):
    x = rnd.uniform(-6, 6); y = rnd.uniform(-2, 16); s = rnd.uniform(1.6, 2.4)
    if zf(y) < s + 1: continue
    o = box(f"rampa_caixote_{k}", (x - s / 2, y - s / 2, 0), (x + s / 2, y + s / 2, s), M_CAIXOTE, C, bev=0.06); uv_caixa(o, 2)
for k, (x, y) in enumerate(((-9.6, 2), (-9.8, 8), (9.7, 5), (9.5, 12), (-9.4, 14), (9.6, -4))):
    for j in range(2 + k % 2):
        cyl(f"rampa_pneu_{k}_{j}", x, y, j * 0.85, j * 0.85 + 0.8, 1.35, mat=M_PNEU, c=C, seg=20)
for k, (x, y) in enumerate(((-4, 10), (4, 13), (0, 7))):
    cyl(f"rampa_tambor_{k}", x, y, 0, 3.0, 1.0, mat=M_TAMBOR, c=C, seg=18)
fim("Props/Cenario", "Rampa de skate improvisada do Léo (kicker 38×16×15): portas, mesas e placas como peças soltas (rampa_peca_i_e/d), borda de aço, vigas, caixotes, pneus, tambores.", ("rampa", "skate", "improvisada", "leo"))
