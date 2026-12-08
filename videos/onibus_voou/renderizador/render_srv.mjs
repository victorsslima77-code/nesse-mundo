// Servidor via page.route: http://app.local/<caminho> -> arquivos locais
import { chromium } from 'playwright';
import fs from 'fs'; import path from 'path';
const MAP = [['/three/', '/home/claude/node_modules/three/'], ['/font/', '/home/claude/node_modules/@fontsource/montserrat/files/'],
  ['/nm/', '/home/claude/nm/'], ['/', '/home/claude/work/']];
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary', '.hdr': 'application/octet-stream', '.woff2': 'font/woff2' };
export async function openPage(url, w = 540, h = 960) {
  const exe = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
  const browser = await chromium.launch({ executablePath: exe, args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-sandbox'] });
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  page.on('console', m => { const t = m.text(); if (!t.includes('GPU stall')) console.log('[pg]', t); });
  page.on('pageerror', e => console.log('[pgerr]', e.message, (e.stack||'').split('\n').slice(0,4).join(' | ')));
  await page.route('http://app.local/**', async r => {
    const u = new URL(r.request().url()); let p = decodeURIComponent(u.pathname);
    for (const [pre, dir] of MAP) if (p.startsWith(pre)) { const f = path.join(dir, p.slice(pre.length)); if (fs.existsSync(f)) return r.fulfill({ body: fs.readFileSync(f), contentType: MIME[path.extname(f)] || 'application/octet-stream' }); break; }
    r.fulfill({ status: 404, body: 'nf ' + p });
  });
  await page.goto(url);
  return { browser, page };
}
