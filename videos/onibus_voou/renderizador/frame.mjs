// node frame.mjs W H t1 t2 ... -> quadros/q_<t>.jpg
import { openPage } from './render_srv.mjs'; import fs from 'fs';
const [w, h, ...ts] = process.argv.slice(2); fs.mkdirSync('quadros', { recursive: true });
const { browser, page } = await openPage(`http://app.local/scene.html?w=${w}&h=${h}`, Math.min(540, +w), Math.min(960, +h));
const t0 = Date.now(); await page.waitForFunction('window.READY===true', null, { timeout: 900000 }); console.log('pronto em', ((Date.now() - t0) / 1000).toFixed(1), 's');
for (const t of ts) { const a = Date.now(); const d = await page.evaluate(t => window.renderAt(t, 0.92), +t); fs.writeFileSync(`quadros/q_${(+t).toFixed(2)}.jpg`, Buffer.from(d.split(',')[1], 'base64')); console.log('t', t, ((Date.now() - a) / 1000).toFixed(2), 's'); }
await browser.close();
