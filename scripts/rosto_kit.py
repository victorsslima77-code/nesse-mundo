"""Kit de expressões para QUALQUER avatar da biblioteca Neste Mundo (Python comum com Pillow).
Converte o pacote de rosto em camadas "RbxFacePanelRig v0.1" (MrXen0) para o formato padrão da faixa de rosto
dos avatares (1024 x 520, transparente, frente no meio) e gera os presets de expressão e os visemas (boca da fala).

Uso: python3 scripts/rosto_kit.py --pacote <pasta extraída do zip>/textures [--saida biblioteca/rosto]
Saída:
  camadas/olhos/NNNN.png, olhos_e/, olhos_d/, sobrancelhas/, sobrancelhas_e/, sobrancelhas_d/, cilios/,
  boca/NNNN.png (paradas), fala/NNNN.png (fala), extras/NNNN.png (já coloridos), prontos/NNNN.png (rostos inteiros)
  expressoes.json  (presets: nome -> camadas, e visemas: letra -> boca de fala)
  previa_numerada.jpg (todas as expressões numeradas, sobre cor de pele, para conferir e pedir ajustes)
Qualquer combinação = sobrepor as camadas na ordem: pronto, olhos, cilios, sobrancelhas, boca, extras, marcas.
"""
import os, json, argparse
from PIL import Image, ImageDraw

W, H = 1024, 520                 # faixa do rosto (150° de cilindro x altura reta + 0,12)
SQ_W, SQ_H = 720, 720            # quadrado do rosto do pacote projetado na faixa (largura x altura em px)
X0, Y0 = (W - SQ_W) // 2, -130   # canto: centralizado; sobrancelhas logo abaixo da linha do cabelo, boca acima da borda

# cor das camadas "extras" (o pacote as traz em branco, para colorir); as RGBA já coloridas ficam como estão
COR_EXTRA = {1: (200, 30, 30), 2: (200, 30, 30), 3: (200, 30, 30), 4: (226, 110, 100), 5: (205, 40, 35),
             6: (40, 28, 24), 7: (226, 110, 100), 8: (150, 85, 70), 9: (150, 85, 70), 10: (150, 85, 70),
             11: (150, 85, 70), 12: (205, 40, 35), 21: (236, 120, 130), 22: (120, 70, 50), 23: (236, 120, 130)}
NOME_EXTRA = {1: "arranhao", 2: "arranhao_2", 3: "arranhao_3", 4: "bochecha_riscos", 5: "veia_raiva",
              6: "tensao", 7: "olheira", 8: "cicatriz", 9: "cicatriz_2", 10: "cicatriz_3", 11: "cicatriz_4",
              12: "x_testa", 13: "sangue", 14: "sangue_2", 15: "sangue_3", 16: "corte", 17: "corte_2",
              18: "respingo", 19: "hematoma", 20: "hematoma_2", 21: "corado", 22: "sardas", 23: "corado_2"}

PASTAS = {  # destino: (pasta no pacote, prefixo do arquivo)
    "olhos": ("Eyes/join", "eye."), "olhos_e": ("Eyes/L", "L_eye."), "olhos_d": ("Eyes/R", "R_eye."),
    "sobrancelhas": ("Eyebrows", "eyebrow."), "sobrancelhas_e": ("Eyebrows/L", "L_eyebrow."),
    "sobrancelhas_d": ("Eyebrows/R", "R_eyebrow."), "cilios": ("Eyelashes/Join", "eyelashes."),
    "boca": ("Mouth/Stills", "mouth."), "fala": ("Mouth/Speech", "mouth."),
    "extras": ("Additions", "addition."), "prontos": ("Misc", "texture."),
}

# Presets montados com as camadas (números = arquivos do pacote). Olhos do pacote: 10 formatos x posição da pupila
# (1-10 sem pupila, 11-20 no centro, 21-30 para baixo, 31-40 para a esquerda da imagem, 41-49 para a direita).
PRESETS = {
    "neutro":       {"olhos": 11, "sobrancelhas": 2, "boca": 65},
    "sorriso":      {"olhos": 11, "sobrancelhas": 2, "boca": 61},
    "feliz":        {"olhos": 30, "sobrancelhas": 4, "boca": 63, "extras": [23]},
    "gargalhada":   {"olhos": 10, "sobrancelhas": 4, "boca": 68, "extras": [21]},
    "sorriso_malandro": {"olhos": 17, "sobrancelhas": 5, "boca": 70},
    "confiante":    {"olhos": 16, "sobrancelhas": 5, "boca": 54},
    "durao":        {"olhos": 16, "cilios": 9, "boca": 65},
    "desconfiado":  {"olhos": 13, "sobrancelhas": 5, "boca": 57},
    "bravo":        {"olhos": 19, "boca": 66, "extras": [5]},
    "furioso":      {"olhos": 29, "boca": 72, "extras": [5, 6]},
    "triste":       {"olhos": 22, "sobrancelhas": 1, "boca": 46},
    "choro":        {"olhos": 20, "sobrancelhas": 1, "boca": 46, "extras": ["lagrimas"]},
    "espanto":      {"olhos": 15, "sobrancelhas": 4, "boca": 33},
    "medo":         {"olhos": 5, "sobrancelhas": 4, "boca": 62, "extras": [6]},
    "nervoso":      {"olhos": 12, "sobrancelhas": 1, "boca": 36, "extras": [6]},
    "entediado":    {"olhos": 18, "sobrancelhas": 6, "boca": 53},
    "pensativo":    {"olhos": 31, "sobrancelhas": 1, "boca": 57},
    "olhando_esq":  {"olhos": 41, "sobrancelhas": 2, "boca": 65},
    "olhando_dir":  {"olhos": 31, "sobrancelhas": 2, "boca": 65},
    "piscadinha":   {"olhos_e": 11, "olhos_d": 20, "sobrancelhas": 2, "boca": 52},
    "envergonhado": {"olhos": 21, "sobrancelhas": 1, "boca": 56, "extras": [21]},
    "lingua":       {"olhos": 10, "sobrancelhas": 2, "boca": 39},
    "olhos_fechados": {"olhos": 20, "sobrancelhas": 2, "boca": 65},
    # expressões meme (rostos prontos do pacote, inteiros)
    "meme_sorriso_amarelo": {"pronto": 10}, "meme_malvado": {"pronto": 12}, "meme_desconfiado": {"pronto": 13},
    "meme_arregalado": {"pronto": 19}, "meme_pavor": {"pronto": 28}, "meme_emburrado": {"pronto": 30},
    "meme_olhos_vazios": {"pronto": 45}, "meme_raiva": {"pronto": 62}, "meme_pidao": {"pronto": 77},
    "meme_emocionado": {"pronto": 78}, "meme_grito": {"pronto": 87},
    "meme_tonto": {"pronto": 54}, "meme_nocaute": {"pronto": 31},
    # variações para enriquecer as narrativas ("fala:N" = boca do conjunto de fala)
    "surpreso_feliz":   {"olhos": 15, "sobrancelhas": 4, "boca": 63},
    "chocado":          {"olhos": 5, "sobrancelhas": 4, "boca": "fala:30"},
    "horrorizado":      {"olhos": 25, "sobrancelhas": 1, "boca": "fala:8", "extras": [6]},
    "gritando":         {"olhos": 19, "boca": "fala:17", "extras": [5]},
    "chorando_alto":    {"olhos": 10, "sobrancelhas": 1, "boca": "fala:8", "extras": ["lagrimas"]},
    "desesperado":      {"olhos": 25, "sobrancelhas": 1, "boca": 31, "extras": [6]},
    "nervoso_sorrindo": {"olhos": 15, "sobrancelhas": 1, "boca": 67, "extras": [6]},
    "assustado_lado":   {"olhos": 35, "sobrancelhas": 4, "boca": 62},
    "determinado":      {"olhos": 19, "sobrancelhas": 5, "boca": 53},
    "raiva_contida":    {"olhos": 19, "boca": 73, "extras": [6]},
    "mal_humorado":     {"olhos": 16, "sobrancelhas": 5, "boca": 46},
    "concentrado":      {"olhos": 23, "sobrancelhas": 5, "boca": 48},
    "de_olho":          {"olhos": 37, "sobrancelhas": 5, "boca": 57},
    "sarcastico":       {"olhos": 18, "sobrancelhas_e": 4, "sobrancelhas_d": 6, "boca": 54},
    "confuso":          {"olhos": 13, "sobrancelhas_e": 4, "sobrancelhas_d": 5, "boca": 49},
    "travesso":         {"olhos": 17, "sobrancelhas": 5, "boca": 52},
    "orgulhoso":        {"olhos": 30, "sobrancelhas": 2, "boca": 60},
    "vitorioso":        {"olhos": 10, "sobrancelhas": 4, "boca": 64},
    "aliviado":         {"olhos": 20, "sobrancelhas": 2, "boca": 56},
    "timido":           {"olhos": 21, "sobrancelhas": 1, "boca": 56, "extras": [21]},
    "beijo":            {"olhos": 20, "sobrancelhas": 2, "boca": 41, "extras": [21]},
    "assobiando":       {"olhos": 21, "sobrancelhas": 2, "boca": "fala:21"},
    "decepcionado":     {"olhos": 26, "sobrancelhas": 1, "boca": 55},
    "cansado":          {"olhos": 18, "sobrancelhas": 1, "boca": 57, "extras": [7]},
    "exausto":          {"olhos": 28, "sobrancelhas": 1, "boca": "fala:25", "extras": [7]},
    "sonolento":        {"olhos": 8, "sobrancelhas": 6, "boca": 48},
    "com_frio":         {"olhos": 12, "sobrancelhas": 1, "boca": 62},
    "nojo":             {"olhos": 13, "sobrancelhas": 5, "boca": 50},
    "dor":              {"olhos": 10, "sobrancelhas": 1, "boca": 66, "extras": [6]},
    "machucado":        {"olhos": 26, "sobrancelhas": 1, "boca": 57, "extras": [8, 19]},
    # protagonista (só camadas do pacote; o curativo vem da camada fixa 'marcas' do personagem)
    "protagonista_durao":      {"olhos": 16, "cilios": 9, "boca": 54},
    "protagonista_confiante":  {"olhos": 17, "sobrancelhas_e": 4, "sobrancelhas_d": 5, "boca": 70},
    "protagonista_bravo":      {"olhos": 19, "sobrancelhas": 5, "boca": 72, "extras": [5]},
    "protagonista_espanto":    {"olhos": 15, "sobrancelhas": 4, "boca": "fala:30"},
    "protagonista_medo":       {"olhos": 25, "sobrancelhas": 1, "boca": 62, "extras": [6]},
    "protagonista_choro":      {"olhos": 10, "sobrancelhas": 1, "boca": "fala:8", "extras": ["lagrimas"]},
    "protagonista_gargalhada": {"olhos": 10, "sobrancelhas": 4, "boca": 69, "extras": [21]},
}
# Visemas (boca da fala) no padrão Rhubarb Lip Sync: X repouso, A M/B/P, B K/S/T, C E, D A, E O, F U/W, G F/V, H L
VISEMAS = {"X": ("boca", 65), "A": ("boca", 53), "B": ("fala", 14), "C": ("fala", 19), "D": ("fala", 26),
           "E": ("fala", 18), "F": ("fala", 21), "G": ("fala", 13), "H": ("fala", 25)}


def projeta(im):
    """quadrado do pacote -> faixa 1024x520 transparente"""
    im = im.convert("RGBA").resize((SQ_W, SQ_H), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(im, (X0, Y0)) if Y0 >= 0 else out.alpha_composite(im.crop((0, -Y0, SQ_W, SQ_H)), (X0, 0))
    return out


AREA = (512, 84, 560, 410)       # rostos prontos: centro x, topo (abaixo da franja), largura e altura máximas


def encaixa(im):
    """rosto pronto do pacote (telas de tamanhos variados) -> recortado e centrado na área visível da faixa"""
    im = im.convert("RGBA")
    bb = im.getchannel("A").getbbox()
    if bb:
        im = im.crop(bb)
    cx, top, mw, mh = AREA
    k = min(mw / im.width, mh / im.height)
    im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(im, (cx - im.width // 2, top + (mh - im.height) // 2))
    return out


def colore(im, cor):
    im = im.convert("RGBA")
    c = Image.new("RGBA", im.size, cor + (255,))
    c.putalpha(im.getchannel("A"))
    return c


def num(arq, pref):
    base = arq[len(pref):-4]
    return int(base) if base.isdigit() else None


def converter(pacote, saida):
    feitos = {}
    for dest, (pasta, pref) in PASTAS.items():
        src = os.path.join(pacote, pasta)
        os.makedirs(os.path.join(saida, "camadas", dest), exist_ok=True)
        lista = []
        for arq in sorted(os.listdir(src)):
            if not (arq.startswith(pref) and arq.endswith(".png")):
                continue
            n = num(arq, pref)
            if n is None:          # arquivos "prev" do pacote
                continue
            im = Image.open(os.path.join(src, arq))
            if dest == "extras" and im.mode != "RGBA" and n in COR_EXTRA:
                im = colore(im, COR_EXTRA[n])
            if dest == "prontos":   # rostos inteiros: recorta o desenho e encaixa na área visível do rosto
                encaixa(im).save(os.path.join(saida, "camadas", dest, f"{n:04d}.png"), optimize=True)
                lista.append(n)
                continue
            projeta(im).save(os.path.join(saida, "camadas", dest, f"{n:04d}.png"), optimize=True)
            lista.append(n)
        feitos[dest] = lista
    return feitos


def caminho(cam, n):
    return f"camadas/{cam}/{n:04d}.png" if isinstance(n, int) else f"camadas/{cam}/{n}.png"


def lagrimas(saida):
    """extra próprio: duas cascatas de lágrimas azuis saindo dos olhos até o queixo"""
    S = 2
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for cx in (X0 + int(0.315 * SQ_W), X0 + int(0.687 * SQ_W)):
        y0 = Y0 + int(0.47 * SQ_H)
        pts = [(cx - 16, y0), (cx + 16, y0), (cx + 22, 488), (cx - 22, 488)]
        dr.polygon([(x * S, y * S) for x, y in pts], fill=(110, 185, 240, 235))
        for sx in (-1, 1):
            dr.line([((cx + sx * 16) * S, y0 * S), ((cx + sx * 22) * S, 488 * S)], fill=(45, 115, 200, 255), width=4 * S)
        dr.ellipse(((cx - 24) * S, 476 * S, (cx + 24) * S, 506 * S), fill=(110, 185, 240, 235), outline=(45, 115, 200, 255), width=3 * S)
    im.resize((W, H), Image.LANCZOS).save(os.path.join(saida, "camadas", "extras", "lagrimas.png"))


def presets_json():
    pres = {}
    for nome, p in PRESETS.items():
        d = {}
        for cam, v in p.items():
            if cam == "extras":
                d["extras"] = [caminho("extras", n) for n in v]   # n: número do pacote ou nome de extra próprio
            elif isinstance(v, str) and v.startswith("fala:"):
                d[cam] = caminho("fala", int(v[5:]))
            else:
                d[cam] = caminho("prontos" if cam == "pronto" else cam, v)
        pres[nome] = d
    vis = {k: caminho(c, n) for k, (c, n) in VISEMAS.items()}
    nomes_extra = {v: caminho("extras", k) for k, v in NOME_EXTRA.items()}
    nomes_extra["lagrimas"] = caminho("extras", "lagrimas")
    return {"formato": "faixa de rosto 1024x520 (150° do cilindro da cabeça, frente no centro), PNG transparente",
            "ordem_camadas": ["pronto", "olhos", "olhos_e", "olhos_d", "cilios", "sobrancelhas", "sobrancelhas_e",
                              "sobrancelhas_d", "boca", "extras", "marcas"],
            "credito": "Camadas: RbxFacePanelRig v0.1 por MrXen0 (convertidas para a faixa de rosto Neste Mundo)",
            "presets": pres, "visemas": vis, "extras_por_nome": nomes_extra}


def compor(base, d, pele=(214, 160, 122)):
    im = Image.new("RGBA", (W, H), pele + (255,))
    for cam in ("desenhado", "pronto", "olhos", "olhos_e", "olhos_d", "cilios", "sobrancelhas", "sobrancelhas_e", "sobrancelhas_d", "boca"):
        if cam in d:
            im.alpha_composite(Image.open(os.path.join(base, d[cam])).convert("RGBA"))
    for e in d.get("extras", []):
        im.alpha_composite(Image.open(os.path.join(base, e)).convert("RGBA"))
    return im


def previa(base, itens, arq, cols=6):
    cw, ch = 340, 172
    rows = (len(itens) + cols - 1) // cols
    S = Image.new("RGB", (cols * cw, rows * (ch + 18)), "white")
    dr = ImageDraw.Draw(S)
    for i, (nome, d) in enumerate(itens):
        r, c = divmod(i, cols)
        S.paste(compor(base, d).resize((cw, ch)).convert("RGB"), (c * cw, r * (ch + 18)))
        dr.text((c * cw + 4, r * (ch + 18) + ch + 2), nome, fill="black")
    S.save(os.path.join(base, arq), quality=85)


def folha_numerada(base, J, arq="previa_numerada.jpg", cols=5):
    """todas as expressões (presets + visemas) numeradas, mostrando só a área visível do rosto"""
    from PIL import ImageFont
    itens = list(J["presets"].items())
    itens += [(f"fala:{k}", {"olhos": caminho("olhos", 11), "sobrancelhas": caminho("sobrancelhas", 2), "boca": v})
              for k, v in J["visemas"].items()]
    try:
        F = ImageFont.truetype("DejaVuSans-Bold.ttf", 22); F2 = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
    except Exception:
        try:
            F = ImageFont.truetype("arialbd.ttf", 22); F2 = ImageFont.truetype("arialbd.ttf", 18)
        except Exception:
            F = F2 = ImageFont.load_default()
    cw = 400; ch = int((cw - 8) * 450 / 800); lh = 32
    rows = (len(itens) + cols - 1) // cols
    S = Image.new("RGB", (cols * cw, rows * (ch + lh) + 60), "white"); dr = ImageDraw.Draw(S)
    dr.text((10, 14), f"Biblioteca Neste Mundo - expressões ({len(itens)}), numeradas", fill="black", font=F)
    for i, (nome, d) in enumerate(itens):
        r, c = divmod(i, cols)
        im = compor(base, d).crop((112, 70, 912, 520)).resize((cw - 8, ch))
        x, y = c * cw + 4, 60 + r * (ch + lh)
        S.paste(im.convert("RGB"), (x, y)); dr.text((x + 4, y + ch + 5), f"{i + 1}. {nome}", fill="black", font=F2)
    S.save(os.path.join(base, arq), quality=88)
    return [n for n, _ in itens]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pacote", required=True)
    ap.add_argument("--saida", default=os.path.join("biblioteca", "rosto"))
    a = ap.parse_args()
    feitos = converter(a.pacote, a.saida)
    lagrimas(a.saida)
    J = presets_json()
    json.dump(J, open(os.path.join(a.saida, "expressoes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    folha_numerada(a.saida, J)
    print("[rosto_kit] ok", {k: len(v) for k, v in feitos.items()})
