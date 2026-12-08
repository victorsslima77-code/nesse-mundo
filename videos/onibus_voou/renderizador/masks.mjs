// máscaras: layer 1 (personagens) a 1 q/s e layer 2 (cabeças) a 2 q/s, 270x480
import { openPage } from './render_srv.mjs'; import fs from 'fs';
fs.mkdirSync('masks', { recursive: true });
const { browser, page } = await openPage('http://app.local/scene.html?w=270&h=480', 270, 480);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const D = 100.22;
for (let t = 0; t < D; t += 0.5) {
  const ts = t.toFixed(1);
  const d2 = await page.evaluate(t => window.renderMask(t, 2), t); fs.writeFileSync(`masks/h_${ts}.png`, Buffer.from(d2.split(',')[1], 'base64'));
  if (Math.abs(t - Math.round(t)) < 0.01) { const d1 = await page.evaluate(t => window.renderMask(t, 1), t); fs.writeFileSync(`masks/p_${ts}.png`, Buffer.from(d1.split(',')[1], 'base64')); }
}
await browser.close(); console.log('ok');
