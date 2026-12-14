// Cenários de "A ração do submarino" (todos da biblioteca, em GLB): submarino_interior, submarino_exterior (+ fundo do mar),
// fabrica_racao, cabine_capitao, dutos_ventilacao, praia (a ilha) e itens_submarino. Coordenadas three.js = (x, z, −y) do Blender.
// INTERIOR: piso dos pobres y 0, dos ricos y 14,4; casco ao longo de z (eclusa em z +72, portas estanques em z −72);
// átrio x ±9, z ±28; balcão da ração z −22..−24 (dispensador z −27,5); escada x −8,4..−4 subindo de z 8 (y 0) a z 28 (y 14,4).
import { THREE, glb, mergeStatic, ENV, skyHDR, solidBox, hash, AV_SRC, clamp, lerp, noise1, obbOf } from './core.js';
export const SETS = {};
const tc = (c, flip = false) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.flipY = flip; return t; };
function spriteTex(stops, n = 64) { const c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'); const g = x.createRadialGradient(n / 2, n / 2, 0, n / 2, n / 2, n / 2);
  stops.forEach(([o, col]) => g.addColorStop(o, col)); x.fillStyle = g; x.fillRect(0, 0, n, n); return new THREE.CanvasTexture(c); }
function fit(x, s, maxW, font) { let f = font; x.font = f; while (x.measureText(s).width > maxW) { const n = parseInt(f.match(/(\d+)px/)[1]) - 4; f = f.replace(/\d+px/, n + 'px'); x.font = f; } return f; }
function makeFx(scene) {
  const fx = {};
  const mk = (N, tex, size, op, extra = {}) => { const g = new THREE.BufferGeometry(); const p = new Float32Array(N * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    const pts = new THREE.Points(g, new THREE.PointsMaterial(Object.assign({ map: tex, size, transparent: true, depthWrite: false, opacity: op }, extra))); pts.frustumCulled = false; scene.add(pts); return { pts, p, n: 0, N }; };
  fx.D = mk(1600, spriteTex([[0, 'rgba(160,145,125,0.9)'], [0.5, 'rgba(150,135,115,0.5)'], [1, 'rgba(140,125,105,0)']]), 3, 0.6);      // poeira
  fx.M = mk(500, spriteTex([[0, 'rgba(200,208,222,0.7)'], [0.5, 'rgba(185,195,212,0.35)'], [1, 'rgba(180,190,208,0)']]), 16, 0.45);      // névoa subindo
  fx.C = mk(2400, spriteTex([[0, 'rgba(255,255,255,1)'], [0.4, 'rgba(255,255,255,0.8)'], [1, 'rgba(255,255,255,0)']], 32), 0.55, 1, { vertexColors: true }); // confete / faíscas
  fx.C.col = new Float32Array(2400 * 3); fx.C.pts.geometry.setAttribute('color', new THREE.BufferAttribute(fx.C.col, 3));
  const CC = new THREE.Color();
  const put = (S, x, y, z) => { if (S.n >= S.N) return -1; const i = S.n++; S.p[i * 3] = x; S.p[i * 3 + 1] = y; S.p[i * 3 + 2] = z; return i; };
  fx.puff = (x, y, z) => put(fx.D, x, y, z);
  fx.mist = (x, y, z) => put(fx.M, x, y, z);
  fx.conf = (x, y, z, col) => { const i = put(fx.C, x, y, z); if (i >= 0) { CC.set(col); fx.C.col[i * 3] = CC.r; fx.C.col[i * 3 + 1] = CC.g; fx.C.col[i * 3 + 2] = CC.b; } };
  fx.dustCloud = (c, k, r = 6, n = 120, h = 4, seed = 0) => { for (let i = 0; i < n; i++) { const a = hash(i * 2.3 + seed) * 6.28; const rr = r * Math.sqrt(hash(i * 5.1 + seed)) * (0.4 + 0.6 * k);
    fx.puff(c.x + Math.cos(a) * rr, c.y + hash(i * 8.7 + seed) * h * k - 1, c.z + Math.sin(a) * rr); } };
  // névoa que sobe do abismo (fixa, animada pelo tempo)
  fx.abyss = (T, n = 140) => { for (let i = 0; i < n; i++) { const a = hash(i * 3.3) * 6.28, r = 8 + Math.sqrt(hash(i * 7.7)) * 56; const u = (T * 0.05 + hash(i * 1.9)) % 1;
    fx.mist(Math.cos(a) * r + noise1(T * 0.2, i) * 6, -38 + u * 30, Math.sin(a) * r + noise1(T * 0.2, i + 50) * 6); } };
  const CONF = [0xf2c35a, 0xe8332a, 0x3ddc6a, 0x2f6aa8, 0xff8a1f, 0xffffff, 0xb04bff];
  fx.confetti = (T, c, k, n = 900, R = 40, H = 40) => { for (let i = 0; i < n; i++) { const u = (T * 0.35 + hash(i * 1.3)) % 1; const a = hash(i * 4.1) * 6.28, r = Math.sqrt(hash(i * 2.2)) * R;
    fx.conf(c.x + Math.cos(a) * r + Math.sin(T * 2 + i) * 0.8, c.y + H * (1 - u) * k, c.z + Math.sin(a) * r, CONF[i % CONF.length]); } };
  const glowT = spriteTex([[0, 'rgba(255,255,255,1)'], [0.2, 'rgba(255,255,255,0.7)'], [1, 'rgba(255,255,255,0)']]);
  fx.glows = []; for (let i = 0; i < 4; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowT, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); s.visible = false; scene.add(s); fx.glows.push(s); }
  fx.glow = (i, p, size, col, op = 1) => { const s = fx.glows[i]; s.visible = true; s.position.copy(p); s.scale.setScalar(size); s.material.color.set(col); s.material.opacity = op; };
  fx.lights = []; for (let i = 0; i < 2; i++) { const l = new THREE.PointLight(0xffffff, 0, 60, 1.4); scene.add(l); fx.lights.push(l); }
  fx.light = (i, p, col, int, dist = 60) => { const l = fx.lights[i]; l.position.copy(p); l.color.set(col); l.intensity = int; l.distance = dist; };
  fx.hideAll = () => { fx.glows.forEach(s => s.visible = false); fx.lights.forEach(l => l.intensity = 0); fx.D.n = fx.M.n = fx.C.n = 0; };
  fx.commit = () => { for (const S of [fx.D, fx.M, fx.C]) { for (let i = S.n; i < S.N; i++) S.p[i * 3 + 1] = -9999; S.pts.geometry.attributes.position.needsUpdate = true; } fx.C.pts.geometry.attributes.color.needsUpdate = true; };
  return fx;
}
// ---------------- multidões (InstancedMesh): plateia e competidores ao fundo ----------------
const PELES = [0xf1c9a5, 0xe0a878, 0xc68b59, 0xa86b45, 0x8d5a3b, 0x6b4430, 0xf5d0b0, 0xb97a50];
const ROUPAS = [0xb23a3a, 0x2f6aa8, 0x3f8a46, 0xc9a227, 0x7a3a8e, 0xc86a1e, 0x2a8f9a, 0xe8e2d0, 0x5c6bc0, 0x6d4c41, 0xd84f7a, 0x26323a];
function crowdMeshes(scene, N, name) {
  const mat = new THREE.MeshStandardMaterial({ roughness: 0.6 });
  const body = new THREE.InstancedMesh(new THREE.BoxGeometry(1.9, 2.4, 1.0), mat, N);
  const head = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.66, 0.66, 1.15, 12), mat, N);
  const arm = new THREE.InstancedMesh(new THREE.BoxGeometry(0.6, 1.9, 0.6).translate(0, -0.8, 0), mat, N * 2);
  const leg = new THREE.InstancedMesh(new THREE.BoxGeometry(0.85, 2.1, 0.85).translate(0, -1.05, 0), mat, N * 2);
  const C = new THREE.Color();
  for (let i = 0; i < N; i++) { const pele = PELES[(i * 5) % 8], roupa = ROUPAS[(i * 7 + (i >> 3)) % ROUPAS.length];
    body.setColorAt(i, C.set(roupa)); head.setColorAt(i, C.set(pele)); arm.setColorAt(2 * i, C.set(roupa)); arm.setColorAt(2 * i + 1, C.set(roupa));
    leg.setColorAt(2 * i, C.set(0x2b2f38)); leg.setColorAt(2 * i + 1, C.set(0x2b2f38)); }
  const all = [body, head, arm, leg];
  for (const m of all) { m.castShadow = false; m.receiveShadow = true; m.frustumCulled = false; m.name = name; scene.add(m); }
  return { body, head, arm, leg, N };
}
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _p = new THREE.Vector3(), _s = new THREE.Vector3(1, 1, 1), _o = new THREE.Vector3();
// coloca a pessoa i: base (x,y,z) no chão, rotação ry; arms: [ângulo e, ângulo d] em rad (0 = para baixo, π = para cima); legs: balanço
function placePerson(cr, i, x, y, z, ry, armsA, legS = 0, sc = 1, lean = 0) {
  _e.set(lean, ry, 0, 'YXZ'); _q.setFromEuler(_e); _s.set(sc, sc, sc);
  const W = (lx, ly, lz) => _o.set(lx * sc, ly * sc, lz * sc).applyQuaternion(_q).add(_p.set(x, y, z)).clone();
  _m.compose(W(0, 3.3, 0), _q, _s); cr.body.setMatrixAt(i, _m);
  _m.compose(W(0, 5.1, 0), _q, _s); cr.head.setMatrixAt(i, _m);
  for (const [k, sx] of [[0, -1.25], [1, 1.25]]) { _e.set(lean + (k ? legS : -legS) * 0.6, ry, 0, 'YXZ'); const q2 = new THREE.Quaternion().setFromEuler(_e);
    _e.set(0, 0, sx * -0.15 + (k ? -1 : 1) * 0 + 0, 'XYZ'); q2.multiply(new THREE.Quaternion().setFromEuler(_e));
    _e.set(0, 0, (k ? 1 : -1) * (armsA[k] || 0)); const qa = _q.clone().multiply(new THREE.Quaternion().setFromEuler(_e));
    _m.compose(W(sx, 4.4, 0), qa, _s); cr.arm.setMatrixAt(2 * i + k, _m);
    _e.set((k ? legS : -legS), 0, 0); const ql = _q.clone().multiply(new THREE.Quaternion().setFromEuler(_e));
    _m.compose(W(k ? 0.5 : -0.5, 2.1, 0), ql, _s); cr.leg.setMatrixAt(2 * i + k, _m); }
}
function hidePerson(cr, i) { _m.makeScale(0, 0, 0); cr.body.setMatrixAt(i, _m); cr.head.setMatrixAt(i, _m); for (let k = 0; k < 2; k++) { cr.arm.setMatrixAt(2 * i + k, _m); cr.leg.setMatrixAt(2 * i + k, _m); } }
function commitCrowd(cr) { for (const m of [cr.body, cr.head, cr.arm, cr.leg]) m.instanceMatrix.needsUpdate = true; }
const B = (x, y, z) => new THREE.Vector3(x, z, -y);
const prep = g => { g.traverse(n => { if (n.isMesh) { n.castShadow = true; n.receiveShadow = true; if (n.material.map) n.material.map.anisotropy = 8; } }); return g; };
function matFixExt(m) { matFix(m); if (/^sbx_casco/.test(m.name)) { m.map = null; m.color.set(m.name === 'sbx_casco' ? 0x3a4c5c : 0x25313c); m.roughness = 0.55; m.metalness = 0.35; m.needsUpdate = true; } }
function matFix(m) {
  if (/latao|ouro|bronze/.test(m.name)) { m.color.multiplyScalar(0.72); m.metalness = 0.3; m.roughness = Math.max(m.roughness, 0.55); m.envMapIntensity = 0.35; }
  if (m.color && m.color.r > 0.85 && m.color.g > 0.85 && m.color.b > 0.8 && !m.map) m.color.multiplyScalar(0.85);
  if (m.emissiveIntensity > 1.5 && !/mar_fora|janela_luz/.test(m.name)) m.emissiveIntensity = Math.min(m.emissiveIntensity, 1.4);   // metal escuro demais sem reflexo forte: reduz metalness, mantém o brilho
  if (m.metalness > 0.3) { m.metalness = Math.min(m.metalness, 0.45); m.roughness = Math.max(m.roughness, 0.38); }
  m.envMapIntensity = 0.6;
  if (/vidro/.test(m.name)) { m.transparent = true; m.opacity = Math.min(m.opacity, 0.18); m.depthWrite = false; }
  if (/lampada|lustre|vela|luz|farol|janela_luz|sirene_lampada/.test(m.name)) m.toneMapped = true;
}
function placaRegraTex() { const c = document.createElement('canvas'); c.width = 2048; c.height = 300; const x = c.getContext('2d');
  x.fillStyle = '#e9ddbb'; x.fillRect(0, 0, 2048, 300); x.strokeStyle = '#7a1410'; x.lineWidth = 16; x.strokeRect(14, 14, 2020, 272);
  x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = fit(x, 'NUNCA SAIA DO SUBMARINO', 1900, '900 190px Georgia, "DejaVu Serif", serif');
  x.fillStyle = '#9c1712'; x.fillText('NUNCA SAIA DO SUBMARINO', 1024, 160); return tc(c); }
function painelTex(k = 1) { const c = document.createElement('canvas'); c.width = 1024; c.height = 440; const x = c.getContext('2d');
  x.fillStyle = '#04140a'; x.fillRect(0, 0, 1024, 440); for (let i = 0; i < 440; i += 6) { x.fillStyle = 'rgba(40,255,120,0.05)'; x.fillRect(0, i, 1024, 2); }
  x.textAlign = 'center'; x.textBaseline = 'middle'; x.shadowColor = '#3dff7a'; x.shadowBlur = 24; x.fillStyle = '#7dffa8';
  x.font = '900 120px Montserrat'; x.fillText('AR LÁ FORA', 512, 130); x.font = '900 190px Montserrat'; x.fillStyle = `rgba(150,255,180,${k})`; x.fillText('LIMPO', 512, 315); return tc(c); }
function grabNodes(root, re) { const out = {}; root.traverse(n => { if (re.test(n.name) && !out[n.name]) out[n.name] = n; }); return out; }
function lampList(root, re) { const L = []; root.updateMatrixWorld(true); root.traverse(n => { if (n.isMesh && re.test(n.name)) { const p = new THREE.Vector3(); n.getWorldPosition(p); L.push(p); } }); return L; }
function solidsFrom(root, re, name = n => n.name) { const S = []; root.updateMatrixWorld(true); root.traverse(n => { if (n.isMesh && re.test(n.name)) S.push({ name: name(n), obb: obbOf(n, 0.05) }); }); return S; }
function baseLights(scene) {
  const hemi = new THREE.HemisphereLight(0xbfd0ff, 0x3a3028, 0.4); scene.add(hemi);
  const pool = []; for (let i = 0; i < 6; i++) { const l = new THREE.PointLight(0xffffff, 0, 70, 1.5); scene.add(l); pool.push(l); }
  const spot = new THREE.SpotLight(0xffe2b8, 0, 120, 0.75, 0.6, 1.2); spot.castShadow = true; spot.shadow.mapSize.set(1024, 1024); spot.shadow.bias = -0.0006; spot.shadow.normalBias = 0.04; scene.add(spot, spot.target);
  const sun = new THREE.DirectionalLight(0xffffff, 0); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.normalBias = 0.03; scene.add(sun, sun.target);
  return { hemi, pool, spot, sun };
}
// peixes (InstancedMesh): corpo fusiforme + cauda, cardume com fase própria
function fishSchool(scene, N, col = 0xc8d8e0) {
  const g = new THREE.SphereGeometry(0.5, 10, 8).scale(0.45, 0.5, 1.3); const tail = new THREE.ConeGeometry(0.4, 0.7, 4).rotateX(-Math.PI / 2).translate(0, 0, 0.95);
  const m = new THREE.MeshStandardMaterial({ color: col, roughness: 0.35, metalness: 0.2, emissive: 0x102030, emissiveIntensity: 0.4 });
  const body = new THREE.InstancedMesh(g, m, N), tl = new THREE.InstancedMesh(tail, m, N); body.frustumCulled = tl.frustumCulled = false; scene.add(body, tl);
  const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3();
  return { N, place(i, x, y, z, yaw, s = 1, T = 0) { E.set(0, yaw + 0.25 * Math.sin(T * 9 + i), 0); Q.setFromEuler(E); S.set(s, s, s); P.set(x, y, z); M4.compose(P, Q, S); body.setMatrixAt(i, M4); tl.setMatrixAt(i, M4); },
    hide(i) { M4.makeScale(0, 0, 0); body.setMatrixAt(i, M4); tl.setMatrixAt(i, M4); }, commit() { body.instanceMatrix.needsUpdate = tl.instanceMatrix.needsUpdate = true; },
    swarm(T, c, R, n = N, sp = 1) { for (let i = 0; i < N; i++) { if (i >= n) { this.hide(i); continue; } const a = hash(i * 3.1) * 6.28 + T * 0.15 * sp * (hash(i) < 0.5 ? 1 : -1), r = R * (0.3 + 0.7 * Math.sqrt(hash(i * 5.7)));
      const x = c.x + Math.cos(a) * r, z = c.z + Math.sin(a) * r, y = c.y + (hash(i * 9.1) - 0.5) * R * 0.5 + Math.sin(T + i) * 0.6; this.place(i, x, y, z, -a + (hash(i) < 0.5 ? 0 : Math.PI), 0.7 + hash(i * 2) * 0.8, T); } this.commit(); } };
}
// baratas (InstancedMesh a partir do prop `barata`)
function roachSwarm(scene, N) {
  const root = AV_SRC.itens.scene; root.updateMatrixWorld(true); const parts = [];
  root.traverse(n => { if (!n.isMesh) return; let p = n, ok = false; while (p) { if (/^barata/.test(p.name)) ok = true; p = p.parent; } if (!ok) return;
    const g2 = n.geometry.clone().applyMatrix4(n.matrixWorld); g2.translate(-4, 0, 0); parts.push(new THREE.InstancedMesh(g2, n.material, N)); });
  parts.forEach(p => { p.frustumCulled = false; p.castShadow = false; scene.add(p); });
  const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3();
  return { N, place(i, x, y, z, yaw, s = 1, pitch = 0) { E.set(pitch, yaw, 0, 'YXZ'); Q.setFromEuler(E); S.set(s, s, s); P.set(x, y, z); M4.compose(P, Q, S); for (const p of parts) p.setMatrixAt(i, M4); },
    hide(i) { M4.makeScale(0, 0, 0); for (const p of parts) p.setMatrixAt(i, M4); }, n: 0, reset() { this.n = 0; }, add(...a) { if (this.n < N) this.place(this.n++, ...a); },
    commit() { for (let i = this.n; i < N; i++) this.hide(i); for (const p of parts) p.instanceMatrix.needsUpdate = true; } };
}
const EXTRA = { bone_amarelo: /^bone_costura/, barata: /^barata_/ };
function itemClone(name) { const g = new THREE.Group(); const root = AV_SRC.itens.scene;
  for (const n of root.children) if (n.name === name || (EXTRA[name] && EXTRA[name].test(n.name))) { const c = n.clone(true); g.add(c); }
  g.traverse(n => { if (n.isMesh) { n.castShadow = true; n.receiveShadow = true; n.material = n.material.clone(); } }); return g; }
export { itemClone };
function seaSky(kind) {   // céu equirretangular pintado: 'dia' azul com cúmulos | 'pordosol'
  const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d'); const g = x.createLinearGradient(0, 0, 0, 1024);
  if (kind === 'dia') { g.addColorStop(0, '#2a66c0'); g.addColorStop(0.35, '#5a98dc'); g.addColorStop(0.49, '#bcd8f2'); g.addColorStop(0.52, '#dfe9f0'); g.addColorStop(1, '#1a4a6a'); }
  else { g.addColorStop(0, '#3a4f8e'); g.addColorStop(0.3, '#9a7aa8'); g.addColorStop(0.44, '#f6a86a'); g.addColorStop(0.5, '#ffd896'); g.addColorStop(0.53, '#e0905e'); g.addColorStop(1, '#2a3a5a'); }
  x.fillStyle = g; x.fillRect(0, 0, 2048, 1024);
  if (kind !== 'dia') { const rg = x.createRadialGradient(1300, 470, 4, 1300, 470, 260); rg.addColorStop(0, 'rgba(255,248,215,1)'); rg.addColorStop(0.14, 'rgba(255,210,140,0.75)'); rg.addColorStop(1, 'rgba(255,160,90,0)'); x.fillStyle = rg; x.fillRect(0, 0, 2048, 1024); }
  x.filter = 'blur(4px)';
  for (let i = 0; i < 55; i++) { const cx = hash(i * 5.3) * 2048, cy = 160 + hash(i * 2.9) * 300, w = 70 + hash(i * 9) * 200, h = 20 + hash(i * 4) * 45;
    for (let k = 0; k < 30; k++) { const a = hash(i * 31 + k * 1.7) * 6.28, r = Math.sqrt(hash(i * 17 + k * 3.1)); const px = cx + Math.cos(a) * r * w, py = cy + Math.sin(a) * r * h * 0.9 - h * 0.2;
      const rr = (8 + hash(i * 7 + k) * 22) * (1 - r * 0.45); const top = py < cy;
      x.fillStyle = kind === 'dia' ? (top ? 'rgba(255,255,255,0.85)' : 'rgba(214,224,238,0.75)') : (top ? 'rgba(255,214,170,0.72)' : 'rgba(170,120,140,0.55)'); x.beginPath(); x.arc(px, py, rr, 0, 7); x.fill(); } }
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return t;
}
export async function buildAll() {
  // ---------------- INTERIOR ----------------
  { const scene = new THREE.Scene(); const g = prep((await glb('lib/submarino_interior.glb')).scene); scene.add(g);
    const keepRe = /^(portao_escada|porta_eclusa|porta_eclusa_volante|placa_regra_face|mar_fora|sirene_.*_lampada|porta_estanque_baixo|porta_estanque_baixo_volante)$/;
    const nodes = grabNodes(g, keepRe);
    const lampsB = lampList(g, /^lamp_baixo_-?\d+_-?\d+$/), lampsC = lampList(g, /^lustre_lampada_\d+_-?\d+_0$/), sirens = lampList(g, /^sirene_.*_lampada$/);
    const solids = solidsFrom(g, /^(mesa_ferro_\d+_-?1|banco_ferro_\d+_-?1_-?\d\.\d|balcao_racao|dispensador_racao|porta_eclusa|beliche_[de]_\d+_estrutura|caixote_\d+|mesa_banquete_\d+_-?1_toalha|vaso_\d+|escada_atrio_longarina_[ed]|disp_tanque)$/);
    const merged = mergeStatic(g, { keep: o => keepRe.test(o.name) || /^sirene_/.test(o.name), matFix }); scene.add(merged); g.removeFromParent();
    const placa = nodes.placa_regra_face; if (placa) { placa.material = new THREE.MeshStandardMaterial({ map: placaRegraTex(), roughness: 0.7 }); placa.material.map.flipY = false; placa.material.map.wrapS = THREE.RepeatWrapping; placa.material.map.repeat.x = -1; }
    const mar = nodes.mar_fora; if (mar) { mar.scale.set(2, 2, 1); mar.position.y = -12; mar.material = mar.material.clone(); mar.material.toneMapped = false; mar.material.emissiveIntensity = 1.0; mar.material.color.set(0x000000); if (mar.material.emissiveMap) { mar.material.emissiveMap.wrapS = THREE.RepeatWrapping; } }
    const sirMats = new Set(); merged.traverse(n => { if (n.isMesh && /^sb_sirene/.test(n.material.name)) sirMats.add(n.material); });
    const fx = makeFx(scene); const fish = fishSchool(scene, 60);
    const crowd = crowdMeshes(scene, 120, 'multidao');
    SETS.sub = { scene, solids, lights: baseLights(scene), fx, extra: { nodes, lampsB, lampsC, sirens, sirMats: [...sirMats], mar, fish, crowd, placa, crowdApi: { place: (i, ...a) => placePerson(crowd, i, ...a), hide: i => hidePerson(crowd, i), commit: () => commitCrowd(crowd) } } };
    const tig = itemClone('racao_tigela'); tig.visible = false; scene.add(tig); SETS.sub.extra.tigela = tig;
    for (const nm of ['bolo', 'frango_travessa', 'fruteira', 'jarra_suco']) { const arr = []; for (let k = 0; k < 6; k++) { const o = itemClone(nm); scene.add(o); arr.push(o); } SETS.sub.extra[nm] = arr; }
  }
  // ---------------- EXTERIOR + FUNDO DO MAR ----------------
  { const scene = new THREE.Scene(); const g = prep((await glb('lib/submarino_exterior.glb')).scene);
    const subRoot = new THREE.Group(); const fundo = new THREE.Group(); scene.add(subRoot, fundo);
    const kids = [...g.children]; for (const k of kids) { if (/^(fundo_mar|fossa_borda|pedra_|alga_|coral_)/.test(k.name)) fundo.add(k); else subRoot.add(k); }
    const nodes = grabNodes(subRoot, /^(sub_helice|sub_escotilha_topo_tampa|sub_janelas_luz|sub_periscopio)$/);
    const fm = mergeStatic(fundo, { matFix }); fundo.clear(); fundo.add(fm);
    const subM = mergeStatic(subRoot, { keep: o => /^(sub_helice|sub_escotilha_topo_tampa|sub_janelas_luz)/.test(o.name) || o.parent?.name === 'sub_escotilha_topo_tampa', matFix: matFixExt }); subRoot.clear(); subRoot.add(subM);
    const fx = makeFx(scene); const fish = fishSchool(scene, 160, 0x9fc4d8);
    SETS.ext = { scene, solids: [], lights: baseLights(scene), fx, extra: { sub: subRoot, fundo, nodes, fish } };
  }
  // ---------------- FÁBRICA, CABINE, DUTOS ----------------
  for (const [key, file, keepRe] of [['fab', 'fabrica_racao', /^(grade_duto_fabrica|esteira_correia|engrenagem_[01]|tanque_nivel_\d)$/],
                                       ['cab', 'cabine_capitao', /^(alavanca_subida|painel_ar_face|luz_ar|radar_tela|grade_duto_cabine|periscopio|periscopio_ocular|periscopio_alca_[ed]|mar_fora_cabine)$/],
                                       ['duto', 'dutos_ventilacao', /^(duto_grade_\d|duto_grade_fim|duto_luz_baixo_\d)$/]]) {
    const scene = new THREE.Scene(); const g = prep((await glb(`lib/${file}.glb`)).scene); scene.add(g);
    const nodes = grabNodes(g, keepRe); const lamps = lampList(g, /^(lamp_fabrica_\d|cc_lampada_\d)$/);
    const solids = solidsFrom(g, /^(esteira_corpo|moedor|fogao_luxo|balcao_marmore|console|cadeira_capitao|mesa_cartas|periscopio_coluna|estante|tanque_racao_\d|funil_baratas)$/);
    const merged = mergeStatic(g, { keep: o => keepRe.test(o.name), matFix }); scene.add(merged); g.removeFromParent();
    const fx = makeFx(scene);
    SETS[key] = { scene, solids, lights: baseLights(scene), fx, extra: { nodes, lamps } };
  }
  { const e = SETS.fab.extra; e.roach = roachSwarm(SETS.fab.scene, 1400); const c = e.nodes.esteira_correia; if (c && c.material.map) { c.material = c.material.clone(); c.material.map = c.material.map.clone(); c.material.map.wrapS = c.material.map.wrapT = THREE.RepeatWrapping; c.material.map.needsUpdate = true; } }
  { const e = SETS.cab.extra; const pf = e.nodes.painel_ar_face; e.painel = pf; if (pf) { pf.rotateY(Math.PI); e.painelTex = painelTex(1); e.painelTex.flipY = false; pf.material = new THREE.MeshStandardMaterial({ map: e.painelTex, emissiveMap: e.painelTex, emissive: 0xffffff, emissiveIntensity: 0.9, roughness: 0.3 }); }
    const la = e.nodes.luz_ar; if (la) { la.material = la.material.clone(); e.luzAr = la.material; }
    const m = e.nodes.mar_fora_cabine; if (m) { m.material = m.material.clone(); m.material.toneMapped = false; m.material.color.set(0x000000); } }
  { const e = SETS.duto.extra; for (const k of [0, 1, 2]) { const n = e.nodes['duto_luz_baixo_' + k]; if (n) { n.material = n.material.clone(); n.material.toneMapped = false; } } }
  // ---------------- SUPERFÍCIE: mar, ilha (praia) e o submarino emergindo ----------------
  { const scene = new THREE.Scene();
    const praia = prep((await glb('lib/praia.glb')).scene); praia.traverse(n => { if (n.name === 'agua') n.visible = false; });
    const ilha = mergeStatic(praia, { matFix: m => { m.envMapIntensity = 0.7; if (m.map && /folha|coqueiro|capim|restinga/.test(m.name)) { m.alphaTest = 0.5; m.side = THREE.DoubleSide; m.transparent = false; } } });
    ilha.rotation.y = Math.PI; ilha.position.set(0, -0.6, -600); scene.add(ilha);
    const sg = prep((await glb('lib/submarino_exterior.glb')).scene); const subRoot = new THREE.Group();
    for (const k of [...sg.children]) if (!/^(fundo_mar|fossa_borda|pedra_|alga_|coral_)/.test(k.name)) subRoot.add(k);
    const nodes = grabNodes(subRoot, /^(sub_escotilha_topo_tampa|sub_helice)$/);
    const subM = mergeStatic(subRoot, { keep: o => /^(sub_escotilha_topo_tampa|sub_helice)/.test(o.name) || o.parent?.name === 'sub_escotilha_topo_tampa', matFix: matFixExt }); subRoot.clear(); subRoot.add(subM); scene.add(subRoot);
    const water = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000, 1, 1).rotateX(-Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: 0x1a6f96, roughness: 0.08, normalMap: (() => { const t = new THREE.TextureLoader().load('http://app.local/lib/water_normal.jpg'); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(120, 120); return t; })(), normalScale: new THREE.Vector2(0.7, 0.7), clearcoat: 0.6, transparent: true, opacity: 0.93 }));
    water.receiveShadow = true; scene.add(water);
    const fx = makeFx(scene); const fish = fishSchool(scene, 50, 0xd8c070);
    SETS.sup = { scene, solids: [], lights: baseLights(scene), fx, extra: { ilha, sub: subRoot, nodes, water, fish, skyDia: seaSky('dia'), skySol: seaSky('pordosol') } };
    const crowd = crowdMeshes(scene, 90, 'convés'); SETS.sup.extra.crowd = crowd; SETS.sup.extra.crowdApi = { place: (i, ...a) => placePerson(crowd, i, ...a), hide: i => hidePerson(crowd, i), commit: () => commitCrowd(crowd) };
    const tig = itemClone('racao_tigela'); tig.visible = false; scene.add(tig); SETS.sup.extra.tigela = tig;
  }
  { const tig = itemClone('racao_tigela'); tig.visible = false; SETS.fab.scene.add(tig); SETS.fab.extra.tigela = tig; }
}
// ---------------- luz ----------------
const _v = new THREE.Vector3(), _f = new THREE.Vector3();
function nearest(list, p, n) { return list.map(q => [q, q.distanceToSquared(p)]).sort((a, b) => a[1] - b[1]).slice(0, n).map(a => a[0]); }
export function applyLight(set, preset, camera, renderer, o = {}) {
  const { scene, lights } = set; const { hemi, pool, spot, sun } = lights; const key = camera.userData.key, fill = camera.userData.fill; const T = o.T || 0; const e = set.extra;
  scene.environment = ENV; scene.environmentIntensity = 0.3; scene.background = new THREE.Color(0x05080c); scene.fog = null;
  pool.forEach(l => { l.intensity = 0; l.castShadow = false; }); spot.intensity = 0; sun.intensity = 0; key.intensity = 0.85; fill.intensity = 0.4; key.color.set(0xfff2e2);
  camera.getWorldDirection(_f); const tgt = camera.position.clone().addScaledVector(_f, 14);
  const alarm = /alarme/.test(preset); const puls = alarm ? 0.55 + 0.45 * Math.max(0, Math.sin(T * 7.5)) : 1;
  if (set === SETS.sub) {
    const night = /noite|memoria/.test(preset);
    hemi.color.set(alarm ? 0xff8a7a : 0xa8c0e0); hemi.groundColor.set(0x2a2220); hemi.intensity = alarm ? 0.35 : night ? 0.35 : 0.5;
    const ps = nearest(tgt.y > 13 ? e.lampsC : e.lampsB.concat(e.lampsC), tgt, 5);
    ps.forEach((p, i) => { const l = pool[i]; l.position.copy(p).add(_v.set(0, -0.8, 0)); const up = p.y > 20; l.color.set(alarm ? 0xff4030 : up ? 0xffc88a : 0xcfe0ff); l.intensity = (alarm ? 55 * puls : up ? 70 : 55) * (night ? 0.55 : 1); l.distance = 60; });
    spot.position.copy(camera.position).add(_v.set(4, 9, 2)); spot.target.position.copy(tgt); spot.color.set(alarm ? 0xff6a50 : 0xffe6c8); spot.intensity = alarm ? 90 * puls : night ? 60 : 100; spot.distance = 90;
    for (const m of e.sirMats) { m.emissiveIntensity = alarm ? 2.5 * puls + 0.4 : 0.3; }
    if (e.mar) e.mar.material.emissiveIntensity = night ? 0.7 : 1.0;
    renderer.toneMappingExposure = alarm ? 0.92 : 0.95; key.color.set(alarm ? 0xffb0a0 : 0xfff2e2); if (preset === 'memoria') { key.color.set(0xffdcb0); }
  } else if (set === SETS.ext || (set === SETS.sup && preset === 'submerso')) {
    scene.background = new THREE.Color(0x06263d); scene.fog = new THREE.FogExp2(0x0a3550, preset === 'fossa' ? 0.0045 : 0.0028);
    hemi.color.set(0x6fb0d8); hemi.groundColor.set(0x0a1a22); hemi.intensity = 0.9;
    sun.color.set(0x8fd0f0); sun.intensity = 1.6; sun.position.copy(tgt).add(_v.set(30, 300, 60)); sun.target.position.copy(tgt);
    const sc = sun.shadow.camera; sc.left = -160; sc.right = 160; sc.top = 160; sc.bottom = -160; sc.near = 10; sc.far = 700; sc.updateProjectionMatrix();
    key.intensity = 0.9; key.color.set(0xbfe6ff); fill.intensity = 0.5; renderer.toneMappingExposure = 1.15;
    if (alarm) { hemi.intensity = 0.6; sun.intensity = 1.0; }
  } else if (set === SETS.sup) {
    const sol = preset === 'pordosol';
    const sky = sol ? e.skySol : e.skyDia; scene.background = sky; scene.environment = ENV; scene.environmentIntensity = 0.55; scene.fog = new THREE.Fog(sol ? 0xe8b08a : 0xbcd4ea, 400, 2600);
    hemi.color.set(sol ? 0xffd0a8 : 0xcfe3ff); hemi.groundColor.set(0x2a4a5a); hemi.intensity = 0.55;
    sun.color.set(sol ? 0xffc890 : 0xfff3df); sun.intensity = sol ? 3.0 : 3.4; const d = sol ? _v.set(-0.5, 0.35, -0.8) : _v.set(0.45, 0.75, 0.4); d.normalize();
    sun.position.copy(tgt).addScaledVector(d, 400); sun.target.position.copy(tgt);
    const sc = sun.shadow.camera; const sp = camera.userData.wide ? 220 : 70; sc.left = -sp; sc.right = sp; sc.top = sp; sc.bottom = -sp; sc.near = 1; sc.far = 1000; sc.updateProjectionMatrix();
    key.intensity = 0.9; fill.intensity = 0.4; renderer.toneMappingExposure = 0.8;
  } else {   // fábrica, cabine, dutos
    const fab = set === SETS.fab, cab = set === SETS.cab, duto = set === SETS.duto;
    hemi.color.set(alarm ? 0xff7060 : fab ? 0xd8e0b0 : cab ? 0xffd8b0 : 0xb8c4d0); hemi.groundColor.set(0x241c18); hemi.intensity = duto ? 0.18 : 0.45;
    const lamps = e.lamps && e.lamps.length ? nearest(e.lamps, tgt, 4) : [];
    lamps.forEach((p, i) => { const l = pool[i]; l.position.copy(p).add(_v.set(0, -0.8, 0)); l.color.set(alarm ? 0xff4a38 : fab ? 0xffe29a : 0xffc98a); l.intensity = (fab ? 45 : 40) * (alarm ? puls : 1); l.distance = 45; });
    if (duto) { // luz que sobe pelas grades + lanterna fraca
      const gl = [-12, 0, 12].map(z => new THREE.Vector3(0, -1.2, -z)); gl.forEach((p, i) => { const l = pool[i]; l.position.copy(p); l.color.set(alarm ? 0xff4a38 : i === 1 ? 0x9fc8ff : 0xffc080); l.intensity = 30 * (alarm ? puls : 1); l.distance = 18; });
      for (const k of [0, 1, 2]) { const n = e.nodes['duto_luz_baixo_' + k]; if (n) n.material.color.set(alarm ? 0xff3020 : k === 1 ? 0x9fc8ff : 0xffc080); }
      pool[4].position.set(22, 1.5, -22); pool[4].color.set(alarm ? 0xff5040 : 0xffd0a0); pool[4].intensity = 40; pool[4].distance = 25;
      key.intensity = 0.8; fill.intensity = 0.55;
    }
    spot.position.copy(camera.position).add(_v.set(3, 7, 2)); spot.target.position.copy(tgt); spot.color.set(alarm ? 0xff6a50 : 0xffe6c8); spot.intensity = duto ? 25 : (alarm ? 70 * puls : 85); spot.distance = 60;
    if (cab && e.luzAr) e.luzAr.emissiveIntensity = o.luzAr ?? 3;
    renderer.toneMappingExposure = duto ? 1.05 : 0.95;
  }
  if (o.dark) renderer.toneMappingExposure *= o.dark;
}
export { placePerson, hidePerson, commitCrowd };
