exec(open(LIB, encoding="utf-8").read())
clear_coll("Grama3D")
G = coll("Grama3D")

m = bpy.data.materials.get("folha_grama")
if not m:
    m = bpy.data.materials.new("folha_grama")
    m.use_nodes = True
    b = principled(m)
    nt = m.node_tree
    # degradê base escura -> ponta clara (atributo de cor por vértice)
    at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Col"; at.attribute_type = "GEOMETRY"
    nt.links.new(at.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.6
    b.inputs["Specular IOR Level"].default_value = 0.4
    m.use_backface_culling = False

rnd = random.Random(21)


def tufts(name, regions, n_per_area, avoid=()):
    bm = bmesh.new()
    col = bm.loops.layers.color.new("Col")
    base_c = (0.10, 0.30, 0.04, 1)
    tip_cs = [(0.42, 0.75, 0.16, 1), (0.36, 0.68, 0.12, 1), (0.5, 0.8, 0.22, 1)]
    count = 0
    for (x0, x1, y0, y1) in regions:
        n = int((x1 - x0) * (y1 - y0) * n_per_area)
        for _ in range(n):
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            if any((x - ax) ** 2 + (y - ay) ** 2 < ar ** 2 for ax, ay, ar in avoid):
                continue
            tip = tip_cs[rnd.randrange(3)]
            for k in range(rnd.randint(4, 6)):
                a = rnd.uniform(0, 2 * math.pi)
                h = rnd.uniform(0.18, 0.42)
                w = rnd.uniform(0.04, 0.07)
                lean = rnd.uniform(0.1, 0.45)
                ox, oy = x + rnd.uniform(-0.2, 0.2), y + rnd.uniform(-0.2, 0.2)
                dx, dy = math.cos(a), math.sin(a)
                px, py = -dy * w, dx * w
                v0 = bm.verts.new((ox - px, oy - py, 0))
                v1 = bm.verts.new((ox + px, oy + py, 0))
                v2 = bm.verts.new((ox + dx * lean * h, oy + dy * lean * h, h))
                f = bm.faces.new((v0, v1, v2))
                for l in f.loops:
                    l[col] = tip if l.vert is v2 else base_c
            count += 1
    ob = mesh_obj(name, bm, m, G)
    return count


avoid = [(sx * 30, 45, 7.6) for sx in (-1, 1)] + [(sx * 30, 82, 6.1) for sx in (-1, 1)]
regs = []
for sx in (-1, 1):
    # gramado dos dois lados do caminho (área vista pelas câmeras próximas)
    a, b = sorted((sx * 6.3, sx * 48))
    regs.append((a, b, 25.0, 61.5))
    regs.append((a, b, 68.5, 82.0))
n = tufts("tufos_patio", regs, 5.0, avoid)
result = {"tufos": n}
