// Cenários (biblioteca, GLB): ponte_levadica, escola (aparada ao redor do portão) e sala_estar + potes_casa.
// Coordenadas three = (x, z, −y) do Blender. Avenida ao longo de z; ponte no z 0; sul (+z) é de onde a turma vem.
import { THREE, glb, mergeStatic, ENV, solidBox, hash, AV_SRC, tex, obbOf, noise1 } from './core.js';
export const SETS = {};
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function spriteTex(stops, n = 64) { const c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'); const g = x.createRadialGradient(n / 2, n / 2, 0, n / 2, n / 2, n / 2);
  stops.forEach(([o, col]) => g.addColorStop(o, col)); x.fillStyle = g; x.fillRect(0, 0, n, n); return new THREE.CanvasTexture(c); }
function makeFx(scene) {
  const fx = {};
  const mk = (N, t, size, op) => { const g = new THREE.BufferGeometry(); const p = new Float32Array(N * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const pts = new THREE.Points(g, new THREE.PointsMaterial({ map: t, size, transparent: true, depthWrite: false, opacity: op })); pts.frustumCulled = false; scene.add(pts); return { pts, p, n: 0, N }; };
  fx.D = mk(900, spriteTex([[0, 'rgba(225,212,190,0.8)'], [0.5, 'rgba(210,196,172,0.42)'], [1, 'rgba(200,185,160,0)']]), 2.4, 0.5);
  fx.A = mk(1400, spriteTex([[0, 'rgba(255,255,255,1)'], [0.45, 'rgba(225,245,255,0.75)'], [1, 'rgba(200,235,255,0)']], 32), 0.75, 0.95);
  fx.F = mk(300, spriteTex([[0, 'rgba(255,250,200,1)'], [0.35, 'rgba(255,190,70,0.9)'], [1, 'rgba(255,120,20,0)']], 32), 0.16, 1); fx.F.pts.material.blending = THREE.AdditiveBlending;
  const put = (S, x, y, z) => { if (S.n >= S.N) return; const i = S.n++; S.p[i * 3] = x; S.p[i * 3 + 1] = y; S.p[i * 3 + 2] = z; };
  fx.po = (x, y, z) => put(fx.D, x, y, z); fx.agua = (x, y, z) => put(fx.A, x, y, z); fx.fagulha = (x, y, z) => put(fx.F, x, y, z);
  // riscos de vento: fitas finas com cauda que some; aditivas e nas cores da roupa
  const NR = 700; const g = new THREE.BoxGeometry(1, 1, 1, 1, 1, 6); g.translate(0, 0, -0.5); const c = new Float32Array(g.attributes.position.count * 4);
  for (let i = 0; i < g.attributes.position.count; i++) { const k = 1 + g.attributes.position.getZ(i); c[i * 4] = c[i * 4 + 1] = c[i * 4 + 2] = 1; c[i * 4 + 3] = k * k; } g.setAttribute('color', new THREE.BufferAttribute(c, 4));
  const R = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.62, depthWrite: false, toneMapped: false }), NR); R.frustumCulled = false; scene.add(R); R.setColorAt(0, new THREE.Color(1, 1, 1));
  let nr = 0; const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3(), C = new THREE.Color(), zf = V(0, 0, 1), d = V(0, 0, 0);
  fx.risco = (x, y, z, dx, dy, dz, L, w, cor) => { if (nr >= NR) return; d.set(dx, dy, dz).normalize(); q.setFromUnitVectors(zf, d); m.compose(p.set(x, y, z), q, s.set(w, w, L)); R.setMatrixAt(nr, m); R.setColorAt(nr, C.set(cor)); nr++; };
  // rastro de um corredor (várias fitas ao longo do corpo)
  fx.rastro = (id, x, y, z, dx, dz, L, cor, k = 5, sc = 1) => { const n = Math.hypot(dx, dz) || 1, px = dz / n, pz = -dx / n; for (let j = 0; j < k; j++) { const a = (hash(id * 7.1 + j * 3.3) - 0.5) * 2.4 * sc, h = (0.5 + 4.6 * ((j + 0.5) / k)) * sc; fx.risco(x + px * a - dx / n * 0.6, y + h, z + pz * a - dz / n * 0.6, dx, 0, dz, L * (0.55 + 0.6 * hash(id + j * 5.5)), (0.05 + 0.10 * hash(id * 2 + j)) * sc, j % 3 === 0 ? '#ffffff' : cor); } };
  fx.hideAll = () => { fx.D.n = fx.A.n = fx.F.n = 0; nr = 0; };
  fx.commit = () => { for (const S of [fx.D, fx.A, fx.F]) { for (let i = S.n; i < S.N; i++) S.p[i * 3 + 1] = -9999; S.pts.visible = S.n > 0; S.pts.geometry.attributes.position.needsUpdate = true; } R.count = nr; R.visible = nr > 0; R.instanceMatrix.needsUpdate = true; if (R.instanceColor) R.instanceColor.needsUpdate = true; };
  return fx;
}
function skyCanvas() {
  const c = document.createElement('canvas'); c.width = 4096; c.height = 2048; const x = c.getContext('2d'); const g = x.createLinearGradient(0, 0, 0, 2048);
  g.addColorStop(0, '#1c5ab6'); g.addColorStop(0.32, '#4a8cd8'); g.addColorStop(0.47, '#9fc8ee'); g.addColorStop(0.52, '#d8e6f0'); g.addColorStop(1, '#8a8a80'); x.fillStyle = g; x.fillRect(0, 0, 4096, 2048);
  const c2 = document.createElement('canvas'); c2.width = 4224; c2.height = 2048; const y = c2.getContext('2d'); y.translate(64, 0);
  for (let i = 0; i < 80; i++) for (const dxw of [-4096, 0, 4096]) { const cx = hash(i * 5.3) * 4096 + dxw, cy = 300 + hash(i * 2.9) * 640, w = 60 + hash(i * 9) * 170, h = 34 + hash(i * 4) * 52;
    for (const [cor, dy, esc] of [['#b9cbe2', 0.34, 1], ['#dbe6f3', 0.12, 0.96], ['#ffffff', -0.14, 0.86]]) { y.fillStyle = cor;
      if (cor === '#ffffff') { y.save(); y.lineWidth = 5; }
      for (let k = 0; k < 60; k++) { const u = hash(i * 31 + k * 1.7) * 2 - 1, env = Math.sqrt(Math.max(0, 1 - u * u)), v = hash(i * 17 + k * 3.1); y.beginPath(); y.arc(cx + u * w * esc, cy + h * dy - env * h * 0.75 * v * esc, (10 + env * h * 0.42 * (0.5 + 0.7 * hash(i * 7 + k))) * esc, 0, 7); y.fill(); if (cor === '#ffffff' && k % 2) { y.strokeStyle = 'rgba(168,190,222,0.6)'; y.stroke(); } } if (cor === '#ffffff') y.restore(); } }
  x.filter = 'blur(2.5px)'; x.drawImage(c2, -64, 0); x.filter = 'none';
  for (let i = 0; i < 260; i++) { const cx = hash(i * 8.1 + 3) * 4096, cy = 120 + hash(i * 6.7) * 820; x.strokeStyle = 'rgba(255,255,255,0.22)'; x.lineWidth = 3 + hash(i) * 6; x.beginPath(); x.moveTo(cx, cy); x.bezierCurveTo(cx + 120, cy - 10, cx + 260, cy + 14, cx + 380 + hash(i * 3) * 300, cy + 4); x.stroke(); }
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return t; }
function grad(kind) { const c = document.createElement('canvas'); c.width = 4096; c.height = 2048; const x = c.getContext('2d'); const g = x.createLinearGradient(0, 0, 0, 2048);
  if (kind === 'tarde') { g.addColorStop(0, '#35599e'); g.addColorStop(0.26, '#7f83b8'); g.addColorStop(0.40, '#f09a72'); g.addColorStop(0.475, '#ffc676'); g.addColorStop(0.51, '#ffd99a'); g.addColorStop(1, '#8a6a5a'); } else { g.addColorStop(0, '#071028'); g.addColorStop(0.35, '#132a5c'); g.addColorStop(0.5, '#2c4c86'); g.addColorStop(1, '#0a1224'); }
  x.fillStyle = g; x.fillRect(0, 0, 4096, 2048); return [c, x]; }
function fimCeu(c) { const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return t; }
function ceuTarde() { const [c, x] = grad('tarde'); const sx = 1024, sy = 985; // direção −z (mar) = u 0,25
  for (let i = 0; i < 46; i++) { const cx = hash(i * 5.3) * 4096, cy = 420 + hash(i * 2.9) * 470, w = 120 + hash(i * 9) * 300; for (let k = 0; k < 16; k++) { x.fillStyle = `rgba(255,${150 + hash(i * k) * 70 | 0},${130 + hash(i + k * 3) * 60 | 0},0.13)`; x.beginPath(); x.ellipse(cx + (hash(i * 7 + k) - .5) * w, cy + (hash(i + k * 5) - .5) * 26, w * (0.2 + 0.3 * hash(k + i * 2)), 8 + 18 * hash(k * 3 + i), 0, 0, 7); x.fill(); } }
  let r = x.createRadialGradient(sx, sy, 10, sx, sy, 620); r.addColorStop(0, 'rgba(255,244,205,1)'); r.addColorStop(0.07, 'rgba(255,226,150,0.85)'); r.addColorStop(0.3, 'rgba(255,186,100,0.35)'); r.addColorStop(1, 'rgba(255,150,80,0)'); x.fillStyle = r; x.fillRect(0, 0, 4096, 2048); x.fillStyle = '#fff6d8'; x.beginPath(); x.arc(sx, sy, 56, 0, 7); x.fill(); return fimCeu(c); }
function ceuNoite() { const [c, x] = grad('noite'); for (let i = 0; i < 1300; i++) { x.fillStyle = `rgba(255,255,255,${0.3 + hash(i * 1.3) * 0.7})`; x.beginPath(); x.arc(hash(i * 7.7) * 4096, hash(i * 3.1) * 960, 0.8 + hash(i) * 2.2, 0, 7); x.fill(); } const mx = 2200, my = 700; const r = x.createRadialGradient(mx, my, 20, mx, my, 300); r.addColorStop(0, 'rgba(240,245,255,0.9)'); r.addColorStop(0.3, 'rgba(180,205,255,0.25)'); r.addColorStop(1, 'rgba(120,150,255,0)'); x.fillStyle = r; x.fillRect(mx - 320, my - 320, 640, 640); x.fillStyle = '#f6f2dd'; x.beginPath(); x.arc(mx, my, 70, 0, 7); x.fill(); return fimCeu(c); }
function solidsFrom(root, re) { const out = []; root.updateMatrixWorld(true); root.traverse(o => { if ((o.isMesh || o.isGroup) && re.test(o.name)) { const bb = new THREE.Box3().setFromObject(o); if (bb.isEmpty()) return; const c = bb.getCenter(V(0, 0, 0)), s = bb.getSize(V(0, 0, 0)).subScalar(0.08).max(V(.01, .01, .01)); out.push(solidBox(o.name, c, s)); } }); return out; }
const up = (o, re, root) => { for (let n = o; n && n !== root; n = n.parent) if (re.test(n.name)) return n; return null; };
// separa do GLB os nós animáveis (com o pivô original) e junta o resto por material
function split(root, re, scene, opts = {}) { root.updateMatrixWorld(true); const mov = {}; const L = []; root.traverse(o => { if (re.test(o.name) && !up(o.parent, re, root)) L.push(o); });
  for (const o of L) { const w = o.matrixWorld.clone(); o.removeFromParent(); w.decompose(o.position, o.quaternion, o.scale); o.traverse(n => { if (n.isMesh) { n.castShadow = n.receiveShadow = true; } }); o.userData.q0 = o.quaternion.clone(); o.userData.p0 = o.position.clone(); scene.add(o); mov[o.name] = o; }
  scene.add(mergeStatic(root, opts)); return mov; }
function luzes(scene, map = 1536) { const sun = new THREE.DirectionalLight(0xfff3df, 3.3); sun.castShadow = true; sun.shadow.mapSize.set(map, map); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.04; sun.shadow.radius = 2; const hemi = new THREE.HemisphereLight(0xcfe3ff, 0x8a7a5a, 0.22); scene.add(sun, sun.target, hemi); return { sun, hemi }; }
export function poteClone(nome) { const g = new THREE.Group(); const o = {}; AV_SRC.potes.scene.traverse(n => { if (n.name === 'pote_' + nome || n.name === 'tampa_' + nome) o[n.name.split('_')[0]] = n; });
  const p = o.pote.clone(true), t = o.tampa.clone(true); const x0 = o.pote.position.x, z0 = o.pote.position.z; p.position.set(0, 0, 0); t.position.set(t.position.x - x0, t.position.y - o.pote.position.y, t.position.z - z0); t.userData.p0 = t.position.clone(); g.add(p, t); g.userData.tampa = t;
  g.traverse(n => { if (n.isMesh) { n.castShadow = n.receiveShadow = true; n.frustumCulled = false; if (/vidro/.test(n.material.name)) { n.material = n.material.clone(); n.material.transparent = true; n.material.opacity = 0.26; n.material.transmission = 0; n.material.depthWrite = false; n.castShadow = false; } } }); return g; }
export const POTES = ['picles', 'geleia', 'prego', 'mel', 'azeitona', 'pimenta', 'biscoito'];
export function addGrime(m, k = 0.12, chapa = 2.6, eixo = 'h') {
  if (m.userData.grime) return; m.userData.grime = true; m.customProgramCacheKey = () => `grime_${k}_${chapa}_${eixo}`;
  m.onBeforeCompile = sh => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWPg;').replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvWPg = transformed;');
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
const QS = new URLSearchParams(location.search).get('sets') || 'pes';
export async function buildAll() {
  const sky = skyCanvas();
  if (QS.includes('p')) { // PONTE
    const scene = new THREE.Scene(); const g = (await glb('lib/ponte_levadica.glb')).scene;
    const solids = solidsFrom(g, /^(plv_predio_\d+|plv_torre_\d_(corpo|base)|plv_cancela_poste_[sn]|plv_aviso_s)$/);
    const mov = split(g, /^(plv_folha_[sn]|plv_cancela_[sn]|plv_semaforo_luz.*)$/, scene, { noCast: m => /morro|agua|skyline|pista/.test(m.name), matFix: m => { if (/agua/.test(m.name)) { m.normalMap = tex('lib/water_normal.jpg', 1, false); m.normalMap.repeat.set(1, 1); m.normalScale = new THREE.Vector2(0.9, 0.9); m.roughness = 0.22; m.envMapIntensity = 0.6; m.color.set(0x1f7f92); SETS._agua = m; } if (/branc|reboco_creme/.test(m.name) && m.color.r > .85) m.color.multiplyScalar(.86); } });
    scene.traverse(n => { if (n.isMesh && n.material && /agua/.test(n.material.name || '')) { const P = n.geometry.attributes.position, uv = new Float32Array(P.count * 2); for (let i = 0; i < P.count; i++) { uv[i * 2] = P.getX(i) / 26; uv[i * 2 + 1] = P.getZ(i) / 26; } n.geometry.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); n.material.needsUpdate = true; } });
    for (const z of [-1, 1]) for (const p of ['s', 'n']) for (const k of [0, 2]) { const l = mov[`plv_semaforo_luz_${p}_${z}_${k}`]; if (l) l.traverse(n => { if (n.isMesh) { n.material = n.material.clone(); n.material.toneMapped = false; } }); }
    const aco = new Set(); for (const k of ['plv_folha_s', 'plv_folha_n']) mov[k].traverse(n => { if (n.isMesh && !/asfalto|pista|faixa|branc|amarel/.test(n.material.name)) aco.add(n.material); }); aco.forEach(m => addGrime(m, 0.3, 1.9, 'h')); console.log('aço', [...aco].map(m => m.name).join());
    const potes = POTES.map(n => { const p = poteClone(n); scene.add(p); p.visible = false; return p; });
    const gig = poteClone('prego'); gig.visible = false; scene.add(gig);
    SETS.p = { name: 'p', scene, solids, lights: luzes(scene), extra: { mov, potes, gig, sky, agua: SETS._agua, ang: 0 }, fx: makeFx(scene) }; }
  if (QS.includes('e')) { // ESCOLA (só o que fica perto do portão, do pátio e da rua)
    const scene = new THREE.Scene(); const g = (await glb('lib/escola.glb')).scene; g.updateMatrixWorld(true); const bb = new THREE.Box3(), c = V(0, 0, 0), kill = [];
    g.traverse(o => { if (!o.isMesh) return; bb.setFromObject(o); bb.getCenter(c); const w = bb.max.x - bb.min.x; if (w > 150) return; const r = Math.hypot(c.x - 5, (c.z + 45) * 0.9); const arv = /arv|arbusto/.test(o.name + (o.parent?.name || '')); if (arv) { const perto = r < 62, fachada = c.z > 14 && c.z < 75 && Math.abs(c.x - 10) < 85, fundo = c.z < -60 && c.z > -135 && Math.abs(c.x) > 50 && Math.abs(c.x) < 105, rua = Math.abs(c.z) < 60 && Math.abs(c.x) < 150 && hash(c.x * .37 + c.z) < .45; if (!(perto || (fachada && hash(c.x + c.z * 1.3) < .7) || fundo || rua)) kill.push(o); } else if (r > 165) kill.push(o); }); g.traverse(o => { if (o.name === 'cup_interior') kill.push(o); }); kill.forEach(o => o.removeFromParent());
    const solids = solidsFrom(g, /^(pilar-?1|pilar_base-?1|degraus|mastro|arvore_[a-d]_tronco.*|assento\d.*|encosto\d.*|poste.*)$/).filter(s => s.obb.halfSize.x < 12 && s.obb.halfSize.z < 12);
    for (const s of [-1, 1]) solids.push(solidBox('muro', V(s * 85, 4, -24.2), V(148, 8, 2.2)));
    const mov = split(g, /^sino$/, scene, { noCast: m => /morro|grama|asfalto|calcada/.test(m.name) });
    { let n = 0; scene.traverse(o => { if (o.isMesh) n += (o.geometry.index?.count || 0) / 3; }); console.log('escola tri', n | 0); }
    SETS.e = { name: 'e', scene, solids, lights: luzes(scene), extra: { mov, sky }, fx: makeFx(scene) }; }
  if (QS.includes('s')) { // SALA
    const scene = new THREE.Scene(); const g = (await glb('lib/sala_estar.glb')).scene; const fora = []; g.traverse(o => { if (/^se_(varao|alca.*|controle_anal.*|revista|caneca.*|mesa_livro.*|controle.*)$/.test(o.name)) fora.push(o); }); fora.forEach(o => o.removeFromParent());
    const solids = solidsFrom(g, /^se_(sofa|poltrona|mesa_tampo|mesa_pe|rack$|estante_lado|mesinha_)/); const mov = split(g, /^__nada$/, scene);
    const potes = POTES.map((n, i) => { const p = poteClone(n); p.scale.setScalar(1.35); p.position.set(-3.9 + i * 1.3, 2.61, -3.2 + 0.25 * (i % 2)); scene.add(p); return p; });
    const L = luzes(scene, 1024); const spot = new THREE.SpotLight(0xffe2b8, 0, 60, 0.95, 0.6, 1.2); spot.position.set(6, 12.5, 7); spot.target.position.set(0, 2, -5); spot.castShadow = true; spot.shadow.mapSize.set(1024, 1024); spot.shadow.bias = -0.0005; spot.shadow.normalBias = 0.03; scene.add(spot, spot.target);
    const pl = [[0, 9.6, -4, 0xffd8a0], [11, 7, -13, 0xffcf90], [-15, 8, 0, 0xcfe4ff]].map(([x, y, z, c]) => { const l = new THREE.PointLight(c, 0, 45, 1.5); l.position.set(x, y, z); scene.add(l); return l; });
    SETS.s = { name: 's', scene, solids, lights: Object.assign(L, { spot, pl }), extra: { mov, potes, sky }, fx: makeFx(scene) }; }
  if (QS.includes('d')) { // PRAIA DETALHADA: mar animado perto da areia
    const scene = new THREE.Scene(); const g = (await glb('lib/praia_detalhada.glb')).scene; g.updateMatrixWorld(true); let terr = null, agua = null; g.traverse(o => { if (o.isMesh) { if (/^terreno_areia/.test(o.name) || /^terreno_areia/.test(o.parent?.name || '')) terr = terr || o; if (o.name === 'agua') agua = o; } });
    const rc = new THREE.Raycaster(), X0 = -90, Z0 = -14, NX = 80, NZ = 44, H = new Float32Array((NX + 1) * (NZ + 1)); { const kill = [], bb = new THREE.Box3(), cc = V(0, 0, 0); g.traverse(o => { if (o.isMesh && /^(castelo_|cadeira|bola)/.test(o.name + '|' + (o.parent?.name || ''))) { bb.setFromObject(o).getCenter(cc); if (Math.hypot(cc.x - 12, cc.z - 10) < 12) kill.push(o); } }); kill.forEach(o => o.removeFromParent()); console.log('praia limpa', kill.length); } const tl = []; g.traverse(o => { if (o.isMesh && (/terreno_areia/.test(o.name) || /terreno_areia/.test(o.parent?.name || ''))) tl.push(o); });
    for (let a = 0; a <= NX; a++) for (let b = 0; b <= NZ; b++) { rc.set(V(X0 + a * 2, 60, Z0 + b * 2), V(0, -1, 0)); const h = rc.intersectObjects(tl, false)[0]; H[a * (NZ + 1) + b] = h ? h.point.y : 0; }
    const alt = (x, z) => { const u = Math.min(NX - 1e-3, Math.max(0, (x - X0) / 2)), w = Math.min(NZ - 1e-3, Math.max(0, (z - Z0) / 2)), a = u | 0, b = w | 0, p = u - a, q = w - b, k = NZ + 1; return (H[a * k + b] * (1 - p) + H[(a + 1) * k + b] * p) * (1 - q) + (H[a * k + b + 1] * (1 - p) + H[(a + 1) * k + b + 1] * p) * q; };
    const solids = solidsFrom(g, /^(coqueiro.*_tronco|guarda_sol.*_poste|cadeira.*|isopor.*|castelo_.*|quiosque_corpo|mesa.*)$/).filter(q => q.obb.halfSize.x < 14);
    const mov = split(g, /^agua$/, scene, { noCast: m => /mata|agua|areia|morro|serra|espuma/.test(m.name), matFix: m => { if (/areia_molhada|espuma/.test(m.name)) { m.transparent = true; m.depthWrite = false; } } });
    if (mov.agua) mov.agua.traverse(n => { if (n.isMesh) { const P = n.geometry.attributes.position; n.material = new THREE.MeshPhysicalMaterial({ color: 0x1f8fa0, roughness: 0.2, envMapIntensity: 0.7, normalMap: tex('lib/water_normal.jpg', 1, false), normalScale: new THREE.Vector2(0.8, 0.8) }); const uv = new Float32Array(P.count * 2); for (let k = 0; k < P.count; k++) { uv[k * 2] = P.getX(k) / 30; uv[k * 2 + 1] = P.getZ(k) / 30; } n.geometry.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); n.castShadow = false; mov.aguaMat = n.material; n.position.y -= 0.12; } });
    // ondas: três cristas que nascem longe, crescem, quebram em espuma e morrem na beira
    const G = new THREE.PlaneGeometry(240, 13, 160, 14); G.rotateX(-Math.PI / 2); const ondas = [0, 1, 2, 3].map(() => { const gg = G.clone(); gg.setAttribute('color', new THREE.BufferAttribute(new Float32Array(gg.attributes.position.count * 4).fill(1), 4)); const m = new THREE.Mesh(gg, new THREE.MeshPhysicalMaterial({ vertexColors: true, transparent: true, roughness: 0.16, envMapIntensity: 0.8, side: THREE.DoubleSide, depthWrite: false })); m.frustumCulled = false; m.receiveShadow = true; scene.add(m); return m; });
    const base = G.attributes.position.array.slice();
    const mar = (T, vel = 1) => { if (mov.aguaMat?.normalMap) mov.aguaMat.normalMap.offset.set(T * 0.012 * vel, -T * 0.02 * vel); ondas.forEach((m, k) => { const per = 11, u = (((T * vel + k * per / 4) % per) + per) % per / per; const z0 = -62 + 60 * u, amp = 2.3 * Math.sin(Math.PI * Math.min(1, u * 1.08)) ** 0.8 * (u > 0.82 ? Math.max(0.05, 1 - (u - 0.82) / 0.2) : 1), br = Math.max(0, (u - 0.45) / 0.5); const a = m.geometry.attributes.position.array, c = m.geometry.attributes.color.array; m.position.set(-10, 0.62, z0);
      for (let i = 0, j = 0; i < a.length; i += 3, j += 4) { const x = base[i], z = base[i + 2], v = z / 6.5; const w = Math.max(0, Math.cos(v * 1.45 - 0.35)); const var_ = 0.72 + 0.28 * Math.sin(x * 0.06 + k * 2.1 + T * 0.2); const h = amp * var_ * w * w; a[i] = x; a[i + 1] = h; a[i + 2] = z + h * 0.9 + 1.6 * Math.sin(x * 0.045 + k * 1.7) + 0.8 * Math.sin(x * 0.11 + k); const esp = Math.min(1, Math.max(0, br * 1.5 * (v > 0.1 ? 1 : 0.25) + Math.max(0, w - 0.93) * 8 * Math.min(1, u * 2) + 0.35 * noise1(x * 0.9 + k * 9, 3) * br)); const bor = Math.min(1, (1 - Math.abs(v)) * 3) * Math.min(1, u * 5) * Math.min(1, (1 - u) * 6); c[j] = 0.07 + 0.88 * esp; c[j + 1] = 0.42 + 0.55 * esp; c[j + 2] = 0.47 + 0.5 * esp; c[j + 3] = bor * (0.82 + 0.18 * esp); }
      m.geometry.attributes.position.needsUpdate = m.geometry.attributes.color.needsUpdate = true; m.geometry.computeVertexNormals(); }); };
    SETS.d = { name: 'd', scene, solids, lights: luzes(scene), extra: { mov, sky, tarde: ceuTarde(), alt, mar }, fx: makeFx(scene) }; }
  if (QS.includes('q')) { // QUARTO à noite
    const scene = new THREE.Scene(); const g = (await glb('lib/quarto_infantil.glb')).scene; const fora = []; g.traverse(o => { if (/^qi_(arvore_queda|cacos_chao|entulho_chao|janela_quebrada|viga_porta|teto_rachadura_m|janela_vidro)$/.test(o.name)) fora.push(o); }); fora.forEach(o => o.removeFromParent());
    const solids = solidsFrom(g, /^qi_(cama_(estrut|colchao|coberta)|criado|escrivaninha_tampo|cadeira_assento|parede_[5-7]|peitoril|estante_[de])$/); scene.add(mergeStatic(g)); const Lz = luzes(scene, 1024); Lz.sun.intensity = 0;
    const lua = new THREE.SpotLight(0x9fc0ff, 0, 160, 0.5, 0.5, 0); lua.position.set(-58, 34, -10); lua.target.position.set(-8, 1, 2); lua.castShadow = true; lua.shadow.mapSize.set(1024, 1024); lua.shadow.bias = -0.0006; lua.shadow.normalBias = 0.04; scene.add(lua, lua.target); const ab = new THREE.PointLight(0xffc070, 0, 46, 1.2); ab.position.set(0.5, 6.4, 12); scene.add(ab);
    SETS.q = { name: 'q', scene, solids, lights: Object.assign(Lz, { lua, ab }), extra: { mov: {}, sky: ceuNoite() }, fx: makeFx(scene) }; }
  if (QS.includes('m')) { // SALA DA MÁQUINA
    const scene = new THREE.Scene(); const g = (await glb('lib/sala_maquina.glb')).scene; const solids = solidsFrom(g, /^sm_(tablado_\d|painel|mancal_.*|tubo_base_\d|tubo_vidro_\d|caixote_\d|barril_\d|contrapeso_\d|parede_fundo|eng_\d|frente_pilar.*|frente_peitoril.*|lado_._pilar.*)$/);
    const mov = split(g, /^sm_(roda|coroa|eng_\d|tela|led_\d+|tubo_luz_\d|alavanca|corrente_\d|contrapeso.*)$/, scene, { noCast: m => /vidro/.test(m.name) }); scene.traverse(n => { if (n.isMesh) { n.frustumCulled = true; if (/vidro_tubo/.test(n.material.name)) { n.material.transparent = true; n.material.opacity = 0.16; n.material.depthWrite = false; n.castShadow = false; } } });
    const tela = document.createElement('canvas'); tela.width = tela.height = 512; const tt = new THREE.CanvasTexture(tela); tt.colorSpace = THREE.SRGBColorSpace; tt.flipY = false; mov.sm_tela.traverse(n => { if (n.isMesh) { n.material = new THREE.MeshBasicMaterial({ map: tt, toneMapped: false }); n.castShadow = false; } });
    const leds = []; for (let k = 1; k <= 12; k++) mov['sm_led_' + k].traverse(n => { if (n.isMesh) { n.material = n.material.clone(); leds[k] = n.material; } }); const luzT = []; for (let k = 0; k < 6; k++) mov['sm_tubo_luz_' + k].traverse(n => { if (n.isMesh) { n.material = n.material.clone(); n.material.toneMapped = false; luzT.push(n.material); n.castShadow = false; } });
    const Lz = luzes(scene, 2048); const pl = [[-8, 13.2, 3], [8, 13.2, 3], [0, 13, 8]].map(([x, y, z]) => { const l = new THREE.PointLight(0xffd9a0, 0, 60, 1.1); l.position.set(x, y, z); scene.add(l); return l; }); const gl = new THREE.PointLight(0x39ff88, 0, 50, 1.0); gl.position.set(0, 8, -2); scene.add(gl);
    const vista = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial()); vista.visible = false; scene.add(vista);
    let kN = ''; const num = (n, cor = '#ffb02e') => { const key = n + cor; if (key === kN) return; kN = key; const x = tela.getContext('2d'); const gr = x.createRadialGradient(256, 256, 20, 256, 256, 270); gr.addColorStop(0, '#152630'); gr.addColorStop(1, '#05090d'); x.fillStyle = gr; x.fillRect(0, 0, 512, 512); if (n !== '') { x.font = `900 ${String(n).length > 1 ? 300 : 380}px Montserrat`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.shadowColor = cor; x.shadowBlur = 34; x.fillStyle = cor; x.fillText(String(n), 252, 276); x.shadowBlur = 0; } tt.needsUpdate = true; };
    // estado(ang da roda, nível dos tubos 0..1, número, cor, leds acesos, brilho da luz verde)
    const est = (o = {}) => { const a = o.ang || 0; const Zx = new THREE.Vector3(0, 0, 1), q = new THREE.Quaternion(); const gira = (n, r) => { mov[n].quaternion.copy(mov[n].userData.q0).premultiply(q.setFromAxisAngle(Zx, r)); }; gira('sm_roda', a); gira('sm_coroa', a); [3.4, 2.2, 2.6, 3.8].forEach((r, k) => gira('sm_eng_' + k, (k === 1 ? 1 : -1) * a * 6.6 / r)); for (let k = 0; k < 6; k++) { const m = mov['sm_tubo_luz_' + k]; const v = Math.max(0.02, (o.tubo ?? 0.06) * (0.92 + 0.08 * Math.sin((o.T || 0) * 7 + k))); m.scale.y = v; luzT[k].color.set(o.corT || '#22d868').multiplyScalar(0.9); luzT[k].emissiveIntensity = 0.25; } num(o.num ?? '', o.cor); for (let k = 1; k <= 12; k++) leds[k].emissiveIntensity = k <= (o.leds ?? 0) ? 3 : 0; set_.verde = o.verde ?? (o.tubo ?? 0.06) * 60; set_.corV = o.corT || '#39ff88'; };
    const set_ = SETS.m = { name: 'm', scene, solids, lights: Object.assign(Lz, { pl, gl }), extra: { mov, sky, est }, fx: makeFx(scene), verde: 0 }; }
  delete SETS._agua;
}
const DIR = { dia: V(0.3546, 0.7431, 0.5675).normalize(), escola: V(0.40, 0.66, 0.64).normalize(), lateral: V(-0.45, 0.62, 0.64).normalize() };
const _f = V(0, 0, 0);
export function applyLight(set, preset, camera, renderer) {
  const { scene, lights: L } = set; const key = camera.userData.key, fill = camera.userData.fill; scene.environment = ENV; scene.fog = null; key.color.set(0xfff4e6);
  camera.getWorldDirection(_f);
  if (set.name === 's') { scene.background = set.extra.sky; scene.backgroundIntensity = 1; scene.environmentIntensity = 0.3; L.sun.intensity = 0; L.sun.castShadow = false; L.hemi.intensity = 0.25; L.spot.intensity = 150; L.pl[0].intensity = 26; L.pl[1].intensity = 20; L.pl[2].intensity = 20; key.intensity = 0.7; fill.intensity = 0.22; renderer.toneMappingExposure = 0.78; return; }
  if (set.name === 'q') { scene.background = set.extra.sky; scene.backgroundIntensity = 0.9; scene.environmentIntensity = 0.16; L.hemi.intensity = 0.3; L.hemi.color.set(0x86a8ff); L.lua.intensity = 3.2; L.ab.intensity = 34; key.color.set(0xdfe6ff); key.intensity = 0.75; fill.intensity = 0.3; renderer.toneMappingExposure = 0.95; return; }
  if (set.name === 'm') { const vm = preset === 'alerta'; scene.background = set.extra.sky; scene.backgroundIntensity = 1; scene.environmentIntensity = 0.3; L.hemi.intensity = 0.28; L.sun.color.set(0xfff0d4); L.sun.intensity = 2.4; L.sun.position.set(-70, 85, 110); L.sun.target.position.set(0, 4, 0); const sc = L.sun.shadow.camera; if (sc.userData?.sp !== 26) { sc.left = -26; sc.right = 26; sc.top = 26; sc.bottom = -26; sc.near = 1; sc.far = 320; sc.userData = { sp: 26 }; sc.updateProjectionMatrix(); } L.pl.forEach((l, i) => l.intensity = i < 2 ? 17 : 9); L.gl.color.set(set.corV || '#39ff88'); L.gl.intensity = set.verde; key.intensity = 0.8; fill.intensity = 0.28; renderer.toneMappingExposure = 0.78; return; }
  if (set.name === 'd' && preset === 'tarde') { scene.background = set.extra.tarde; scene.backgroundIntensity = 1; scene.environmentIntensity = 0.42; scene.fog = new THREE.Fog(0xf0b890, 260, 1500); L.sun.color.set(0xffb878); L.sun.intensity = 2.7; L.hemi.intensity = 0.4; L.hemi.color.set(0xffc9a0); key.color.set(0xffe2c4); key.intensity = 1.35; fill.intensity = 0.5; renderer.toneMappingExposure = 0.86; const sp = camera.userData.wide ? 90 : 34; const c = camera.position.clone().addScaledVector(_f, sp * 0.62); c.y = 0; L.sun.position.copy(c).addScaledVector(V(-0.35, 0.42, -0.84).normalize(), 300); L.sun.target.position.copy(c); const sc = L.sun.shadow.camera; if (sc.userData?.sp !== sp) { sc.left = -sp; sc.right = sp; sc.top = sp; sc.bottom = -sp; sc.near = 1; sc.far = 700; sc.userData = { sp }; sc.updateProjectionMatrix(); } return; }
  if (L.hemi) L.hemi.color.set(0xcfe3ff);
  const mem = preset === 'memoria'; scene.background = set.extra.sky; scene.backgroundIntensity = 1; scene.environmentIntensity = 0.5; scene.fog = new THREE.Fog(0xcfe0ee, 240, 1500);
  L.sun.color.set(mem ? 0xffd9a8 : 0xfff1da); L.sun.intensity = 3.4; L.hemi.intensity = 0.24; key.intensity = 1.1; fill.intensity = 0.45; renderer.toneMappingExposure = 0.84;
  const dir = preset === 'lateral' ? DIR.lateral : set.name === 'e' ? DIR.escola : DIR.dia; const sp = camera.userData.wide ? 110 : 36; const c = camera.position.clone().addScaledVector(_f, sp * 0.62); c.y = 0;
  const tx = sp * 2 / 1536 * 8; c.x = Math.round(c.x / tx) * tx; c.z = Math.round(c.z / tx) * tx;
  L.sun.position.copy(c).addScaledVector(dir, 300); L.sun.target.position.copy(c); const sc = L.sun.shadow.camera; if (sc.userData?.sp !== sp) { sc.left = -sp; sc.right = sp; sc.top = sp; sc.bottom = -sp; sc.near = 1; sc.far = 700; sc.userData = { sp }; sc.updateProjectionMatrix(); }
}
