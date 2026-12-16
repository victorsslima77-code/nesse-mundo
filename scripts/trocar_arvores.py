"""Troca, dentro de um .blend já pronto, as árvores e arbustos pelas versões de scripts/arvores_lib.py.
Só troca a malha: posições, rotações, nomes e todo o resto do cenário ficam iguais.
Uso: blender -b --factory-startup --python scripts/trocar_arvores.py -- biblioteca/<nome>.blend [--perto X Y0 Y1]
--perto: dentro de |x| <= X e Y0 <= y <= Y1 usa a versão completa; fora, a leve (_longe). Sem ela, tudo completo."""
import bpy, os, re, sys, argparse
D = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(D, "lib.py")
ap = argparse.ArgumentParser(); ap.add_argument("blend"); ap.add_argument("--perto", nargs=3, type=float)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(a.blend))
bpy.ops.file.make_paths_absolute()
exec(open(LIB, encoding="utf-8").read())
exec(open(os.path.join(D, "arvores_lib.py"), encoding="utf-8").read())
RX = re.compile(r"^(arvore_[abcd]|arbusto)_(copa|tronco|m)(\.\d+)?$")
bpy.context.view_layer.update()
velhos = {m for m in bpy.data.meshes if RX.match(m.name)}
alvos = [(o, RX.match(o.data.name)) for o in bpy.data.objects if o.type == "MESH" and o.data in velhos]
for m in velhos:
    m.name = "_velha"
TR = bpy.data.materials.get("tronco") or mat_pbr("tronco", "bark_brown_01", tile=3, val=0.9, bump=0.5)
tmp = {}
for c in todas(lambda n: tmp.setdefault(n, bpy.data.collections.new("_T_" + n)), TR):
    for o in c.objects:
        o.data.name = re.sub(r"\.\d+$", "", o.data.name)
perto = lambda p: a.perto is None or (abs(p.x) <= a.perto[0] and a.perto[1] <= p.y <= a.perto[2])
pega = lambda n, parte: next(o.data for o in tmp[n].objects if o.data.name.endswith("_" + parte))
n1 = n2 = 0; galhos = []
for o, m in alvos:
    nome, parte = m.group(1), m.group(2)
    fonte = any(re.match(r"(arvore_[abcd]|arbusto)(\.\d+)?$", c.name) for c in o.users_collection)
    leve = nome != "arbusto" and not fonte and not perto(o.matrix_world.translation)
    o.data = pega(nome + ("_longe" if leve else ""), parte)
    n1 += 1; n2 += leve
    if nome == "arbusto":                                   # o arbusto novo tem também galhos: copia ao lado
        g = o.copy(); g.data = pega("arbusto", "galhos"); g.name = o.name.replace("arbusto_m", "arbusto_galhos")
        for c in o.users_collection:
            c.objects.link(g)
# cenário com instâncias de coleção (escola): cria as coleções leves e usa nas árvores de fundo do bairro
n3 = 0
fontes = {f"arvore_{k}": bpy.data.collections.get(f"arvore_{k}") for k in "abcd"}
insts = [o for o in bpy.data.objects if o.instance_type == "COLLECTION" and o.instance_collection in fontes.values() and o.instance_collection]
if insts:
    for n, f in fontes.items():
        c = coll(n + "_longe", bpy.data.collections.get("SRC"))
        for o in list(tmp[n + "_longe"].objects):
            c.objects.link(o)
        mark_asset(c, "Props/Natureza", f"Versão leve da {n}, para fundos e florestas")
    for o in insts:
        if o.name.split(".")[0] in ("arv", "arv_b") and not perto(o.matrix_world.translation):
            o.instance_collection = bpy.data.collections[o.instance_collection.name + "_longe"]; n3 += 1
for c in tmp.values():
    for o in list(c.objects):
        if len(o.users_collection) == 1:
            bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(c)
for m in velhos:
    if m.users == 0 or (m.users == 1 and m.use_fake_user):
        bpy.data.meshes.remove(m)
save_library(os.path.abspath(a.blend))
print(f"[trocar] {os.path.basename(a.blend)}: {n1} malhas trocadas ({n2} leves), {n3} de {len(insts)} instâncias leves")
