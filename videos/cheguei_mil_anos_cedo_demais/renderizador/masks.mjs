import { openPage } from './render_srv.mjs'; import fs from 'fs'; fs.rmSync('masks', { recursive: true, force: true }); fs.mkdirSync('masks');
const { browser, page } = await openPage('http://app.local/scene.html?w=270&h=480', 270, 480); await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
for (let t = 0; t < 103.1; t += 0.5) for (const [k, l] of [['h', 2], ['p', 1]]) { if (k === 'p' && t % 1) continue; const d = await page.evaluate(([t, l]) => window.renderMask(t, l), [t, l]); fs.writeFileSync(`masks/${k}_${t.toFixed(1)}.png`, Buffer.from(d.split(',')[1], 'base64')); }
await browser.close(); console.log('ok');
