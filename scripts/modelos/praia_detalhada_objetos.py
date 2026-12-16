# Objetos da PRAIA DETALHADA (executado de dentro de praia_detalhada.py).
RX = lambda a: Matrix.Rotation(a, 3, "X"); RY = lambda a: Matrix.Rotation(a, 3, "Y"); RZ = lambda a: Matrix.Rotation(a, 3, "Z")
H = h_terreno
CORES = [VERM, AZUL, AMAR, VERDE, LARANJA, ROSA, TURQ]


def guarda_sol(nome, x, y, a, b, incl=.10, rz=0.0):
    p = Malha(); p.tubo([(0, 0, -1), (0, 0, 9.5)], .13, BRANCO, 10); p.tubo([(0, 0, 4.6), (0, 0, 4.95)], .2, CINZA, 10); p.torno([(1.15, -.05), (.95, .22), (.35, .5), (0, .55)], A_PIS, 18)
    for k in range(8): t = math.tau * (k + .5) / 8; p.tubo([(0, 0, 7.7), (math.cos(t) * 2.5, math.sin(t) * 2.5, 8.62)], .035, CINZA, 4)
    l = Malha(3); G, N = 8, 6; R0 = 5.1
    def pt(r, u):                                    # gomo esticado entre varetas, cede no meio
        k = u * G; s = math.sin(math.pi * (k % 1)); rr = R0 * r * (1 - .075 * s * r); return V3((rr * math.cos(math.tau * u), rr * math.sin(math.tau * u), 9.75 - 1.75 * r ** 1.7 - .20 * s * r))
    for k in range(G):
        mt = a if k % 2 else b
        for j in range(4):
            u0, u1 = (k + j / 4) / G, (k + (j + 1) / 4) / G
            for i in range(N):
                r0, r1 = i / N, (i + 1) / N; q = [pt(r0, u0), pt(r1, u0), pt(r1, u1), pt(r0, u1)]; l.face(q if i else [q[0], q[1], q[2]], mt)
            e0, e1 = pt(1, u0), pt(1, u1); d0, d1 = .62 + .16 * math.cos(math.tau * j / 4 * 2), .62 + .16 * math.cos(math.tau * (j + 1) / 4 * 2); l.face([e0, e0 * 1.0 - V3((0, 0, d0)), e1 - V3((0, 0, d1)), e1], mt)   # bainha
    l.bola((0, 0, 9.95), .24, a, 2)
    for m in (a, b): m.use_backface_culling = False
    z = H(x, y); rot = (incl, 0, rz); p.obj(nome + "_poste", (x, y, z), rot=rot); l.obj(nome + "_lona", (x, y, z), rot=rot, ang=30)


def toalha(nome, x, y, rz, i):
    m = Malha(); nx, ny = 8, 14; z0 = H(x, y); c, s = math.cos(rz), math.sin(rz)
    def P(i_, j): u, v = -2.1 + 4.2 * i_ / nx, -3.9 + 7.8 * j / ny; X, Y = x + u * c - v * s, y + u * s + v * c; return V3((X - x, Y - y, H(X, Y) - z0 + .10 + .07 * math.sin(u * 2.3 + i) * math.sin(v * 1.4 + i)))
    for a in range(nx):
        for b in range(ny): m.face([P(a, b), P(a + 1, b), P(a + 1, b + 1), P(a, b + 1)], LONA[i % 4], [(b / ny, a / nx), (b / ny, (a + 1) / nx), ((b + 1) / ny, (a + 1) / nx), ((b + 1) / ny, a / nx)])
    for b in (0, ny):
        for a in range(nx * 4): p = P(a / 4, b); d = V3((-s, c, 0)) * (.28 if b else -.28); q = V3((c, s, 0)) * .05; m.face([p - q, p + q, p + d + q * .5, p + d - q * .5], BRANCO)
    BRANCO.use_backface_culling = False; m.obj(nome, (x, y, z0), ang=180)


def cadeira(nome, x, y, rz, i):
    m = Malha(2.2); W = 1.25
    for sx in (-W, W):
        m.tubo([(sx, -1.9, 0), (sx, 1.0, 1.9), (sx, 1.25, 2.1)], .085, MAD, 8); m.tubo([(sx, 1.5, 0), (sx, -1.5, 1.35), (sx, -1.6, 1.4)], .085, MAD, 8); m.tubo([(sx, .55, 1.05), (sx, 2.15, 4.3)], .085, MAD, 8); m.caixa((sx - .17, -1.2, 2.0), (sx + .17, 1.35, 2.13), MAD, .04); m.tubo([(sx, -1.1, 1.1), (sx, -1.1, 2.0)], .07, MAD, 6)
    for p in ((-1.5, 1.35), (.6, 1.05), (2.1, 4.2)): m.tubo([(-W, p[0], p[1]), (W, p[0], p[1])], .08, MAD, 8)
    L = [(-1.5, 1.42), (-.8, 1.05), (0, .92), (.6, 1.1), (1.0, 1.9), (1.55, 3.0), (2.1, 4.25)]
    for k in range(len(L) - 1): (a, b), (c, d) = L[k], L[k + 1]; m.face([(-1.12, a, b), (1.12, a, b), (1.12, c, d), (-1.12, c, d)], LONA[i % 4], [(0, k / 6), (.6, k / 6), (.6, (k + 1) / 6), (0, (k + 1) / 6)])
    m.obj(nome, (x, y, H(x, y) - .05), rz)


def isopor(nome, x, y, rz, cor):
    m = Malha(); m.caixa((-1.5, -1, 0), (1.5, 1, 1.75), cor, .16); m.caixa((-1.6, -1.1, 1.72), (1.6, 1.1, 2.12), BRANCO, .13); m.caixa((-1.53, -1.03, .78), (1.53, 1.03, .98), BRANCO, .03)
    m.tubo([(-1.62, -.65, 1.45), (-1.62, -.65, 2.65), (-1.62, .65, 2.65), (-1.62, .65, 1.45)], .07, BRANCO, 6)
    for k, (a, b) in enumerate(((-.6, -.2), (.2, .25), (.75, -.3))): m.torno([(.0, 0), (.22, 0), (.22, .62), (.09, .82), (.09, 1.05), (0, 1.05)], (VERDE, LARANJA, TURQ)[k], 10, (a + 3.0, b, .02))
    m.obj(nome, (x, y, H(x, y) - .08), rz)


def prancha(nome, x, y, rz, cor, deitada=False):
    m = Malha(); n, L = 22, 7.6; w = lambda t: 1.02 * math.sin(math.pi * min(1, (t * .93 + .07))) ** .55 * (1 - .12 * t); an = []
    for k in range(n + 1):
        t = k / n; ww = max(.02, w(t)); zz = L * t; r = .55 * max(0, t - .72) ** 1.6 + .10 * max(0, .15 - t); e = .16 * math.sin(math.pi * (t * .9 + .05)) + .01; an.append([V3((ww * a, b * e + r, zz)) for a, b in ((-1, 0), (-.8, .8), (-.28, 1), (.28, 1), (.8, .8), (1, 0), (.8, -.8), (.28, -1), (-.28, -1), (-.8, -.8))])
    for k in range(n):
        for j in range(10): m.face([an[k][j], an[k][(j + 1) % 10], an[k + 1][(j + 1) % 10], an[k + 1][j]], cor if j in (2, 7) or .30 < k / n < .40 else BRANCO)
    for sx in (-.45, 0, .45): m.face([(sx, .12, .5), (sx, .12, 1.25), (sx, .78, .45), (sx, .7, .25)], PRETO)
    PRETO.use_backface_culling = False; z = H(x, y); m.obj(nome, (x, y, z + .25) if deitada else (x, y, z - .9), rot=(-math.pi / 2 + .03, 0, rz) if deitada else (.14, 0, rz), ang=50)


def bola(nome, x, y):
    m = Malha(); r = .95; S, T = 24, 12
    for i in range(T):
        for k in range(S):
            P = lambda a, b: V3((r * math.sin(math.pi * a / T) * math.cos(math.tau * b / S), r * math.sin(math.pi * a / T) * math.sin(math.tau * b / S), r * math.cos(math.pi * a / T))); q = [P(i, k), P(i + 1, k), P(i + 1, k + 1), P(i, k + 1)]; mt = BRANCO if i == 0 or i == T - 1 else (VERM, BRANCO, AZUL, BRANCO, AMAR, BRANCO)[k // 4]
            m.face(q[:3] if i == 0 else ([q[0], q[1], q[3]] if i == T - 1 else q), mt)
    m.obj(nome, (x, y, H(x, y) + r - .08), rot=(.5, .3, .4), ang=180)


AREIA_M = mat("pd_areia_castelo", "areia_cor.jpg", "areia_vento_nor.jpg", .9, (.72, .62, .50))
def castelo(nome, x, y, e=1.0):
    m = Malha(5); m.torno([(4.2, -.2), (3.3, .5), (2.7, .9), (2.6, 1.0), (0, 1.02)], AREIA_M, 26)
    def torre(cx, cy, r, h, z=.9, cone=False):
        m.torno([(r * 1.12, z), (r, z + .3), (r * .9, z + h), (r * 1.15, z + h + .12), (r * 1.15, z + h + .38), (r * .85, z + h + .38), (r * .85, z + h + .2), (0, z + h + .2)], AREIA_M, 16, (cx, cy, 0))
        if cone: m.torno([(r * .95, z + h + .3), (.05, z + h + 1.9), (0, z + h + 1.9)], AREIA_M, 14, (cx, cy, 0))
        else:
            for k in range(6): t = math.tau * k / 6; m.caixa((cx + math.cos(t) * r - .13, cy + math.sin(t) * r - .13, z + h + .3), (cx + math.cos(t) * r + .13, cy + math.sin(t) * r + .13, z + h + .68), AREIA_M, .03)
    for k in range(4):
        t = math.pi / 2 * k + .4; a = V3((1.95 * math.cos(t), 1.95 * math.sin(t), 0)); b = V3((1.95 * math.cos(t + math.pi / 2), 1.95 * math.sin(t + math.pi / 2), 0)); torre(a.x, a.y, .62, 1.7, cone=k % 2 == 0); c = (a + b) / 2; d = (b - a).length / 2; m.caixa((c.x - d, c.y - .2, .9), (c.x + d, c.y + .2, 2.0), AREIA_M, .05, RZ(t + math.pi * .75))
    torre(0, 0, .95, 2.5, cone=True); m.tubo([(0, 0, 5.1), (0, 0, 6.7)], .04, MAD, 6); m.face([(0, 0, 6.7), (0, 0, 6.0), (1.0, .12, 6.3)], VERM); VERM.use_backface_culling = False
    m.torno([(0, .0), (.62, 0), (.82, 1.25), (.9, 1.25), (.9, 1.35), (.78, 1.35), (.6, .1), (0, .1)], AMAR, 18, (4.9, -1.4, 0)); m.tubo([(4.1 + 1.6 * k / 8, -1.4, 1.3 + .75 * math.sin(math.pi * k / 8)) for k in range(9)], .04, BRANCO, 5)
    m.tubo([(5.9, .6, .12), (7.3, 1.0, .2)], .09, AZUL, 6); m.caixa((7.1, .75, .06), (8.1, 1.45, .2), AZUL, .06)
    m.obj(nome, (x, y, H(x, y) - .05))


def barco(nome, x, y, rz, ca, cb, txt):
    m = Malha(5); L, n, K = 19.0, 22, 6; prof = [(1, 1), (.97, .72), (.88, .46), (.70, .24), (.38, .08), (0, 0)]
    def anel(t, f=1.0):
        yy = -L / 2 + L * t; w = 2.9 * max(.03, math.sin(math.pi * (.5 * min(1, t / .55) if t < .55 else .5 + .32 * (t - .55) / .45))) ** .75; q = 3.1 + 1.9 * max(0, .42 - t) ** 1.4 * 3 + .5 * max(0, t - .75); qz = 1.5 * max(0, .2 - t) ** 1.3 * 5
        return [V3((s * w * a * f, yy * (1 if f == 1 else .97), qz + (q - qz) * b + (0 if f == 1 else .14))) for s, l in ((-1, prof), (1, prof[::-1][1:])) for a, b in l]
    E = [anel(k / n) for k in range(n + 1)]; I = [anel(k / n, .93) for k in range(n + 1)]
    for k in range(n):
        for j in range(10):
            j_ = min(j, 9 - j); mt = ca if j_ == 0 else (BRANCO if j_ == 1 else cb); m.face([E[k][j], E[k][j + 1], E[k + 1][j + 1], E[k + 1][j]], mt); m.face([I[k][j + 1], I[k][j], I[k + 1][j], I[k + 1][j + 1]], TABUA)
        for j in (0, 10): m.tubo([(E[k][j] + I[k][j]) / 2 + V3((0, 0, .03)), (E[k + 1][j] + I[k + 1][j]) / 2 + V3((0, 0, .03))], .2, MAD, 6)
    m.face(E[n], cb); m.face(I[n][::-1], TABUA)
    for t in (.3, .52, .76): q = anel(t, .93); m.caixa((q[2].x, q[0].y - .6, 1.75), (-q[2].x, q[0].y + .6, 1.95), TABUA, .04)
    for s in (-1, 1): m.tubo([(s * 1.1, -6.2, 2.25), (s * 1.3, 4.6, 2.3)], .09, MAD, 6); m.caixa((s * 1.3 - .28, 4.4, 2.22), (s * 1.3 + .28, 7.0, 2.34), MAD, .05)
    r = random.Random(4)
    for k in range(26): a = r.uniform(0, 6.28); q = [V3((math.cos(a + i * .5) * (1.0 + .3 * math.sin(i + k)), 5.0 + math.sin(a + i * .5) * 1.1, 2.05 + .05 * k * .5 + .1 * math.sin(i * 2 + k))) for i in range(9)]; m.tubo(q, .05, CORDA if k % 3 else TURQ, 4)
    for s in (-1, 1): m.tubo([(s * 1.9 - 2.2, 3.4, -.1), (s * 1.9 + 2.2, 3.4, -.1)], .34, MAD, 8)
    ob = m.obj(nome, (x, y, H(x, y) + .35), rot=(0, .06, rz), ang=35)


def volei(nome, x, y):
    m = Malha()
    for s in (-13, 13): m.tubo([(s, 0, -1), (s, 0, 8.4)], .2, MAD, 10); m.tubo([(s, 0, 8.0), (s * 1.28, 0, 0)], .035, CORDA, 4); m.caixa((s - .34, -.34, 1.5), (s + .34, .34, 5), AZUL, .1)
    for k in range(6): z = 5.3 + k * .5; m.tubo([(-13 + 26 * i / 8, 0, z - .16 * math.sin(math.pi * i / 8)) for i in range(9)], .025, PRETO, 3)
    for k in range(53): u = k / 52; d = .16 * math.sin(math.pi * u); m.tubo([(-13 + 26 * u, 0, 5.3 - d), (-13 + 26 * u, 0, 7.8 - d)], .022, PRETO, 3)
    for k in range(8): a, b = k / 8, (k + 1) / 8; f = lambda u: .16 * math.sin(math.pi * u); m.face([(-13 + 26 * a, .03, 7.75 - f(a)), (-13 + 26 * b, .03, 7.75 - f(b)), (-13 + 26 * b, .03, 8.1 - f(b)), (-13 + 26 * a, .03, 8.1 - f(a))], AMAR)
    AMAR.use_backface_culling = False; m.obj(nome, (x, y, H(x, y)))
    f = Malha()                                              # marcação da quadra
    for a, b in (((-13, -11), (13, -11)), ((13, -11), (13, 11)), ((13, 11), (-13, 11)), ((-13, 11), (-13, -11))):
        for k in range(8):
            p, q = [V3(a).lerp(V3(b), t) if False else V3((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0)) for t in (k / 8, (k + 1) / 8)]; n = V3((-(q - p).y, (q - p).x, 0)).normalized() * .13
            f.face([V3((v.x, v.y, H(x + v.x, y + v.y) - H(x, y) + .09)) for v in (p - n, q - n, q + n, p + n)], AZUL)
    AZUL.use_backface_culling = False; f.obj(nome + "_linhas", (x, y, H(x, y)), ang=180)


def quiosque(x, y):
    z = H(x, y) + .2; m = Malha(7); t = Malha(5); r = random.Random(8)
    m.caixa((-10, -8, -1), (10, 8, .55), TABUA, .06, tam=7)
    for k in range(3): m.caixa((-2.4, 8 + k * .9, -1), (2.4, 8.9 + k * .9, .4 - k * .28), TABUA, .04); m.caixa((-2.4, -8.9 - k * .9, -1), (2.4, -8 - k * .9, .4 - k * .28), TABUA, .04)
    for px in (-8.6, 0, 8.6):
        for py in (-6.6, 6.6):
            if px == 0: continue
            m.tubo([(px + .1 * math.sin(k + px), py + .1 * math.cos(k * 2 + py), .4 + k * 1.75) for k in range(6)], [.42, .38, .36, .37, .34, .34], MAD, 10)
    for py in (-6.6, 6.6): m.tubo([(-11, py, 9.1), (11, py, 9.1)], .28, MAD, 8)
    for px in (-8.6, 8.6): m.tubo([(px, -8.6, 9.3), (px, 8.6, 9.3)], .26, MAD, 8)
    # balcão em volta, revestido de bambu
    for a, b, eixo in ((-6.5, 6.5, 3.2), (-6.5, 6.5, -3.2)):
        n = 33
        for k in range(n): X = a + (b - a) * k / (n - 1); m.tubo([(X, eixo, .55), (X, eixo, 3.7)], .2, BAMBU, 6)
    for X in (-6.5, 6.5):
        for k in range(16): Y = -3.2 + 6.4 * k / 15; m.tubo([(X, Y, .55), (X, Y, 3.7)], .2, BAMBU, 6)
    for a, b in (((-7.2, 2.5, 3.7), (7.2, 4.1, 3.98)), ((-7.2, -4.1, 3.7), (7.2, -2.5, 3.98)), ((-7.2, -2.5, 3.7), (-5.8, 2.5, 3.98)), ((5.8, -2.5, 3.7), (7.2, 2.5, 3.98))): m.caixa(a, b, TABUA, .06)
    m.caixa((-5, -.5, .55), (5, .5, 7.6), TABUA, .05)
    for zz in (4.6, 6.1):                                    # prateleiras com garrafas
        for s in (-1, 1):
            m.caixa((-4.8, min(0, s * 1.3), zz), (4.8, max(0, s * 1.3), zz + .12), MAD, .02)
            for k in range(13): h = r.uniform(.7, 1.05); c = r.choice((VERDE, LARANJA, TURQ, VERM, AMAR, BRANCO)); m.torno([(0, 0), (.19, 0), (.19, h * .6), (.07, h * .82), (.07, h), (0, h)], c, 8, (-4.3 + k * .72, s * .9, zz + .12))
    for k in range(16): a = r.uniform(-6, 6); s = r.choice((-1, 1)); m.bola((a, s * 3.3 + r.uniform(-.35, .35), 4.4), .46, COCOV, 2, (1, 1, 1.1)) if k < 9 else None
    for k in range(11): m.bola((7.9 + (k % 3) * .85, 4.6 + (k // 3 % 2) * .85, .95 + .72 * (k // 6)), .47, COCOV if k % 4 else COCO, 2, (1, 1, 1.12))
    for s in (-1, 1):
        for k in range(5): X = -5.2 + k * 2.6; m.torno([(.0, 2.55), (.62, 2.55), (.66, 2.68), (.6, 2.82), (0, 2.82)], MAD, 12, (X, s * 5.4, 0)); [m.tubo([(X + math.cos(q) * .3, s * 5.4 + math.sin(q) * .3, 2.6), (X + math.cos(q) * .62, s * 5.4 + math.sin(q) * .62, .55)], .07, BAMBU, 6) for q in (.8, 2.37, 3.94, 5.5)]
    # telhado de palha em 3 camadas com franja desfiada
    def camada(hx, hy, z0, tx, ty, z1):
        c0 = [(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)]; c1 = [(-tx, -ty), (tx, -ty), (tx, ty), (-tx, ty)]
        for k in range(4):
            a, b, c, d = c0[k], c0[(k + 1) % 4], c1[(k + 1) % 4], c1[k]; n = 10; LL = math.hypot(b[0] - a[0], b[1] - a[1]); dz = math.hypot(hx - tx, z1 - z0); ant = None
            for i in range(n + 1):
                u = i / n; p = V3((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, z0)); q = V3((d[0] + (c[0] - d[0]) * u, d[1] + (c[1] - d[1]) * u, z1)); w = p.lerp(q, .5) - V3((0, 0, .28)); 
                if ant:
                    P, W_, Q, U = ant; t.face([P, p, w, W_], PALHA, [(U * LL / 6, 0), (u * LL / 6, 0), (u * LL / 6, dz / 12), (U * LL / 6, dz / 12)]); t.face([W_, w, q, Q], PALHA, [(U * LL / 6, dz / 12), (u * LL / 6, dz / 12), (u * LL / 6, dz / 6), (U * LL / 6, dz / 6)])
                ant = (p, w, q, u)
            nf = int(LL * 3.2); out = V3((a[0] + b[0], a[1] + b[1], 0)).normalized()
            for i in range(nf):
                u = (i + r.random()) / nf; p = V3((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, z0 + .12)); e_ = V3((b[0] - a[0], b[1] - a[1], 0)).normalized() * r.uniform(.10, .2); l = r.uniform(.5, 1.25); t.face([p - e_, p + e_, p + e_ * .3 + out * l * .28 - V3((0, 0, l))], PALHA, [(u * 4, .2), (u * 4 + .05, .2), (u * 4 + .02, 0)])
    camada(12.6, 10.6, 8.7, 8.6, 6.8, 11.5); camada(9.7, 7.8, 11.0, 5.4, 3.9, 13.8); camada(6.4, 4.8, 13.3, 2.2, .25, 16.4); t.face([(-12.6, 10.6, 8.75), (12.6, 10.6, 8.75), (12.6, -10.6, 8.75), (-12.6, -10.6, 8.75)], TABUA); t.tubo([(-2.6, 0, 16.4), (2.6, 0, 16.4)], .42, PALHA, 8)
    PALHA.use_backface_culling = False
    for s in (-1, 1):                                        # letreiro dos dois lados e varal de lâmpadas
        Y = s * 11.2; m.caixa((-6.6, Y - .14, 8.0), (6.6, Y + .14, 10.5), AZUL, .12); m.caixa((-6.3, Y - .18, 8.3), (6.3, Y + .18, 8.42), AMAR); m.caixa((-6.3, Y - .18, 10.08), (6.3, Y + .18, 10.2), AMAR)
        for X in (-4.6, 4.6): m.tubo([(X, Y, 10.3), (X, Y - s * 1.2, 11.2)], .05, CORDA, 4)
        text_obj(f"quiosque_texto{s}", "COCO GELADO", 1.75, (x, y + Y + s * .17, z + 9.22), (math.radians(90), 0, math.pi if s > 0 else 0), BRANCO, C, font=sans_font(), extrude=.02)
        pts = [V3((-11 + 22 * k / 24, s * 8.9, 8.2 - .55 * abs(math.sin(k / 24 * math.pi * 3)))) for k in range(25)]; m.tubo(pts, .035, PRETO, 3)
        for k in range(1, 24, 2): m.bola(tuple(pts[k] - V3((0, 0, .22))), .17, LUZ, 1)
    m.caixa((9.2, -9.8, .2), (9.4, -7.4, 4.0), F("lousa", (.05, .07, .06), .8), .04, RZ(.5))
    m.obj("quiosque_corpo", (x, y, z)); t.obj("quiosque_telhado", (x, y, z), ang=35)


def mesa(nome, x, y):
    m = Malha(3); m.torno([(0, 2.55), (1.9, 2.55), (2.0, 2.65), (1.9, 2.8), (0, 2.8)], TABUA, 22); m.tubo([(0, 0, 0), (0, 0, 2.6)], .22, MAD, 8); m.torno([(1.0, 0), (.9, .18), (0, .25)], MAD, 14)
    for k in range(3): m.bola((math.cos(k * 2.1) * .9, math.sin(k * 2.1) * .9, 3.2), .42, COCOV, 2); m.tubo([(math.cos(k * 2.1) * .9, math.sin(k * 2.1) * .9, 3.4), (math.cos(k * 2.1) * .8, math.sin(k * 2.1) * .8, 4.2)], .04, (VERM, AMAR, ROSA)[k], 5)
    for k in range(4):
        q = math.pi / 2 * k + .4; M0 = m.M; m.M = Matrix.Translation((math.cos(q) * 3.6, math.sin(q) * 3.6, 0)) @ Matrix.Rotation(q - math.pi / 2, 4, "Z"); cor = (TURQ, AMAR)[k % 2]
        m.caixa((-.9, -.9, 1.5), (.9, .9, 1.68), cor, .07)
        for px in (-.75, .75): m.tubo([(px, -.75, 0), (px, -.75, 1.55)], .08, MAD, 6); m.tubo([(px, .75, 0), (px, .8, 3.7)], .08, MAD, 6)
        for zz in (2.3, 2.9, 3.4): m.caixa((-.8, .7, zz), (.8, .82, zz + .34), cor, .04)
        m.M = M0
    m.obj(nome, (x, y, H(x, y)))


def torre_salva_vidas(x, y):
    z = H(x, y); m = Malha(6)
    for a in (-1, 1):
        for b in (-1, 1): m.tubo([(a * 3.9, b * 3.9, -1), (a * 3.1, b * 3.1, 10)], .34, MAD, 10)
        m.tubo([(a * 3.7, -3.7, 1.5), (a * 3.2, 3.2, 8.8)], .17, MAD, 6); m.tubo([(a * 3.7, 3.7, 1.5), (a * 3.2, -3.2, 8.8)], .17, MAD, 6); m.tubo([(-3.7, a * 3.7, 1.5), (3.2, a * 3.2, 8.8)], .17, MAD, 6)
    m.caixa((-5, -5, 10), (5, 5, 10.5), TABUA, .05)
    for k in range(9): zz = 10.5 + k * .62; s = 3.2; [m.caixa(a, b, VERM if k < 5 else BRANCO, .05) for a, b in (((-s, 2.95, zz), (s, 3.2, zz + .6)), ((-s, -2, zz), (-s + .25, 3, zz + .6)), ((s - .25, -2, zz), (s, 3, zz + .6)), ((-s, -2.2, zz), (-1.1, -1.95, zz + .6)), ((1.1, -2.2, zz), (s, -1.95, zz + .6)))]
    for a, b in (((-2.2, 3.12, 12.9), (2.2, 3.28, 15.2)), ((-3.28, -.9, 12.9), (-3.12, 2, 15.2)), ((3.12, -.9, 12.9), (3.28, 2, 15.2))): m.caixa(a, b, VIDRO); d = .16; m.caixa([a[i] - (d if b[i] - a[i] > .5 else -.04) for i in range(2)] + [a[2] - d], [b[i] + (d if b[i] - a[i] > .5 else -.04) for i in range(2)] + [a[2]], BRANCO); m.caixa([a[i] - (d if b[i] - a[i] > .5 else -.04) for i in range(2)] + [b[2]], [b[i] + (d if b[i] - a[i] > .5 else -.04) for i in range(2)] + [b[2] + d], BRANCO)
    m.caixa((-1.0, -2.1, 10.5), (1.0, -2.0, 15.4), AZUL, .03)
    for s in (-1, 1): m.caixa((-4.6, -.1 if s > 0 else -4.7, 16.9), (4.6, 5.3 if s > 0 else .7, 17.15), AMAR, .05, RX(-s * .30))
    m.face([(-3.2, 3.2, 16.0), (-3.2, -2.2, 16.0), (-3.2, .3, 17.6)], BRANCO); m.face([(3.2, 3.2, 16.0), (3.2, .3, 17.6), (3.2, -2.2, 16.0)], BRANCO)
    for a, b in (((-4.8, 4.8), (4.8, 4.8)), ((-4.8, -4.8), (-4.8, 4.8)), ((4.8, -4.8), (4.8, 4.8)), ((-4.8, -4.8), (-1.6, -4.8)), ((1.6, -4.8), (4.8, -4.8))):
        n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 1.6))
        for zz in (11.5, 12.6): m.tubo([(*a, zz), (*b, zz)], .09, BRANCO, 6)
        for k in range(n + 1): X, Y = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n; m.tubo([(X, Y, 10.5), (X, Y, 12.6)], .09, BRANCO, 6)
    for s in (-1.4, 1.4): m.tubo([(s, -4.8, 10.4), (s, -13.5, -.2)], .16, MAD, 8); m.tubo([(s, -4.8, 12.6), (s, -13.5, 2.0)], .08, BRANCO, 6); [m.tubo([(s, -4.8 - 8.7 * k / 4, 10.4 - 10.6 * k / 4), (s, -4.8 - 8.7 * k / 4, 12.6 - 10.6 * k / 4)], .08, BRANCO, 6) for k in range(5)]
    for k in range(13): m.caixa((-1.4, -5.6 - k * .67, 9.45 - k * .815), (1.4, -4.9 - k * .67, 9.6 - k * .815), TABUA, .03)
    for k in range(24):                                       # boia
        a, b = math.tau * k / 24, math.tau * (k + 1) / 24; mt = VERM if k // 3 % 2 else BRANCO; q = lambda t: (4.95, 2.4 + math.cos(t) * .85, 11.6 + math.sin(t) * .85); m.tubo([q(a), q(b)], .24, mt, 8)
    m.tubo([(3.4, 3.4, 16), (3.4, 3.4, 25)], .1, METAL, 8)
    for k in range(6): f = lambda u: V3((3.5 + 4.4 * u, 3.4 + .35 * math.sin(u * 6), 0)); a, b = f(k / 6), f((k + 1) / 6); m.face([a + V3((0, 0, 22)), b + V3((0, 0, 22 - .1)), b + V3((0, 0, 24.5)), a + V3((0, 0, 24.7))], VERM if k % 2 == 0 or True else AMAR)
    m.obj("torre_salva_vidas", (x, y, z)); text_obj("torre_texto", "SALVA-VIDAS", .95, (x, y + 4.92, z + 11.95), (math.radians(90), 0, math.pi), VERM, C, font=sans_font(), extrude=.02)


def bandeira(nome, x, y, mt):
    m = Malha(); m.tubo([(0, 0, -1), (0, 0, 10)], .11, MAD, 8)
    for k in range(6): f = lambda u: V3((.1 + 3.6 * u, .3 * math.sin(u * 5), 0)); a, b = f(k / 6), f((k + 1) / 6); m.face([a + V3((0, 0, 7.4)), b + V3((0, 0, 7.4 - .15 * k / 6)), b + V3((0, 0, 9.8 - .15 * k / 6)), a + V3((0, 0, 9.8))], mt)
    m.obj(nome, (x, y, H(x, y)), ang=180)


GRUPOS = ((-26, -15, .3), (-8, -24, -.2), (22, -19, .6), (44, -13, .1), (62, -27, -.4), (-52, -21, .2), (88, -15, .5), (-82, -12, -.3), (118, -24, 0), (-110, -30, .4), (130, -40, -.2), (-70, -33, .9), (5, -44, .2))
GS = [(VERM, BRANCO), (AZUL, AMAR), (VERDE, BRANCO), (LARANJA, AMAR), (TURQ, BRANCO), (ROSA, BRANCO)]
for k, (x, y) in enumerate(((-30, -22), (-12, -30), (18, -26), (40, -20), (58, -34), (-55, -28), (85, -22), (-85, -18), (115, -30), (-74, -40))): guarda_sol(f"guarda_sol{k}", x, y, *GS[k % 6], R.uniform(.05, .16), R.uniform(0, 6))
for k, (x, y, r) in enumerate(GRUPOS):
    toalha(f"toalha{k}", x + 3, y + 2, r, k)
    if k % 2 == 0: cadeira(f"cadeira{k}", x - 4, y + 1, math.pi + r * .6, k // 2)
    if k % 3 == 0: isopor(f"isopor{k}", x + 8, y - 2, r, CORES[(k + 1) % 7])
for k, (x, y) in enumerate(((-36, -36), (-38.4, -36.6), (-40.8, -36), (72, -44), (-96, -38), (28, -31))): prancha(f"prancha{k}", x, y, R.uniform(-.4, .4), CORES[(k * 2 + 1) % 7], k == 5)
for k, (x, y) in enumerate(((5, -10), (-40, -8), (100, -11), (64, -52))): bola(f"bola{k}", x, y)
castelo("castelo_areia", 12, -6.5); castelo("castelo_areia2", -64, -9.5)
barco("barco_pescador", -146, -24, 1.9, AZUL, AMAR, ""); barco("barco_pescador2", -122, -22, 1.35, VERM, TURQ, "")
volei("rede_volei", 60, -60); quiosque(-25, -64); torre_salva_vidas(150, -18)
for k, (x, y) in enumerate(((-3, -70), (4, -58), (-46, -72))): mesa(f"mesa{k}", x, y)
for k, (x, y) in enumerate(((128, -8), (172, -8), (-112, -8))): bandeira(f"bandeira{k}", x, y, AMAR if k == 1 else VERM)

# conchas, estrelas-do-mar, algas secas na linha da maré
m = Malha(); r = random.Random(6)
for k in range(150):
    x = r.uniform(-140, 140); y = costa(x) - r.uniform(5, 16) if k < 100 else r.uniform(-60, -15); z = H(x, y); a = r.uniform(0, 6.28); s = r.uniform(.14, .3)
    if k % 12 == 0:
        c = r.choice((LARANJA, ROSA)); P = [V3((x + math.cos(a + i * math.pi / 5) * s * (2.6 if i % 2 == 0 else 1.0), y + math.sin(a + i * math.pi / 5) * s * (2.6 if i % 2 == 0 else 1.0), z + .05)) for i in range(10)]
        for i in range(10): m.face([P[i], P[(i + 1) % 10], (x, y, z + .05 + s * .9)], c)
    elif k % 3 == 0: m.tubo([(x + i * .35 * math.cos(a) + .12 * math.sin(i * 2), y + i * .35 * math.sin(a), H(x + i * .35 * math.cos(a), y + i * .35 * math.sin(a)) + .05) for i in range(5)], [.07, .1, .08, .07, .02], MAD if k % 2 else F("alga_seca", (.16, .17, .05), .9), 4)
    else: m.bola((x, y, z + .04), s, CONCHA if k % 2 else BRANCO, 1, (1, .75, .5))
m.obj("conchas", ang=60)
# algas do fundo
m = Malha(); ALGA = F("alga", (.10, .32, .08), .6); ALGA.use_backface_culling = False
for k in range(90):
    x, y = r.uniform(-70, 70), r.uniform(34, 100); z = H(x, y); hh = r.uniform(3, 7.5); ph = r.uniform(0, 6)
    for j in range(3):
        a = ph + j * 2.1; c = lambda t: V3((x + .5 * math.cos(a) + .7 * math.sin(ph + t * 4) * t, y + .5 * math.sin(a) + .5 * math.cos(ph + t * 3) * t, z + hh * t * (1 - .12 * j)))
        for i in range(6): t0, t1 = i / 6, (i + 1) / 6; w = lambda t: V3((math.cos(a), math.sin(a), 0)) * (.34 * (1 - t) + .04); m.face([c(t0) - w(t0), c(t0) + w(t0), c(t1) + w(t1), c(t1) - w(t1)], ALGA)
m.obj("algas_fundo", ang=180)

# restinga: touceiras de capim 3D e salsa-da-praia florida
def touceira(sd):
    r = random.Random(sd); m = Malha()
    for k in range(34):
        a = r.uniform(0, 6.28); b = V3((math.cos(a), math.sin(a), 0)); d = r.uniform(.05, .5); l = r.uniform(1.7, 3.4); c = r.uniform(.15, .75); w = V3((-b.y, b.x, 0)) * .075; P = [b * d + (b * (c * t * t) + V3((0, 0, t * (1 - .28 * c * t)))) * l for t in (0, .4, .75, 1)]; tt = r.choice((2, 3, 4, 5, 6)); u = (tt + .5) / 8
        m.face([P[0] - w, P[0] + w, P[1] + w, P[1] - w], FOLIOLO, [(u, 0)] * 2 + [(u, .4)] * 2); m.face([P[1] - w, P[1] + w, P[2] + w * .7, P[2] - w * .7], FOLIOLO, [(u, .4)] * 2 + [(u, .7)] * 2); m.face([P[2] - w * .7, P[2] + w * .7, P[3]], FOLIOLO, [(u, .7)] * 2 + [(u, 1)])
    me = m.malha(f"touceira{sd}", 180, False); me.normals_split_custom_set_from_vertices([(V3((v.co.x * .25, v.co.y * .25, 1))).normalized() for v in me.vertices]); return me
TC = [touceira(k) for k in range(4)]
def livre(x, y): return not (-40 < x < 12 and -80 < y < -48) and not (44 < x < 76 and y > -74) and not any(abs(x - q) < 6 for q in (-90, 30, 140))
n = 0
for k in range(1500):
    x, y = r.uniform(-260, 260), r.uniform(-95, -55); d = fbm(x * .04, y * .05, 31, 2)
    if d < .02 + max(0, (y + 72) * .02) or not livre(x, y) or n > 430: continue
    copia(f"capim{n}", r.choice(TC), (x, y, H(x, y) - .08), r.uniform(0, 6.28), r.uniform(.6, 1.15)); n += 1
m = Malha()
for k in range(26):
    cx, cy = r.uniform(-200, 200), r.uniform(-84, -54)
    if not livre(cx, cy): continue
    for q in range(5):
        a = r.uniform(0, 6.28); X, Y = cx, cy
        for i in range(13):
            a += r.gauss(0, .25); X += math.cos(a) * .55; Y += math.sin(a) * .55; z = H(X, Y) + .12; s = r.uniform(.22, .36); f = a + (1.3 if i % 2 else -1.3); c = V3((X + math.cos(f) * .3, Y + math.sin(f) * .3, z + r.uniform(0, .12))); tt = r.choice((2, 3, 3, 4)); u = (tt + .5) / 8
            p = [c + V3((math.cos(f + w) * s * l, math.sin(f + w) * s * l, .05 * l)) for w, l in ((0, 1.1), (.9, 1.05), (2.1, .9), (3.14, .5), (4.2, .9), (5.4, 1.05))]; m.face(p, FOLIOLO, [(u, .5)] * 6)
            if i % 6 == 3: m.torno([(.02, 0), (.10, .12), (.26, .22)], FLOR, 6, (X, Y, z + .1))
FLOR.use_backface_culling = False; m.obj("salsa_da_praia", ang=180, solda=False)
AB = bpy.data.collections.new("tmp2"); arbusto("pd_arbusto", 5, 4, MAD, AB); AB_ME = [(o.data, o.name) for o in AB.objects]
for k in range(22):
    x, y = r.uniform(-230, 230), r.uniform(-93, -78)
    if livre(x, y): z = H(x, y); rz, s = r.uniform(0, 6), r.uniform(.7, 1.2); [copia(f"arbusto{k}_{i}", me, (x, y, z - .1), rz, s) for i, (me, _) in enumerate(AB_ME)]

# ---------------------------------------------------------------- calçadão, escadas, postes, bancos e avenida
m = Malha(12); AC = [-90, 30, 140]
m.caixa((-440, -112, -2), (440, -96, 4.86), CALCADA); m.face([(-440, -111.2, 4.9), (440, -111.2, 4.9), (440, -97.2, 4.9), (-440, -97.2, 4.9)], ONDAS, [(-440 / 14, 0), (440 / 14, 0), (440 / 14, 1), (-440 / 14, 1)]); m.caixa((-440, -112.5, 3), (440, -111.6, 5.0), BRANCO, .06)
x0 = -440
for a in AC + [446]:
    x1 = a - 6
    if x1 > x0: m.caixa((x0, -97, 3.5), (x1, -95.6, 6.1), CALCADA, .06, tam=8); m.caixa((x0 - .1, -97.2, 6.1), (x1 + .1, -95.4, 6.4), BRANCO, .08)
    if a < 440:
        for k in range(7): m.caixa((a - 6, -96.4 + k * 1.1, 0), (a + 6, -95.2 + k * 1.1, 4.86 - k * .42), TABUA, .04)
        for s in (-5.8, 5.8): m.tubo([(a + s, -95.6, 8.0), (a + s, -88.4, 5.3)], .13, MAD, 8); [m.tubo([(a + s, -95.6 + 3.6 * k, 4), (a + s, -95.6 + 3.6 * k, 8 - 1.35 * k)], .14, MAD, 8) for k in range(3)]
    x0 = a + 6
m.obj("calcadao")
p = Malha(); p.torno([(.75, 0), (.7, .5), (.34, .9), (.26, 1.4), (.17, 15), (0, 15)], VERDE, 14)
for s in (-1, 1): p.tubo([(0, 0, 14), (0, s * 1.0, 15.4), (0, s * 2.6, 15.7)], .11, VERDE, 8); p.torno([(0, .0), (.5, .1), (.62, .55), (.42, 1.0), (0, 1.05)], LUZ, 12, (0, s * 2.7, 14.6)); p.torno([(.7, 0), (.35, .4), (0, .5)], VERDE, 12, (0, s * 2.7, 15.6))
PO = p.malha("poste_praia"); b = Malha(4)
for s in (-2.6, 2.6): b.caixa((s - .2, -.8, 0), (s + .2, .8, 1.5), CALCADA, .06); b.caixa((s - .14, .65, 1.4), (s + .14, .9, 3.4), CALCADA, .05)
for k in range(4): b.caixa((-3.1, -.8 + k * .42, 1.5), (3.1, -.45 + k * .42, 1.66), TABUA, .03)
for k in range(3): b.caixa((-3.1, .62, 2.0 + k * .5), (3.1, .74, 2.38 + k * .5), TABUA, .03)
BA = b.malha("banco_praia"); l = Malha(); l.torno([(0, 0), (.85, 0), (1.0, 2.9), (1.1, 2.9), (1.1, 3.2), (.5, 3.7), (0, 3.75)], LARANJA, 16); l.torno([(.9, 1.2), (1.0, 1.22), (1.0, 1.8), (.96, 1.82)], BRANCO, 16); LI = l.malha("lixeira_praia")
for k, x in enumerate(range(-396, 397, 44)): copia(f"poste{k}", PO, (x, -99.5, 4.9)); copia(f"banco{k}", BA, (x + 16, -99.3, 4.9), math.pi); copia(f"lixeira{k}", LI, (x + 22, -99.3, 4.9))
for k, x in enumerate((-78, 42, 152)):
    c = Malha(); c.torno([(1.6, -.4), (1.6, .25), (1.5, .3), (0, .3)], CALCADA, 18); c.tubo([(0, 0, 0), (0, 0, 8.6), (.5, 0, 9.2), (1.7, 0, 9.2)], .18, METAL, 8); c.torno([(0, 8.95), (.5, 8.7), (.55, 8.6), (0, 8.6)], METAL, 12, (1.7, 0, 0)); c.obj(f"chuveiro{k}", (x, -86, H(x, -86)))
m = Malha(16); m.caixa((-440, -151, -2), (440, -112, 4.62), ASFALTO, tam=16)
for y in (-130.6, -131.4): m.face([(-440, y - .16, 4.66), (440, y - .16, 4.66), (440, y + .16, 4.66), (-440, y + .16, 4.66)], AMAR)
for k in range(-36, 37):
    for y in (-121.5, -141): m.face([(k * 12 - 2.6, y - .16, 4.66), (k * 12 + 2.6, y - .16, 4.66), (k * 12 + 2.6, y + .16, 4.66), (k * 12 - 2.6, y + .16, 4.66)], BRANCO)
for a in AC:
    for k in range(12): m.face([(a - 5, -150 + k * 3.2, 4.67), (a + 5, -150 + k * 3.2, 4.67), (a + 5, -148.3 + k * 3.2, 4.67), (a - 5, -148.3 + k * 3.2, 4.67)], BRANCO)
m.caixa((-440, -420, -2), (440, -151, 4.95), CALCADA, tam=14); m.caixa((-900, -900, -3), (900, -420, 4.0), MATO, tam=40); m.caixa((-900, -420, -3), (-440, -100, 3.5), MATO, tam=40); m.caixa((440, -420, -3), (900, -100, 3.5), MATO, tam=40); m.obj("avenida")


# ---------------------------------------------------------------- cidade à beira-mar (frentes para +Y)
LAJE = mat("pd_laje", "calcada_cor.jpg", None, .9, (.72, .52, .42))
def predio(nome, x, y, w, d, andares, reb, sd, loja=True):
    r = random.Random(sd); m = Malha(26); z0, A = 4.95, 9.6; y1 = y; y0 = y - d; h0 = 12.5; x0, x1 = x - w / 2, x + w / 2; top = z0 + h0 + andares * A; nb = max(2, int(w / 9.5)); bw = w / nb; tipo = r.randrange(3); det = r.choice((BRANCO, reb, BRANCO)); cv = r.choice((BRANCO, MAD, CINZA))
    m.caixa((x0, y0, z0), (x1, y1, top), reb); m.caixa((x0 - .5, y0 - .5, top), (x1 + .5, y1 + .5, top + .7), det); m.face([(x0 + .2, y0 + .2, top + .74), (x1 - .2, y0 + .2, top + .74), (x1 - .2, y1 - .4, top + .74), (x0 + .2, y1 - .4, top + .74)], LAJE); m.caixa((x0 + .3, y1 - .9, top + .7), (x1 - .3, y1 - .4, top + 2.6), reb)
    cx = x + r.uniform(-w / 5, w / 5); m.caixa((cx - 4, y - d * .65, top), (cx + 4, y - d * .35, top + 6.5), reb); m.torno([(2.2, 0), (2.2, 3.2), (0, 3.9)], AZUL, 14, (cx + (6.5 if cx < x else -6.5), y - d * .5, top + .7))
    for f in range(andares):
        z = z0 + h0 + f * A
        for b in range(nb):
            a = x0 + b * bw; c = a + bw; mg = bw * .14
            if tipo == 2 or (tipo == 1 and b % 2):             # janela com moldura, peitoril e persiana
                m.caixa((a + mg, y1 - .1, z + 2.6), (c - mg, y1 + .06, z + 7.6), VIDRO); m.caixa((a + mg - .3, y1, z + 2.2), (c - mg + .3, y1 + .5, z + 2.6), det); m.caixa((a + mg - .3, y1, z + 7.6), (c - mg + .3, y1 + .3, z + 8.0), det); m.caixa(((a + c) / 2 - .1, y1, z + 2.6), ((a + c) / 2 + .1, y1 + .16, z + 7.6), cv)
                if r.random() < .3: m.caixa((a + mg + .4, y1 + .05, z + .3), (a + mg + 2.4, y1 + 1.1, z + 1.7), BRANCO, .08)
            else:                                              # sacada com guarda-corpo, porta de vidro e vasos
                m.caixa((a + mg, y1 - .1, z + .5), (c - mg, y1 + .05, z + 7.8), VIDRO); m.caixa((a + .5, y1, z), (c - .5, y1 + 3.6, z + .5), det); m.caixa(((a + c) / 2 - .1, y1, z + .5), ((a + c) / 2 + .1, y1 + .18, z + 7.8), cv); m.caixa((a + .5, y1 + 3.35, z + 2.9), (c - .5, y1 + 3.6, z + 3.15), cv)
                n = 7
                for k in range(n): q = a + .6 + (bw - 1.3) * k / (n - 1); m.caixa((q, y1 + 3.4, z + .5), (q + .12, y1 + 3.55, z + 2.9), cv)
                if r.random() < .45: q = r.uniform(a + 1.6, c - 1.6); m.bola((q, y1 + 2.6, z + 2.2), 1.0, F("vaso_planta", (.10, .30, .07), .8), 1, (1, .9, 1.1))
                if r.random() < .22: q = a + bw * .55; m.caixa((q, y1 + 3.6, z + 1.2), (q + 1.8, y1 + 3.7, z + 3.2), r.choice(LONA))
        for s, X in ((-1, x0), (1, x1)):
            for k in range(2): q = y0 + d * (.28 + .42 * k); m.caixa((X - .06, q - 1.4, z + 3), (X + .06, q + 1.4, z + 7.2), VIDRO); m.caixa((X - .3, q - 1.7, z + 2.6), (X + .3, q + 1.7, z + 3), det)
    if loja:
        for b in range(nb):
            a = x0 + b * bw; c = a + bw; m.caixa((a + .8, y1 - .1, z0 + .3), (c - .8, y1 + .08, z0 + 7.2), VIDRO); m.caixa((a + .5, y1, z0 + 9.2), (c - .5, y1 + .4, z0 + 11.4), r.choice(CORES), .08); l_ = LONA[r.randrange(4)]
            m.face([(a + .4, y1 + .1, z0 + 9.0), (a + .4, y1 + 4.2, z0 + 7.2), (c - .4, y1 + 4.2, z0 + 7.2), (c - .4, y1 + .1, z0 + 9.0)], l_, [(0, 0), (0, 1), (bw / 12, 1), (bw / 12, 0)]); m.face([(a + .4, y1 + 4.2, z0 + 7.2), (a + .4, y1 + 4.2, z0 + 6.3), (c - .4, y1 + 4.2, z0 + 6.3), (c - .4, y1 + 4.2, z0 + 7.2)], l_, [(0, 0), (0, .2), (bw / 12, .2), (bw / 12, 0)])
    m.obj(nome, ang=30, solda=False)
r = random.Random(77); x = -420; k = 0
while x < 405:
    w = r.choice((28, 33, 38, 44)); w = min(w, 440 - x); predio(f"predio_f{k}", x + w / 2, -164, w, r.choice((24, 28)), r.choice((3, 4, 4, 5, 6, 7)), REB[(k * 5 + r.randrange(2)) % 6], 100 + k); x += w + r.choice((3, 5, 12)); k += 1
x = -410; k = 0
while x < 400:
    w = r.choice((30, 36, 42)); predio(f"predio_t{k}", x + w / 2, -232, w, 28, r.choice((6, 8, 9, 10, 12)), REB[(k * 5 + 2) % 6], 300 + k, False); x += w + r.choice((10, 18, 30)); k += 1
VL = bpy.data.collections.new("tmp3"); arvore("pd_amendoeira", 4, 8.5, 6.6, 3, MAD, VL, n=12, vert=.6, r_tufo=(.31, .41), r_tronco=.7, garfo=.5, curva=.9, longe=True); VM = [o.data for o in VL.objects]
for k, x in enumerate(range(-405, 406, 27)): s, rz = r.uniform(.8, 1.1), r.uniform(0, 6); [copia(f"amendoeira{k}_{i}", me, (x + r.uniform(-4, 4), -155.5, 4.9), rz, s) for i, me in enumerate(VM)]

# carros da biblioteca estacionados
def mundo(o): return (mundo(o.parent) @ o.matrix_parent_inverse if o.parent else Matrix()) @ o.matrix_basis   # matrix_world ainda não foi avaliada logo após carregar
try:
    with bpy.data.libraries.load(os.path.join(ROOT, "biblioteca", "escola.blend"), link=False) as (src, dst): dst.collections = [f"carro{k}" for k in range(5)] + ["onibus"]
    for k, (x, y) in enumerate(((-230, -146), (-188, -146), (-150, -146), (-60, -146), (-12, -146), (62, -146), (96, -146), (182, -146), (226, -146), (-118, -125), (78, -137), (200, -125), (10, -125))):
        S = bpy.data.collections["onibus" if k == 9 else f"carro{k % 5}"]; rz = 0 if y < -131 else math.pi; M0 = Matrix.Translation((x, y, 4.65)) @ Matrix.Rotation(rz, 4, "Z")
        for o in S.all_objects:
            if o.type in ("MESH", "FONT", "CURVE"): q = o.copy(); C.objects.link(q); q.parent = None; q.matrix_world = M0 @ mundo(o); q.name = f"veic{k}_{o.name}"
    for n in [f"carro{k}" for k in range(5)] + ["onibus"]:       # só as cópias ficam: a coleção de origem sairia solta na origem do GLB
        S = bpy.data.collections.get(n)
        for o in list(S.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(S)
except Exception as ex: print("[modelo] Error veiculos", ex)
