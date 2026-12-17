// Base do filme: planos, câmera, props e atalhos de atuação
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1, AV_SRC, tex } from './core.js';
import { CAST as L, CROWD, pose, M, mix, setSel, setTrava, noColo, corKid, handW, headW } from './cast.js';
import { SETS, POTES } from './sets.js';
import * as B from './base.js';
export * from './core.js'; export { L, CROWD, pose, M, mix, setSel, setTrava, noColo, corKid, handW, headW, SETS, POTES, B };
export const { rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, saidaKid } = B;
export const SHOTS = [], CRAC = 387.9;
export function S(t0, t1, set, alvos, act, o = {}) { const [cam, K] = rota(alvos, { livre: true, ...o }); SHOTS.push(Object.assign({ t0, t1, set, cam, alvos: K, light: set === 'p' ? 'frente' : 'dia', sfx: '', act: (lt, u, d, s, T) => act(T, s.fx, lt, s) }, o)); }
export const sg = (T, a, d = 0.4) => sm((T - a) / d);                       // degrau suave a partir de a
export const k = (T, a, b) => clamp((T - a) / (b - a));
// câmera em volta de um ponto: ang em graus (0 = +z, 90 = +x), distância, altura da câmera, altura do olhar, desvio lateral do olhar
export const fr = (p, ang, d, h = 3.6, lh = 3.5, sx = 0) => { const a = ang * PI / 180, c = Math.cos(a), s = Math.sin(a); return { pos: [p[0] + s * d, p[1] + h, p[2] + c * d], look: [p[0] + c * sx, p[1] + lh, p[2] - s * sx] }; };
export const frT = (pf, ang, d, h, lh, sx) => ({ pos: T => fr(pf(T), typeof ang === 'function' ? ang(T) : ang, typeof d === 'function' ? d(T) : d, h, lh, sx).pos, look: T => fr(pf(T), typeof ang === 'function' ? ang(T) : ang, typeof d === 'function' ? d(T) : d, h, lh, sx).look });
export const a = (t, palavra, c, f = 44, o = {}) => ({ t, palavra, ...c, f, deriva: 0.13, ...o });
export const c = (pos, look) => ({ pos, look });
export const fala = (T, ini, fim) => T > ini && T < fim ? ['C', 'D', 'E', 'B', 'D', 'C', 'F', 'D'][Math.floor((T - ini) / 0.1) % 8] : undefined;
// ---- props por cenário ----
const PR = {};
const acha = (src, nome) => { let r = null; src.traverse(n => { if (!r && n.name === nome) r = n; }); return r; };
function pomboObj(cor = '#8f98a8', peito = '#6f7f92') { const g = new THREE.Group(); const m = (c, r = .6) => new THREE.MeshStandardMaterial({ color: c, roughness: r }); const s = (r, c, p, e) => { const o = new THREE.Mesh(new THREE.SphereGeometry(r, 20, 14), m(c)); o.position.set(...p); o.scale.set(...e); o.castShadow = true; g.add(o); return o; };
  s(.42, cor, [0, .62, 0], [.8, .78, 1.25]); s(.3, peito, [0, .78, .34], [.82, 1, .8]); const cab = new THREE.Group(); cab.position.set(0, 1.12, .42); g.add(cab); const h = s(.22, cor, [0, 0, 0], [1, 1, 1]); cab.add(h); for (const x of [-1, 1]) { const o = s(.055, '#ffffff', [x * .16, .05, .1], [1, 1, 1]); cab.add(o); const q = s(.034, '#14181d', [x * .195, .05, .13], [1, 1, 1]); cab.add(q); }
  const b = new THREE.Mesh(new THREE.ConeGeometry(.07, .22, 10), m('#e8963a')); b.rotation.x = PI / 2; b.position.set(0, -.02, .29); cab.add(b); const asas = []; for (const x of [-1, 1]) { const w = new THREE.Group(); w.position.set(x * .28, .78, .1); const o = s(.34, '#737d8f', [x * .06, -.06, -.16], [.22, .6, 1.2]); w.add(o); g.add(w); asas.push(w); } const r = s(.26, '#5c6575', [0, .6, -.62], [.75, .22, 1.2]);
  const pes = []; for (const x of [-1, 1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.03, .04, .34, 8), m('#d9694a')); p.position.set(x * .13, .17, .05); g.add(p); pes.push(p); } g.traverse(n => { if (n.isMesh) n.castShadow = true; }); g.userData = { cab, asas, pes }; return g; }
const FAZ = {
  pombo: i => pomboObj(['#8f98a8', '#b9bec8', '#7c8798'][i % 3]), passaro: () => { const g = pomboObj('#f2c12e', '#ff8a2a'); g.scale.setScalar(.6); return g; },
  coco: () => { const g = AV_SRC.coco.scene.clone(true); g.scale.setScalar(.66); g.traverse(n => { if (n.isMesh) { n.castShadow = true; n.frustumCulled = false; } }); return g; },
  chave: () => { const n = acha(AV_SRC.chave.scene, 'chavinha').clone(true); const g = new THREE.Group(); n.position.set(0, 0, 0); g.add(n); g.scale.setScalar(2.4); g.traverse(q => { if (q.isMesh) { q.frustumCulled = false; q.castShadow = true; } }); return g; },
  pano: () => { const geo = new THREE.PlaneGeometry(1.5, 1.2, 12, 10); const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: '#d9534a', roughness: .85, side: THREE.DoubleSide })); m.castShadow = true; return m; },
  furo: () => { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.CircleGeometry(.2, 9), new THREE.MeshStandardMaterial({ color: '#f1c9a5', roughness: .7, side: THREE.DoubleSide })); const b = new THREE.Mesh(new THREE.RingGeometry(.19, .29, 9), new THREE.MeshStandardMaterial({ color: '#2a2118', roughness: .9, side: THREE.DoubleSide })); b.position.z = .004; g.add(m, b); return g; },
  desenho: () => { const cv = document.createElement('canvas'); cv.width = 820; cv.height = 1024; const x = cv.getContext('2d'); x.fillStyle = '#efe6cf'; x.fillRect(0, 0, 820, 1024); for (let i = 0; i < 60; i++) { x.fillStyle = `rgba(120,90,50,${.02 + .05 * hash(i)})`; x.beginPath(); x.arc(hash(i * 3) * 820, hash(i * 7) * 1024, 20 + 90 * hash(i * 5), 0, 7); x.fill(); } x.strokeStyle = 'rgba(90,70,40,.35)'; x.lineWidth = 5; for (const q of [341, 682]) { x.beginPath(); x.moveTo(0, q); x.lineTo(820, q + 8); x.stroke(); } x.beginPath(); x.moveTo(410, 0); x.lineTo(404, 1024); x.stroke();
    x.strokeStyle = '#27496b'; x.lineJoin = 'round'; x.lineCap = 'round'; const l = (w, ...p) => { x.lineWidth = w; for (let r = 0; r < 2; r++) { x.beginPath(); p.forEach(([u, v], i) => { const j = (hash(u + v * 3 + r) - .5) * 5; i ? x.lineTo(u + j, v + j) : x.moveTo(u + j, v + j); }); x.stroke(); } }; l(9, [230, 930], [230, 330], [590, 330], [590, 930], [230, 930]); l(9, [190, 330], [410, 120], [630, 330], [190, 330]); l(7, [120, 930], [700, 930]); l(6, [60, 800], [230, 800]); l(6, [590, 800], [760, 800]); l(6, [60, 850], [230, 850]); l(6, [590, 850], [760, 850]);
    x.strokeStyle = '#c8321f'; x.lineWidth = 12; x.beginPath(); x.arc(410, 600, 140, 0, 7); x.stroke(); x.lineWidth = 7; x.beginPath(); x.arc(410, 600, 72, 0, 7); x.stroke(); for (let i = 0; i < 20; i++) { const q = i * PI / 10; x.beginPath(); x.moveTo(410 + 140 * Math.cos(q), 600 + 140 * Math.sin(q)); x.lineTo(410 + 162 * Math.cos(q), 600 + 162 * Math.sin(q)); x.stroke(); } x.fillStyle = '#c8321f'; x.font = '900 88px Montserrat'; x.textAlign = 'center'; x.fillText('12', 410, 632);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const m = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 2.5, 6, 8), new THREE.MeshStandardMaterial({ map: t, roughness: .85, side: THREE.DoubleSide })); const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, .05 * Math.sin(p.getX(i) * 3) + .04 * Math.cos(p.getY(i) * 4)); m.geometry.computeVertexNormals(); m.castShadow = true; return m; },
};
export function prop(set, tipo, i = 0) { const key = set.name + tipo + i; let o = PR[key]; if (!o) { o = PR[key] = FAZ[tipo](i); o.traverse(n => { if (n.isMesh) n.layers.enable(1); }); set.scene.add(o); } o.visible = true; return o; }
export function naMao(o, av, lado = 'd', off = [0, 0, 0]) { const h = handW(av, lado); o.position.set(h.x + off[0], h.y + off[1], h.z + off[2]); return o; }
export function pombo(set, i, x, y, z, ry, T, anda = 1, voa = 0) { const o = prop(set, 'pombo', i), d = o.userData; o.position.set(x, y, z); o.rotation.set(0, ry, 0); const q = T * 9 + i * 2; d.cab.position.z = .42 + .1 * Math.sin(q) * anda; d.pes[0].rotation.x = .6 * Math.sin(q) * anda; d.pes[1].rotation.x = -.6 * Math.sin(q) * anda; const f = voa ? 1.1 * Math.sin(T * 26 + i) : 0; d.asas[0].rotation.z = -f - (voa ? .6 : 0); d.asas[1].rotation.z = f + (voa ? .6 : 0); return o; }
// ---- reset por quadro ----
export function resetFx(set, T, sh) { for (const o of Object.values(PR)) o.visible = false; B.resetFx(set, sh?.ot ? (typeof sh.ot === 'function' ? sh.ot(T) : sh.ot) : 0, 1e9); if (T > CRAC || sh?.semTrava) setTrava(L.leo, sh?.semTrava ? 9 : T - CRAC); if (set.name === 'd') set.extra.mar(T, sh?.marV ?? 1); if (set.name === 'm') set.extra.est({ T }); }
// ---- atuação ----
export const lento = (T, f = 0.55) => M.walk(T, f, 0.34);                  // passo do "1"
export const bate = (T, f = 0.09) => Math.sin(T * 40) * f;
export const N = (av, n) => setSel(L[av], n);
export const conta = (T, t0, a0, b0, d = 0.4) => Math.round(lerp(a0, b0, clamp((T - t0) / d)));
export const fantasma = (n, on = true) => { L[n].ghost = on; };
