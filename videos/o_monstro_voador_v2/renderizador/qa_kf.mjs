import { openPage } from './render_srv.mjs'; import fs from 'fs'; fs.rmSync('qa', { recursive: true, force: true }); fs.mkdirSync('qa');
const { browser, page } = await openPage('http://app.local/scene.html?w=270&h=480', 270, 480); await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const wr = (n, d) => fs.writeFileSync('qa/' + n, Buffer.from(d.split(',')[1], 'base64')); const sg = [];
for (let t = 0; t < 68.6; t += 0.5) { wr(`f_${t.toFixed(1)}.jpg`, await page.evaluate(t => window.renderAt(t, .92), t)); wr(`h_${t.toFixed(1)}.png`, await page.evaluate(t => window.renderMask(t, 2), t)); wr(`p_${t.toFixed(1)}.png`, await page.evaluate(t => window.renderMask(t, 1), t)); }
for (let t = 6.98; t < 9.5; t += .1) sg.push([t, await page.evaluate(t => window.signCorners(t), t)]); fs.writeFileSync('qa/sign.json', JSON.stringify(sg)); fs.writeFileSync('qa/info.json', JSON.stringify(await page.evaluate(() => window.shotInfo()))); await browser.close();
