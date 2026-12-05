"""FASE DO CASTELO (videogame, design próprio): ilhas flutuantes acima das nuvens. Ilha de início com grama, degraus de
blocos de pedra flutuando em alturas diferentes, plataforma de madeira suspensa por correntes, e a ilha do castelo
(castelo de tijolo claro com 4 torres de telhado cônico vermelho, portão em arco e estandartes azuis) com a vaga da
bandeira de chegada ('bandeira_slot') diante do portão. Nada de canos, blocos de interrogação ou cogumelos.
Origem: centro da ilha de início (topo z 0); caminho para +Y. Ilha do castelo: topo z 6, y 90 a 150.
Uso: blender -b --factory-startup --python scripts/modelos/fase_castelo.py"""
import os
NOME, NOME_COLECAO = "fase_castelo", "CENARIO_FASE_CASTELO"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_jogo.py"), encoding="utf-8").read())
CAMS = coll("CAM_FASE_CASTELO")
rnd = random.Random(5)
M_GRAMA = mat_foto("fc_grama", "grass_ground", rough=0.9, tint=(0.75, 0.95, 0.6), normal=0.8)
M_TERRA = mat_foto("fc_terra", "brown_mud_dry", rough=0.95, tint=(0.75, 0.6, 0.48), normal=1.0)
M_ROCHA = mat_foto("fc_rocha", "rock_face_03", rough=0.9, tint=(0.75, 0.72, 0.7), normal=1.2)
M_BLOCO = mat_foto("fc_bloco", "stone_wall", rough=0.85, tint=(0.88, 0.84, 0.78), normal=1.1)
M_TIJOLO = mat_foto("fc_tijolo", "castle_brick_01", rough=0.85, tint=(0.95, 0.9, 0.82), normal=1.1)
M_TELHA = mat_foto("fc_telha", "red_slate_roof_tiles_01", rough=0.8, tint=(1.0, 0.75, 0.7), normal=1.0)
M_MAD = mat_foto("fc_madeira", "medieval_wood", rough=0.8, tint=(0.75, 0.6, 0.45))
M_FERRO = mat_flat("fc_ferro", (0.08, 0.08, 0.09), rough=0.45, metal=0.8)
M_PORTA = mat_flat("fc_porta", (0.03, 0.025, 0.03), rough=0.9)
M_EST = mat_flat("fc_estandarte", (0.1, 0.28, 0.75), rough=0.8)
M_OURO = mat_flat("fc_ouro", (0.85, 0.62, 0.16), rough=0.35, metal=0.8)
M_NUVEM = mat_flat("fc_nuvem", (0.96, 0.97, 1.0), rough=1.0)
M_FOLHA = mat_flat("fc_arbusto", (0.18, 0.45, 0.12), rough=0.85)
M_FLOR = [mat_flat(f"fc_flor_{i}", c, rough=0.6) for i, c in enumerate([(0.95, 0.2, 0.25), (1.0, 0.85, 0.1), (0.95, 0.95, 0.95)])]


def ilha(name, x0, x1, y0, y1, ztop, prof=10, seed=0.0):
    """Ilha flutuante: tampo de grama, camada de terra e fundo de rocha pendurado."""
    g = bloco(name + "_grama", (x0, y0, ztop - 0.6), (x1, y1, ztop), M_GRAMA, 0.25); uv_caixa(g, 6)
    t = bloco(name + "_terra", (x0 + 0.2, y0 + 0.2, ztop - 3), (x1 - 0.2, y1 - 0.2, ztop - 0.6), M_TERRA, 0.2); uv_caixa(t, 6)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    o = bola(name + "_rocha", (cx, cy, ztop - 3), 1.0, M_ROCHA, C, escala=((x1 - x0) / 2 * 0.95, (y1 - y0) / 2 * 0.95, prof),
             sub=4, amp=0.2, seed=seed)
    for v in o.data.vertices:
        if v.co.z > ztop - 3: v.co.z = ztop - 3
    uv_caixa(o, 6)
    for i in range(int((x1 - x0) * (y1 - y0) / 60)):   # arbustos e flores na borda
        bx, by = rnd.uniform(x0 + 1, x1 - 1), rnd.uniform(y0 + 1, y1 - 1)
        if abs(bx - cx) < (x1 - x0) * 0.3 and abs(by - cy) < (y1 - y0) * 0.35: continue
        sphere(f"{name}_arbusto_{i}", (bx, by, ztop + 0.4), rnd.uniform(0.8, 1.5), M_FOLHA, C, sub=2, scale=(1, 1, 0.75))
        for k in range(3):
            sphere(f"{name}_flor_{i}_{k}", (bx + rnd.uniform(-1.2, 1.2), by + rnd.uniform(-1.2, 1.2), ztop + 0.15), 0.22, rnd.choice(M_FLOR), C, sub=1)


ilha("ilha_inicio", -12, 12, -12, 14, 0.0, prof=9, seed=1.1)
# degraus de blocos flutuando
blocos = [(-4, 22, 1.5), (4, 30, 3.5), (-2, 38, 5.5), (6, 46, 4.0), (0, 70, 5.5)]
for i, (x, y, z) in enumerate(blocos):
    b = bloco(f"bloco_{i}", (x - 2.5, y - 2.5, z - 5), (x + 2.5, y + 2.5, z), M_BLOCO, 0.2); uv_caixa(b, 5)
# plataforma suspensa por correntes
p = bloco("plataforma_madeira", (-5, 52, 4.4), (5, 62, 5.0), M_MAD, 0.1); uv_caixa(p, 4)
for sx in (-4.5, 4.5):
    for sy in (52.5, 61.5):
        cyl(f"corrente_{sx}_{sy}", sx, sy, 5.0, 45, 0.12, 0.12, M_FERRO, C, seg=6)
# ilha do castelo
ilha("ilha_castelo", -32, 32, 80, 152, 6.0, prof=18, seed=3.7)
# castelo
Z = 6.0
mur = [bloco("castelo_frente_e", (-18, 120, Z), (-4.5, 124, Z + 18), M_TIJOLO, 0.15), bloco("castelo_frente_d", (4.5, 120, Z), (18, 124, Z + 18), M_TIJOLO, 0.15),
       bloco("castelo_frente_topo", (-4.5, 120, Z + 12), (4.5, 124, Z + 18), M_TIJOLO, 0.15),
       bloco("castelo_fundo", (-18, 140, Z), (18, 144, Z + 18), M_TIJOLO, 0.15),
       bloco("castelo_lado_e", (-18, 120, Z), (-14, 144, Z + 18), M_TIJOLO, 0.15), bloco("castelo_lado_d", (14, 120, Z), (18, 144, Z + 18), M_TIJOLO, 0.15)]
for o in mur: uv_caixa(o, 5)
for i in range(9):   # ameias
    x = -16 + i * 4
    uv_caixa(bloco(f"ameia_{i}", (x - 1, 120, Z + 18), (x + 1, 122, Z + 20), M_TIJOLO, 0.1), 5)
bloco("castelo_porta", (-4.5, 120.6, Z), (4.5, 121.0, Z + 12), M_PORTA, 0)
rodar(cyl("castelo_arco", 0, 0, -0.2, 0.2, 4.5, 4.5, M_PORTA, C, seg=24), rx=math.pi / 2, loc=(0, 120.8, Z + 12))
for (x, y) in [(-18, 120), (18, 120), (-18, 144), (18, 144)]:
    cyl(f"torre_{x}_{y}", x, y, Z, Z + 27, 4.2, 4.2, M_TIJOLO, C, seg=28); uv_caixa(bpy.data.objects[f"torre_{x}_{y}"], 5)
    cyl(f"torre_beiral_{x}_{y}", x, y, Z + 27, Z + 28, 5.0, 5.0, M_TIJOLO, C, seg=28)
    cyl(f"torre_telhado_{x}_{y}", x, y, Z + 28, Z + 40, 5.4, 0.05, M_TELHA, C, seg=28); uv_caixa(bpy.data.objects[f"torre_telhado_{x}_{y}"], 4)
    cyl(f"torre_mastro_{x}_{y}", x, y, Z + 40, Z + 45, 0.12, 0.12, M_FERRO, C, seg=8)
    bloco(f"torre_flamula_{x}_{y}", (x + 0.1, y - 0.05, Z + 43), (x + 3, y + 0.05, Z + 44.8), M_EST, 0)
    for k in range(4):
        a = k * math.pi / 2 + 0.4
        bloco(f"torre_janela_{x}_{y}_{k}", (x + 4.1 * math.cos(a) - 0.5, y + 4.1 * math.sin(a) - 0.5, Z + 18), (x + 4.1 * math.cos(a) + 0.5, y + 4.1 * math.sin(a) + 0.5, Z + 21), M_PORTA, 0.1)
for s in (-1, 1):
    bloco(f"estandarte_{s}", (s * 9 - 1.6, 119.7, Z + 4), (s * 9 + 1.6, 120.0, Z + 15), M_EST, 0)
    sphere(f"estandarte_emblema_{s}", (s * 9, 119.6, Z + 11), 0.9, M_OURO, C, sub=2, scale=(1, 0.2, 1))
# caminho de pedra até o portão
for i in range(8):
    uv_caixa(bloco(f"laje_{i}", (-2.5, 86 + i * 4, Z - 0.1), (2.5, 89.4 + i * 4, Z + 0.08), M_BLOCO, 0.1), 3)
empty("bandeira_slot", (8, 104, Z))
empty("slot_inicio", (0, 0, 0.0))
empty("slot_chegada_primo", (0, 96, Z))
# nuvens
for i in range(60):
    x, y = rnd.uniform(-160, 160), rnd.uniform(-80, 260)
    z = rnd.uniform(-45, -20) if rnd.random() < 0.7 else rnd.uniform(15, 40)
    if z > 0 and abs(x) < 45 and -20 < y < 160: continue
    for k in range(4):
        sphere(f"nuvem_{i}_{k}", (x + rnd.uniform(-8, 8), y + rnd.uniform(-5, 5), z + rnd.uniform(-1, 2)), rnd.uniform(5, 11), M_NUVEM, C, sub=2, scale=(1.4, 1, 0.55))
camera("cam_castelo_inicio", (8, -24, 8), (0, 60, 8), 60, CAMS)
camera("cam_castelo_portao", (14, 92, 9), (0, 125, 16), 62, CAMS)
camera("cam_castelo_aereo", (60, -40, 60), (0, 90, 0), 50, CAMS)
fim("Cenarios", "Fase do castelo de videogame (design próprio): ilhas flutuantes sobre as nuvens, blocos de pedra flutuando, plataforma suspensa, castelo de tijolo com torres de telhado vermelho e vaga da bandeira de chegada. 320 x 340.", ("jogo", "videogame", "castelo", "nuvens", "fase", "cenario"))
