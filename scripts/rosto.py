"""Rosto em camadas para QUALQUER avatar da biblioteca Neste Mundo (Blender 5.x).
Carregue depois do lib.py:  exec(open(LIB).read()); exec(open(os.path.join(SCRIPTS, "rosto.py")).read())

- faixa_rosto(nome, c, z_meio, raio=0.74, altura=0.96, mat=None): faixa de 150° na frente da cabeça cilíndrica,
  com o UV padrão (1024x520) que todas as camadas de biblioteca/rosto/ usam.
- material_rosto(nome, marcas=None, desenhado=None): material com as camadas empilhadas
  (desenhado, pronto, olhos, olhos_e, olhos_d, cilios, sobrancelhas(_e/_d), boca, extra1-3, marcas).
  'marcas' é fixa do personagem (curativo, cicatriz…); 'desenhado' é um rosto inteiro próprio do personagem.
- aplicar_expressao(mat, "bravo")  ou  aplicar_expressao(mat, {"olhos": "camadas/olhos/0019.png", "boca": ...})
  Presets e visemas: biblioteca/rosto/expressoes.json. Caminhos relativos a biblioteca/rosto/ ou absolutos.
- falar(mat, "D"): troca só a boca pelo visema (padrão Rhubarb: X A B C D E F G H).
- animar_rosto(mat, eventos): eventos = [(quadro, "bravo"), (quadro, {"boca": ...}), (quadro, "fala:C"), ...];
  grava no material e registra o handler que troca as imagens a cada quadro (chame registrar_handler_rosto()
  ao abrir o arquivo do vídeo antes de renderizar).
"""
import bpy, bmesh, os, json, math
from mathutils import Vector

ROSTO_DIR = os.path.join(ROOT, "biblioteca", "rosto")
CAMADAS_ROSTO = ["desenhado", "pronto", "olhos", "olhos_e", "olhos_d", "cilios", "sobrancelhas", "sobrancelhas_e",
                 "sobrancelhas_d", "boca", "extra1", "extra2", "extra3", "marcas"]
_EXPR_CACHE = {}


def expressoes_json():
    if "j" not in _EXPR_CACHE:
        _EXPR_CACHE["j"] = json.load(open(os.path.join(ROSTO_DIR, "expressoes.json"), encoding="utf-8"))
    return _EXPR_CACHE["j"]


def faixa_rosto(nome, c, z_meio, raio=0.74, altura=0.96, mat=None, x=0.0, y=0.0, segs=48):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap")
    hr = altura / 2; cols = []
    for i in range(segs + 1):
        a = math.radians(-75 + 150 * i / segs)
        px, py = x + (raio + 0.004) * math.sin(a), y - (raio + 0.004) * math.cos(a)
        cols.append((bm.verts.new((px, py, z_meio - hr)), bm.verts.new((px, py, z_meio + hr)), i / segs))
    for i in range(segs):
        (b0, t0, u0), (b1, t1, u1) = cols[i], cols[i + 1]
        f = bm.faces.new((b0, b1, t1, t0))
        for l, (u, v) in zip(f.loops, ((u0, 0), (u1, 0), (u1, 1), (u0, 1))):
            l[uv].uv = (u, v)
    for f in bm.faces:
        cc = f.calc_center_median()
        if f.normal.dot(Vector((cc.x - x, cc.y - y, 0))) < 0:
            f.normal_flip()
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.shade_smooth()
    ob = bpy.data.objects.new(nome, me); c.objects.link(ob)
    if mat:
        me.materials.append(mat)
    ob.visible_shadow = False
    return ob


def _vazio():
    im = bpy.data.images.get("rosto_vazio")
    if im is None:
        im = bpy.data.images.new("rosto_vazio", 4, 4, alpha=True)
        im.pixels.foreach_set([0.0] * 64)
        im.pack()
        im.use_fake_user = True
    return im


def _img(caminho):
    if caminho is None:
        return _vazio()
    p = caminho if os.path.isabs(caminho) else os.path.join(ROSTO_DIR, caminho)
    im = bpy.data.images.load(p, check_existing=True)
    im.alpha_mode = "STRAIGHT"
    return im


def material_rosto(nome, marcas=None, desenhado=None, rough=0.62):
    """Empilha as camadas com 'over' correto (sem halo escuro em bordas suaves)."""
    m = bpy.data.materials.new(nome); m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    N.clear()
    out = N.new("ShaderNodeOutputMaterial"); out.location = (1800, 0)
    b = N.new("ShaderNodeBsdfPrincipled"); b.location = (1500, 0)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = 0.08
    b.inputs["Specular IOR Level"].default_value = 0.42
    L.new(b.outputs[0], out.inputs[0])
    uvn = N.new("ShaderNodeUVMap"); uvn.uv_map = "UVMap"; uvn.location = (-600, 0)
    cor, alfa = None, None
    for i, cam in enumerate(CAMADAS_ROSTO):
        t = N.new("ShaderNodeTexImage"); t.name = t.label = "camada_" + cam
        t.location = (-300, -i * 260); t.extension = "CLIP"; t.interpolation = "Linear"
        t.image = _img(marcas if cam == "marcas" else desenhado if cam == "desenhado" else None)
        L.new(uvn.outputs[0], t.inputs[0])
        if cor is None:
            cor, alfa = t.outputs["Color"], t.outputs["Alpha"]
            continue
        # a_novo = a + la*(1-a);  cor = mix(cor, cor_camada, la / a_novo)
        um = N.new("ShaderNodeMath"); um.operation = "SUBTRACT"; um.inputs[0].default_value = 1.0
        L.new(alfa, um.inputs[1])
        mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY_ADD"
        L.new(t.outputs["Alpha"], mul.inputs[0]); L.new(um.outputs[0], mul.inputs[1]); L.new(alfa, mul.inputs[2])
        mx_ = N.new("ShaderNodeMath"); mx_.operation = "MAXIMUM"; mx_.inputs[1].default_value = 1e-4
        L.new(mul.outputs[0], mx_.inputs[0])
        fat = N.new("ShaderNodeMath"); fat.operation = "DIVIDE"; fat.use_clamp = True
        L.new(t.outputs["Alpha"], fat.inputs[0]); L.new(mx_.outputs[0], fat.inputs[1])
        mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
        L.new(fat.outputs[0], mix.inputs["Factor"])
        L.new(cor, mix.inputs[6]); L.new(t.outputs["Color"], mix.inputs[7])
        for k, nd in enumerate((um, mul, mx_, fat, mix)):
            nd.location = (0 + k * 180, -i * 260)
        cor, alfa = mix.outputs[2], mul.outputs[0]
    L.new(cor, b.inputs["Base Color"]); L.new(alfa, b.inputs["Alpha"])
    try:
        m.surface_render_method = "BLENDED"
    except Exception:
        m.blend_method = "BLEND"
    m.use_backface_culling = True
    m["expressao"] = ""
    return m


def _layers(expr):
    J = expressoes_json()
    if isinstance(expr, str):
        if expr.startswith("fala:"):
            return {"boca": J["visemas"][expr[5:]]}, False
        if expr in J["presets"]:
            return J["presets"][expr], True
        raise KeyError(f"expressão desconhecida: {expr}")
    return expr, True


def aplicar_expressao(mat, expr):
    """Troca as camadas (preserva 'marcas'). Um preset/dict completo limpa as camadas que não cita."""
    d, completo = _layers(expr)
    N = mat.node_tree.nodes
    extras = list(d.get("extras", []))
    for cam in CAMADAS_ROSTO:
        if cam == "marcas":
            continue
        if cam.startswith("extra"):
            idx = int(cam[5:]) - 1
            val = extras[idx] if idx < len(extras) else None
            if not completo and "extras" not in d:
                continue
        else:
            if cam not in d and not completo:
                continue
            val = d.get(cam)
        N["camada_" + cam].image = _img(val)
    if isinstance(expr, str):
        mat["expressao"] = expr


def falar(mat, letra):
    aplicar_expressao(mat, "fala:" + letra)


# ---------- animação (troca de imagem por quadro) ----------
def animar_rosto(mat, eventos):
    """eventos: lista de (quadro, expressão). Grava em mat['timeline_rosto'] (JSON) e registra o handler."""
    ev = sorted(((int(f), e) for f, e in eventos), key=lambda x: x[0])
    mat["timeline_rosto"] = json.dumps(ev, ensure_ascii=False)
    registrar_handler_rosto()


def _handler_rosto(scene, *_):
    f = scene.frame_current
    for mat in bpy.data.materials:
        tl = mat.get("timeline_rosto")
        if not tl:
            continue
        ev = json.loads(tl)
        # base = último evento completo até f; por cima, a última fala depois dele
        base, fala = None, None
        for q, e in ev:
            if q > f:
                break
            if isinstance(e, str) and e.startswith("fala:"):
                fala = e
            else:
                base, fala = e, None
        chave = json.dumps([base, fala], ensure_ascii=False)
        if mat.get("_rosto_estado") == chave:
            continue
        if base is not None:
            aplicar_expressao(mat, base)
        if fala is not None:
            aplicar_expressao(mat, fala)
        mat["_rosto_estado"] = chave


def registrar_handler_rosto():
    hs = bpy.app.handlers.frame_change_pre
    for h in list(hs):
        if getattr(h, "__name__", "") == "_handler_rosto":
            hs.remove(h)
    hs.append(_handler_rosto)


def visemas_rhubarb(caminho_tsv, fps):
    """Converte a saída TSV do Rhubarb Lip Sync (tempo<TAB>letra) em eventos [(quadro, 'fala:L')]."""
    ev = []
    for linha in open(caminho_tsv, encoding="utf-8"):
        p = linha.strip().split()
        if len(p) >= 2:
            ev.append((round(float(p[0]) * fps), "fala:" + p[1]))
    return ev
