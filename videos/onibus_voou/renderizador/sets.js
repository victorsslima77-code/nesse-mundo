// Cenário de "O ônibus que voou": cidade_muralha + bunker_patio (mesmo sistema de coordenadas) + peças animáveis + efeitos + luz por plano.
// three = (x_bl, z_bl, −y_bl). Muro em z −60..−66 (altura 42); barricada norte do bunker em z −21; rampa (pé z 21 → borda z −17, y 15);
// garagem z 58..100 (portão em z 58); abrigo x −60..−26, z 62..100; carro do alarme (84, 0, 30); trecho quebrável x 63, z 16..44.
import { THREE, glb, mergeStatic, skyHDR, ENV, solidBox, hash, AV_SRC, canvasSky, clamp, lerp, B2T } from './core.js';
export const SETS = {};
const tc = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.flipY = false; return t; };
function spriteTex(stops) { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  stops.forEach(([o, col]) => g.addColorStop(o, col)); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); }
function fit(x, s, maxW, font) { let f = font; x.font = f; while (x.measureText(s).width > maxW) { const n = parseInt(f.match(/(\d+)px/)[1]) - 4; f = f.replace(/\d+px/, n + 'px'); x.font = f; } return f; }
// textos nas faces com UV 0..1 (glTF: flipY=false, topo da imagem = topo da face)
function faceTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h); return tc(c); }
function titulo() { return faceTex(1024, 300, (x, w, h) => { x.fillStyle = '#dccaa0'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(80,50,20,0.12)'; for (let i = 0; i < 40; i++) { x.beginPath(); x.ellipse(hash(i) * w, hash(i * 3) * h, 60, 14, 0, 0, 7); x.fill(); }
  x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#3a1d10'; x.font = fit(x, 'DIAS DESDE QUE ALGUÉM', w * 0.9, '900 96px Montserrat'); x.fillText('DIAS DESDE QUE ALGUÉM', w / 2, h * 0.32);
  x.font = fit(x, 'TENTOU ESCALAR', w * 0.9, '900 96px Montserrat'); x.fillText('TENTOU ESCALAR', w / 2, h * 0.72); }); }
function numero(n) { return faceTex(1024, 640, (x, w, h) => { x.fillStyle = '#18261f'; x.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { x.strokeStyle = `rgba(230,235,225,${0.04 + hash(i * 3) * 0.08})`; x.lineWidth = 18 + hash(i) * 40; x.beginPath(); const ax = hash(i * 2) * w, ay = hash(i * 5) * h; x.moveTo(ax, ay); x.quadraticCurveTo(ax + 80, ay - 40 + hash(i * 7) * 80, ax + 160 + hash(i * 9) * 200, ay + (hash(i * 4) - 0.5) * 60); x.stroke(); } for (let i = 0; i < 40; i++) { x.fillStyle = 'rgba(230,230,220,0.18)'; x.font = '700 38px Montserrat'; x.fillText(['|||', 'IIII', '/', 'x'][i % 4], hash(i * 11) * w, hash(i * 13) * h); }
  x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '900 400px Montserrat'; x.fillStyle = 'rgba(214,212,200,0.92)'; x.fillText(String(n), w / 2, h * 0.54); }); }
function aviso(l1, l2) { return faceTex(1024, 512, (x, w, h) => { x.fillStyle = '#f2c81e'; x.fillRect(0, 0, w, h); x.strokeStyle = '#111'; x.lineWidth = 26; x.strokeRect(24, 24, w - 48, h - 48);
  x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#111'; x.font = fit(x, l1, w * 0.86, '900 150px Montserrat'); x.fillText(l1, w / 2, h * 0.36); x.font = fit(x, l2, w * 0.86, '900 120px Montserrat'); x.fillText(l2, w / 2, h * 0.7); }); }
// ---------------- efeitos ----------------
function makeFx(scene) {
  const fx = {};
  const NP = 3000, pg = new THREE.BufferGeometry(); const pp = new Float32Array(NP * 3), pc = new Float32Array(NP * 3);
  pg.setAttribute('position', new THREE.BufferAttribute(pp, 3)); pg.setAttribute('color', new THREE.BufferAttribute(pc, 3));
  const spr = spriteTex([[0, 'rgba(255,255,255,1)'], [0.35, 'rgba(255,255,255,0.55)'], [1, 'rgba(255,255,255,0)']]);
  fx.sparks = new THREE.Points(pg, new THREE.PointsMaterial({ map: spr, size: 0.35, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  fx.sparks.frustumCulled = false; scene.add(fx.sparks); fx.np = 0;
  const NS = 1400, sg = new THREE.BufferGeometry(); const sp = new Float32Array(NS * 3); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3));
  const dust = spriteTex([[0, 'rgba(150,135,115,0.9)'], [0.5, 'rgba(140,125,105,0.5)'], [1, 'rgba(130,115,95,0)']]);
  fx.dust = new THREE.Points(sg, new THREE.PointsMaterial({ map: dust, size: 6, transparent: true, depthWrite: false, opacity: 0.7 })); fx.dust.frustumCulled = false; scene.add(fx.dust); fx.ns = 0;
  const NK = 500, kg = new THREE.BufferGeometry(); const kp = new Float32Array(NK * 3); kg.setAttribute('position', new THREE.BufferAttribute(kp, 3));
  const smk = spriteTex([[0, 'rgba(40,40,44,0.9)'], [0.5, 'rgba(50,50,55,0.5)'], [1, 'rgba(50,50,55,0)']]);
  fx.smoke = new THREE.Points(kg, new THREE.PointsMaterial({ map: smk, size: 2.6, transparent: true, depthWrite: false, opacity: 0.75 })); fx.smoke.frustumCulled = false; scene.add(fx.smoke); fx.nk = 0;
  const C = new THREE.Color();
  fx.spark = (x, y, z, col) => { if (fx.np >= NP) return; const i = fx.np++; pp[i * 3] = x; pp[i * 3 + 1] = y; pp[i * 3 + 2] = z; C.set(col); pc[i * 3] = C.r; pc[i * 3 + 1] = C.g; pc[i * 3 + 2] = C.b; };
  fx.puff = (x, y, z) => { if (fx.ns >= NS) return; const i = fx.ns++; sp[i * 3] = x; sp[i * 3 + 1] = y; sp[i * 3 + 2] = z; };
  fx.smk = (x, y, z) => { if (fx.nk >= NK) return; const i = fx.nk++; kp[i * 3] = x; kp[i * 3 + 1] = y; kp[i * 3 + 2] = z; };
  // solda: chuva de faíscas a partir de p
  fx.weld = (p, T, n = 70, seed = 0) => { for (let i = 0; i < n; i++) { const a = hash(i * 3.1 + seed) * 6.28, u = (T * 2.5 + hash(i * 1.7 + seed)) % 1; const v = 2 + hash(i * 5.3) * 3;
    fx.spark(p.x + Math.cos(a) * v * u, p.y + 2.2 * u - 6 * u * u, p.z + Math.sin(a) * v * u, i % 3 ? 0xffd27a : 0xffffff); } };
  // nuvem de poeira em volta de c (impacto)
  fx.dustCloud = (c, k, r = 12, n = 160, h = 6, seed = 0) => { for (let i = 0; i < n; i++) { const a = hash(i * 2.3 + seed) * 6.28; const rr = r * Math.sqrt(hash(i * 5.1 + seed)) * (0.4 + 0.6 * k);
    fx.puff(c.x + Math.cos(a) * rr, c.y + hash(i * 8.7 + seed) * h * k + 0.5, c.z + Math.sin(a) * rr); } };
  // fumaça subindo de p
  fx.smokeTrail = (p, T, n = 60, h = 8, seed = 0) => { for (let i = 0; i < n; i++) { const u = (T * 0.6 + hash(i * 1.9 + seed)) % 1; fx.smk(p.x + (hash(i * 7.3 + seed) - 0.5) * (1 + u * 3), p.y + u * h, p.z + (hash(i * 4.4 + seed) - 0.5) * (1 + u * 3)); } };
  fx.commit = () => { for (let i = fx.np; i < NP; i++) pp[i * 3 + 1] = -9999; for (let i = fx.ns; i < NS; i++) sp[i * 3 + 1] = -9999; for (let i = fx.nk; i < NK; i++) kp[i * 3 + 1] = -9999;
    pg.attributes.position.needsUpdate = true; pg.attributes.color.needsUpdate = true; sg.attributes.position.needsUpdate = true; kg.attributes.position.needsUpdate = true; };
  const glowT = spriteTex([[0, 'rgba(255,255,255,1)'], [0.2, 'rgba(255,255,255,0.7)'], [1, 'rgba(255,255,255,0)']]);
  fx.glows = []; for (let i = 0; i < 8; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowT, color: 0xffffff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); s.visible = false; scene.add(s); fx.glows.push(s); }
  fx.lights = []; for (let i = 0; i < 4; i++) { const l = new THREE.PointLight(0xffffff, 0, 30, 1.6); scene.add(l); fx.lights.push(l); }
  fx.glow = (i, p, size, col, op = 1) => { const s = fx.glows[i]; s.visible = true; s.position.copy(p); s.scale.setScalar(size); s.material.color.set(col); s.material.opacity = op; };
  fx.light = (i, p, col, int, dist = 30) => { const l = fx.lights[i]; l.position.copy(p); l.color.set(col); l.intensity = int; l.distance = dist; };
  // faróis do ônibus: 2 holofotes que seguem o ônibus
  fx.spots = []; for (let i = 0; i < 2; i++) { const l = new THREE.SpotLight(0xfff2d0, 0, 120, 0.5, 0.5, 1.2); scene.add(l, l.target); fx.spots.push(l); }
  // corda (flashback da escalada)
  fx.rope = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 1, 8), new THREE.MeshStandardMaterial({ color: 0x8a6a3a, roughness: 0.9 })); fx.rope.geometry.translate(0, 0.5, 0); fx.rope.visible = false; scene.add(fx.rope);
  fx.hideAll = () => { fx.glows.forEach(s => s.visible = false); fx.lights.forEach(l => l.intensity = 0); fx.spots.forEach(l => l.intensity = 0); fx.rope.visible = false; fx.np = fx.ns = fx.nk = 0; };
  return fx;
}
function solidsFrom(root, re, shrink = 0.05) {
  const out = []; root.updateMatrixWorld(true);
  root.traverse(o => { if (o.isMesh && re.test(o.name)) { const bb = new THREE.Box3().setFromObject(o); if (bb.isEmpty()) return;
    const c = bb.getCenter(new THREE.Vector3()), s = bb.getSize(new THREE.Vector3()).subScalar(shrink); out.push(solidBox(o.name, c, s.max(new THREE.Vector3(0.01, 0.01, 0.01)))); } });
  return out;
}
const prep = g => { g.traverse(n => { if (n.isMesh) { n.castShadow = true; n.receiveShadow = true; if (n.material.map) n.material.map.anisotropy = 8; } }); return g; };
export function propClone(name) { let src = null; AV_SRC.itens.scene.traverse(n => { if (n.name === name) src = n; }); const c = src.clone(true);
  c.traverse(n => { if (n.isMesh) { n.castShadow = true; n.receiveShadow = true; n.material = n.material.clone(); } }); c.position.set(0, 0, 0); c.rotation.set(0, 0, 0); return c; }
// concreto do muro: cópia da textura em cinza e com contraste baixo (a foto original puxa para marrom e lê como madeira)
const _muroCache = new Map();
function muroCinza(m) { const img = m.map && m.map.image; if (!img) return; let t = _muroCache.get(img);
  if (!t) { const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.filter = 'grayscale(1) contrast(0.55) brightness(1.25)'; x.drawImage(img, 0, 0);
    t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = m.map.wrapS; t.wrapT = m.map.wrapT; t.repeat.copy(m.map.repeat); t.offset.copy(m.map.offset); t.flipY = m.map.flipY; t.anisotropy = 8; _muroCache.set(img, t); }
  m.map = t; const k = +m.name.slice(-1); m.color.setRGB(...[[0.78, 0.79, 0.82], [0.7, 0.71, 0.74], [0.84, 0.84, 0.86]][k] || [0.78, 0.79, 0.82]); m.needsUpdate = true; }
// céu pintado com nuvens de borda recortada (várias camadas de elipses pequenas, sem desfoque forte): dá estrutura ao céu
function skyCanvas(kind) {
  const c = document.createElement('canvas'); c.width = 4096; c.height = 2048; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 2048);
  if (kind === 'dia') { g.addColorStop(0, '#1f5fb8'); g.addColorStop(0.32, '#4f8fd8'); g.addColorStop(0.48, '#a9cdee'); g.addColorStop(0.52, '#d8e6f0'); g.addColorStop(1, '#8a8a80'); }
  else { g.addColorStop(0, '#2c4680'); g.addColorStop(0.28, '#7a6ea8'); g.addColorStop(0.42, '#f09a62'); g.addColorStop(0.5, '#ffcf88'); g.addColorStop(0.54, '#e0805a'); g.addColorStop(1, '#3a2e3e'); }
  x.fillStyle = g; x.fillRect(0, 0, 4096, 2048);
  if (kind !== 'dia') { const sx = 2048, sy = 960; const rg = x.createRadialGradient(sx, sy, 5, sx, sy, 520); rg.addColorStop(0, 'rgba(255,248,210,1)'); rg.addColorStop(0.12, 'rgba(255,205,130,0.75)'); rg.addColorStop(1, 'rgba(255,150,80,0)'); x.fillStyle = rg; x.fillRect(0, 0, 4096, 2048); }
  for (let i = 0; i < 70; i++) {   // nuvens: cúmulos com bordas recortadas e base sombreada
    const cx = hash(i * 5.3) * 4096, cy = 300 + hash(i * 2.9) * 640 * (kind === 'dia' ? 1 : 0.9), w = 160 + hash(i * 9) * 420, h = 40 + hash(i * 4) * 90;
    for (let k = 0; k < 46; k++) { const a = hash(i * 31 + k * 1.7) * 6.28, r = Math.sqrt(hash(i * 17 + k * 3.1)); const px = cx + Math.cos(a) * r * w, py = cy + Math.sin(a) * r * h * 0.9 - h * 0.2;
      const rr = (14 + hash(i * 7 + k) * 38) * (1 - r * 0.45);
      const top = py < cy; x.fillStyle = kind === 'dia' ? (top ? 'rgba(255,255,255,0.78)' : 'rgba(214,224,238,0.7)') : (top ? 'rgba(255,214,170,0.7)' : 'rgba(170,120,140,0.55)');
      x.beginPath(); x.arc(px, py, rr, 0, 7); x.fill(); } }
  for (let i = 0; i < 120; i++) { const cx = hash(i * 8.1 + 3) * 4096, cy = 120 + hash(i * 6.7) * 820; x.strokeStyle = kind === 'dia' ? 'rgba(255,255,255,0.22)' : 'rgba(255,200,170,0.22)'; x.lineWidth = 3 + hash(i) * 6;
    x.beginPath(); x.moveTo(cx, cy); x.bezierCurveTo(cx + 120, cy - 10, cx + 260, cy + 14, cx + 380 + hash(i * 3) * 300, cy + 4); x.stroke(); }   // cirros
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return t;
}
// detalhe estruturado no shader (sujeira em riscos verticais + emendas de chapa) para superfícies lisas sem UV (ônibus, portão)
export function addGrime(m, k = 0.12, chapa = 2.6, eixo = 'h') {
  if (m.userData.grime) return; m.userData.grime = true; m.customProgramCacheKey = () => `grime_${k}_${chapa}_${eixo}`;
  m.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWPg;').replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvWPg = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWPg;
float hg(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float ng(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hg(i), hg(i + vec2(1, 0)), f.x), mix(hg(i + vec2(0, 1)), hg(i + vec2(1, 1)), f.x), f.y); }`)
      .replace('#include <map_fragment>', `#include <map_fragment>
{ vec3 w = vWPg; float h = ${eixo === 'y' ? 'w.y' : '(w.x + w.z) * 0.7'};
  float hx = (w.x + w.z) * 0.7; float streak = ng(vec2(hx * 3.1, w.y * 0.35)) * 0.6 + ng(vec2(hx * 9.0, w.y * 1.2)) * 0.4;
  float blot = ng(w.xz * 0.45 + w.y * 0.2);
  float seam = 1.0 - smoothstep(0.0, 0.05, abs(fract(h / ${chapa.toFixed(2)}) - 0.5) * 2.0 - 0.9) * 0.0;
  float line = smoothstep(0.93, 1.0, abs(fract(h / ${chapa.toFixed(2)}) * 2.0 - 1.0));
  diffuseColor.rgb *= 1.0 - ${k.toFixed(3)} * (streak * 1.4 - 0.5) - ${k.toFixed(3)} * 0.8 * blot - 0.22 * line;
  ${eixo === 'grade' ? 'float gx = smoothstep(0.82, 1.0, abs(fract(hx / 0.55) * 2.0 - 1.0)); float gy = smoothstep(0.82, 1.0, abs(fract(w.y / 0.55) * 2.0 - 1.0)); float gz = smoothstep(0.82, 1.0, abs(fract(w.z / 0.55) * 2.0 - 1.0)); diffuseColor.rgb *= 1.0 - 0.32 * max(max(gx, gy), gz * 0.0) - 0.18 * (1.0 - abs(fract(hx / 0.55) * 2.0 - 1.0)) * 0.6;' : ''} }`);
  };
  m.needsUpdate = true;
}
export async function buildAll() {
  const scene = new THREE.Scene();
  const cid = await glb('lib/cidade_muralha.glb'); const bun = await glb('lib/bunker_patio.glb');
  const nodes = {}; for (const g of [cid, bun]) g.scene.traverse(o => { if (o.name) nodes[o.name] = o; });
  const solids = [...solidsFrom(bun.scene, /^bp_(barricada|abrigo_parede|garagem_parede|garagem_frente|garagem_verga|beliche_pe|mesa_tampo|bancada|caixa_agua$|canteiro_\d$|tambor_fogo|poste_\d$)/),
    ...solidsFrom(cid.scene, /^cm_(muro_\d|torre_\d$|jersey)/)];
  for (let i = solids.length - 1; i >= 0; i--) { const h = solids[i].obb.halfSize; if ((h.x > 40 || h.z > 40) && !/^cm_muro/.test(solids[i].name)) solids.splice(i, 1); }
  const KEEP_B = /^(bp_barreira_quebra|bp_portao_garagem|bp_teto_)/;
  const KEEP_C = /^(cm_placa_aviso_face|cm_alarme_pisca)/;
  const quebra = []; const ex = {};
  const mB = mergeStatic(bun.scene, { keep: o => KEEP_B.test(o.name) || KEEP_B.test(o.parent?.name || ''), matFix: m => { if (m.emissiveIntensity > 2) m.emissiveIntensity = 1.4; } });
  const mC = mergeStatic(cid.scene, { keep: o => KEEP_C.test(o.name) || KEEP_C.test(o.parent?.name || ''), noCast: m => /colinas|chao|grama|mato|terra|lavoura/.test(m.name), matFix: m => { if (m.emissiveIntensity > 2) m.emissiveIntensity = 1.6; if (/^cm_muro_\d/.test(m.name)) muroCinza(m); } });
  scene.add(mB, mC);
  for (const o of [...mB.children, ...mC.children]) {
    const nm = o.name || '';
    if (/^bp_barreira_quebra_\d/.test(nm)) { o.userData.p0 = o.position.clone(); o.userData.r0 = o.rotation.clone(); quebra.push(o); }
    if (nm === 'bp_portao_garagem') { ex.portao = o; o.userData.p0 = o.position.clone(); o.traverse(n => { if (n.isMesh) { n.material = n.material.clone(); addGrime(n.material, 0.32, 0.62, 'y'); } }); }
    if (/^bp_teto_/.test(nm)) ex[nm] = o;
    if (/^cm_alarme_pisca/.test(nm)) { (ex.piscas = ex.piscas || []).push(o); o.material = o.material.clone(); o.material.toneMapped = false; }
    if (/^cm_placa_aviso_face_(\d)/.test(nm)) { const k = +nm.slice(-1); o.material = new THREE.MeshStandardMaterial({ map: [aviso('SILÊNCIO!', 'ELES SEGUEM O BARULHO'), aviso('NÃO ESCALE', 'ÁREA DE QUARENTENA'), aviso('PERIGO', 'ZONA ISOLADA'), aviso('SILÊNCIO!', 'ELES OUVEM')][k], roughness: 0.6 }); if (k === 0) ex.avisoRegra = o; }
  }
  ex.quebra = quebra.sort((a, b) => a.name.localeCompare(b.name));
  // rampa: peças soltas para animar
  const ramp = prep((await glb('lib/rampa_skate_improvisada.glb')).scene); ramp.position.copy(B2T(0, -2, 0.08)); scene.add(ramp); ramp.updateMatrixWorld(true);
  ex.pecas = []; ramp.traverse(o => { if (/^rampa_peca_\d_[ed]$/.test(o.name)) { o.userData.p0 = o.position.clone(); o.userData.r0 = o.rotation.clone(); ex.pecas.push(o); } });
  ex.ramp = ramp;
  solids.push(...solidsFrom(ramp, /^rampa_(caixote|tambor|pneu)/));
  // ônibus
  // ônibus: variação da fuga (4 rodas) e variação em construção (sobre cavaletes), no mesmo grupo
  const busFuga = prep((await glb('lib/onibus_fuga.glb')).scene), busObra = prep((await glb('lib/onibus_remendado.glb')).scene);
  const bus = new THREE.Group(); bus.add(busFuga, busObra); scene.add(bus); ex.bus = bus; ex.busFuga = busFuga; ex.busObra = busObra;
  for (const busSrc of [busFuga, busObra]) busSrc.traverse(n => { if (n.isMesh && /^(obr_amarelo|obr_chapa|obr_interior|obr_banco|obr_piso|obr_aco|obr_preto)/.test(n.material.name)) addGrime(n.material, /amarelo/.test(n.material.name) ? 0.34 : 0.26, 3.05, /banco|interior|preto/.test(n.material.name) ? 'grade' : 'h');
    if (n.isMesh && /^obr_vidro/.test(n.material.name)) { n.material = n.material.clone(); n.material.transparent = true; n.material.opacity = 0.16; n.material.depthWrite = false; n.castShadow = false; }
    if (n.isMesh && /farol_luz|^farol$/.test(n.material.name)) { n.material = n.material.clone(); n.material.toneMapped = false; (ex.busLuz = ex.busLuz || []).push(n.material); } });
  // roda dianteira que solta no fim
  ex.rodaSolta = []; busFuga.traverse(n => { if (n.name === 'obr_roda' || n.name === 'obr_calota') { n.userData.p0 = n.position.clone(); n.userData.q0 = n.quaternion.clone(); ex.rodaSolta.push(n); } });
  // paredes, vidros e teto do ônibus como sólidos móveis: ninguém atravessa para fora
  busFuga.traverse(n => { if (n.isMesh && /^obr_(casca_(lado|frente|tras|teto)|vidro_)/.test(n.name)) solids.push({ name: 'onibus.' + n.name, dyn: n, on: () => bus.visible && busFuga.visible }); });
  // barreira leste quebrada (modelo da biblioteca): peças com pivô na base tombam; sacos, entulho e estacas voam para o lugar
  const bq = prep((await glb('lib/barreira_quebrada.glb')).scene); scene.add(bq); bq.visible = false; ex.bq = bq; ex.bqPecas = [];
  for (const o of [...bq.children]) { o.userData.p1 = o.position.clone(); o.userData.q1 = o.quaternion.clone(); o.userData.pivo = Math.abs(o.position.x - 63) < 0.01 && Math.abs(o.position.y - 0.08) < 0.01; ex.bqPecas.push(o); }
  // placa de contagem (vaga na parede norte interna do abrigo)
  const placa = prep((await glb('lib/placa_contagem.glb')).scene); placa.position.copy(B2T(-35, -63.06, 3.0)); scene.add(placa);
  ex.numTex = { 1094: numero(1094), 1095: numero(1095), 0: numero(0) };
  placa.traverse(o => { if (o.name === 'pc_titulo_face') o.material = new THREE.MeshStandardMaterial({ map: titulo(), roughness: 0.75 }); if (o.name === 'pc_numero_face') { o.material = new THREE.MeshStandardMaterial({ map: ex.numTex[1095], roughness: 0.9 }); ex.numFace = o; } });
  ex.placa = placa;
  // skate, caixinha de som, panela, rádio da filha
  ex.skate = prep(AV_SRC.skate.scene.clone(true)); scene.add(ex.skate);
  ex.caixa = propClone('caixa_som'); ex.caixaLuz = propClone('caixa_som_luz'); ex.caixa.add(ex.caixaLuz); ex.caixaLuz.traverse(n => { if (n.isMesh) { n.material.toneMapped = false; ex.caixaLuzM = n.material; } });
  // centraliza a caixa (no asset ela fica em x=4)
  ex.caixa.traverse(n => { if (n.isMesh) { n.geometry = n.geometry.clone(); n.geometry.translate(-4, 0, 0); } });
  ex.panela = propClone('panela'); ex.panela.traverse(n => { if (n.isMesh) { n.geometry = n.geometry.clone(); n.geometry.translate(-8, 0, 0); } });
  ex.radioF = propClone('radio_walkie');
  for (const k of ['caixa', 'panela', 'radioF']) { scene.add(ex[k]); ex[k].visible = false; }
  // luzes: sol + hemisférica + práticas (abrigo, garagem, pátio)
  const sun = new THREE.DirectionalLight(0xfff3df, 3.2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
  scene.add(sun, sun.target); const hemi = new THREE.HemisphereLight(0xcfe3ff, 0x8a7a5a, 0.22); scene.add(hemi);
  const PL = (col, int, dist, p) => { const l = new THREE.PointLight(col, int, dist, 1.6); l.position.set(...p); scene.add(l); return l; };
  const prat = { abrigo: [PL(0xffc98a, 0, 30, [-50, 9.5, 80]), PL(0xffc98a, 0, 30, [-36, 9.5, 80]), PL(0xffc98a, 0, 30, [-44, 9.5, 70])],
    garagem: [PL(0xe8f2ff, 0, 40, [-12, 16, 79]), PL(0xe8f2ff, 0, 40, [0, 16, 79]), PL(0xe8f2ff, 0, 40, [12, 16, 79])],
    patio: [PL(0xffd6a0, 0, 40, [-50, 12, 40]), PL(0xffd6a0, 0, 40, [50, 12, 40]), PL(0xffd6a0, 0, 40, [-50, 12, -10]), PL(0xffd6a0, 0, 40, [50, 12, -10])],
    fogo: PL(0xff8a30, 0, 26, [-22, 4.5, 44]) };
  const fx = makeFx(scene);
  SETS.mundo = { name: 'mundo', scene, solids, lights: { sun, hemi }, kind: 'ext', extra: Object.assign(ex, { prat, sky: { dia: skyCanvas('dia'), pordosol: skyCanvas('pordosol'), noite: canvasSky('noite') } }), fx };
}
const DIR0 = new THREE.Vector3(0.3546, 0.7431, 0.5675);
export function applyLight(set, preset, camera, renderer, o = {}) {
  const { scene, lights } = set; const { sun, hemi } = lights; const e = set.extra;
  scene.environment = ENV; scene.fog = null; const key = camera.userData.key, fill = camera.userData.fill;
  const dir = DIR0.clone(); const P = e.prat; const on = (arr, v) => arr.forEach(l => l.intensity = v);
  on(P.abrigo, 0); on(P.garagem, 0); on(P.patio, 0); P.fogo.intensity = 0;
  if (preset === 'dia' || preset === 'tarde') {
    scene.background = e.sky.dia; scene.backgroundIntensity = 1.0; scene.environmentIntensity = 0.55;
    sun.color.set(preset === 'tarde' ? 0xffd9a8 : 0xfff3df); sun.intensity = preset === 'tarde' ? 3.0 : 3.3; hemi.color.set(0xcfe3ff); hemi.groundColor.set(0x8a7a5a); hemi.intensity = 0.22; key.intensity = 1.15; fill.intensity = 0.5;
    renderer.toneMappingExposure = 0.82; scene.fog = new THREE.Fog(0xcfe0ee, 260, 2600);
    if (preset === 'tarde') dir.set(0.62, 0.42, 0.66);
    on(P.abrigo, 55); on(P.garagem, 45);
  } else if (preset === 'pordosol') {
    scene.background = e.sky.pordosol; scene.backgroundIntensity = 1.0; scene.environmentIntensity = 0.45;
    sun.color.set(0xffb878); sun.intensity = 2.9; hemi.color.set(0xffc8a8); hemi.groundColor.set(0x5a4a5a); hemi.intensity = 0.32; key.intensity = 1.25; fill.intensity = 0.55;
    dir.set(0.15, 0.36, -0.92); renderer.toneMappingExposure = 0.9; scene.fog = new THREE.Fog(0xe8a878, 220, 2200);
    on(P.abrigo, 55); on(P.garagem, 50); on(P.patio, 35); P.fogo.intensity = 40;
  } else if (preset === 'noite' || preset === 'flash') {
    const fl = preset === 'flash';
    scene.background = e.sky.noite; scene.backgroundIntensity = 1.0; scene.environmentIntensity = fl ? 0.24 : 0.16;
    sun.color.set(0x9fb8ff); sun.intensity = fl ? 1.1 : 0.7; hemi.color.set(0x6a88d0); hemi.groundColor.set(0x2a2a3a); hemi.intensity = fl ? 0.4 : 0.3; key.intensity = 1.35; fill.intensity = 0.6;
    dir.set(-0.4, 0.6, -0.7); renderer.toneMappingExposure = fl ? 1.0 : 0.95; scene.fog = new THREE.Fog(0x1a2440, 160, 1400);
    on(P.abrigo, 70); on(P.garagem, 70); on(P.patio, 45); P.fogo.intensity = 50;
  }
  dir.normalize(); set.sunDir = dir;
  const fwd = new THREE.Vector3(); camera.getWorldDirection(fwd);
  const center = camera.position.clone().addScaledVector(fwd, camera.userData.wide ? 60 : 25); center.y = 0;
  sun.position.copy(center).addScaledVector(dir, 400); sun.target.position.copy(center);
  const sc = sun.shadow.camera; const span = camera.userData.wide ? 130 : 50;
  sc.left = -span; sc.right = span; sc.top = span; sc.bottom = -span; sc.near = 1; sc.far = 900; sc.updateProjectionMatrix();
}
