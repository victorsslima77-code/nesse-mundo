"""Marca os props da escola como assets (usado pela exportação glTF; build_library.py faz o mesmo com IDs fixos)."""
exec(open(LIB, encoding="utf-8").read())
ITENS = [("arvore_a", "Props/Natureza", "Árvore redonda, copa em tufos com folhas 3D"), ("arvore_b", "Props/Natureza", "Árvore alta verde-clara, folhas 3D"),
         ("arvore_c", "Props/Natureza", "Árvore grande e aberta, galhos à vista, folhas 3D"), ("arvore_d", "Props/Natureza", "Árvore pequena, folhas 3D"),
         *[(f"arvore_{k}_longe", "Props/Natureza", f"Versão leve da arvore_{k}, para fundos e florestas") for k in "abcd"],
         ("arbusto", "Props/Natureza", "Arbusto com folhas 3D"), ("banco", "Props/Mobiliario", "Banco de praça"),
         ("poste", "Props/Mobiliario", "Poste com globo"), ("onibus", "Props/Veiculos", "Ônibus escolar amarelo"),
         ("janela_a", "Construcoes/Detalhes", "Janela de escola com desenhos"),
         ("janela_b", "Construcoes/Detalhes", "Janela de escola com desenhos"),
         ("janela_c", "Construcoes/Detalhes", "Janela de escola com desenhos")]
n = 0
for nome, cat, desc in ITENS:
    c = bpy.data.collections.get(nome)
    if c and not c.asset_data:
        mark_asset(c, cat, desc); n += 1
for c in bpy.data.collections:
    if c.asset_data:
        continue
    if c.name.startswith("carro"):
        mark_asset(c, "Props/Veiculos", "Carro"); n += 1
    elif c.name.startswith("casa_"):
        mark_asset(c, "Construcoes/Casas", "Casa de madeira do bairro"); n += 1
result = {"marcados": n}
