// node render2.mjs k n   — renderiza os quadros que faltam (f % n == k), reabrindo o navegador a cada 200 quadros ou se o WebGL cair
import { openPage } from './render_srv.mjs'; import fs from 'fs';
const [k, n] = process.argv.slice(2).map(Number); const N = 5051, OUT = process.env.OUT || 'frames', ST = +(process.env.ST || 1), RW = process.env.RW || 1080, RH = process.env.RH || 1920;
fs.mkdirSync(OUT, { recursive: true });
const todo = () => { const L = []; for (let f = k * ST; f < N; f += n * ST) if (!fs.existsSync(`${OUT}/f${String(f).padStart(5, '0')}.jpg`)) L.push(f); return L; };
let L = todo(); console.log(`w${k}: faltam ${L.length}`);
while (L.length) {
  let browser, page;
  try { ({ browser, page } = await openPage('http://app.local/scene.html?w=' + RW + '&h=' + RH, 540, 960));
  await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
  let c = 0; const t0 = Date.now();
  for (const f of L) {
    const d = await page.evaluate(t => window.renderAt(t, 0.95), f / 60);
    if (await page.evaluate(() => window.lost())) { console.log(`w${k}: contexto perdido no quadro ${f}, reabrindo`); break; }
    const fn = `${OUT}/f${String(f).padStart(5, '0')}.jpg`; fs.writeFileSync(fn + '.tmp', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(fn + '.tmp', fn);
    if (++c % 30 === 0) console.log(`w${k}: ${c} quadros, ${((Date.now() - t0) / c / 1000).toFixed(2)} s/quadro`);
    if (c >= +(process.env.CHUNK || 150)) break;
  }
  } catch (e) { console.log(`w${k}: erro (${e.message.split('\n')[0]}), reabrindo`); }
  try { await browser.close(); } catch (e) { }
  L = todo();
}
console.log(`w${k}: fim`);
