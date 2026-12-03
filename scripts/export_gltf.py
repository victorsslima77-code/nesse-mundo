"""Exporta um arquivo da biblioteca para glTF (GLB) para uso no three.js.
Uso: blender -b --factory-startup --python scripts/export_gltf.py                      (recria e exporta a escola)
     blender -b --factory-startup --python scripts/export_gltf.py -- --blend biblioteca/<nome>.blend [--saida <nome>]
Saída: biblioteca/gltf/<nome>.glb + biblioteca/gltf/<nome>.json (câmeras e sol, já em Y-up; a escola usa cena.json)
Conversões feitas (o glTF não tem os truques de nó do Blender):
- projeção em caixa  -> UVs em caixa gravados na malha (mesma escala de repetição);
- matiz/saturação/brilho e tingimento -> gravados numa cópia da textura;
- relevo (bump) -> normal map (_nor);
- variação de tom por ruído -> cor média chapada;
- textos e tubos (curvas) -> malha;
- rosto em camadas (scripts/rosto.py) -> uma imagem PNG da expressão atual (com transparência)."""
import bpy, os, sys, json, math, traceback
import numpy as np
from mathutils import Vector

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
OUT = os.path.join(ROOT, "biblioteca", "gltf")
TEXOUT = os.path.join(OUT, "tex")  # texturas processadas (o GLB já as embute)
os.makedirs(TEXOUT, exist_ok=True)
MAXRES = 1024

import argparse
_argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
_ap = argparse.ArgumentParser(); _ap.add_argument("--blend"); _ap.add_argument("--saida")
_ap.add_argument("--sem-props", action="store_true", help="não exporta os objetos avulsos (props) em GLBs separados")
ARGS = _ap.parse_args(_argv)
NOME = ARGS.saida or (os.path.splitext(os.path.basename(ARGS.blend))[0] if ARGS.blend else "escola")
if ARGS.blend:
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(ARGS.blend))
    bpy.ops.file.make_paths_absolute()
    # traz para a cena as coleções-asset que estejam fora dela (ex.: arquivo só com props)
    sc0 = bpy.context.scene
    for c in bpy.data.collections:
        if c.asset_data and c.name not in sc0.collection.children and not any(c.name in p.children for p in bpy.data.collections):
            sc0.collection.children.link(c)
    print("[gltf] aberto", ARGS.blend)
else:
    bpy.ops.wm.read_factory_settings(use_empty=False)
    for s in ["setup.py", "street.py", "assets.py", "school.py", "houses.py", "vehicles.py", "grass.py", "cams.py", "marcar_assets.py"]:
        g = {"LIB": os.path.join(D, "lib.py"), "SKY_ROT": 0, "__name__": "nm"}
        try:
            exec(open(os.path.join(D, s), encoding="utf-8").read(), g)
        except Exception:
            traceback.print_exc(); sys.exit(1)
    print("[gltf] cena construída")


# ---------- utilidades de cor ----------
def srgb2lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lin2srgb(c):
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - 0.055)


def hsv_adjust(rgb, hue, sat, val):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = np.max(rgb, -1); mn = np.min(rgb, -1); df = mx - mn
    h = np.zeros_like(mx)
    m = df > 1e-6
    rc = np.where(m, (mx - r) / np.where(m, df, 1), 0)
    gc = np.where(m, (mx - g) / np.where(m, df, 1), 0)
    bc = np.where(m, (mx - b) / np.where(m, df, 1), 0)
    h = np.where(r == mx, bc - gc, np.where(g == mx, 2.0 + rc - bc, 4.0 + gc - rc))
    h = (h / 6.0) % 1.0
    s = np.where(mx > 1e-6, df / np.where(mx > 1e-6, mx, 1), 0)
    v = mx
    h = (h + (hue - 0.5)) % 1.0
    s = np.clip(s * sat, 0, 1)
    v = v * val
    i = np.floor(h * 6).astype(int) % 6
    f = h * 6 - np.floor(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    out = np.stack([np.choose(i, [v, q, p, p, t, v]), np.choose(i, [t, v, v, q, p, p]),
                    np.choose(i, [p, p, t, v, v, q])], -1)
    return out


def load_px(path, noncolor=False):
    img = bpy.data.images.load(path, check_existing=False)
    if noncolor:
        img.colorspace_settings.name = "Non-Color"
    if max(img.size) > MAXRES:
        img.scale(MAXRES, MAXRES)
    w, h = img.size
    px = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(px)
    bpy.data.images.remove(img)
    return px.reshape(h, w, 4), w, h


def save_px(name, px, w, h, noncolor=False):
    img = bpy.data.images.new(name, w, h)
    if noncolor:
        img.colorspace_settings.name = "Non-Color"
    img.pixels.foreach_set(px.ravel())
    img.filepath_raw = os.path.join(TEXOUT, name + ".jpg")
    img.file_format = "JPEG"
    img.save()
    return img


def find(nt, typ):
    return [n for n in nt.nodes if n.type == typ]


def sock_val(sock):
    v = sock.default_value
    try:
        return tuple(v)
    except TypeError:
        return v


# ---------- conversão de materiais ----------
INFO = {}   # material -> {"tile": t, "rot": r} para gerar UVs


def convert_pbr(m):
    nt = m.node_tree
    texs = [n for n in find(nt, "TEX_IMAGE") if n.projection == "BOX"]
    diff = next(n for n in texs if n.image and "_diff" in n.image.filepath)
    mp = find(nt, "MAPPING")[0]
    tile = 1.0 / mp.inputs["Scale"].default_value[0]
    rot = mp.inputs["Rotation"].default_value[2]
    hs = find(nt, "HUE_SAT")
    hue, sat, val = (hs[0].inputs["Hue"].default_value, hs[0].inputs["Saturation"].default_value,
                     hs[0].inputs["Value"].default_value) if hs else (0.5, 1, 1)
    tint, fac = None, 0
    for mx in find(nt, "MIX"):
        if mx.data_type == "RGBA":
            fac = mx.inputs["Factor"].default_value
            tint = [s for s in mx.inputs if s.name == "B" and s.type == "RGBA"][0].default_value[:3]
    radd = 0.0
    for ma in find(nt, "MATH"):
        radd = ma.inputs[1].default_value
    bump = 0.5
    for bp in find(nt, "BUMP"):
        bump = bp.inputs["Strength"].default_value
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    spec = b.inputs["Specular IOR Level"].default_value
    base = bpy.path.abspath(diff.image.filepath)
    # cor: matiz/saturação/brilho e tingimento em espaço linear, gravados na textura
    px, w, h = load_px(base)
    lin = srgb2lin(px[..., :3])
    lin = hsv_adjust(lin, hue, sat, val)
    if tint is not None:
        lin = lin * (np.array(tint) * fac + (1 - fac))
    px[..., :3] = lin2srgb(lin); px[..., 3] = 1
    dimg = save_px(f"{m.name}_cor", px, w, h)
    rough = 0.7
    rp = base.replace("_diff", "_rough")
    if os.path.exists(rp):
        rpx, _, _ = load_px(rp, True)
        rough = float(np.clip(rpx[..., 0].mean() + radd, 0, 1))
    nimg = None
    np_ = base.replace("_diff", "_nor")
    if os.path.exists(np_):
        npx, nw, nh = load_px(np_, True)
        nimg = save_px(f"{m.name}_nor", npx, nw, nh, True)
    # novo node tree simples (UV + imagem)
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(b.outputs[0], o.inputs[0])
    ti = nt.nodes.new("ShaderNodeTexImage"); ti.image = dimg
    nt.links.new(ti.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    if nimg:
        tn = nt.nodes.new("ShaderNodeTexImage"); tn.image = nimg
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = min(1.0, bump * 1.2)
        nt.links.new(tn.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    INFO[m.name] = {"tile": tile, "rot": rot}


def convert_flat(m):
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None:
        return
    col = list(b.inputs["Base Color"].default_value)
    attr = [n for n in nt.nodes if n.type == "ATTRIBUTE"]
    mixes = [n for n in find(nt, "MIX") if n.data_type == "RGBA"]
    if mixes:   # variação por ruído -> média de A e B
        A = [s for s in mixes[0].inputs if s.name == "A" and s.type == "RGBA"][0].default_value
        Bc = [s for s in mixes[0].inputs if s.name == "B" and s.type == "RGBA"][0].default_value
        col = [(A[i] + Bc[i]) / 2 for i in range(3)] + [1]
    keep = {k: sock_val(b.inputs[k]) for k in ["Roughness", "Metallic", "Specular IOR Level", "Emission Color",
                                                "Emission Strength", "Alpha", "Coat Weight"]}
    img_nodes = [n for n in find(nt, "TEX_IMAGE") if n.projection == "FLAT"]
    if img_nodes:   # bandeira: já tem UV
        return
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(b.outputs[0], o.inputs[0])
    b.inputs["Base Color"].default_value = col
    for k, v in keep.items():
        b.inputs[k].default_value = v
    if attr:   # grama 3D: cor por vértice
        vc = nt.nodes.new("ShaderNodeVertexColor"); vc.layer_name = "Col"
        nt.links.new(vc.outputs["Color"], b.inputs["Base Color"])


def convert_rosto(m):
    """rosto em camadas (scripts/rosto.py) -> uma imagem PNG com a expressão atual (alpha preservado)"""
    nt = m.node_tree
    camadas = sorted((n for n in nt.nodes if n.type == "TEX_IMAGE" and n.name.startswith("camada_")),
                     key=lambda n: -n.location.y)            # mesma ordem de empilhamento do material
    acc = None
    for n in camadas:
        im = n.image
        if im is None or im.name == "rosto_vazio":
            continue
        w, h = im.size
        if w == 0:
            continue
        px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px); px = px.reshape(h, w, 4)
        if acc is None:
            acc = np.zeros((h, w, 4), np.float32); W0, H0 = w, h
        if (w, h) != (W0, H0):
            continue
        a, la = acc[..., 3:4], px[..., 3:4]
        na = a + la * (1 - a)
        acc[..., :3] = np.where(na > 1e-4, (px[..., :3] * la + acc[..., :3] * a * (1 - la)) / np.maximum(na, 1e-4), 0)
        acc[..., 3:4] = na
    rough = 0.62
    b = next((x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"), None)
    if b is not None:
        rough = b.inputs["Roughness"].default_value
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial"); b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(b.outputs[0], o.inputs[0]); b.inputs["Roughness"].default_value = rough
    if acc is None:
        b.inputs["Alpha"].default_value = 0.0
        return
    img = bpy.data.images.new(m.name + "_expr", W0, H0, alpha=True)
    img.pixels.foreach_set(acc.ravel())
    img.filepath_raw = os.path.join(TEXOUT, m.name + "_expr.png"); img.file_format = "PNG"; img.save()
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; t.extension = "CLIP"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    try:
        m.surface_render_method = "BLENDED"
    except Exception:
        m.blend_method = "BLEND"
    print("[gltf] rosto em camadas achatado:", m.name, m.get("expressao", ""))


for m in list(bpy.data.materials):
    if not m.use_nodes or m.users == 0:
        continue
    try:
        if any(n.name.startswith("camada_") for n in m.node_tree.nodes):
            convert_rosto(m)
        elif any(n.type == "TEX_IMAGE" and n.projection == "BOX" for n in m.node_tree.nodes):
            convert_pbr(m)
        else:
            convert_flat(m)
    except Exception:
        print("[gltf] falha no material", m.name); traceback.print_exc()
print(f"[gltf] materiais convertidos: {len(INFO)} com textura")

# ---------- curvas e textos -> malha ----------
dg = bpy.context.evaluated_depsgraph_get()
for ob in list(bpy.data.objects):
    if ob.type in ("CURVE", "FONT"):
        ev = ob.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(ev)
        nob = bpy.data.objects.new(ob.name + "_m", me)
        nob.matrix_world = ob.matrix_world.copy()
        for c in ob.users_collection:
            c.objects.link(nob)
        bpy.data.objects.remove(ob, do_unlink=True)

# ---------- UVs em caixa nas malhas com textura ----------
done = set()
for ob in bpy.data.objects:
    if ob.type != "MESH" or ob.data.name in done:
        continue
    me = ob.data
    mats = [mm.name if mm else None for mm in me.materials]
    if not any(n in INFO for n in mats if n):
        continue
    done.add(me.name)
    uv = me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    for poly in me.polygons:
        name = mats[poly.material_index] if poly.material_index < len(mats) else None
        if name not in INFO:
            continue
        t, r = INFO[name]["tile"], INFO[name]["rot"]
        n = poly.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        a, b_ = [(1, 2), (0, 2), (0, 1)][ax]
        cr, sr = math.cos(r), math.sin(r)
        for li in poly.loop_indices:
            p = co[me.loops[li].vertex_index]
            u, v = p[a] / t, p[b_] / t
            uv.data[li].uv = (u * cr - v * sr, u * sr + v * cr)
print(f"[gltf] UVs gerados em {len(done)} malhas")

# ---------- câmeras e sol (Z-up -> Y-up: x, z, -y) ----------
def yup(v):
    return [v[0], v[2], -v[1]]

sc = bpy.context.scene
cena = {"cameras": {}, "sol": {}}
for ob in bpy.data.objects:
    if ob.type == "CAMERA":
        mw = ob.matrix_world
        fwd = (mw.to_3x3() @ Vector((0, 0, -1))).normalized()
        up = (mw.to_3x3() @ Vector((0, 1, 0))).normalized()
        cena["cameras"][ob.name] = {"pos": yup(mw.translation), "fwd": yup(fwd), "up": yup(up),
                                     "fov_v_graus": math.degrees(ob.data.angle)}
sun = next((o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"), None)
if sun:
    d = (sun.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
    cena["sol"] = {"dir": yup(d), "energia": sun.data.energy, "cor": list(sun.data.color), "angulo_graus": math.degrees(sun.data.angle)}
cena["exposicao"] = sc.view_settings.exposure
with open(os.path.join(OUT, "cena.json" if NOME == "escola" else f"{NOME}.json"), "w", encoding="utf-8") as f:
    json.dump(cena, f, indent=1)

# ---------- exportação ----------
fp = os.path.join(OUT, f"{NOME}.glb")
bpy.ops.export_scene.gltf(filepath=fp, export_format="GLB", export_apply=True, export_cameras=False,
                          export_lights=False, export_image_format="AUTO", export_jpeg_quality=88,
                          export_yup=True, use_visible=True)
print(f"[gltf] salvo {fp} ({os.path.getsize(fp) / 1e6:.1f} MB)")


# ---------- catálogo para o visualizador (biblioteca/gltf/catalogo.json) ----------
def tipo_de(nome_col, catalogo_path=""):
    n = nome_col.upper()
    if n.startswith("CENARIO_") or catalogo_path.startswith("Cenarios"):
        return "cenario"
    if n.startswith("PERSONAGEM_") or catalogo_path.startswith("Personagens"):
        return "avatar"
    return "objeto"

CAT_FILE = os.path.join(OUT, "catalogo.json")
catalogo = json.load(open(CAT_FILE, encoding="utf-8")) if os.path.exists(CAT_FILE) else {"itens": []}
def registrar(item):
    catalogo["itens"] = [i for i in catalogo["itens"] if i["nome"] != item["nome"]] + [item]

cat_paths = {}
cats_txt = os.path.join(ROOT, "biblioteca", "blender_assets.cats.txt")
if os.path.exists(cats_txt):
    for l in open(cats_txt, encoding="utf-8"):
        parts = l.strip().split(":")
        if len(parts) >= 2 and "-" in parts[0]:
            cat_paths[parts[0]] = parts[1]

principal = next((c for c in bpy.data.collections if c.asset_data and tipo_de(c.name, cat_paths.get(c.asset_data.catalog_id, "")) == "cenario"
                  and c.name != "Cameras"), None) if NOME != "escola" else bpy.data.collections.get("CENARIO_ESCOLA")
if NOME == "escola" or principal is not None:
    registrar({"nome": NOME, "tipo": "cenario", "glb": f"{NOME}.glb", "cena": "cena.json" if NOME == "escola" else f"{NOME}.json",
               "descricao": (principal.asset_data.description if principal and principal.asset_data else "Escola Vale Verde, rua e bairro")})

# objetos e avatares avulsos: um GLB por coleção-asset (origem no centro da base)
if not ARGS.sem_props:
    os.makedirs(os.path.join(OUT, "props"), exist_ok=True)
    vl = bpy.context.view_layer
    def acha_lc(lc, nome):
        if lc.collection.name == nome:
            return lc
        for ch in lc.children:
            r = acha_lc(ch, nome)
            if r:
                return r
    # inclui coleções-fonte (ex.: SRC) para poderem ser exportadas sozinhas
    def incluir(lc):
        lc.exclude = False
        for ch in lc.children:
            incluir(ch)
    incluir(vl.layer_collection)
    for c in list(bpy.data.collections):
        if not c.asset_data or c.name == "Cameras":
            continue
        t = tipo_de(c.name, cat_paths.get(c.asset_data.catalog_id, ""))
        if t == "cenario":
            continue
        lc = acha_lc(vl.layer_collection, c.name)
        if lc is None:
            bpy.context.scene.collection.children.link(c); lc = acha_lc(vl.layer_collection, c.name)
        vl.active_layer_collection = lc
        arq = os.path.join(OUT, "props", f"{c.name}.glb")
        bpy.ops.export_scene.gltf(filepath=arq, export_format="GLB", export_apply=True, export_cameras=False,
                                  export_lights=False, export_image_format="AUTO", export_jpeg_quality=88,
                                  export_yup=True, use_active_collection=True, use_active_collection_with_nested=True)
        registrar({"nome": c.name, "tipo": t, "glb": f"props/{c.name}.glb",
                   "catalogo": cat_paths.get(c.asset_data.catalog_id, ""), "descricao": c.asset_data.description})
    print(f"[gltf] objetos avulsos exportados em {os.path.join(OUT, 'props')}")

catalogo["itens"].sort(key=lambda i: (i["tipo"], i["nome"]))
json.dump(catalogo, open(CAT_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"[gltf] catálogo: {len(catalogo['itens'])} itens -> {CAT_FILE}")
