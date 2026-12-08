"""BUNKER E PÁTIO (cenário reutilizável): o abrigo dos sobreviventes, no mesmo sistema de coordenadas da `cidade_muralha`.
Área x −64..64, y −104..24. Barricada em volta (base de blocos jersey + chapas onduladas + sacos de areia + estacas), altura ~9;
trecho leste quebrável `bp_barreira_quebra_0..7` (x ≈ 62, y −44..−16), virado para o carro do alarme.
- Prédio do abrigo (oeste): x −60..−26, y −100..−62, altura 14; porta norte; dentro: beliches, mesa comprida com bancos,
  prateleiras com latas, lampiões (`bp_lampiao_luz_*`). Placa de contagem: vaga `placa_slot` na parede norte interna, frente −Y.
  Teto destacável `bp_teto_abrigo` (esconda para câmeras internas).
- Garagem (centro): x −22..22, y −100..−58, altura 18; portão de enrolar `bp_portao_garagem` (x −14..14, derrubável) virado
  para o norte; bancada, parede de ferramentas, pneus, tambores, guincho, manchas de óleo, luminárias `bp_luz_garagem_*`.
  Vaga do ônibus `onibus_slot` em (0, −79) (ônibus de frente para +Y: rotação Z = π no Blender). Teto destacável `bp_teto_garagem`.
- Depósito/horta (leste): caixa d'água, canteiros, varal, barraca.
- Pátio: piso intertravado, vaga da rampa `rampa_slot` em (0, −2) (a rampa sobe para +Y, borda em y 17), mini rampas do Léo
  (portas sobre caixotes), tambor de fogo, postes com lâmpadas `bp_lampada_*`, bancos, pneus.
Sólidos: `bp_*` (barricada, paredes, móveis). Uso: blender -b --factory-startup --python scripts/modelos/bunker_patio.py"""
NOME, NOME_COLECAO = "bunker_patio", "CENARIO_BUNKER_PATIO"
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cab.py"), encoding="utf-8").read())
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
rnd = random.Random(23)
M_PISO = mat_foto("bp_piso", "interlocking_concrete_pavers", rough=0.82, tint=(0.8, 0.79, 0.76), normal=0.8)
M_CONC = mat_foto("bp_concreto", "concrete", rough=0.85, tint=(0.72, 0.71, 0.68), normal=1.0)
M_CONC_PISO = mat_foto("bp_piso_garagem", "concrete_pavement", rough=0.8, tint=(0.7, 0.7, 0.7), normal=0.8)
M_REBOCO = mat_foto("bp_reboco", "white_plaster_rough_01", rough=0.85, tint=(0.82, 0.8, 0.72), normal=0.8)
M_TIJ = mat_foto("bp_tijolo", "red_brick", rough=0.85, tint=(0.9, 0.82, 0.74), normal=0.9)
M_MAD = mat_foto("bp_madeira", "wood_planks", rough=0.8, tint=(0.92, 0.82, 0.68), normal=0.8)
M_MAD_ESC = mat_foto("bp_madeira_esc", "dark_wooden_planks", rough=0.85, tint=(0.85, 0.75, 0.65), normal=0.8)
M_ASSOALHO = mat_foto("bp_assoalho", "plank_flooring", rough=0.8, tint=(0.85, 0.75, 0.62), normal=0.7)
M_JERSEY = mat_foto("bp_jersey", "concrete", rough=0.8, tint=(0.82, 0.8, 0.76), normal=0.8)
M_TERRA = mat_foto("bp_terra", "farm_soil", rough=0.9, tint=(0.85, 0.75, 0.6), normal=0.9)
CHAPAS = [mat_flat(f"bp_chapa_{k}", c, rough=0.5, metal=0.55, noise=0.18, noise_scale=0.4) for k, c in
          enumerate(((0.46, 0.47, 0.48), (0.50, 0.36, 0.24), (0.32, 0.40, 0.36), (0.55, 0.52, 0.45)))]
M_SACO = mat_flat("bp_saco_areia", (0.62, 0.55, 0.40), rough=0.9, noise=0.1, noise_scale=1.0)
M_ACO = mat_flat("bp_aco", (0.30, 0.31, 0.33), rough=0.4, metal=0.85)
M_PORTAO = mat_flat("bp_portao_mat", (0.48, 0.5, 0.52), rough=0.45, metal=0.7, noise=0.12, noise_scale=0.3)
M_PNEU = mat_flat("bp_pneu", (0.05, 0.05, 0.05), rough=0.85)
M_TAMBOR_A = mat_flat("bp_tambor_azul", (0.12, 0.3, 0.58), rough=0.45, metal=0.3)
M_TAMBOR_V = mat_flat("bp_tambor_verm", (0.62, 0.14, 0.1), rough=0.45, metal=0.3)
M_OLEO = mat_flat("bp_oleo", (0.03, 0.03, 0.035), rough=0.15)
M_LUZ = mat_flat("bp_luz_mat", (1, 0.95, 0.82), rough=0.2, emit=(1, 0.9, 0.7), emit_str=3.0)
M_LUZ_FRIA = mat_flat("bp_luz_fria_mat", (0.95, 0.98, 1.0), rough=0.2, emit=(0.9, 0.97, 1.0), emit_str=3.0)
M_FOGO = mat_flat("bp_fogo_mat", (1.0, 0.5, 0.1), rough=0.3, emit=(1.0, 0.45, 0.08), emit_str=4.0)
M_COLCHAO = mat_flat("bp_colchao", (0.72, 0.68, 0.6), rough=0.9)
M_COBERTOR = [mat_flat(f"bp_cobertor_{k}", c, rough=0.9) for k, c in enumerate(((0.55, 0.16, 0.14), (0.16, 0.3, 0.5), (0.3, 0.42, 0.22), (0.6, 0.48, 0.18)))]
M_LATA = mat_flat("bp_lata", (0.68, 0.68, 0.7), rough=0.3, metal=0.85)
M_LONA = mat_flat("bp_lona", (0.18, 0.38, 0.6), rough=0.7)
M_ROUPA = [mat_flat(f"bp_roupa_{k}", c, rough=0.85) for k, c in enumerate(((0.85, 0.82, 0.75), (0.7, 0.2, 0.18), (0.2, 0.35, 0.6), (0.9, 0.7, 0.2)))]
M_FOLHA = mat_flat("bp_folhagem", (0.22, 0.48, 0.16), rough=0.8, noise=0.2, noise_scale=1.5)
M_CAIXA_AGUA = mat_flat("bp_caixa_agua", (0.12, 0.35, 0.62), rough=0.4)
M_FERRAM = mat_flat("bp_ferramenta", (0.6, 0.62, 0.66), rough=0.3, metal=0.9)
M_PAINEL = mat_flat("bp_painel_ferram", (0.3, 0.45, 0.32), rough=0.7)
M_VIDRO = mat_flat("bp_vidro_sujo", (0.35, 0.42, 0.45), rough=0.2, alpha=1.0)

def bx(name, mn, mx, mat, bev=0.05, uv=None):
    o = box(name, mn, mx, mat, C, bev=bev, seg=2)
    if uv: uv_caixa(o, uv)
    return o

# ---------------- piso ----------------
bx("bp_piso_patio", (-64, -104, 0.0), (64, 24, 0.08), M_PISO, 0, uv=10)
for k in range(10):   # manchas de terra sobre o piso
    rodar(oval(f"bp_terra_{k}", rnd.uniform(3, 7), rnd.uniform(2, 4), 0.06, 0.11, M_TERRA, n=16, bev=0), rz=rnd.uniform(0, 3), loc=(rnd.uniform(-55, 55), rnd.uniform(-50, 15), 0))

# ---------------- barricada ----------------
def jersey(nome, x, y, rz, L=6.0):
    o = poly_prism(nome, [(-1.2, 0), (1.2, 0), (0.5, 1.2), (0.4, 2.8), (-0.4, 2.8), (-0.5, 1.2)], -L / 2, L / 2, M_JERSEY, C, axis="X")
    uv_caixa(o, 4); o.rotation_euler = (0, 0, rz); o.location = (x, y, 0.08); return o

def trecho(pref, a, b, quebravel=False):
    """barricada reta de a=(x,y) a b: jerseys + chapas onduladas em pé + sacos de areia + estacas"""
    ax, ay = a; bxx, byy = b; L = math.hypot(bxx - ax, byy - ay); rz = math.atan2(byy - ay, bxx - ax)
    n = max(1, int(L // 6)); objs = []
    for i in range(n):
        t = (i + 0.5) / n; x = ax + (bxx - ax) * t; y = ay + (byy - ay) * t
        objs.append(jersey(f"{pref}_jersey_{i}", x, y, rz, L / n - 0.1))
        ch = box(f"{pref}_chapa_{i}", (-L / n / 2 - 0.3, -0.12, 0), (L / n / 2 + 0.3, 0.12, 6.0 + rnd.uniform(-0.6, 0.8)), CHAPAS[rnd.randrange(4)], C, bev=0.03)
        for j in range(6):   # ondulação: frisos verticais
            fx = -L / n / 2 + (j + 0.5) * L / n / 6
            sub = box(f"{pref}_friso_{i}_{j}", (fx - 0.12, -0.2, 0.2), (fx + 0.12, 0.2, 5.6), ch.data.materials[0], C)
            ch = join([ch, sub], f"{pref}_chapa_{i}")
        ch.rotation_euler = (rnd.uniform(-0.04, 0.04), 0, rz); ch.location = (x, y, 2.6); objs.append(ch)
        for k in range(3):   # estacas inclinadas para fora no topo
            sx = (k - 1) * L / n / 3
            st = box(f"{pref}_estaca_{i}_{k}", (-0.15, -0.15, 0), (0.15, 0.15, 3.0), M_MAD_ESC, C, bev=0.04)
            st.rotation_euler = (0.5, 0, rz); st.location = (x + math.cos(rz) * sx, y + math.sin(rz) * sx, 8.0); objs.append(st)
    # sacos de areia na base, do lado de dentro
    for i in range(int(L // 2.2)):
        t = (i + 0.5) / int(L // 2.2); x = ax + (bxx - ax) * t; y = ay + (byy - ay) * t
        nx, ny = -math.sin(rz), math.cos(rz)
        for lay in range(2):
            o = bola(f"{pref}_saco_{i}_{lay}", (x - nx * 2.0, y - ny * 2.0, 0.55 + lay * 0.9), 1.0, M_SACO, C, escala=(1.1, 0.6, 0.45), sub=2, amp=0.12, seed=i + lay * 7)
            o.rotation_euler = (0, 0, rz); objs.append(o)
    if not quebravel:
        join(objs, pref)
    return objs

trecho("bp_barricada_norte", (-64, 21), (64, 21))
trecho("bp_barricada_oeste", (-63, -104), (-63, 21))
trecho("bp_barricada_sul", (-64, -105), (64, -105))
trecho("bp_barricada_leste_a", (63, -104), (63, -44))
trecho("bp_barricada_leste_b", (63, -16), (63, 21))
# trecho quebrável (separado em 8 peças soltas)
q = trecho("bp_barreira_tmp", (63, -44), (63, -16), quebravel=True)
grupos = [[] for _ in range(8)]
bpy.context.view_layer.update()
for o in q:
    vs = o.data.vertices
    cy = sum((o.matrix_world @ v.co).y for v in vs) / max(1, len(vs))
    grupos[min(7, max(0, int((cy + 44) / 28 * 8)))].append(o)
for k, g in enumerate(grupos):
    if g: join(g, f"bp_barreira_quebra_{k}")

# ---------------- prédio do abrigo (oeste) ----------------
X0, X1, Y0, Y1, H = -60.0, -26.0, -100.0, -62.0, 14.0
E = 1.0
bx("bp_abrigo_piso", (X0, Y0, 0.08), (X1, Y1, 0.4), M_ASSOALHO, 0, uv=6)
bx("bp_abrigo_parede_s", (X0, Y0, 0), (X1, Y0 + E, H), M_TIJ, 0.05, uv=8)
bx("bp_abrigo_parede_o", (X0, Y0, 0), (X0 + E, Y1, H), M_TIJ, 0.05, uv=8)
bx("bp_abrigo_parede_l", (X1 - E, Y0, 0), (X1, Y1, H), M_TIJ, 0.05, uv=8)
# parede norte com porta (x −46..−40) e duas janelas gradeadas
for nm, a, b in (("n0", X0, -46.0), ("n1", -40.0, X1)):
    bx(f"bp_abrigo_parede_{nm}", (a, Y1 - E, 0), (b, Y1, H), M_TIJ, 0.05, uv=8)
bx("bp_abrigo_verga", (-46, Y1 - E, 9.5), (-40, Y1, H), M_TIJ, 0.05, uv=8)
bx("bp_abrigo_porta", (-45.9, Y1 - 0.4, 0.4), (-43.0, Y1 - 0.1, 9.4), M_MAD_ESC, 0.04, uv=4)   # folha entreaberta
for k, x in enumerate((-55, -32)):
    bx(f"bp_abrigo_janela_{k}", (x - 2.5, Y1 - 0.55, 5.5), (x + 2.5, Y1 - 0.45, 9.5), M_VIDRO, 0)
    for j in range(5):
        bx(f"bp_abrigo_grade_{k}_{j}", (x - 2.3 + j * 1.15 - 0.08, Y1 - 1.2, 5.5), (x - 2.3 + j * 1.15 + 0.08, Y1 - 1.05, 9.5), M_ACO, 0)
# reboco interno (lado de dentro das paredes)
bx("bp_abrigo_reboco_n", (X0 + E, Y1 - E - 0.05, 0.4), (X1 - E, Y1 - E, H), M_REBOCO, 0, uv=8)
bx("bp_abrigo_reboco_s", (X0 + E, Y0 + E, 0.4), (X1 - E, Y0 + E + 0.05, H), M_REBOCO, 0, uv=8)
bx("bp_teto_abrigo", (X0 - 0.6, Y0 - 0.6, H), (X1 + 0.6, Y1 + 0.6, H + 0.8), M_CONC, 0.05, uv=8)
# placa (vaga): parede norte interna, entre a porta e a janela leste, frente −Y
slot = bpy.data.objects.new("placa_slot", None); slot.location = (-35.0, Y1 - E - 0.06, 3.0); C.objects.link(slot)
# beliches (4) junto à parede sul
for k, x in enumerate((-56, -50, -44, -38)):
    for lvl, z in enumerate((1.6, 6.0)):
        bx(f"bp_beliche_estrado_{k}_{lvl}", (x - 2.2, Y0 + 1.4, z), (x + 2.2, Y0 + 8.6, z + 0.35), M_MAD, 0.04, uv=3)
        bx(f"bp_beliche_colchao_{k}_{lvl}", (x - 2.0, Y0 + 1.6, z + 0.35), (x + 2.0, Y0 + 8.4, z + 1.0), M_COLCHAO, 0.2)
        bx(f"bp_beliche_cobertor_{k}_{lvl}", (x - 2.05, Y0 + 4.0, z + 0.9), (x + 2.05, Y0 + 8.45, z + 1.15), M_COBERTOR[(k + lvl) % 4], 0.15)
    for sx in (-1, 1):
        for sy in (Y0 + 1.5, Y0 + 8.5):
            bx(f"bp_beliche_pe_{k}_{sx}_{sy}", (x + sx * 2.1 - 0.2, sy - 0.2, 0.4), (x + sx * 2.1 + 0.2, sy + 0.2, 8.6), M_MAD_ESC, 0.03)
# mesa comprida com bancos no meio
bx("bp_mesa_tampo", (-56, -82, 3.4), (-30, -78, 3.8), M_MAD, 0.05, uv=4)
for x in (-55, -31):
    for y in (-81.5, -78.5):
        bx(f"bp_mesa_pe_{x}_{y}", (x - 0.25, y - 0.25, 0.4), (x + 0.25, y + 0.25, 3.4), M_MAD_ESC, 0.03)
for y in (-84.5, -75.5):
    bx(f"bp_banco_{y}", (-55, y - 0.8, 2.0), (-31, y + 0.8, 2.3), M_MAD, 0.04, uv=4)
    for x in (-54, -32):
        bx(f"bp_banco_pe_{y}_{x}", (x - 0.2, y - 0.6, 0.4), (x + 0.2, y + 0.6, 2.0), M_MAD_ESC, 0.03)
# prateleiras com latas na parede oeste
for lvl in range(4):
    z = 2.0 + lvl * 2.6
    bx(f"bp_prat_{lvl}", (X0 + E, -90, z), (X0 + E + 1.8, -70, z + 0.25), M_MAD, 0.03, uv=4)
    for k in range(9):
        cyl(f"bp_lata_{lvl}_{k}", X0 + E + 0.9, -89 + k * 2.1, z + 0.25, z + 1.3, 0.38, mat=M_LATA, c=C, seg=12)
# lampiões pendurados
for k, (x, y) in enumerate(((-50, -80), (-36, -80), (-44, -70))):
    tube(f"bp_lampiao_fio_{k}", [(x, y, H), (x, y, 10.5)], 0.03, M_ACO, C)
    cyl(f"bp_lampiao_corpo_{k}", x, y, 9.4, 10.5, 0.35, mat=M_ACO, c=C, seg=12)
    sphere(f"bp_lampiao_luz_{k}", (x, y, 9.8), 0.32, M_LUZ, C, sub=2)

# ---------------- garagem (centro) ----------------
G0, G1, GY0, GY1, GH = -22.0, 22.0, -100.0, -58.0, 18.0
bx("bp_garagem_piso", (G0, GY0, 0.08), (G1, GY1, 0.3), M_CONC_PISO, 0, uv=8)
bx("bp_garagem_parede_s", (G0, GY0, 0), (G1, GY0 + E, GH), M_CONC, 0.05, uv=10)
bx("bp_garagem_parede_o", (G0, GY0, 0), (G0 + E, GY1, GH), M_CONC, 0.05, uv=10)
bx("bp_garagem_parede_l", (G1 - E, GY0, 0), (G1, GY1, GH), M_CONC, 0.05, uv=10)
bx("bp_garagem_frente_o", (G0, GY1 - E, 0), (-14, GY1, GH), M_CONC, 0.05, uv=10)
bx("bp_garagem_frente_l", (14, GY1 - E, 0), (G1, GY1, GH), M_CONC, 0.05, uv=10)
bx("bp_garagem_verga", (-14, GY1 - E, 14), (14, GY1, GH), M_CONC, 0.05, uv=10)
bx("bp_garagem_caixa_portao", (-14.5, GY1 - 2.2, 14), (14.5, GY1 - E, 15.6), M_ACO, 0.1)
por = [box("bp_portao_base", (-14, -0.15, 0), (14, 0.15, 13.9), M_PORTAO, C, bev=0.03)]
for k in range(22):
    z = 0.3 + k * 0.62
    por.append(box(f"bp_portao_lam_{k}", (-14, -0.3, z), (14, -0.12, z + 0.18), M_PORTAO, C))
po = join(por, "bp_portao_garagem"); po.location = (0, GY1 - 0.4, 0.3)
bx("bp_teto_garagem", (G0 - 0.6, GY0 - 0.6, GH), (G1 + 0.6, GY1 + 0.6, GH + 0.8), M_CONC, 0.05, uv=10)
for k, x in enumerate((-12, 0, 12)):   # luminárias tubulares
    bx(f"bp_luz_garagem_caixa_{k}", (x - 0.5, -92, GH - 1.2), (x + 0.5, -66, GH - 0.8), M_ACO, 0.03)
    bx(f"bp_luz_garagem_{k}", (x - 0.35, -91.6, GH - 1.35), (x + 0.35, -66.4, GH - 1.15), M_LUZ_FRIA, 0)
slot = bpy.data.objects.new("onibus_slot", None); slot.location = (0, -79, 0.3); slot.rotation_euler = (0, 0, math.pi); C.objects.link(slot)
# bancada + parede de ferramentas (oeste), pneus e tambores (leste), guincho
bx("bp_bancada", (G0 + E, -96, 3.4), (G0 + E + 3.5, -72, 3.9), M_MAD, 0.05, uv=4)
bx("bp_bancada_base", (G0 + E, -96, 0.3), (G0 + E + 3.3, -72, 3.4), M_ACO, 0.05)
bx("bp_painel_ferram", (G0 + E, -95, 5.0), (G0 + E + 0.15, -73, 11.0), M_PAINEL, 0.02)
for k in range(14):
    y = -94 + k * 1.5; L = rnd.uniform(1.2, 2.6)
    bx(f"bp_ferram_{k}", (G0 + E + 0.15, y - 0.12, 8.5 - L), (G0 + E + 0.35, y + 0.12, 8.5), M_FERRAM, 0.02)
for k in range(5):
    y = -92 + k * 3.2
    for j in range(rnd.randint(2, 4)):
        cyl(f"bp_garagem_pneu_{k}_{j}", G1 - E - 2.0, y, 0.3 + j * 0.85, 0.3 + j * 0.85 + 0.8, 1.4, mat=M_PNEU, c=C, seg=18)
for k, (x, y) in enumerate(((17, -72), (14.6, -71), (17, -69))):
    cyl(f"bp_garagem_tambor_{k}", x, y, 0.3, 3.3, 1.0, mat=(M_TAMBOR_V if k % 2 else M_TAMBOR_A), c=C, seg=18)
gu = [bx("bp_guincho_base", (-17, -64, 0.3), (-13, -62, 0.8), M_ACO, 0.03), bx("bp_guincho_mastro", (-15.4, -63.4, 0.8), (-14.6, -62.6, 10), M_ACO, 0.03),
      bx("bp_guincho_braco", (-15.4, -70, 9.4), (-14.6, -62.6, 10.2), M_ACO, 0.03)]
tube("bp_guincho_corrente", [(-15, -69.5, 9.4), (-15, -69.5, 5.5)], 0.06, M_FERRAM, C)
for k in range(6):
    rodar(oval(f"bp_oleo_{k}", rnd.uniform(1, 3), rnd.uniform(0.8, 2), 0.3, 0.32, M_OLEO, n=14, bev=0), rz=rnd.uniform(0, 3), loc=(rnd.uniform(-8, 8), rnd.uniform(-96, -62), 0))

# ---------------- leste: horta, caixa d'água, varal, barraca ----------------
cyl("bp_caixa_agua", 45, -90, 6.0, 12.0, 4.0, mat=M_CAIXA_AGUA, c=C, seg=28)
for sx in (-3, 3):
    for sy in (-3, 3):
        bx(f"bp_caixa_pe_{sx}_{sy}", (45 + sx - 0.3, -90 + sy - 0.3, 0), (45 + sx + 0.3, -90 + sy + 0.3, 6.0), M_ACO, 0.03)
for k in range(4):
    y = -82 + k * 6
    bx(f"bp_canteiro_{k}", (30, y, 0), (56, y + 4, 1.4), M_MAD, 0.04, uv=4)
    bx(f"bp_canteiro_terra_{k}", (30.4, y + 0.4, 1.0), (55.6, y + 3.6, 1.45), M_TERRA, 0, uv=4)
    for j in range(8):
        sphere(f"bp_horta_{k}_{j}", (31.6 + j * 3.1, y + 2, 1.9), 0.75, M_FOLHA, C, sub=2, scale=(1, 1, 0.7))
for x in (30, 56):
    bx(f"bp_varal_poste_{x}", (x - 0.15, -60.15, 0), (x + 0.15, -59.85, 7.0), M_MAD_ESC, 0.03)
tube("bp_varal_fio", [(30, -60, 6.8), (43, -60, 6.2), (56, -60, 6.8)], 0.03, M_ACO, C)
for k in range(7):
    x = 32 + k * 3.4; z = 6.6 - 0.6 * math.sin(math.pi * (x - 30) / 26)
    bx(f"bp_roupa_{k}", (x - 1.0, -60.05, z - 2.6), (x + 1.0, -59.95, z), M_ROUPA[k % 4], 0)
pr = [(-6, -4), (6, -4), (0, 4)]
for k, (bxx, byy) in enumerate(((44, -46), (52, -30))):
    o = poly_prism(f"bp_barraca_{k}", [(-4.5, 0), (4.5, 0), (0, 5.0)], -4.0, 4.0, M_LONA, C, axis="Y")
    o.location = (bxx, byy, 0.08)

# ---------------- pátio ----------------
slot = bpy.data.objects.new("rampa_slot", None); slot.location = (0, -2, 0.08); C.objects.link(slot)
# mini rampas do Léo: portas apoiadas em caixotes
for k, (x, y, rz) in enumerate(((-36, -30, 0.4), (36, -20, -0.5), (-40, 0, 1.4))):
    o = bx(f"bp_minirampa_porta_{k}", (-1.6, -4.0, -0.15), (1.6, 4.0, 0.15), M_MAD_ESC, 0.04, uv=3)
    o.rotation_euler = (math.radians(14), 0, rz); o.location = (x, y, 1.2)
    cx, cy = x + 3.2 * math.sin(-rz), y + 3.2 * math.cos(rz)
    bx(f"bp_minirampa_caixote_{k}", (cx - 1.2, cy - 1.2, 0.08), (cx + 1.2, cy + 1.2, 2.0), M_MAD, 0.05, uv=2)
# tambor de fogo
cyl("bp_tambor_fogo", -22, -44, 0.08, 3.2, 1.1, mat=M_TAMBOR_V, c=C, seg=18)
for k in range(5):
    rodar(cyl(f"bp_chama_{k}", 0, 0, 0, 1.2 + k * 0.2, 0.5 - k * 0.07, 0.0, M_FOGO, C, seg=8), loc=(-22 + rnd.uniform(-0.4, 0.4), -44 + rnd.uniform(-0.4, 0.4), 3.1))
# postes com lâmpadas e fiação
for k, (x, y) in enumerate(((-50, -40), (50, -40), (-50, 10), (50, 10))):
    bx(f"bp_poste_{k}", (x - 0.3, y - 0.3, 0), (x + 0.3, y + 0.3, 13), M_MAD_ESC, 0.04)
    bx(f"bp_poste_braco_{k}", (x - 0.2, y - 0.2, 12.4), (x + 0.2 + (2 if x < 0 else -2) * 0, y + 0.2, 12.8), M_MAD_ESC, 0.03)
    sphere(f"bp_lampada_{k}", (x, y, 12.2), 0.45, M_LUZ, C, sub=2)
tube("bp_fiacao", [(-50, 10, 12.8), (-25, 10, 11.5), (0, 10, 11.2), (25, 10, 11.5), (50, 10, 12.8)], 0.05, M_ACO, C)
for k in range(10):   # lâmpadas no fio
    x = -45 + k * 10; z = 11.2 + 0.8 * (abs(x) / 50) ** 2 - 0.25
    sphere(f"bp_lampada_fio_{k}", (x, 10, z), 0.22, M_LUZ, C, sub=1)
# bancos, pneus, caixotes, sacos espalhados
for k, (x, y, rz) in enumerate(((-30, -50, 0), (30, -50, 0), (-46, -20, 1.57))):
    o = bx(f"bp_banco_patio_{k}", (-3, -0.7, 1.6), (3, 0.7, 2.0), M_MAD, 0.04, uv=3); o.rotation_euler = (0, 0, rz); o.location = (x, y, 0)
for k in range(10):
    x = rnd.choice((-1, 1)) * rnd.uniform(14, 58); y = rnd.uniform(-54, 16)
    if abs(x) < 16: continue
    if rnd.random() < 0.5:
        for j in range(rnd.randint(1, 3)):
            cyl(f"bp_pneu_patio_{k}_{j}", x, y, 0.08 + j * 0.8, 0.08 + j * 0.8 + 0.75, 1.3, mat=M_PNEU, c=C, seg=16)
    else:
        s = rnd.uniform(1.6, 2.6); bx(f"bp_caixote_patio_{k}", (x - s / 2, y - s / 2, 0.08), (x + s / 2, y + s / 2, s), M_MAD, 0.05, uv=2)

# ---------------- câmeras de revisão ----------------
CC = coll("CAM_BUNKER_PATIO")
def add_cam(name, loc, alvo, fov=60):
    cd = bpy.data.cameras.new(name); cd.angle = math.radians(fov)
    co = bpy.data.objects.new(name, cd); CC.objects.link(co); co.location = Vector(loc)
    co.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
add_cam("cam_bp_patio", (30, -50, 6), (0, 0, 6), 62)
add_cam("cam_bp_aereo", (90, -150, 80), (0, -40, 0), 55)
add_cam("cam_bp_abrigo", (-30, -95, 6), (-40, -64, 5), 70)
add_cam("cam_bp_garagem", (-18, -96, 7), (5, -62, 6), 68)
fim("Cenarios", "Bunker dos sobreviventes: barricada com trecho quebrável, abrigo com beliches e vaga da placa, garagem com portão derrubável e vaga do ônibus, horta, pátio com vaga da rampa. Mesmo sistema da cidade_muralha.", ("cenario", "bunker", "patio", "garagem", "zumbi"))
