exec(open(LIB, encoding="utf-8").read())
random.seed(7)
clear_coll("Rua")
C = coll("Rua")

M_ASF = mat_pbr("asfalto", "asphalt_02", tile=24, val=0.85, sat=0.6, bump=0.3)
M_CALC = mat_pbr("calcada", "concrete_pavement", tile=10, val=1.15, sat=0.4, bump=0.4)
M_GUIA = mat_pbr("guia", "concrete", tile=6, val=1.25, sat=0.3, bump=0.3)
M_GRAMA = mat_pbr("grama", "leafy_grass", tile=9, tint=(0.30, 0.62, 0.12), tint_fac=1.0, sat=0.25, val=1.9, bump=0.5)
M_BRANCO = mat_flat("tinta_branca", (0.85, 0.85, 0.83), rough=0.55, noise=0.06, noise_scale=0.8)
M_AMAR = mat_flat("tinta_amarela", (0.95, 0.66, 0.06), rough=0.55, noise=0.06, noise_scale=0.8)

R = 600
plane("chao_grama", (-R, -R), (R, R), -0.05, M_GRAMA, C)
# rua principal (ao longo de X) e duas transversais
plane("rua", (-R, -12), (R, 12), 0.0, M_ASF, C)
for xr in (-140, 140):
    plane(f"rua_t{xr}", (xr - 12, -R), (xr + 12, -12), 0.0, M_ASF, C)
    plane(f"rua_tn{xr}", (xr - 12, 12), (xr + 12, R), 0.0, M_ASF, C)

# faixas
def stripe(name, x0, x1, y0, y1, m):
    box(name, (x0, y0, 0.0), (x1, y1, 0.03), m, C)

gaps = [(-9, 9), (-152, -128), (128, 152)]
def segs(a, b):
    out, cur = [], a
    for g0, g1 in sorted(gaps):
        if g1 <= cur or g0 >= b:
            continue
        if g0 > cur:
            out.append((cur, g0))
        cur = max(cur, g1)
    if cur < b:
        out.append((cur, b))
    return out

for i, (a, b) in enumerate(segs(-R, R)):
    stripe(f"amarela_a{i}", a, b, 0.25, 0.6, M_AMAR)
    stripe(f"amarela_b{i}", a, b, -0.6, -0.25, M_AMAR)
    stripe(f"borda_n{i}", a, b, 10.6, 11.0, M_BRANCO)
    stripe(f"borda_s{i}", a, b, -11.0, -10.6, M_BRANCO)

# faixa de pedestres em frente à escola (listras largas atravessando a rua)
for k in range(9):
    y0 = -10.2 + k * 2.4
    stripe(f"zebra{k}", -6.5, 6.5, y0, y0 + 1.3, M_BRANCO)
for sx in (-7.4, 7.0):
    stripe(f"zebra_lado{sx}", sx, sx + 0.4, -11, 11, M_BRANCO)
# linha de retenção
for sx, sgn in ((-24, 1), (24, -1)):
    pass

# calçadas + guias (dos dois lados)
for sgn in (1, -1):
    y_in, y_out = 12 * sgn, 23 * sgn
    lo, hi = min(y_in, y_out), max(y_in, y_out)
    for xa, xb in [(-R, -152), (-128, 128), (152, R)]:
        box(f"calcada{sgn}_{xa}", (xa, lo, 0.0), (xb, hi, 0.55), M_CALC, C)
        gy = (12, 12.7) if sgn > 0 else (-12.7, -12)
        box(f"guia{sgn}_{xa}", (xa, gy[0], 0.0), (xb, gy[1], 0.62), M_GUIA, C, bev=0.12)
# calçadas das transversais
for xr in (-140, 140):
    for sx in (1, -1):
        x_in, x_out = xr + 12 * sx, xr + 21 * sx
        lo, hi = min(x_in, x_out), max(x_in, x_out)
        box(f"calc_t{xr}{sx}n", (lo, 23, 0), (hi, R, 0.55), M_CALC, C)
        box(f"calc_t{xr}{sx}s", (lo, -R, 0), (hi, -23, 0.55), M_CALC, C)

result = {"objs": len(C.objects)}
