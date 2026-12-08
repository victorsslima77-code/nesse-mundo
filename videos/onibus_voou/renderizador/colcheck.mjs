import { openPage } from './render_srv.mjs'; import fs from 'fs';
const { browser, page } = await openPage('http://app.local/scene.html?w=270&h=480', 270, 480);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const N = Math.round(100.22 * 60); const step = parseInt(process.argv[2] || '1');
const t0 = Date.now();
for (let f = 0; f < N; f += step) await page.evaluate(t => window.checkOnly(t), f / 60);
const hits = await page.evaluate(() => window.hits()); const info = await page.evaluate(() => window.shotInfo());
const agg = {};
for (const h of hits) { const sh = info.findIndex(s => h.t < s.t1); const k = `plano ${sh + 1} (${info[sh].t0}): ${h.quem} x ${h.com}`; agg[k] = (agg[k] || 0) + 1; }
console.log('quadros', Math.ceil(N / step), 'em', ((Date.now() - t0) / 1000).toFixed(0), 's; colisões', hits.length); console.log(JSON.stringify(agg, null, 1));
fs.writeFileSync('hits_check.json', JSON.stringify(hits)); await browser.close();
