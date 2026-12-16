# Materiais e utilitários medievais de dois_reinos.py (casas, cx, juntar, fotos PBR) para outros cenários. exec depois do _cab.py.
import random
from mathutils import Matrix, Euler, noise
exec(open(os.path.join(SCRIPTS, "inverno_lib.py"), encoding="utf-8").read())
_dr = open(os.path.join(SCRIPTS, "modelos", "dois_reinos.py"), encoding="utf-8").read()
rnd = random.Random(42)
exec("M_VERDE = " + _dr.split("M_VERDE = ", 1)[1].split("# ------------------------------------------------------------------ geografia", 1)[0])
exec(_dr[_dr.index("def f(x, y, esc"):_dr.index("def dist_seg")])
def altura(x, y): return 0.0                       # redefina no cenário
exec(_dr[_dr.index("def cx(name"):_dr.index("def vila(ld")])          # cx, juntar, pousar, cone, casa
