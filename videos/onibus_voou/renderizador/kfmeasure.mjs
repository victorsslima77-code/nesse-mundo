// quadro-chave + máscaras (personagens e cabeças) do meio de cada plano, para medir área lisa e closes antes do render
import { openPage } from './render_srv.mjs'; import fs from 'fs';
fs.mkdirSync('kfm', { recursive: true });
const { browser, page } = await openPage('http://app.local/scene.html?w=270&h=480', 270, 480);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const info = await page.evaluate(() => window.shotInfo());
for (const s of info) { for (const [k, u] of [['a', 0.25], ['b', 0.75]]) { const t = s.t0 + (s.t1 - s.t0) * u;
  fs.writeFileSync(`kfm/${s.i}_${k}_f.jpg`, Buffer.from((await page.evaluate(t => window.renderAt(t, 0.9), t)).split(',')[1], 'base64'));
  fs.writeFileSync(`kfm/${s.i}_${k}_p.png`, Buffer.from((await page.evaluate(t => window.renderMask(t, 1), t)).split(',')[1], 'base64'));
  fs.writeFileSync(`kfm/${s.i}_${k}_h.png`, Buffer.from((await page.evaluate(t => window.renderMask(t, 2), t)).split(',')[1], 'base64')); } }
await browser.close(); console.log('ok', info.length);
