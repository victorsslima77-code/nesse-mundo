import { openPage } from './render_srv.mjs'; import fs from 'fs';
const { browser, page } = await openPage('http://app.local/scene.html?w=90&h=160', 90, 160);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const N = 5051, t0 = Date.now(); const cs = await page.evaluate(async N => { const o = []; for (let f = 0; f < N; f++) { window.checkOnly(f / 60); if (f % 3 === 0) o.push([f / 60, ...window.camState(f / 60)]); } return o; }, N);
const hits = await page.evaluate(() => window.hits()), info = await page.evaluate(() => window.shotInfo()); const agg = {};
for (const h of hits) { const i = info.findIndex(s => h.t < s.t1); const k = `${info[i].t0} ${h.quem} x ${h.com}`; (agg[k] = agg[k] || [h.t, h.t, 0]); agg[k][1] = h.t; agg[k][2]++; }
console.log('colisões', hits.length, ((Date.now() - t0) / 1000).toFixed(0) + 's'); console.log(JSON.stringify(agg, null, 0).replace(/\],/g, '],\n'));
fs.writeFileSync('cam.json', JSON.stringify(cs)); fs.writeFileSync('work/beats.json', JSON.stringify(info, null, 1)); await browser.close();
