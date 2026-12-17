// Elenco de "O seletor travado": Léo (protagonista), Tobias (irmão: `repicado`), mãe (`coque`), professor (`franja_lateral`),
// Rafa (`topete` ruivo), figurantes próximos (cabelos simples) e multidão em InstancedMesh com as peças do figurante.
import { THREE, makeAvatar, pose, M, mix, setExpr, clamp, hash, AV_SRC, lerp, faceTexture } from './core.js';
export const CAST = {};
export function hairDestaque(av, estilo, cor) {
  let src = null; AV_SRC.cab.scene.traverse(n => { if (!src && n.name === 'cabelo_' + estilo) src = n; });
  const h = src.clone(true); h.position.set(0, 0, 0); h.rotation.set(0, 0, 0); h.scale.set(1, 1, 1);
  h.traverse(n => { if (!n.isMesh) return; n.material = n.material.clone(); if (cor && n.material.name === 'cab_' + estilo) n.material.color = new THREE.Color(cor);
    n.material.roughness = 0.55; n.material.metalness = 0; n.castShadow = true; n.receiveShadow = true; n.frustumCulled = false; n.layers.enable(1); n.layers.enable(2); av.heads.push(n); });
  for (const m of av.meshes) if (/^cabelo/.test(m.name)) m.visible = false;
  av.root.updateMatrixWorld(true); av.root.add(h); av.root.updateMatrixWorld(true); av.bones.cabeca.attach(h); av.hairD = h;
}
// ---------- seletor de velocidade ----------
const NUM = {}; export const corN = n => n <= 1 ? '#ffb02e' : n <= 9 ? '#59e0ff' : n === 10 ? '#39ff88' : '#ff4a36';
export function numTex(n) { if (NUM[n]) return NUM[n]; const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
  const g = x.createRadialGradient(128, 128, 10, 128, 128, 140); g.addColorStop(0, '#15222c'); g.addColorStop(1, '#070b10'); x.fillStyle = g; x.fillRect(0, 0, 256, 256);
  x.font = `900 ${n > 9 ? 158 : 200}px Montserrat`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.shadowColor = corN(n); x.shadowBlur = 16; x.fillStyle = corN(n); x.fillText(String(n), 126, 138);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 8; return NUM[n] = t; }
export function addSel(av, trava = false) {
  const s = AV_SRC.sel.scene.clone(true); const o = { leds: [], trava: [] }; const pre = new Map();
  s.traverse(n => { if (n.name) o[n.name] = n; if (!n.isMesh) return; const k = n.material.uuid; if (!pre.has(k)) pre.set(k, n.material.clone()); n.material = pre.get(k); n.castShadow = false; n.receiveShadow = true; n.frustumCulled = false; n.layers.enable(1); n.userData.sel = true; });
  for (let i = 1; i <= 12; i++) { const l = o['sel_led_' + i]; l.material = l.material.clone(); l.material.emissive = new THREE.Color(i > 10 ? '#ff3a28' : i > 3 ? '#39ff88' : '#ffb02e'); o.leds.push(l.material); }
  o.sel_tela.material = new THREE.MeshBasicMaterial({ map: numTex(1), toneMapped: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 });
  if (o.sel_cadeado_arco_m && o.sel_trava_a) o.sel_trava_a.attach(o.sel_cadeado_arco_m);
  for (const k of ['sel_trava_a', 'sel_trava_b', 'sel_cadeado']) { const n = o[k]; if (n) { n.userData.p0 = n.position.clone(); n.userData.q0 = n.quaternion.clone(); if (!trava) n.visible = false; } }
  o.q0 = o.sel_roda.quaternion.clone(); s.position.set(0, 0, 0); av.root.updateMatrixWorld(true); av.root.add(s); av.root.updateMatrixWorld(true); av.bones.quadril.attach(s); o.root = s; av.sel = o; setSel(av, 1);
}
const _qz = new THREE.Quaternion(), _z = new THREE.Vector3(0, 0, 1);
export function setSel(av, n, giro = 0) { const o = av.sel; if (!o) return; o.sel_tela.material.map = numTex(n);
  o.leds.forEach((m, i) => { m.emissiveIntensity = i < n ? 3.2 : 0; });
  _qz.setFromAxisAngle(_z, -(n - 1) * 0.436 - giro); o.sel_roda.quaternion.copy(_qz).multiply(o.q0); }
// trava do Léo: k = 0 inteira, >0 = s desde que quebrou
export function setTrava(av, k) { const o = av.sel; const E = [['sel_trava_a', -2.6, 3.4, 2.2], ['sel_trava_b', 2.4, 3.0, 2.6]];
  for (const [nm, vx, vy, vz] of E) { const n = o[nm]; if (!n) continue; n.visible = k < 2.2; n.position.copy(n.userData.p0); n.quaternion.copy(n.userData.q0);
    if (k > 0) { n.position.add(new THREE.Vector3(vx * k, vy * k - 4.5 * k * k, vz * k)); n.rotateX(k * 9); n.rotateZ(k * 7); } } }
// ---------- mãos e poses ----------
function handLocal(av) { av.root.updateMatrixWorld(true);
  av.hand = { e: av.bones.braco_e.worldToLocal(new THREE.Vector3(1.5, 2.05, 0.05)), d: av.bones.braco_d.worldToLocal(new THREE.Vector3(-1.5, 2.05, 0.05)) }; }
export function handW(av, lado = 'd') { av.group.updateMatrixWorld(true); return av.bones[lado === 'd' ? 'braco_d' : 'braco_e'].localToWorld(av.hand[lado].clone()); }
export function headW(av) { av.group.updateMatrixWorld(true); return av.bones.cabeca.localToWorld(new THREE.Vector3(0, 0.7, 0)); }
M.dial = (t, f = 1, w = 7) => { const s = Math.sin(t * w); return { aL: [-0.5 + 0.10 * s * f, -0.5], aR: [-0.5 - 0.10 * s * f, -0.5], lean: 0.06 + 0.03 * f * Math.abs(s), head: [0.42, 0.05 * s * f, 0] }; };
M.forca = (t) => { const s = Math.sin(t * 31); return { aL: [-0.54 + 0.03 * s, -0.5], aR: [-0.54 - 0.03 * s, -0.5], lean: 0.2 + 0.015 * s, side: 0.02 * s, head: [0.12 + 0.02 * s, 0.03 * s, 0.02 * s], lL: -0.3, lR: 0.3, hip: -0.1 }; };
M.sprint = (t, f = 4.2) => { const s = Math.sin(t * f * Math.PI * 2); return { lL: -1.15 * s - 0.2, lR: 1.15 * s - 0.2, aL: [1.5 * s - 0.1, 0.12], aR: [-1.5 * s - 0.1, 0.12], hip: 0.12 + 0.28 * Math.abs(Math.cos(t * f * Math.PI * 2)), lean: 0.42, head: [-0.3, 0, 0] }; };
M.freia = (t) => { const s = Math.sin(t * 15); return { lL: -0.75, lR: -0.35, lean: -0.42, aL: [-1.2 + 0.5 * s, 0.9], aR: [-1.2 - 0.5 * s, 0.9], head: [0.15, 0.1 * s, 0], hip: -0.22 }; };
M.para = (t) => ({ aL: [-1.35, 0.75 + 0.06 * Math.sin(t * 12)], aR: [-1.35, 0.75 - 0.06 * Math.sin(t * 12)], lean: -0.05, lL: -0.35, lR: 0.35, hip: -0.1, head: [-0.08, 0, 0] });
M.fall = (t) => ({ aL: [-2.5 + 0.5 * Math.sin(t * 13), 0.9], aR: [-2.3 - 0.5 * Math.sin(t * 13), 0.9], lL: -0.9 + 0.4 * Math.sin(t * 11), lR: -0.3 - 0.3 * Math.sin(t * 11), lean: 0.1, head: [0.1, 0, 0] });
M.carrega = (t) => ({ aL: [-1.12, 0.02], aR: [-1.12, 0.02] });
M.mao = (lado, t) => lado === 'd' ? { aR: [-0.06 + 0.05 * Math.sin(t * 3), 0.32] } : { aL: [-0.06 + 0.05 * Math.sin(t * 3), 0.32] };
// deita `b` nos braços de `a` (cabeça para a direita de `a`)
const _m4 = new THREE.Matrix4();
export function noColo(a, b, o = {}) { a.group.updateMatrixWorld(true); const q = a.group.getWorldQuaternion(new THREE.Quaternion()); const r = new THREE.Vector3(1, 0, 0).applyQuaternion(q), f = new THREE.Vector3(0, 0, 1).applyQuaternion(q), u = new THREE.Vector3(0, 1, 0).applyQuaternion(q);
  const c = a.group.position.clone().addScaledVector(f, o.f ?? 1.75).addScaledVector(u, o.u ?? 3.55); const d = r.clone().negate().addScaledVector(u, o.inc ?? 0.12).normalize(); const z = u.clone().addScaledVector(d, -u.dot(d)).normalize(); const x = d.clone().cross(z);
  _m4.makeBasis(x, d, z); b.group.quaternion.setFromRotationMatrix(_m4); b.group.position.copy(c).addScaledVector(d, -2.6 * b.scale); b.group.updateMatrixWorld(true); }
// ---------- multidão ----------
const PELES = ['#f1c9a5', '#e0a878', '#c68b59', '#a86b45', '#8d5a3b', '#f5d0b0', '#b97a50', '#7a4c34'];
const ROUPAS = ['#c8403a', '#2f76c0', '#3f9a4c', '#e0b02a', '#8a46a0', '#e07a2a', '#2a9aa6', '#e9e2d0', '#5c6bd0', '#d8558a', '#8a5a3c', '#34495a'];
const CALCAS = ['#2c3e5c', '#4a4a52', '#5a4632', '#39506e', '#262a33']; const CABS = ['#2a1d15', '#4a2c18', '#1b1b1b', '#8a5a2a', '#c99a4a', '#5a3a22'];
export const corKid = i => ({ pele: PELES[(i * 5 + (i >> 3)) % 8], camiseta: ROUPAS[(i * 7 + (i >> 2)) % 12], calca: CALCAS[(i * 3) % 5], cabelo: CABS[(i * 5 + 1) % 6], sapato: '#23242a' });
export const CROWD = { N: 110, n: 0, parts: [], faces: {} };
function setupCrowd() {
  const C = CROWD; const rig = makeAvatar('fig', { name: 'rig' }); rig.ghost = true; C.rig = rig; rig.isRig = true; const root = new THREE.Group(); C.root = root; root.name = 'crowd';
  const col = new THREE.Color(); const mkI = (g, m) => { const im = new THREE.InstancedMesh(g, m, C.N); im.frustumCulled = false; im.castShadow = true; im.receiveShadow = true; im.layers.enable(1); root.add(im); return im; };
  const FX = ['sorriso', 'gargalhada', 'meme_pavor', 'chocado', 'feliz'];
  for (const m of rig.meshes) { const nm = m.material.name || '', hair = /^cabelo_(\w+?)(_\d+)?$/.exec(m.name);
    if (m.name.startsWith('rosto')) { for (const f of FX) { const im = mkI(m.geometry, new THREE.MeshStandardMaterial({ map: faceTexture(f), transparent: true, roughness: 0.8, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false })); im.castShadow = false; im.renderOrder = 2; im.layers.enable(2); C.parts.push({ src: m, im, face: f }); } continue; }
    const im = mkI(m.geometry, new THREE.MeshStandardMaterial({ roughness: 0.58 })); if (/^(cabeca|cabelo|pescoco)/.test(m.name)) im.layers.enable(2);
    const key = { fig_pele: 'pele', fig_camiseta: 'camiseta', fig_calca: 'calca', fig_cabelo: 'cabelo', fig_sapato: 'sapato' }[nm] || 'pele';
    for (let i = 0; i < C.N; i++) im.setColorAt(i, col.set(corKid(i)[key])); C.parts.push({ src: m, im, hair: hair ? m.name : null }); }
  // cinto + seletor simplificado com peças do próprio modelo
  AV_SRC.sel.scene.updateMatrixWorld(true); const sel = {}; AV_SRC.sel.scene.traverse(n => { if (n.isMesh) sel[n.name] = n; });
  const s = AV_SRC.sel.scene.clone(true); rig.root.updateMatrixWorld(true); rig.root.add(s); rig.root.updateMatrixWorld(true); rig.bones.quadril.attach(s); const S = {}; s.traverse(n => { if (n.isMesh) { S[n.name] = n; n.visible = false; } });
  for (const k of ['sel_cinto', 'sel_moldura', 'sel_roda', 'sel_tela']) { let src = S[k]; if (!src) s.traverse(n => { if (!src && n.isMesh && n.parent && n.parent.name === k) src = n; }); if (!src) { console.log('sem', k); continue; }
    if (k === 'sel_tela') { for (const n of [1, 3, 10]) C.parts.push({ src, im: mkI(src.geometry, new THREE.MeshBasicMaterial({ map: numTex(n), toneMapped: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 })), num: n }); } else C.parts.push({ src, im: mkI(src.geometry, src.material.clone()) }); }
  for (const p of C.parts) if (/sel_/.test(p.src.name)) p.im.castShadow = false;
  C.pos = []; C.begin = () => { C.n = 0; C.pos.length = 0; };
  const zero = new THREE.Matrix4().makeScale(0, 0, 0); const HS = ['cabelo_curto', 'cabelo_longo', 'cabelo_cacheado'];
  // id = identidade (cor/cabelo) fixa; a instância usa o próprio id
  C.used = new Uint8Array(C.N);
  C.add = (id, p, expr = 'sorriso', num = 10) => { num = num <= 2 ? 1 : num <= 6 ? 3 : 10; const i = id % C.N; C.used[i] = 1; C.n++; C.pos.push([p.x || 0, p.y || 0, p.z || 0]); rig.scale = 0.86 + 0.16 * hash(id * 3.7); const ex = rig.face.key; pose(rig, Object.assign({}, p, { expr: undefined, blink: undefined, viseme: undefined })); rig.group.updateMatrixWorld(true); const hs = HS[id % 3];
    for (const q of C.parts) { const on = q.face ? q.face === expr : q.num ? q.num === num : q.hair ? q.hair.startsWith(hs) : true; q.im.setMatrixAt(i, on ? q.src.matrixWorld : zero); } };
  C.commit = () => { for (let i = 0; i < C.N; i++) if (!C.used[i]) for (const q of C.parts) q.im.setMatrixAt(i, zero); C.used.fill(0); root.visible = C.n > 0; for (const q of C.parts) q.im.instanceMatrix.needsUpdate = true; };
}
const FIG = [['nina', 'cabelo_longo', '#e0558a', '#39506e', '#e0a878', '#4a2c18'], ['caio', 'cabelo_curto', '#2f76c0', '#4a4a52', '#8d5a3b', '#1b1b1b'], ['lia', 'cabelo_cacheado', '#e0b02a', '#2c3e5c', '#a86b45', '#1b1b1b'], ['beto', 'cabelo_curto', '#3f9a4c', '#5a4632', '#f1c9a5', '#8a5a2a']];
export function setupCast() {
  const mk = (nome, kind, o) => { const av = CAST[nome] = makeAvatar(kind, Object.assign({ name: nome }, o)); handLocal(av); return av; };
  mk('leo', 'prot', {}); addSel(CAST.leo, true);
  mk('tobias', 'fig', { expr: 'sorriso', scale: 0.76, colors: { camiseta: '#2fae9a', calca: '#3a4a78', pele: '#f1c9a5', sapato: '#e8e2d0' } }); hairDestaque(CAST.tobias, 'repicado'); addSel(CAST.tobias);
  mk('rafa', 'fig', { expr: 'travesso', scale: 1.04, colors: { camiseta: '#7a2fa0', calca: '#26282f', pele: '#f5d0b0', sapato: '#1c1c20' } }); hairDestaque(CAST.rafa, 'topete'); addSel(CAST.rafa);
  mk('mae', 'fig', { expr: 'feliz', scale: 1.1, colors: { camiseta: '#d8743a', calca: '#4a5a78', pele: '#f1c9a5', sapato: '#3a2a24' } }); hairDestaque(CAST.mae, 'coque'); addSel(CAST.mae);
  mk('prof', 'fig', { expr: 'concentrado', scale: 1.16, colors: { camiseta: '#e9e4d6', calca: '#34495a', pele: '#c68b59', sapato: '#2a1d15' } }); hairDestaque(CAST.prof, 'franja_lateral'); addSel(CAST.prof);
  for (const [n, h, cam, cal, pele, cab] of FIG) { mk(n, 'fig', { hair: h, scale: 0.96, expr: 'sorriso', colors: { camiseta: cam, calca: cal, pele, cabelo: cab, sapato: '#23242a' } }); addSel(CAST[n]); }
  mk('iris', 'fig', { expr: 'sorriso', scale: 0.98, colors: { camiseta: '#f3c53a', calca: '#3f6fa8', pele: '#f5d0b0', sapato: '#f0ece2' } }); let cr = '#b5482a'; CAST.rafa.hairD.traverse(n => { if (n.isMesh && n.material.name === 'cab_topete') cr = '#' + n.material.color.getHexString(); }); console.log('ruivo', cr); hairDestaque(CAST.iris, 'ondulado_flor', cr); addSel(CAST.iris);
  mk('velha', 'fig', { expr: 'mal_humorado', scale: 0.86, colors: { camiseta: '#8a6fb0', calca: '#5a4a52', pele: '#f1c9a5', sapato: '#3a2a24' } }); hairDestaque(CAST.velha, 'coque', '#c9c9cc'); addSel(CAST.velha);
  mk('bebe', 'prot', { scale: 0.44 }); addSel(CAST.bebe, true);
  hairDestaque(CAST.caio, 'franja_lateral', '#5a3418');
  setupCrowd();
}
export { pose, M, mix, setExpr };
