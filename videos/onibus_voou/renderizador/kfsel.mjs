// node kfsel.mjs "query" out_prefix i1 i2 ...  -> quadros do meio dos planos escolhidos
import { openPage } from './render_srv.mjs'; import fs from 'fs';
const [q, pre, ...ids] = process.argv.slice(2);
const { browser, page } = await openPage(`http://app.local/scene.html?w=360&h=640&${q}`, 360, 640);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const info = await page.evaluate(() => window.shotInfo());
for (const i of ids.map(Number)) { const s = info[i]; const t = i === 0 ? 0 : (s.t0 + s.t1) / 2; const d = await page.evaluate(t => window.renderAt(t, 0.9), t); fs.writeFileSync(`${pre}_${i}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
await browser.close();
