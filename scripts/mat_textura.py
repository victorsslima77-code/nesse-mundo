# Materiais com textura de imagem e UV explícito (exportam direto para glTF). Use depois do lib.py.
def mat_tex(name, path, rough=0.8, tint=None, spec=0.4, alpha_img=False):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = principled(m)
    t = m.node_tree.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(path, check_existing=True)
    img.pack()
    t.image = img
    col = t.outputs["Color"]
    if tint is not None:
        mx = m.node_tree.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"
        mx.inputs["Factor"].default_value = 1.0
        m.node_tree.links.new(col, _sock(mx, "A", "RGBA"))
        _sock(mx, "B", "RGBA").default_value = (*tint, 1)
        col = _sock(mx, "Result", "RGBA", out=True)
    m.node_tree.links.new(col, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    return m


def uv_mundo(ob, tam=10.0, eixos="xy"):
    """UV = coordenada do mundo / tam (textura em escala real, repetida)."""
    me = ob.data
    if not me.uv_layers:
        me.uv_layers.new(name="UVMap")
    uv = me.uv_layers.active.data
    mw = ob.matrix_world
    ia, ib = (0, 1) if eixos == "auto" else ({"x": 0, "y": 1, "z": 2}[eixos[0]], {"x": 0, "y": 1, "z": 2}[eixos[1]])
    for poly in me.polygons:
        n = poly.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        for li in poly.loop_indices:
            co = mw @ me.vertices[me.loops[li].vertex_index].co
            if eixos == "auto":
                a, b = [(1, 2), (0, 2), (0, 1)][ax]
            else:
                a, b = ia, ib
            uv[li].uv = (co[a] / tam, co[b] / tam)


def exportar_glb(colecao, caminho):
    """Exporta só a coleção para GLB (aplica modificadores)."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    for ob in bpy.context.view_layer.objects:
        ob.select_set(False)
    for ob in colecao.all_objects:
        try:
            ob.select_set(True)
        except Exception:
            pass
    bpy.ops.export_scene.gltf(filepath=caminho, export_format="GLB", export_apply=True, export_cameras=False,
                              export_lights=False, use_selection=True, export_yup=True)


def mat_tex_alpha(name, path, rough=0.7):
    """Imagem PNG com recorte por transparência (exporta como alphaMode MASK)."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = mat_tex(name, path, rough=rough)
    t = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"][0]
    b = principled(m)
    m.node_tree.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    try:
        m.blend_method = "CLIP"; m.alpha_threshold = 0.5
    except Exception:
        pass
    try:
        m.surface_render_method = "DITHERED"
    except Exception:
        pass
    m.use_backface_culling = False
    return m
