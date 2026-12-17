// Plano de filmagem de "O seletor travado" (84,19 s): planos-sequência com alvos ligados às palavras (words.json). Coordenadas three.js.
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1 } from './core.js';
import { CAST as L, CROWD, pose, M, mix, setSel, setTrava, noColo, corKid, handW } from './cast.js';
import { SETS, POTES } from './sets.js';
export { setupCast } from './cast.js';
export const DUR = 7.4, SHOTS = [];
const PI = Math.PI, V3 = (x, y, z) => new THREE.Vector3(x, y, z), U = new THREE.Vector3(0, 1, 0);
const sm = x => { x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10); };
// ---------------- câmera por alvos ----------------
export const AVISOS = [];
function rota(alvos, o = {}) {
  const ev = (v, t) => V3(...(typeof v === 'function' ? v(t) : v)); const quat = (p, l) => new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(p, l, U));
  const K = alvos.map(a => ({ f: 55, roll: 0, deriva: 0.13, ...a }));
  K.forEach((k, i) => { if (!i) return; const a = K[i - 1]; const qa = quat(ev(a.pos, k.t), ev(a.look, k.t)), qb = quat(ev(k.pos, k.t), ev(k.look, k.t)); k.viagem = Math.max(k.viagem ?? 0.8, 0.45, qa.angleTo(qb) * 57.3 / 215); if (k.t - k.viagem < a.t + 0.12 && !o.livre) AVISOS.push(`pouso curto antes de "${k.palavra}" (${(k.t - k.viagem - a.t).toFixed(2)} s)`); });
  const pose_ = (k, t) => { const l = ev(k.look, t), p = ev(k.pos, t); if (k.zo) p.sub(l).multiplyScalar(k.zo).add(l); const dt = clamp(t - k.t, -1.2, 4); p.sub(l).multiplyScalar(Math.exp(-k.deriva * dt)); if (k.orb) p.applyAxisAngle(U, k.orb * dt); p.add(l); return [p, quat(p, l)]; };
  const fn = (cam, t) => { let i = 0; while (i < K.length - 1 && t >= K[i + 1].t - K[i + 1].viagem) i++; const b = K[i], a = K[i - 1]; let [p, q] = pose_(b, t), r = b.roll, f = b.f;
    if (a && t < b.t) { const x = clamp((t - (b.t - b.viagem)) / b.viagem), s = sm(x), g = sm(x * 1.12); const [pa, qa] = pose_(a, t); p = pa.lerp(p, s); if (b.arco) p.addScaledVector(V3(...b.arco), Math.sin(PI * s)); q = qa.slerp(q, g); r = lerp(a.roll, r, s) + (b.rollV || 0) * Math.sin(PI * s); f = lerp(a.f, f, s); }
    cam.position.copy(p); cam.quaternion.copy(q); const n = (w, h) => Math.sin(t * w * 6.283 + h) * .6 + Math.sin(t * w * 2.3 * 6.283 + h * 2) * .4; const k = o.mao ?? 1; let tr = 0; for (const x of o.tremor || []) if (t > x.t && t < x.t + x.d) tr = Math.max(tr, x.a * (1 - (t - x.t) / x.d));
    cam.rotateY(n(.45, 0) * .011 * k + noise1(t * 22, 7) * tr); cam.rotateX(n(.55, 2) * .008 * k + noise1(t * 24, 8) * tr); cam.rotateZ((r + n(.35, 4) * .5) * PI / 180); return { f, r, wide: t > b.t - b.viagem * .5 ? b.wide : a?.wide }; };
  return [fn, K]; }
function S(t0, t1, set, alvos, act, o = {}) { const [cam, K] = rota(alvos, o); SHOTS.push(Object.assign({ t0, t1, set, cam, alvos: K, act: (lt, u, d, s, T) => act(T, s.fx) }, o)); }
// ---------------- mundo ----------------
export const angF = T => T < 46.9 ? 0 : 0.42 * easeOut(clamp((T - 46.86) / 3.6));
const tip = T => { const a = angF(T + OW); return { y: 30 * Math.sin(a), z: 30 - 30 * Math.cos(a) }; };
const solo = (z, T) => z < 30 && z > -2 ? (30 - Math.max(z, 0)) * Math.tan(angF(T + OW)) : 0;
const _q = new THREE.Quaternion();
const rotN = (o, ax, a) => { o.quaternion.copy(o.userData.q0).premultiply(_q.setFromAxisAngle(ax, a)); };
const X = V3(1, 0, 0), Z = V3(0, 0, 1);
const T_CRAC = 3.34, OW = 70, ZL = 80;
const sinoA = a => { const o = SETS.e.extra.mov.sino; if (!o) return; rotN(o, Z, a); const c = V3(0, 50.2, -121); o.position.copy(o.userData.p0).sub(c).applyAxisAngle(Z, a).add(c); };
export function resetFx(set, T) {
  for (const s of Object.values(SETS)) s.fx.hideAll();
  if (set.name === 'p') { const e = set.extra, m = e.mov, a = angF(T + OW); rotN(m.plv_folha_s, X, a); rotN(m.plv_folha_n, X, -a); rotN(m.plv_cancela_s, Z, -1.35); rotN(m.plv_cancela_n, Z, 1.35);
    const verm = true; for (const p of ['s', 'n']) for (const z of [-1, 1]) for (const k of [0, 2]) { const l = m[`plv_semaforo_luz_${p}_${z}_${k}`]; l && l.traverse(n => { if (n.isMesh) { n.material.emissiveIntensity = (k === 0) === verm ? (verm ? 2 + 2 * (Math.sin(T * 12) > 0) : 2.5) : 0.05; } }); }
    if (e.agua.normalMap) e.agua.normalMap.offset.set(T * 0.015, T * 0.01); e.gig.visible = false; e.potes.forEach(p => p.visible = false); }
  if (set.name === 's') set.extra.potes.forEach((p, i) => { p.userData.tampa.position.copy(p.userData.tampa.userData.p0); p.userData.tampa.rotation.set(0, 0, 0); });
  if (set.name === 'e' && set.extra.mov.sino) sinoA(0);
  for (const k of Object.keys(L)) setSel(L[k], 1); setTrava(L.leo, T > T_CRAC ? T - T_CRAC : 0);
}
const blink = (t, s = 0) => ((t + 1.3 + s * 1.7) % 3.1) < 0.07;
const P = (n, b, ...mo) => pose(L[n], mix({ blink: blink(b.T ?? 0, n.length) }, ...mo, b));
const ex = (T, ...l) => { let e = l[0]; for (let i = 1; i < l.length; i += 2) if (T >= l[i]) e = l[i + 1]; return e; };
const fala = (T, a, b) => T > a && T < b ? ['C', 'D', 'E', 'B', 'D', 'C', 'F', 'D'][Math.floor((T - a) / 0.09) % 8] : undefined;
const W = (n, dx, dy, dz) => { const g = L[n].group.position; return [g.x + dx, g.y + dy, g.z + dz]; };
// faixas da avenida: 8 raias fora do centro
const raia = i => [-9.8, 3.7, -6.7, 9.8, -3.7, 6.7][i % 6] + (hash(i * 2.7) - 0.5) * 0.3, fil = i => (i / 6) | 0;
const mod = (a, n) => ((a % n) + n) % n;
// corredor da multidão com rastro; dir = ±1 em z
function corre(fx, i, x, y, z, dir, T, expr, num = 10, k = 3, L_ = 11) { CROWD.add(i, mix(M.sprint(T + i * 0.37), { x, y, z, ry: dir > 0 ? 0 : PI }), expr, num); if (k) fx.rastro(i, x, y, z, 0, dir, L_, corKid(i).camiseta, k); fx.po(x + (hash(i + T * 3) - .5), y + 0.4, z - dir * (1.5 + 3 * hash(i * 3 + Math.floor(T * 20)))); }
const vento = (fx, T, x, z, r = 3.5, n = 26, cor = '#ffffff', h = 5.5) => { for (let i = 0; i < n; i++) { const a = T * (7 + 5 * hash(i)) + i * 2.4, y = mod(hash(i * 3.1) * h + T * (2 + 3 * hash(i * 7)), h); const rr = r * (0.6 + 0.6 * hash(i * 5)); fx.risco(x + Math.cos(a) * rr, y + 0.2, z + Math.sin(a) * rr, -Math.sin(a), 0.15, Math.cos(a), 1.6, 0.05, i % 3 ? cor : '#ffffff'); } };
const chega = i => 62.02 + 0.5 * hash(i * 4.3);
const nF = 44;
function turmaPonte(T, fx) { for (let i = 0; i < nF; i++) { const fila = fil(i); const x = raia(i), zs = 5.4 + fila * 3.5 + hash(i * 9) * 1.1; const ta = chega(i), dt = ta - T; const z = dt > 0.4 ? zs + 8.4 + 42 * (dt - 0.4) : zs + 8.4 * (Math.max(0, dt) / 0.4) ** 2; if (z > 230) continue; const y = solo(z, T);
  if (dt > 0.3) corre(fx, i, x, y, z, -1, T, T > 60.4 ? 'meme_pavor' : i % 2 ? 'gargalhada' : 'sorriso', 10, 3, 12);
  else { const k = clamp(1 + dt / 0.3); CROWD.add(i, mix(T < ta + 0.5 ? M.freia(T + i) : mix(M.idle(T + i), { aL: [-2.2, -0.3 + .4 * hash(i)], aR: [-2.2, -0.3] }), { x, y, z, ry: PI }), i % 2 ? 'meme_pavor' : 'chocado', 10); if (dt > -0.4) for (let j = 0; j < 3; j++) fx.po(x + hash(j + i) - .5, y + .4 + hash(j) * .6, z - 1 - hash(j * 3 + i) * 1.6); } } }

// ================= TESTE 16:9 — "É só um pote, Léo. Giro! Giro! CRAC! O cadeado explode! Dez! Onze! Doze! FUUUUM!" =================
const N10 = 5.04, N11 = 5.60, N12 = 6.10, TF = 6.55;
const nL = T => T < N10 ? 1 : T < N11 ? 10 : T < N12 ? 11 : 12;
const gira = T => (T > 1.74 && T < 2.2) || (T > 2.6 && T < T_CRAC);
const leoZ = T => ZL - 62 * clamp((T - TF) / 0.85) ** 1.7;
function leo(T, fx) {
  turmaPonte(T + OW, fx); const c = T - T_CRAC; setSel(L.leo, nL(T));
  if (T >= TF) { const z = leoZ(T), y = solo(z, T); P('leo', { T, x: 0, y, z, ry: PI, expr: 'furioso' }, M.sprint(T, 5)); fx.rastro(3, 0, y, z, 0, -1, 10 + 40 * (T - TF), '#ff4a36', 18);
    for (let k = 0; k < 70; k++) { const a = hash(k) * 6.28, e = T - TF, v = 4 + 10 * hash(k * 3); fx.po(Math.cos(a) * v * e, 0.4 + 3 * hash(k * 5) * e, ZL + 1 + Math.abs(Math.sin(a)) * v * e * 1.4); } return; }
  const e = ex(T, 'olhos_fechados', 0.5, 'determinado', 1.74, 'protagonista_bravo', 2.25, 'raiva_contida', 2.6, 'protagonista_bravo', 3.5, 'protagonista_espanto', 4.75, 'protagonista_confiante', N11, 'determinado', N12, 'furioso');
  const forte = gira(T); const abre = sm(c / 0.22);
  let p = T < 1.5 ? mix(M.dial(T, 0.12, 4), { head: [lerp(0.45, 0.08, sm((T - 0.35) / 0.4)), 0, 0] }) : M.forca(T);
  if (!forte && T > 2.2 && T < 2.6) p = mix(M.forca(T), { lean: 0.1 });
  if (c > 0) p = mix(M.idle(T), { aL: [lerp(-0.54, -0.9, abre), lerp(-0.5, 0.75, abre)], aR: [lerp(-0.54, -0.9, abre), lerp(-0.5, 0.75, abre)], lean: lerp(0.2, -0.16, abre), lL: -0.25, lR: 0.3, hip: -0.08, head: [0.32, 0, 0] });
  if (T > 4.75) { const k = sm((T - 4.75) / 0.25); p = mix(p, { aL: [lerp(-0.9, -0.5, k), lerp(0.75, -0.5, k)], aR: [lerp(-0.9, -0.5, k), lerp(0.75, -0.5, k)], lean: lerp(-0.16, 0.08, k) }); }
  if (T > N11 - 0.12) { const k = sm((T - N11 + 0.12) / 0.3), v = 0.025 * Math.sin(T * 44) * (T > N12 ? 1.6 : 1); p = mix(p, { aL: [lerp(-0.5, 0.75, k), lerp(-0.5, 0.35, k)], aR: [lerp(-0.5, -0.95, k), lerp(-0.5, 0.2, k)], lean: lerp(0.08, 0.42, k) + v, lL: -0.75 * k, lR: 0.6 * k, hip: -0.22 * k, head: [-0.32 * k, 0, v] }); }
  P('leo', { T, x: 0, z: ZL, ry: PI, expr: e }, p);
  setSel(L.leo, nL(T), forte ? 0.14 * Math.sin(T * 30) + 0.12 : T > 4.85 && T < N10 ? (T - 4.85) * 14 : 0);
  if (forte) { const I = T > 2.6 ? 34 : 18; for (let k = 0; k < I; k++) { const a = hash(k + Math.floor(T * 30)) * 6.28, r = 0.35 + hash(k * 3 + Math.floor(T * 30)) * 0.8; fx.fagulha(Math.cos(a) * r, 2.15 + Math.sin(a) * r, ZL - 0.95); } vento(fx, T, 0, ZL, 3.4, T > 2.6 ? 22 : 10, '#ffb02e'); }
  if (c > 0 && c < 1.3) for (let k = 0; k < 150; k++) { const a = hash(k) * 6.28, v = 1 + 6 * hash(k * 3); fx.fagulha(Math.cos(a) * v * c, 2.3 + Math.sin(a) * v * c - 3 * c * c, ZL - 0.8 - 3.6 * hash(k * 7) * c); }
  if (T > N10) vento(fx, T, 0, ZL + 0.4, 3.0, 26 + (T - N10) * 60, T > N12 ? '#ff4a36' : T > N11 ? '#ffd23f' : '#39ff88', 7);
  if (T > N11) for (let k = 0; k < 40; k++) fx.po(Math.cos(k + T * 7) * (2.6 + hash(k) * 1.6), 0.4 + hash(k * 3), ZL + 1.2 + Math.abs(Math.sin(k + T * 7)) * (1.5 + hash(k) * 2));
}
S(0, 6.5, 'p', [
  { palavra: 'pote', t: 0.05, pos: [-3.4, 3.4, ZL - 6.6], look: [0.3, 3.7, ZL], f: 46, deriva: 0.22, orb: 0.06 },
  { palavra: 'giro', t: 1.8, viagem: 0.75, pos: [1.1, 2.9, ZL - 3.6], look: [0, 2.35, ZL - 0.5], f: 44, deriva: 0.2 },
  { palavra: 'giro', t: 2.66, viagem: 0.5, pos: [3.1, 2.0, ZL - 4.4], look: [-0.2, 3.7, ZL], f: 48, deriva: 0.25 },
  { palavra: 'CRAC', t: 3.32, viagem: 0.45, pos: [-0.5, 2.7, ZL - 3.1], look: [0.05, 2.25, ZL - 0.6], f: 44, deriva: -0.25 },
  { palavra: 'explode', t: 4.3, viagem: 0.7, arco: [-1.2, 0, 0], pos: [-3.2, 1.7, ZL - 6.4], look: [0.3, 3.3, ZL], f: 52, deriva: 0.12, orb: -0.12 },
  { palavra: 'dez', t: 5.06, viagem: 0.5, pos: [0.4, 2.6, ZL - 3.1], look: [-0.35, 2.15, ZL - 0.6], f: 42, deriva: 0.12 },
  { palavra: 'onze', t: 5.64, viagem: 0.46, pos: [4.6, 1.0, ZL - 5.6], look: [-0.6, 3.4, ZL], f: 54, deriva: 0.14, orb: 0.2 },
  { palavra: 'doze', t: 6.14, viagem: 0.45, pos: [0.9, 1.1, ZL - 5.0], look: [-0.5, 3.4, ZL], f: 56, deriva: 0.3 }], leo,
  { light: 'frente', livre: true, sfx: '', ono: [{ t: 3.32, d: 0.5, txt: 'CRAC!', cor: '#FFD23F', x: 0.24, y: 0.26 }], num: [{ t: N10, d: 0.54, txt: '10', cor: '#39ff88', x: 0.2, y: 0.34 }, { t: N11, d: 0.48, txt: '11', cor: '#FFD23F', x: 0.2, y: 0.34 }, { t: N12, d: 0.4, txt: '12', cor: '#FF4A36', x: 0.2, y: 0.34 }],
    tremor: [{ t: 1.74, d: 0.4, a: 0.025 }, { t: 2.6, d: 0.7, a: 0.04 }, { t: 3.32, d: 0.5, a: 0.08 }, { t: N10, d: 0.3, a: 0.02 }, { t: N11, d: 0.35, a: 0.03 }, { t: N12, d: 0.45, a: 0.05 }], desc: 'A trava quebra: 10, 11, 12' });
S(6.5, 7.4, 'p', [
  { palavra: 'FUUUM', t: 6.5, pos: T => [4.6, 3.0, ZL + 8.5 - 26 * clamp((T - 6.62) / 0.78) ** 1.8], look: T => [0, 4.0, Math.min(ZL - 4, leoZ(T) - 6)], f: 62, deriva: 0.1, wide: true }], leo,
  { light: 'frente', livre: true, sfx: 'whoosh', ono: [{ t: 6.56, d: 0.7, txt: 'FUUUUM!', cor: '#FF4A36', x: 0.5, y: 0.2 }], tremor: [{ t: 6.55, d: 0.6, a: 0.05 }], desc: 'Léo dispara no 12' });
