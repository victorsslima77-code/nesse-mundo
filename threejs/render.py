"""Renderiza o cenário exportado (biblioteca/gltf/escola.glb) no three.js, em Chromium sem tela.
Pré-requisitos (uma vez, dentro de threejs/):  npm i three  e  pip install playwright && playwright install chromium
Uso: python threejs/render.py [cam_rua,cam_portao,cam_aereo,cam_cerca] [parametros] [prefixo]
Parâmetros aprovados (aproximam o look do Blender): tm=agx&sun=2.0&env=0.55&rot=0&sat=1.15&con=1.06
Em máquina com GPU, troque o swiftshader por --use-angle=default (ou remova os flags)."""
import asyncio, os, sys, time, base64, mimetypes
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NM = os.path.join(HERE, "node_modules", "three")
OUT = os.path.join(ROOT, "renders", "threejs")
FILES = {"index.html": os.path.join(HERE, "index.html"),
         "escola.glb": os.path.join(ROOT, "biblioteca", "gltf", "escola.glb"),
         "cena.json": os.path.join(ROOT, "biblioteca", "gltf", "cena.json"),
         "sky_4k.hdr": os.path.join(ROOT, "tex", "sky_4k.hdr")}
os.makedirs(OUT, exist_ok=True)
CAMS = sys.argv[1].split(",") if len(sys.argv) > 1 else ["cam_rua", "cam_portao", "cam_aereo", "cam_cerca"]
QS = sys.argv[2] if len(sys.argv) > 2 else "tm=agx&sun=2.0&env=0.55&rot=0&sat=1.15&con=1.06"
TAG = sys.argv[3] if len(sys.argv) > 3 else "t"


async def route(r):
    u = r.request.url.replace("http://app.local/", "")
    u = u.split("?")[0]
    p = os.path.join(NM, u[len("three/"):]) if u.startswith("three/") else FILES.get(u, "")
    if not os.path.isfile(p):
        await r.fulfill(status=404, body="nf"); return
    ct = mimetypes.guess_type(p)[0] or "application/octet-stream"
    if p.endswith(".js"):
        ct = "text/javascript"
    await r.fulfill(status=200, body=open(p, "rb").read(), headers={"Content-Type": ct})


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
                                           "--ignore-gpu-blocklist", "--disable-gpu-sandbox"])
        pg = await b.new_page(viewport={"width": 540, "height": 960})
        pg.on("console", lambda m: print("[console]", m.text) if m.type in ("error", "warning", "log") else None)
        pg.on("pageerror", lambda e: print("[pageerror]", e))
        await pg.route("http://app.local/**", route)
        t = time.time()
        await pg.goto("http://app.local/index.html?" + QS)
        await pg.wait_for_function("window.READY === true", timeout=600000)
        print("carregou em", round(time.time() - t, 1), "s", await pg.evaluate("window.INFO"))
        rots = os.environ.get("ROTS")
        jobs = [(c, None) for c in CAMS] if not rots else [(CAMS[0], float(x)) for x in rots.split(",")]
        for c, rv in jobs:
            if rv is not None:
                await pg.evaluate(f"window.setRot({rv})")
            t1 = time.time()
            ms = await pg.evaluate(f"window.renderCam('{c}')")
            ms2 = await pg.evaluate(f"window.renderCam('{c}')")
            data = await pg.evaluate("document.querySelector('canvas').toDataURL('image/jpeg', 0.92)")
            open(f"{OUT}/{TAG}_{c}" + (f"_r{rv}" if rv is not None else "") + ".jpg", "wb").write(base64.b64decode(data.split(",")[1]))
            print(c, "quadro completo (2 renders + leitura):", round(time.time() - t1, 2), "s")
        await b.close()

asyncio.run(main())
