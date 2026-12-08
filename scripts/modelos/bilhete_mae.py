"""BILHETE DA MÃE (prop), em dois estados, cada um com a origem no próprio centro, deitado em z = 0:
- `bilhete_dobrado`: o papel dobrado em quatro (0,8 × 1,0), com camadas, a borda da dobra e `bilhete_fita`
  (fita adesiva translúcida, para ele aparecer grudado na escotilha).
- `bilhete_aberto`: a folha aberta (1,6 × 2,0) com as dobras em cruz em relevo e os cantos levemente erguidos.
  UV 0..1 na folha inteira (u em X, v em Y; o alto do texto fica em +Y). A letra da mãe é escrita no three.js:
  desenhe biblioteca/texturas/bilhete_mae/papel.png num canvas, escreva o texto por cima e use-o como `map`.
Uso: python scripts/modelos/bilhete_mae_texturas.py && blender -b --factory-startup --python scripts/modelos/bilhete_mae.py"""
NOME, NOME_COLECAO = "bilhete_mae", "PROP_BILHETE_MAE"
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "modelos", "_cab.py"), encoding="utf-8").read())
from mathutils import Matrix
TX = os.path.join(ROOT, "biblioteca", "texturas", "bilhete_mae")
M_PAPEL = mat_tex("bilhete_papel", os.path.join(TX, "papel.png"), rough=0.85)
M_PAPEL_D = mat_tex("bilhete_papel_dobrado", os.path.join(TX, "papel_dobrado.png"), rough=0.85)
M_BORDA = mat_flat("bilhete_borda", (0.86, 0.80, 0.66), rough=0.85)
M_FITA = mat_flat("bilhete_fita_mat", (0.95, 0.93, 0.82), rough=0.25, alpha=0.55)
for m in (M_PAPEL, M_PAPEL_D, M_BORDA, M_FITA):
    m.use_backface_culling = False

# ---- folha aberta ----
W, H, NX, NY = 1.6, 2.0, 16, 20
bm = bmesh.new()
vs = {}
for j in range(NY + 1):
    for i in range(NX + 1):
        x, y = -W / 2 + W * i / NX, -H / 2 + H * j / NY
        ax, ay = abs(x) / (W / 2), abs(y) / (H / 2)
        z = 0.012 + 0.06 * ax + 0.035 * (1 - ay)                      # vinco vale em X=0, crista em Y=0
        z += 0.10 * max(0.0, ax - 0.75) * max(0.0, ay - 0.6) * 8       # cantos erguidos
        vs[i, j] = bm.verts.new((x, y, z))
uvl = bm.loops.layers.uv.new("UVMap")
for j in range(NY):
    for i in range(NX):
        f = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
        for lp in f.loops:
            co = lp.vert.co; lp[uvl].uv = ((co.x + W / 2) / W, (co.y + H / 2) / H)
aberto = mesh_obj("bilhete_aberto", bm, M_PAPEL, C, smooth=True)
aberto.location = (1.3, 0, 0)

# ---- dobrado em quatro ----
w, h = 0.8, 1.0
pd = [bloco("d_camada1", (-w / 2, -h / 2, 0.0), (w / 2, h / 2, 0.012), M_BORDA, 0.004),
      bloco("d_camada2", (-w / 2 + 0.01, -h / 2 + 0.008, 0.012), (w / 2 - 0.006, h / 2 - 0.004, 0.024), M_BORDA, 0.004),
      bloco("d_camada3", (-w / 2 + 0.004, -h / 2 + 0.014, 0.024), (w / 2 - 0.012, h / 2 - 0.01, 0.036), M_BORDA, 0.004)]
topo = bloco("d_topo", (-w / 2 + 0.008, -h / 2 + 0.006, 0.036), (w / 2 - 0.004, h / 2 - 0.006, 0.046), M_PAPEL_D, 0.004)
uv_caixa01(topo, "xy"); pd.append(topo)
dob = cyl("d_dobra", 0, 0, -h / 2 + 0.004, h / 2 - 0.004, 0.023, mat=M_BORDA, c=C, seg=12)
dob.data.transform(Matrix.Translation((-w / 2 + 0.004, 0, 0.023)) @ Matrix.Rotation(math.pi / 2, 4, "X"))
pd.append(dob)
dobrado = join(pd, "bilhete_dobrado")
dobrado.location = (-0.9, 0, 0)
fita = bloco("bilhete_fita", (-0.12, -0.08, 0.046), (0.12, 0.62, 0.052), M_FITA, 0.0)
fita.data.transform(Matrix.Translation((0, h / 2 - 0.5, 0)))
fita.location = (-0.9, 0, 0)
fita.parent = dobrado; fita.location = (0, 0, 0)

fim("Props", "Bilhete da mãe em dois estados: bilhete_dobrado (dobrado em quatro, com fita adesiva bilhete_fita) e bilhete_aberto (folha 1,6 × 2,0 com vincos em cruz e UV 0..1 para escrever a letra no three.js sobre texturas/bilhete_mae/papel.png).",
    ("prop", "bilhete", "papel", "carta"))
