// Plano de filmagem de "O seletor travado" (84,19 s): planos-sequência com alvos ligados às palavras (words.json). Coordenadas three.js.
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1 } from './core.js';
import { CAST as L, CROWD, pose, M, mix, setSel, setTrava, noColo, corKid, handW } from './cast.js';
import { SETS, POTES } from './sets.js';
export { setupCast } from './cast.js';
export const SHOTS = [];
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
const tip = T => { const a = angF(T); return { y: 30 * Math.sin(a), z: 30 - 30 * Math.cos(a) }; };
const solo = (z, T) => z < 30 && z > -2 ? (30 - Math.max(z, 0)) * Math.tan(angF(T)) : 0;
const _q = new THREE.Quaternion();
const rotN = (o, ax, a) => { o.quaternion.copy(o.userData.q0).premultiply(_q.setFromAxisAngle(ax, a)); };
const X = V3(1, 0, 0), Z = V3(0, 0, 1);
const T_CRAC = 73.84;
const sinoA = a => { const o = SETS.e.extra.mov.sino; if (!o) return; rotN(o, Z, a); const c = V3(0, 50.2, -121); o.position.copy(o.userData.p0).sub(c).applyAxisAngle(Z, a).add(c); };
export function resetFx(set, T, TC = 1e9) {
  for (const s of Object.values(SETS)) s.fx.hideAll();
  if (set.name === 'p') { const e = set.extra, m = e.mov, a = angF(T); rotN(m.plv_folha_s, X, a); rotN(m.plv_folha_n, X, -a); rotN(m.plv_cancela_s, Z, -1.35); rotN(m.plv_cancela_n, Z, 1.35);
    const verm = T > 46.8; for (const p of ['s', 'n']) for (const z of [-1, 1]) for (const k of [0, 2]) { const l = m[`plv_semaforo_luz_${p}_${z}_${k}`]; l && l.traverse(n => { if (n.isMesh) { n.material.emissiveIntensity = (k === 0) === verm ? (verm ? 2 + 2 * (Math.sin(T * 12) > 0) : 2.5) : 0.05; } }); }
    if (e.agua.normalMap) e.agua.normalMap.offset.set(T * 0.015, T * 0.01); e.gig.visible = false; e.potes.forEach(p => p.visible = false); }
  if (set.name === 's') set.extra.potes.forEach((p, i) => { p.userData.tampa.position.copy(p.userData.tampa.userData.p0); p.userData.tampa.rotation.set(0, 0, 0); });
  if (set.name === 'e' && set.extra.mov.sino) sinoA(0);
  for (const k of Object.keys(L)) setSel(L[k], 1); setTrava(L.leo, TC > 1e8 ? 0 : Math.max(0, T - TC));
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
// ================= 1. ABERTURA (0–5,00): todo mundo voa, o Léo parado com o "1" =================
const Z0 = 110;
function aberturaCrowd(T, fx) { for (let i = 0; i < 36; i++) { const z = 40 + mod(fil(i) * 14 + (i % 6) * 5.1 + T * 40, 84); const x0 = raia(i), x = Math.abs(x0) < 5 ? Math.sign(x0) * 5.5 : Math.abs(x0) < 8 ? Math.sign(x0) * 8.2 : x0 * 1.08; if (Math.abs(x) < 9 && T < 0.75 && z > 78 + T * 40) continue; if (Math.abs(x) < 6 && T > 2.3) continue; corre(fx, i, x, 0, z, 1, T, i % 4 === 1 ? 'gargalhada' : 'sorriso', 10, 7, 16); } }
S(0, 5.0, 'p', [
  { palavra: 'neste', t: -0.2, pos: [-0.15, 2.5, 123.4], look: [0, 3.2, Z0], f: 66, deriva: 0.9 },
  { palavra: 'mundo', t: 0.2, viagem: 0.45, pos: [1.0, 2.3, Z0 + 6.6], look: [0.1, 2.75, Z0], f: 64, deriva: 0.1, orb: 0.07 },
  { palavra: 'seletor', t: 1.6, viagem: 0.85, pos: [0.75, 2.75, Z0 + 3.5], look: [0, 2.25, Z0 + 0.5], f: 46, deriva: 0.14 },
  { palavra: 'gira', t: 2.98, viagem: 0.7, pos: [3.3, 3.0, 108.6], look: [4.9, 2.5, 104.4], f: 50, deriva: 0.12 },
  { palavra: 'velocidade', t: 4.35, viagem: 0.8, arco: [-1, 1.6, 0], pos: [2.5, 5.2, 113.5], look: [6, 2.4, 150], f: 64, deriva: 0.2, wide: true }], (T, fx) => {
  aberturaCrowd(T, fx);
  if (T < 0.8) for (const [n, sx, dz] of [['caio', -1, 0], ['beto', 1, -1.2]]) { const z = 104.5 + dz + 34 * T, fa = M.sprint(T + (sx > 0 ? 0.125 : 0.008), 4.2); P(n, { T, x: sx * 4.65, z, expr: sx > 0 ? 'gargalhada' : 'travesso' }, fa, { lean: 0.12, lL: fa.lL * 0.75, lR: fa.lR * 0.75 }); setSel(L[n], 10); fx.rastro(sx + 40, sx * 5.0, 0, z, 0, 1, 26, '#39ff88', 12); }
  P('leo', { T, x: 0, z: Z0, expr: ex(T, 'protagonista_medo', 1.2, 'triste') }, M.idle(T), { aL: [0.02, 0.03], aR: [0.02, 0.03], head: [0.08, 0.1 * Math.sin(T * 2), 0] });
  const n = Math.round(lerp(1, 9, clamp((T - 2.95) / 0.65))); const sai = T > 3.72; const z = sai ? 104 + 31 * Math.max(0, T - 3.72) ** 1.05 : 104;
  P('nina', { T, visible: T > 1.2, x: 5 + 2.2 * sm((T - 3.72) / 0.35), z, expr: ex(T, 'travesso', 3.5, 'gargalhada') }, sai ? M.sprint(T) : M.dial(T, 1.3, 14)); setSel(L.nina, n); if (sai) fx.rastro(99, 8, 0, z, 0, 1, 16, '#ff7ab0', 9); },
  { livre: true, sfx: '', desc: 'Léo parado com o "1"; a turma voa dos dois lados com o "10" aceso' });
// ================= 2. "Todo mundo gira, menos eu..." =================
S(5.0, 8.95, 'p', [
  { palavra: 'todo mundo', t: 5.0, pos: [0.5, 15, 130], look: [0, 2, 106], f: 58, deriva: 0.22, wide: true },
  { palavra: 'eu', t: 6.3, zo: 1.25, viagem: 0.8, pos: [-1.6, 3.4, Z0 + 5.4], look: [0, 3.9, Z0], f: 56, deriva: 0.12, orb: -0.08 },
  { palavra: 'travado', t: 7.15, viagem: 0.55, pos: [-1.35, 3.2, Z0 + 2.7], look: [-0.12, 2.4, Z0 + 0.6], f: 42, deriva: 0.15 },
  { palavra: 'nasci', t: 8.2, viagem: 0.7, pos: [3.4, 1.3, Z0 + 9.5], look: [0, 4.2, Z0], f: 62, deriva: -0.14, wide: true }], (T, fx) => {
  for (let i = 0; i < 48; i++) { const x = raia(i), z0 = 82 + 4.8 * fil(i) + hash(i) * 1.2; const ts = 5.42 + hash(i * 3.3) * 0.35; const dt = Math.max(0, T - ts); const z = z0 + 55 * dt ** 1.6; if (z > 190) continue; if (dt > 0) corre(fx, i, x, 0, z, 1, T, 'sorriso', 10, 4, Math.min(12, dt * 40)); else CROWD.add(i, mix(M.dial(T + i, 1.3, 13), { x, z, ry: 0 }), 'sorriso', T > ts - 0.2 ? 10 : 1); }
  const f = T > 7.6 ? 1.2 : 0.2; P('leo', { T, z: Z0, expr: ex(T, 'confuso', 6.2, 'triste', 7.5, 'protagonista_bravo', 8.45, 'decepcionado') }, T > 6.9 ? M.dial(T, f, 10) : M.idle(T), T > 8.45 ? { aL: [0.05, 0.05], aR: [0.05, 0.05], head: [0.4, 0, 0], lean: 0.15 } : {});
  for (let k = 0; k < 40; k++) if (T > 5.8) fx.po((hash(k) - .5) * 20, 0.5 + (T - 5.8) * hash(k * 3), 95 + hash(k * 7) * 30); }, { sfx: '', desc: 'A turma gira e some; Léo fica sozinho' });
// ================= 3. "Mas uma pessoa sempre espera por mim" =================
S(8.95, 12.35, 'p', [
  { palavra: 'mas', t: 9.0, zo: 1.35, pos: [-3.4, 5.0, 117.5], look: [0.6, 3.0, 100], f: 54, deriva: 0.14 },
  { palavra: 'espera', t: 10.1, viagem: 0.9, pos: [0.2, 2.6, 103.6], look: [1.5, 2.7, 98], f: 52, deriva: 0.12, orb: 0.06 },
  { palavra: 'entendi', t: 11.2, zo: 1.35, viagem: 0.85, pos: [0.2, 3.0, 103.4], look: [-0.9, 4.2, 110], f: 56, deriva: 0.13 }], (T, fx) => {
  P('tobias', { T, x: 1.5, z: 98, ry: 0, expr: ex(T, 'sorriso', 9.9, 'feliz') }, M.idle(T), { aR: [-1.35 + 0.08 * Math.sin(T * 5), 0.1], aL: [0, 0.1], head: [-0.15, 0, 0.08 * Math.sin(T * 3)] });
  const z = 112.5 - 1.6 * Math.max(0, T - 8.95); P('leo', { T, x: -0.9, z: Math.max(z, 110), ry: PI + 0.1, expr: ex(T, 'protagonista_espanto', 10.8, 'confuso', 11.6, 'pensativo') }, T < 10.3 ? M.walk(T, 1.1, 0.4) : M.idle(T), T > 10.9 ? { aR: [-2.75, 0.12], head: [0.05, 0.1, 0.14] } : {});
  for (let i = 0; i < 10; i++) { const s = i % 2 ? 1 : -1; const zz = 150 - mod(i * 17 + T * 48, 130); corre(fx, i + 60, s * (8 + (i % 3)), 0, zz, -1, T, 'sorriso', 10, 5, 14); } }, { light: 'frente', sfx: 'whoosh', desc: 'Tobias espera o Léo com a mão estendida' });
// ================= 4. ESCOLA: o professor ajusta no 3 =================
const NX = 0, NZ = -29;
const filaEscola = (T, fx) => {
  P('nina', { T, x: NX, y: 0.1, z: NZ, ry: PI, expr: ex(T, 'neutro', 13.3, 'entediado', 14.3, 'decepcionado') }, M.idle(T)); setSel(L.nina, T < 13.3 ? Math.round(lerp(1, 3, clamp((T - 12.9) / 0.3))) : 3);
  const k = Math.sin(T * 9); P('prof', { T, x: NX + 3.5, y: 0.1, z: NZ - 1.15, ry: -PI / 2, expr: ex(T, 'concentrado', 14.0, 'mal_humorado') }, { lean: 0.22, aR: [-0.95 + 0.05 * k, -0.1], aL: [-0.2, 0.15], lL: -0.15, lR: 0.1, head: [0.25, 0.2, 0] }); setSel(L.prof, 3);
  for (let i = 0; i < 14; i++) { const z = NZ + 3.6 + i * 2.7; CROWD.add(i, mix(M.idle(T + i), { x: 0.5 * Math.sin(i * 2.1), y: z < -24.6 ? 0.1 : z < -12 ? 0.6 : 0, z, ry: PI }), i % 3 ? 'sorriso' : 'chocado', 1); }
  for (let i = 0; i < 8; i++) { const z = NZ - 6 - mod(i * 5.3 + T * 4, 46); CROWD.add(20 + i, mix(M.walk(T + i, 1.6), { x: -3.6 - (i % 2) * 1.6 + (z > NZ - 13 ? 0 : 0), y: 0.1, z, ry: PI }), 'sorriso', 3); } };
S(12.35, 13.0, 'e', [
  { palavra: 'escola', t: 12.4, pos: [4.5, 6.5, 0], look: [0, 13, -60], f: 64, deriva: 0.3, wide: true }], (T, fx) => filaEscola(T, fx), { sfx: 'whoosh', desc: 'A escola e a fila no portão' });
S(13.0, 15.15, 'e', [
  { palavra: 'três', t: 13.15, pos: [-1.0, 2.9, NZ - 3.6], look: [0, 2.1, NZ - 0.4], f: 48, deriva: 0.16 },
  { palavra: 'ajustam', t: 14.08, zo: 1.3, viagem: 0.5, pos: [-1.6, 3.6, NZ - 4.8], look: [1.9, 4.6, NZ], f: 52, deriva: 0.1 },
  { palavra: 'entrada', t: 14.78, viagem: 0.55, pos: [-5.5, 8.5, NZ - 11], look: [0.3, 2, NZ + 8], f: 60, deriva: -0.12, wide: true }], filaEscola, { sfx: '', desc: 'Portão da escola: professor trava todos no 3' });
// ================= 5. "no último dia de aula, o 10 é liberado" =================
S(15.15, 17.65, 'e', [
  { palavra: 'último', t: 15.2, pos: [-4.5, 1.7, -64], look: [0, 9.5, -95], f: 64, deriva: 0.25, wide: true },
  { palavra: 'dez', t: 16.32, viagem: 0.75, pos: [0.7, 2.7, -74.6], look: [0, 2.25, -77.4], f: 46, deriva: 0.14 },
  { palavra: 'liberado', t: 17.05, viagem: 0.65, pos: [4.5, 8.5, -60], look: [0, 6.5, -90], f: 64, deriva: -0.12, wide: true }], (T, fx) => {
  for (let i = 0; i < 46; i++) { const x = (i % 11 - 5) * 2.9 + (hash(i) - .5), z = -82 - 2.2 * ((i / 11) | 0) - hash(i * 3); if (Math.abs(x) < 2 && z > -84) continue; CROWD.add(i, mix(M.cheer(T * 0.9 + hash(i) * 4), { x, y: 0.1, z: Math.max(z, -90.5), ry: 0.2 * (hash(i * 9) - .5) }), i % 3 ? 'gargalhada' : 'feliz', T > 16.1 ? 10 : 3); }
  P('nina', { T, x: 0, y: 0.1, z: -78, expr: ex(T, 'surpreso_feliz', 16.2, 'gargalhada') }, T < 16.75 ? M.dial(T, 1, 13) : M.cheer(T)); setSel(L.nina, T < 16.0 ? 3 : Math.round(lerp(3, 10, clamp((T - 16) / 0.3)))); }, { sfx: '', desc: 'Último dia: todos pulam com o 10 liberado' });
// ================= 6. "Meu nome é Léo..." =================
const LX = 2.2, LZ = -50;
const fundoPatio = (T, fx) => { for (let i = 0; i < 9; i++) { const s = i % 2 ? 1 : -1; const x = -46 + mod(i * 13 + T * 22, 92); CROWD.add(30 + i, mix(M.sprint(T + i), { x: s * x, y: 0.1, z: -63.4 - (i % 3) * 1.5, ry: s * PI / 2 }), 'sorriso', 3); fx.rastro(i, s * x, 0.1, -63.4 - (i % 3) * 1.5, s, 0, 8, corKid(30 + i).camiseta, 4); } };
S(17.65, 21.9, 'e', [
  { palavra: 'nome', t: 17.75, pos: [0.4, 1.5, LZ + 6.8], look: [LX, 3.7, LZ], f: 58, deriva: 0.17, orb: 0.1 },
  { palavra: 'seletor', t: 19.15, viagem: 0.8, pos: [LX + 0.6, 3.0, LZ + 2.9], look: [LX, 2.2, LZ + 0.6], f: 46, deriva: 0.1 },
  { palavra: 'vezes', t: 20.15, zo: 1.4, viagem: 0.75, pos: [LX + 5.6, 4.6, LZ + 4.2], look: [LX, 3.6, LZ], f: 55, deriva: 0.1, orb: 0.22 },
  { palavra: 'um', t: 21.3, viagem: 0.7, pos: [LX - 0.5, 2.5, LZ + 2.5], look: [LX - 0.05, 2.2, LZ + 0.6], f: 42, deriva: 0.16 }], (T, fx) => { fundoPatio(T, fx);
  P('leo', { T, x: LX, y: 0.1, z: LZ, expr: ex(T, 'protagonista_confiante', 18.9, 'protagonista_bravo', 20.0, 'dor', 20.65, 'exausto') }, T < 18.7 ? mix(M.idle(T), { aR: [-2.6, 0.45 + 0.2 * Math.sin(T * 10)], aL: [0.1, 0.1], head: [-0.05, 0, 0.05] }) : T < 20.6 ? M.dial(T, 1.6, 17) : M.dial(T, 0.3, 5)); setSel(L.leo, 1, T > 18.9 && T < 20.6 ? 0.1 * Math.sin(T * 17) : 0); }, { sfx: '', desc: 'Léo se apresenta e gira o seletor travado' });
// ================= 7. "minhas mãos ficaram fortes. Fortes demais" =================
S(21.9, 25.05, 'e', [
  { palavra: 'girar', t: 22.0, zo: 1.45, pos: [LX - 3.2, 2.6, LZ + 4.6], look: [LX, 3.2, LZ + 0.5], f: 52, deriva: 0.16 },
  { palavra: 'mãos', t: 22.8, zo: 1.6, viagem: 0.6, pos: [LX + 0.5, 4.0, LZ + 4.2], look: [LX, 4.0, LZ + 0.8], f: 50, deriva: 0.1 },
  { palavra: 'fortes', t: 23.85, viagem: 0.8, pos: [LX + 7.6, 3.9, LZ + 2.2], look: [LX, 3.5, LZ + 1.9], f: 52, deriva: 0.13 },
  { palavra: 'demais', t: 24.4, zo: 1.5, viagem: 0.5, pos: [LX + 3.2, 5.0, LZ - 0.4], look: [LX + 0.1, 4.5, LZ + 4.1], f: 55, deriva: 0.2 }], (T, fx) => { fundoPatio(T, fx); const ap = T > 23.45; const k = clamp((T - 23.45) / 0.25);
  P('leo', { T, x: LX, y: 0.1, z: LZ, expr: ex(T, 'cansado', 22.6, 'protagonista_espanto', 23.4, 'protagonista_confiante') }, ap ? { aR: [-1.42 * k + 0.05 * Math.sin(T * 20), 0.0], aL: [0, 0.1], lean: 0.06 } : T > 22.35 ? { aL: [-1.75 + 0.06 * Math.sin(T * 8), -0.28], aR: [-1.75 - 0.06 * Math.sin(T * 8), -0.28], head: [0.2, 0.12 * Math.sin(T * 5), 0] } : M.dial(T, 1, 12));
  const dor = T > 23.95; const s = Math.sin(T * 40); P('rafa', { T, x: lerp(LX - 12, LX, easeOut(clamp((T - 23.2) / 0.4))), y: 0.1, z: LZ + 3.2, ry: PI, visible: T > 23.15, expr: dor ? 'meme_grito' : 'sorriso_malandro' }, dor ? { aR: [-1.42 + 0.04 * s, 0], aL: [-2.6, 0.8 + 0.15 * s], lean: -0.1, lL: -0.7 * Math.abs(Math.sin(T * 12)), head: [-0.2, 0.1 * s, 0.05 * s], hip: 0.12 * Math.abs(Math.sin(T * 12)) } : { aR: [-1.42, 0], aL: [0, 0.1] }); setSel(L.rafa, 3); }, { sfx: '', desc: 'Aperto de mão forte demais no Rafa' });
// ================= 8. POTES =================
const TP = [27.72, 28.08, 29.02, 28.28, 28.46, 28.62, 28.8];
S(25.05, 29.2, 's', [
  { palavra: 'Léo', t: 25.15, pos: [3.8, 5.6, 8], look: [-3.0, 3.9, -5], f: 62, deriva: 0.14 },
  { palavra: 'potes', t: 25.95, viagem: 0.65, pos: [4.6, 3.9, 1.2], look: [-0.6, 3.2, -3.4], f: 52, deriva: 0.12 },
  { palavra: 'todos', t: 27.2, viagem: 0.75, pos: [0.4, 4.4, 4.6], look: [-0.6, 4.4, -7], f: 56, deriva: 0.14 },
  { palavra: 'picles', t: 27.85, viagem: 0.5, pos: T => [lerp(-4.2, 0.2, sm((T - 27.8) / 1.0)), 3.9, 2.7], look: T => [lerp(-3.9, -0.6, sm((T - 27.8) / 1.0)), 3.5, -3.4], f: 50, deriva: 0.02 },
  { palavra: 'prego', t: 29.0, viagem: 0.42, pos: [1.9, 5.0, 6.2], look: [-0.4, 4.6, -5], f: 60, deriva: 0.2 }], (T, fx) => { const p = SETS.s.extra.potes; const alvoX = T < 27.6 ? -0.6 : lerp(-3.9, 0.2, sm((T - 27.7) / 1.3));
  TP.forEach((tp, i) => { const dt = T - tp; const c = p[i].userData.tampa; if (dt > 0) { c.position.y = c.userData.p0.y + 7.5 * dt - 5.5 * dt * dt; c.position.x += (hash(i) - .5) * 2.4 * dt; c.rotation.set(dt * 9, dt * 22, dt * 5); if (c.position.y < -1.6) c.position.y = -9; for (let k = 0; k < 8; k++) if (dt < 0.35) fx.fagulha(p[i].position.x + (hash(k + i) - .5) * 3 * dt, 3.9 + dt * 3 * hash(k * 3), p[i].position.z + (hash(k * 7) - .5) * 3 * dt); } else if (dt > -0.22) c.rotation.y = (dt + 0.22) * 16; });
  const g = Math.sin(T * 26); P('leo', { T, x: alvoX, z: -7.35, expr: ex(T, 'protagonista_espanto', 26.2, 'protagonista_confiante', 27.6, 'determinado', 28.95, 'protagonista_gargalhada') }, T > 27.5 && T < 29.05 ? { lean: 0.22, aL: [-1.28 + 0.12 * g, -0.22], aR: [-1.28 - 0.12 * g, -0.22], head: [0.2, 0.1 * g, 0] } : T >= 29.05 ? { aL: [-2.7, 0.5], aR: [-2.7, 0.5], head: [-0.15, 0, 0] } : mix(M.idle(T), { head: [0.1, -0.3, 0] }));
  P('mae', { T, x: -7.7, z: -3.4, ry: 1.25, expr: ex(T, 'sorriso', 26.4, 'feliz', 28.2, 'surpreso_feliz'), viseme: fala(T, 25.14, 26.2) }, M.idle(T), { aR: [-1.35 + 0.1 * Math.sin(T * 6), 0.0], aL: [-0.3, 0.2] }); }, { sfx: 'whoosh', desc: 'Léo abre todos os potes da mãe' });
// ================= 9. SAÍDA: risco de vento =================
function saidaKid(i, T) { const v = 46, s0 = (T - 29.2) * v - i * 4.2 + 24; const lx = (i % 5 - 2) * 1.7, lz = -11 + (i % 4) * 2.3, z0 = -60; const d1 = lz - z0; if (s0 < 0) return null; if (s0 < d1) return { x: lx, z: z0 + s0, dx: 0, dz: 1, ry: 0 }; const x = lx + s0 - d1; return x > 190 ? null : { x, z: lz, dx: 1, dz: 0, ry: PI / 2 }; }
const ySide = z => z < -24.6 ? 0.1 : z < -12 ? 0.6 : 0;
S(29.2, 32.7, 'e', [
  { palavra: 'saída', t: 29.3, pos: [-10, 5.5, 6], look: [0, 6, -28], f: 64, deriva: 0.2, wide: true },
  { palavra: 'risco', t: 30.7, viagem: 0.8, pos: [2, 4.0, 1.0], look: [40, 3.0, -8], f: 66, deriva: 0.22, wide: true },
  { palavra: 'tartaruga', t: 31.75, viagem: 0.75, pos: [24.6, 4.3, -9.6], look: [17.2, 3.5, -16.8], f: 58, deriva: 0.12 }], (T, fx) => {
  for (let i = 0; i < 40; i++) { const k = saidaKid(i, T); if (!k) continue; if (T > 31.1 && k.x > -6) continue; const y = ySide(k.z); CROWD.add(i, mix(M.sprint(T + i * .3), { x: k.x, y, z: k.z, ry: k.ry }), i % 3 ? 'gargalhada' : 'sorriso', 10); fx.rastro(i, k.x, y, k.z, k.dx, k.dz, 17, corKid(i).camiseta, 6); fx.po(k.x - k.dx * 2, y + .5, k.z - k.dz * 2); }
  P('leo', { T, x: 18, y: 0.6, z: -18.2, ry: PI / 2 - 0.25, expr: ex(T, 'protagonista_medo', 31.5, 'triste', 32.2, 'decepcionado') }, M.idle(T), T > 32.25 ? { aL: [-0.8, 0.7], aR: [-0.8, 0.7], lean: -0.12 } : {});
  const vai = Math.max(0, T - 32.2); const x = T < 31.15 ? -40 + 0 : lerp(-20, 15.4, easeOut(clamp((T - 31.15) / 0.35))) + 70 * vai ** 1.4; P('rafa', { T, x, y: 0.6, z: -14.2, ry: vai > 0 || T < 31.5 ? PI / 2 : PI / 2 + 0.2, expr: 'gargalhada' }, vai > 0 || T < 31.5 ? M.sprint(T) : M.laughPoint ? M.laugh(T) : M.laugh(T), vai > 0 || T < 31.5 ? {} : { aR: [-1.5, 0.05] }); setSel(L.rafa, 10); if (vai > 0 || T < 31.6) fx.rastro(77, x, 0.6, -14.2, 1, 0, 16, '#b060ff', 10); }, { sfx: 'whoosh', desc: 'A turma sai como um risco de vento; Rafa zoa o Léo' });
// ================= 10–11. Só o Tobias fica =================
const wx = T => 16 + 2.3 * (Math.min(T, 38.3) - 32.7);
const par = (T, eL, eT, hL = [0, 0, 0], hT = [0, 0, 0]) => { const anda = T < 38.3, w = anda ? M.walk(T, 1.25, 0.42) : M.idle(T), w2 = anda ? M.walk(T + 0.2, 1.5, 0.45) : M.idle(T + 1); const b = 0.05 * Math.sin(T * 5);
  P('leo', { T, x: wx(T), y: 0.6, z: -18.6, ry: PI / 2, expr: eL }, w, { aR: [-0.06 + b, 0.17], head: hL }); P('tobias', { T, x: wx(T) - 0.02, y: 0.6, z: -15.4, ry: PI / 2, expr: eT }, w2, { aL: [-0.06 + b * 1.3, 0.17], head: hT }); };
const R = (dx, y, z) => T => [wx(T) + dx, y, z];
S(32.7, 40.4, 'e', [
  { palavra: 'só', t: 32.75, pos: R(8.5, 4.6, -8), look: R(0, 3.4, -17), f: 56, deriva: 0.14 },
  { palavra: 'irmãozinho', t: 33.75, viagem: 0.7, pos: R(4.8, 2.9, -11.6), look: R(0, 3.1, -15.6), f: 54, deriva: 0.12, orb: -0.05 },
  { palavra: 'um', t: 34.95, viagem: 0.65, pos: R(8.4, 2.9, -16.0), look: R(0, 2.5, -16.9), f: 50, deriva: 0.1 },
  { palavra: 'lado', t: 35.9, viagem: 0.75, pos: R(-8.5, 4.6, -13.5), look: R(2, 3.2, -17.2), f: 56, deriva: 0.1, arco: [0, 2.2, 7] },
  { palavra: 'queria', t: 36.85, zo: 1.35, viagem: 0.85, pos: R(3.9, 3.2, -13.6), look: R(0, 4.4, -18.4), f: 56, deriva: 0.12, arco: [0, 1.5, 7] },
  { palavra: 'Tobias', t: 37.6, zo: 1.45, viagem: 0.5, pos: R(3.8, 4.2, -17.8), look: R(0, 3.6, -15.5), f: 52, deriva: 0.14 },
  { palavra: 'sorri', t: 38.75, zo: 1.4, viagem: 0.6, pos: R(4.4, 3.5, -16.9), look: R(0, 3.5, -15.6), f: 50, deriva: 0.14, orb: 0.06 },
  { palavra: 'mão', t: 39.75, viagem: 0.8, pos: R(5.2, 3.0, -16.0), look: R(0, 2.2, -16.8), f: 42, deriva: 0.16 }], (T, fx) => {
  par(T, ex(T, 'triste', 33.6, 'aliviado', 34.6, 'sorriso', 36.4, 'pensativo', 38.3, 'aliviado'), ex(T, 'feliz', 34.4, 'sorriso', 37.3, 'surpreso_feliz', 38.3, 'sorriso', 38.65, 'feliz'), T > 36.3 ? [0.28, -0.75, 0] : [0.05, -0.3 * (T < 34.6), 0], T > 38.9 ? [-0.2, 0.3, 0.06] : T > 36.9 ? [-0.3, 0.7, 0] : [-0.1, 0.25 * (T < 34.6), 0]);
  for (let i = 0; i < 5; i++) { const x = -60 + mod(i * 31 + T * 44, 170); CROWD.add(50 + i, mix(M.sprint(T + i), { x, y: 0, z: -4 + i * 2.2, ry: PI / 2 }), 'sorriso', 10); fx.rastro(i, x, 0, -4 + i * 2.2, 1, 0, 14, corKid(50 + i).camiseta, 5); } }, { sfx: '', desc: 'Léo e Tobias andam de mãos dadas, os dois no 1' });
// ================= 12. O sinal =================
S(40.4, 41.8, 'e', [
  { palavra: 'último dia', t: 40.45, pos: [12, 22, -50], look: [0, 40, -118], f: 58, deriva: 0.3, wide: true },
  { palavra: 'sinal', t: 41.3, viagem: 0.6, pos: [1.5, 48.5, -108], look: [0, 48.2, -121], f: 44, deriva: 0.3, wide: true }], (T) => { sinoA(0.45 * Math.sin((T - 40.9) * 9) * clamp((T - 40.7) * 4)); for (let i = 0; i < 30; i++) CROWD.add(i, mix(M.cheer(T + hash(i) * 3), { x: (i % 10 - 5) * 3, y: 0.1, z: -84 - 2.4 * ((i / 10) | 0) }), 'gargalhada', 10); }, { sfx: 'whoosh', desc: 'O sino da escola toca' });
// ================= 13–14. VUM: plano-sequência na avenida até a ponte =================
const TV = 43.45;
function bando(T, fx) { const longe = T > 45.62 && T < 48.45; const pav = T > 48.4;
  for (let i = 0; i < 84; i++) { const x = raia(i), z0 = 66 + 8.7 * fil(i) + hash(i * 3) * 3; const dt = Math.max(0, T - TV - 0.25 * hash(i * 5)); let z = z0 - 42 * Math.max(0, dt - 0.15 * (1 - Math.exp(-dt * 6))); if (dt > 0) z = 32 + mod(z - 32, 122); if (longe) { if (z < 78) continue; }
    if (T < TV) CROWD.add(i, mix(T > 42.2 ? M.dial(T + i, 1.3, 14) : M.idle(T + i), { x, z, ry: PI }), 'sorriso', T > 42.75 ? 10 : 1);
    else corre(fx, i, x, 0, z, -1, T, pav ? (i % 2 ? 'meme_pavor' : 'chocado') : i % 2 ? 'gargalhada' : 'sorriso', 10, 3, 12); } }
S(41.8, 46.84, 'p', [
  { palavra: 'cidade', t: 41.85, pos: [1, 19, 46], look: [0, 1, 84], f: 62, deriva: 0.22, wide: true },
  { palavra: 'dez', t: 42.82, viagem: 0.7, pos: [0.9, 2.8, 64.4], look: [0.1, 2.35, 67.6], f: 48, deriva: 0.12 },
  { palavra: 'VUM', t: 43.6, viagem: 0.5, pos: [-0.8, 1.5, 53], look: [0.2, 3.9, 80], f: 66, deriva: 0.12, wide: true },
  { palavra: 'avenida', t: 45.1, viagem: 0.9, pos: [-1.5, 4.2, 96], look: [7, 2.6, 74], f: 62, deriva: 0.1, wide: true },
  { palavra: 'ponte', t: 46.1, viagem: 0.75, pos: [0, 13, 68], look: [0, 6, 0], f: 62, deriva: 0.24, wide: true }], (T, fx) => { bando(T, fx);
  if (T < 44.6) { const dt = Math.max(0, T - TV - 0.05); const z = 68 - 44 * dt ** 1.3; P('rafa', { T, x: 0, z, ry: PI, expr: ex(T, 'travesso', 42.8, 'gargalhada') }, dt > 0 ? M.sprint(T) : M.dial(T, 1.3, 14)); setSel(L.rafa, Math.round(lerp(3, 10, clamp((T - 42.45) / 0.35)))); if (dt > 0) fx.rastro(77, 0, 0, z, 0, -1, 14, '#b060ff', 9); } }, { light: 'frente', sfx: 'whoosh', livre: true, ono: [{ t: 43.46, d: 0.55, txt: 'VUM!', cor: '#39FF88', y: 0.3 }], tremor: [{ t: 43.45, d: 0.6, a: 0.05 }], desc: 'VUM: mil crianças disparam pela avenida; a ponte levadiça sobe' });
S(46.84, 48.66, 'p', [
  { palavra: 'ponte', t: 46.9, pos: [-72, 0, 4], look: [0, 7, 0], f: 62, deriva: 0.2, wide: true },
  { palavra: 'subindo', t: 48.0, viagem: 0.65, pos: [-40, 10, 5], look: [0, 8.5, -1], f: 70, deriva: 0.14, wide: true, arco: [0, 2, 0] }], (T, fx) => { for (let i = 0; i < 70; i++) fx.agua(-13 + 26 * hash(i) , lerp(8, -7, mod(hash(i * 3) + T * 1.1, 1)), (i % 2 ? 1 : -1) * (1.5 + hash(i * 7))); }, { light: 'lateral', sfx: 'whoosh', tremor: [{ t: 46.9, d: 1.7, a: 0.012 }], desc: 'A ponte levadiça sobe' });
S(48.66, 50.35, 'p', [
  { palavra: 'dez', t: 48.75, pos: [0.8, 3.4, 37], look: [0, 3.6, 62], f: 56, deriva: 0.16, wide: true },
  { palavra: 'parar', t: 49.85, viagem: 0.6, pos: [-1.0, 0.8, 38.5], look: [1.4, 3.8, 60], f: 70, deriva: 0.14, wide: true }], (T, fx) => bando(T, fx), { light: 'frente', sfx: '', desc: 'No 10, ninguém consegue parar' });
// ================= 15–16. Tobias solta a mão =================
const ZL = 80, XL = -1.6, XT = 1.65;
const passantes = (T, fx, n = 12) => { for (let i = 0; i < n; i++) { const z = 34 + mod(i * 10 - 46 * T, 120); const s = i % 2 ? 1 : -1; corre(fx, i, s * (5.6 + (i % 3) * 2.2), 0, z, -1, T, 'meme_pavor', 10, 4, 14); } };
const nTob = T => T < 52.5 ? 1 : T < 53.36 ? Math.round(lerp(1, 9, clamp((T - 52.5) / 0.6))) : 10;
S(50.35, 54.9, 'p', [
  { palavra: 'Tobias', t: 50.6, zo: 1.12, pos: [0.6, 3.6, ZL - 8.2], look: [0, 3.4, ZL], f: 54, deriva: 0.14 },
  { palavra: 'mão', t: 51.4, viagem: 0.6, pos: [0.7, 3.2, ZL - 6.2], look: [0.2, 1.9, ZL], f: 42, deriva: 0.1 },
  { palavra: 'seletor', t: 52.6, viagem: 0.75, pos: [XT + 0.5, 2.1, ZL - 2.7], look: [XT, 1.7, ZL - 0.5], f: 44, deriva: 0.13 },
  { palavra: 'dez', t: 54.1, zo: 1.45, viagem: 0.65, pos: [XT - 1.0, 2.5, ZL - 3.9], look: [XT - 0.1, 3.1, ZL], f: 52, deriva: 0.16 }], (T, fx) => { passantes(T, fx); const solta = sm((T - 50.95) / 0.45);
  P('leo', { T, x: XL, z: ZL, ry: PI, expr: ex(T, 'protagonista_medo', 51.3, 'protagonista_espanto', 53.4, 'chocado') }, M.idle(T), { aR: [lerp(0, -0.7, solta), 0.17], head: [0.12, -0.5, 0] });
  P('tobias', { T, x: XT, z: ZL, ry: PI, expr: ex(T, 'sorriso', 50.9, 'determinado') }, T > 52.2 ? mix(M.dial(T, T < 53.4 ? 1.2 : 0, 15), T > 53.6 ? { head: [-0.05, 0, 0] } : {}) : M.idle(T), T < 52.2 ? { aL: [0, lerp(0.17, 0.05, solta)], head: [0, lerp(0.3, 0, solta), 0] } : {}); setSel(L.tobias, nTob(T)); if (T > 53.36) vento(fx, T, XT, ZL, 2.0, 22, '#39ff88', 4.4); }, { light: 'frente', sfx: '', desc: 'Tobias solta a mão e gira o seletor até o 10' });
S(54.9, 56.2, 'p', [
  { palavra: 'nunca', t: 55.0, pos: [XT + 2.4, 0.9, ZL - 5.4], look: [XT - 0.5, 3.2, ZL], f: 58, deriva: 0.16, orb: -0.1 }], (T, fx) => { passantes(T, fx, 8);
  P('tobias', { T, x: XT, z: ZL, ry: PI, expr: 'protagonista_confiante' }, { aL: [0.35, 0.28], aR: [0.35, 0.28], lean: 0.1, lL: -0.25, lR: 0.3, hip: -0.06, head: [-0.08, 0, 0] }); setSel(L.tobias, 10); vento(fx, T, XT, ZL, 2.3, 34, '#39ff88', 4.6);
  P('leo', { T, x: XL - 0.5, z: ZL + 0.6, ry: PI, expr: 'protagonista_espanto' }, M.idle(T), { aR: [-0.5, 0.5], aL: [-0.5, 0.5], lean: -0.1, head: [0.1, -0.45, 0] }); }, { light: 'frente', sfx: '', desc: 'Revelação: ele nunca foi lento' });
// ================= 17. Lembrança =================
const mx = T => 33 + 2.2 * (T - 56.2);
const tobM = T => { const c = 26.5; if (T < 56.75) return lerp(-5, c, easeOut(clamp((T - 56.2) / 0.45))); if (T < 57.5) return c; return lerp(c, mx(T), sm((T - 57.5) / 0.55)); };
S(56.2, 58.75, 'e', [
  { palavra: 'todo dia', t: 56.3, pos: [34.2, 4.0, -12.0], look: [25, 2.8, -15.9], f: 60, deriva: 0.14 },
  { palavra: 'um', t: 57.3, viagem: 0.6, pos: [30.2, 2.2, -14.0], look: [27, 1.95, -15.4], f: 46, deriva: 0.14 },
  { palavra: 'comigo', t: 58.15, viagem: 0.7, pos: T => [mx(T) + 7.4, 4.0, -12.0], look: T => [mx(T) - 0.3, 3.4, -17], f: 54, deriva: 0.14, orb: 0.05 }], (T, fx) => { const x = tobM(T); const corr = T < 56.75; const anda = T > 57.5;
  P('leo', { T, x: mx(T), y: 0.6, z: -18.6, ry: PI / 2, expr: 'aliviado' }, M.walk(T, 1.25, 0.42), { aR: anda ? [-0.06, 0.17] : [0.1, 0.1], head: [0.05, anda ? -0.4 : 0, 0] });
  P('tobias', { T, x, y: 0.6, z: -15.4, ry: corr || anda ? PI / 2 : PI / 2 - 0.1, expr: ex(T, 'determinado', 56.9, 'piscadinha', 57.6, 'feliz') }, corr ? M.sprint(T) : anda ? M.walk(T, 1.9, 0.5) : M.dial(T, 1.2, 14), T > 58 ? { aL: [-0.06, 0.17], head: [-0.2, 0.4, 0] } : {}); setSel(L.tobias, T < 56.95 ? 10 : Math.round(lerp(10, 1, clamp((T - 56.95) / 0.4)))); if (T < 56.95) fx.rastro(5, x, 0.6, -15.4, 1, 0, 18, '#39ff88', 12, 0.8); for (let k = 0; k < 14; k++) if (T > 56.6 && T < 57.6) fx.po(x - hash(k) * 4, 0.8 + (T - 56.6) * hash(k * 3), -15.4 + hash(k * 5) * 2 - 1); }, { light: 'memoria', memory: true, grade: 'quente', sfx: 'whoosh', desc: 'Lembrança: Tobias corre no 10 e volta para o 1 para andar com o Léo' });
// ================= 18. Tobias passa na frente =================
const zTob = T => T < 60.5 ? 165 - 87.4 * (T - 58.75) : lerp(12, 8, sm((T - 60.5) / 0.35));
const chega = i => 62.02 + 0.5 * hash(i * 4.3);
const nF = 44;
function turmaPonte(T, fx) { for (let i = 0; i < nF; i++) { const fila = fil(i); const x = raia(i), zs = 5.4 + fila * 3.5 + hash(i * 9) * 1.1; const ta = chega(i), dt = ta - T; const z = dt > 0.4 ? zs + 8.4 + 42 * (dt - 0.4) : zs + 8.4 * (Math.max(0, dt) / 0.4) ** 2; if (z > 230) continue; const y = solo(z, T);
  if (dt > 0.3) corre(fx, i, x, y, z, -1, T, T > 60.4 ? 'meme_pavor' : i % 2 ? 'gargalhada' : 'sorriso', 10, 3, 12);
  else { const k = clamp(1 + dt / 0.3); CROWD.add(i, mix(T < ta + 0.5 ? M.freia(T + i) : mix(M.idle(T + i), { aL: [-2.2, -0.3 + .4 * hash(i)], aR: [-2.2, -0.3] }), { x, y, z, ry: PI }), i % 2 ? 'meme_pavor' : 'chocado', 10); if (dt > -0.4) for (let j = 0; j < 3; j++) fx.po(x + hash(j + i) - .5, y + .4 + hash(j) * .6, z - 1 - hash(j * 3 + i) * 1.6); } } }
const TT = (dx, dy, dz) => T => { const z = zTob(T); return [dx, dy + solo(z, T), z + dz]; };
const sprintTob = (T, fx) => { turmaPonte(T, fx); const z = zTob(T), y = solo(z, T); const par = T > 60.48;
  P('tobias', { T, x: 0, y, z, ry: par ? lerp(PI, 0, sm((T - 60.46) / 0.2)) : PI, expr: ex(T, 'determinado', 59.9, 'gritando'), viseme: undefined }, par ? M.para(T) : M.sprint(T, 4.8)); setSel(L.tobias, 10); if (T < 61) fx.rastro(5, 0, y, z, 0, -1, T > 60.45 ? 6 : 24, '#39ff88', 14, 0.8); };
S(58.75, 60.45, 'p', [
  { palavra: 'passa', t: 58.95, pos: TT(0.5, 6.9, -9.5), look: TT(0, 2.6, 1.5), f: 62, deriva: 0.05, wide: true },
  { palavra: 'todo mundo', t: 59.85, viagem: 0.65, pos: TT(-3.6, 3.2, -6.0), look: TT(0, 2.6, 1.5), f: 60, deriva: 0.1, orb: 0.1, wide: true }], sprintTob, { light: 'frente', sfx: 'whoosh', desc: 'Tobias ultrapassa todos' });
S(60.45, 61.85, 'p', [
  { palavra: 'para', t: 60.5, pos: [3.6, 12.9, 18.5], look: [0, 11.6, 8], f: 58, deriva: 0.14 },
  { palavra: 'ponte', t: 61.4, viagem: 0.45, pos: [5.6, 17.5, 23], look: [-0.5, 7.5, 0], f: 62, deriva: 0.1, wide: true }], sprintTob, { light: 'frente', sfx: '', desc: 'Para! A ponte!' });
// ================= 19. A turma freia; o Tobias não =================
const zEsc = T => lerp(8, tip(T).z + 0.3, sm((T - 63.3) / 1.75));
const T_CAI = 65.15;
const yCai = T => tip(T_CAI).y - 5.2 * (T - T_CAI) ** 1.55;
S(61.85, 64.45, 'p', [
  { palavra: 'freia', t: 62.0, pos: [4.2, 15.6, -4.6], look: [-0.2, 12.0, 14], f: 62, deriva: 0.15, wide: true },
  { palavra: 'beirada', t: 62.75, viagem: 0.6, pos: [7.5, 15.0, -0.5], look: [1.5, 10.6, 6.5], f: 64, deriva: 0.14, wide: true },
  { palavra: 'Tobias', t: 63.75, zo: 1.2, viagem: 0.75, pos: [1.0, 17.0, 14.2], look: [0, 13.0, 5.0], f: 54, deriva: 0.14 }], (T, fx) => { turmaPonte(T, fx); const z = T < 63.3 ? 8 : zEsc(T), y = solo(z, T); const d = T > 63.4; P('tobias', { T, x: 0, y, z, ry: 0, expr: ex(T, 'gritando', 63.45, 'horrorizado') }, d ? mix(M.freia(T), { lean: -0.2, lL: -0.5 + 0.35 * Math.sin(T * 17), lR: -0.2 - 0.35 * Math.sin(T * 17) }) : M.para(T)); setSel(L.tobias, 10); if (d) for (let k = 0; k < 8; k++) fx.po(hash(k) * 2 - 1, y + .4, z + 1 + hash(k * 3) * 2); }, { light: 'frente', sfx: '', desc: 'A turma freia na beirada; Tobias continua escorregando' });
const quedaTob = (T, fx) => { turmaPonte(T, fx); const c = T > T_CAI; const z = c ? lerp(tip(T).z + 0.1, 1.5, clamp((T - T_CAI) / 0.5)) : zEsc(T), y = c ? yCai(T) : solo(z, T); const k = clamp((T - T_CAI) / 0.9); const b = sm((T - 64.6) / 0.5);
  P('tobias', { T, x: 0, y, z, ry: 0, rx: c ? -1.15 * easeOut(k) : -0.18 * b, expr: ex(T, 'desesperado', 65.0, 'meme_grito') }, c ? M.fall(T) : mix(M.freia(T), { aL: [-2.0 + 0.9 * Math.sin(T * 16), 0.9], aR: [-2.0 - 0.9 * Math.sin(T * 16), 0.9], lean: -0.15 })); setSel(L.tobias, 10); if (c) for (let i = 0; i < 12; i++) fx.risco((hash(i) - .5) * 5, y + 2 + hash(i * 3) * 3, z + (hash(i * 7) - .5) * 5, 0, -1, 0, 4, 0.05, '#ffffff'); };
S(64.45, 66.0, 'p', [
  { palavra: 'escorrega', t: 64.6, pos: [1.5, 17.6, 9.8], look: [0, 13.4, 3.2], f: 54, deriva: 0.14 },
  { palavra: 'despenca', t: 65.55, viagem: 0.5, pos: [0.5, 20.5, 2.2], look: T => [0, Math.max(-4, yCai(Math.max(T, T_CAI)) - 0.5), 0.2], f: 50, deriva: 0.06 }], quedaTob, { light: 'frente', sfx: 'whoosh', desc: 'Tobias escorrega e despenca' });
S(66.0, 66.8, 'p', [
  { palavra: 'cima', t: 66.1, pos: [3.4, -3.4, -0.4], look: T => [0, yCai(Math.max(T, T_CAI)) + 2.4, 0.2], f: 66, deriva: 0.1, wide: true }], quedaTob, { light: 'frente', sfx: '', desc: 'Queda vista da água' });
// ================= 21. "E eu, no 1, nunca vou chegar" =================
S(66.8, 69.05, 'p', [
  { palavra: 'eu', t: 66.85, zo: 1.35, pos: [-2.2, 3.2, ZL - 5.6], look: [0, 4.0, ZL], f: 56, deriva: 0.2 },
  { palavra: 'um', t: 67.62, viagem: 0.5, pos: [0.7, 2.8, ZL - 2.9], look: [0, 2.2, ZL - 0.5], f: 44, deriva: 0.14 },
  { palavra: 'chegar', t: 68.4, viagem: 0.62, pos: [2.2, 6.0, ZL + 9.5], look: [0.4, 4.9, 45], f: 54, deriva: 0.12, wide: true, arco: [4.5, 2, 0] }], (T, fx) => { turmaPonte(T, fx); P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'protagonista_medo', 67.3, 'protagonista_choro', 68.6, 'desesperado') }, M.idle(T), T > 67.7 ? { aR: [-1.55, 0.02], aL: [-0.4, 0.4], lean: 0.2, head: [-0.1, 0, 0] } : { aL: [-0.5, 0.4], aR: [-0.5, 0.4] }); }, { light: 'frente', sfx: '', desc: 'Léo longe demais, no 1' });
// ================= 22. "É só um pote, Léo" =================
const nL = T => T < 75.68 ? 1 : T < 76.38 ? 10 : T < 77.32 ? 11 : 12;
const a22 = (T, fx) => { const g = SETS.p.extra.gig; g.visible = T > 71.25 && T < 72.35; if (g.visible) { g.scale.setScalar(15); g.position.set(5.5, 0, ZL + 14); g.rotation.y = PI; g.userData.tampa.position.copy(g.userData.tampa.userData.p0); }
  const f = T > 72.4; P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'protagonista_medo', 69.4, 'raiva_contida', 70.4, 'olhos_fechados', 71.1, 'determinado', 72.9, 'protagonista_bravo') }, f ? M.forca(T) : M.dial(T, 0.15, 5), T > 70.4 && T < 72.3 ? { head: [0.1, 0, 0] } : {}); setSel(L.leo, 1, f ? 0.16 * Math.sin(T * 30) + (T > 73 ? 0.2 : 0) : 0);
  if (f) { for (let k = 0; k < 24; k++) { const a = hash(k + Math.floor(T * 30)) * 6.28, r = 0.4 + hash(k * 3 + T) * 0.6; fx.fagulha(Math.cos(a) * r, 2.2 + Math.sin(a) * r, ZL - 0.95); } vento(fx, T, 0, ZL, 3.2, (T - 72.4) * 18, '#ffb02e'); } turmaPonte(T, fx); };
const a23 = (T, fx) => { turmaPonte(T, fx); const q = T > 74.5; const c = T - T_CRAC; if (c > 0 && c < 0.9) for (let k = 0; k < 60; k++) { const a = hash(k) * 6.28, v = 1 + 4 * hash(k * 3); fx.fagulha(-0.3 + Math.cos(a) * v * c, 2.5 + Math.sin(a) * v * c - 2.5 * c * c, ZL - 0.8 - 3 * hash(k * 7) * c); }
  P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'protagonista_bravo', 74.0, 'protagonista_espanto', 75.3, 'protagonista_confiante', 76.4, 'determinado', 77.2, 'furioso') }, T > 76.2 ? { aL: [0.5, 0.35], aR: [0.5, 0.35], lean: 0.3, lL: -0.6, lR: 0.5, hip: -0.16, head: [-0.2, 0, 0.02 * Math.sin(T * 40)] } : T > 75.3 ? M.dial(T, 1.2, 16) : q ? mix(M.idle(T), { aL: [-0.6, 0.3], aR: [-0.6, 0.3], head: [0.4, 0, 0] }) : M.forca(T)); setSel(L.leo, nL(T), T > 75.3 && T < 75.68 ? (T - 75.3) * 10 : 0); if (T > 75.68) vento(fx, T, 0, ZL + 0.6, 2.7, 30 + (T - 75.68) * 30, T > 76.38 ? '#ff4a36' : '#39ff88', 7); if (T > 76.4) for (let k = 0; k < 24; k++) fx.po(Math.cos(k + T * 6) * (2 + hash(k) * 1.2), 0.5 + hash(k * 3), ZL + 0.8 + Math.sin(k + T * 6) * (2 + hash(k) * 1.2)); };
S(69.05, 77.95, 'p', [
  { palavra: 'agarro', t: 69.45, pos: [-0.7, 3.0, ZL - 3.3], look: [0, 2.4, ZL - 0.4], f: 46, deriva: 0.15 },
  { palavra: 'pote', t: 70.85, zo: 1.55, viagem: 0.8, pos: [1.5, 3.7, ZL - 4.8], look: [0, 4.2, ZL], f: 54, deriva: 0.12, orb: 0.08 },
  { palavra: 'gigante', t: 71.8, viagem: 0.65, pos: [2.6, 1.3, ZL - 10.5], look: [0, 7.2, ZL + 6], f: 64, deriva: 0.12, wide: true },
  { palavra: 'giro', t: 72.6, viagem: 0.55, pos: [0.6, 3.2, ZL - 2.8], look: [-0.05, 2.35, ZL - 0.5], f: 46, deriva: 0.15 },
  { palavra: 'giro', t: 73.25, zo: 1.35, viagem: 0.5, pos: [-1.9, 2.7, ZL - 4.2], look: [0, 3.9, ZL], f: 54, deriva: 0.2 },
  { palavra: 'CRAC', t: 73.84, viagem: 0.45, pos: [0.5, 2.9, ZL - 2.9], look: [-0.05, 2.4, ZL - 0.6], f: 50, deriva: -0.28 },
  { palavra: 'trava', t: 74.85, zo: 1.3, viagem: 0.6, pos: [2.2, 3.0, ZL - 5.2], look: [0, 3.8, ZL], f: 56, deriva: 0.1, orb: 0.1 },
  { palavra: 'dez', t: 75.72, viagem: 0.55, pos: [0.4, 2.6, ZL - 2.8], look: [0, 2.15, ZL - 0.6], f: 46, deriva: 0.1 },
  { palavra: 'onze', t: 76.5, viagem: 0.55, pos: [-3.4, 1.2, ZL - 5.6], look: [0, 3.5, ZL], f: 62, deriva: 0.12, orb: -0.25 },
  { palavra: 'doze', t: 77.35, zo: 1.15, viagem: 0.6, pos: [1.0, 1.6, ZL - 5.4], look: [0, 3.6, ZL], f: 62, deriva: 0.2 }], (T, fx) => (T < 73.78 ? a22 : a23)(T, fx),
  { light: 'frente', livre: true, sfx: '', ono: [{ t: 73.83, d: 0.65, txt: 'CRAC!', cor: '#FFD23F', y: 0.27 }], num: [{ t: 75.68, d: 0.66, txt: '10', cor: '#ffffff' }, { t: 76.38, d: 0.9, txt: '11', cor: '#FFD23F' }, { t: 77.32, d: 0.63, txt: '12', cor: '#FF4A36' }], tremor: [{ t: 72.48, d: 0.4, a: 0.03 }, { t: 73.04, d: 0.6, a: 0.045 }, { t: 73.82, d: 0.5, a: 0.09 }, { t: 75.68, d: 0.3, a: 0.03 }, { t: 76.38, d: 0.4, a: 0.04 }, { t: 77.32, d: 0.6, a: 0.06 }], desc: 'Léo encara o seletor como um pote gigante; a trava quebra: 10, 11, 12' });
// ================= 24. FUUUM: Léo salva o Tobias =================
const T0 = 78.14, TJ = 78.82, TC = 79.3;
const tobY = T => lerp(5.5, -3.6, clamp((T - 77.9) / (TC - 77.9)) ** 1.15);
const leoP = T => { const tp = tip(T); if (T < T0) return { x: 0, y: 0, z: ZL, m: 0 }; if (T < TJ) { const z = lerp(ZL, tp.z + 0.5, clamp((T - T0) / (TJ - T0)) ** 1.6); return { x: 0, y: solo(z, T), z, m: 1 }; }
  if (T < TC) { const k = (T - TJ) / (TC - TJ); return { x: lerp(0, -1.2, k), y: lerp(tp.y, -6.0, k * k) + 1.2 * Math.sin(PI * k), z: lerp(tp.z + 0.5, 0, k), m: 2 }; } const d = T - TC; return { x: -1.2 + 21 * d, y: -6.55 + 0.1 * Math.sin(T * 24), z: 0, m: 3 }; };
const LP = (dx, dy, dz) => T => { const p = leoP(T); return [p.x + dx, p.y + dy, p.z + dz]; };
const salva = (T, fx) => { turmaPonte(T, fx); const p = leoP(T); setSel(L.leo, 12); setSel(L.tobias, 10);
  const no = p.m === 3; P('leo', { T, x: p.x, y: p.y, z: p.z, ry: p.m === 3 ? PI / 2 : p.m === 2 ? lerp(PI, PI / 2, clamp((T - TJ) / (TC - TJ))) : PI, expr: ex(T, 'furioso', 79.35, 'protagonista_confiante', 80.3, 'protagonista_gargalhada') }, p.m === 2 ? { aL: [-1.5, 0.1], aR: [-1.5, 0.1], lean: 0.35, lL: 0.3, lR: 0.7, head: [-0.2, 0, 0] } : no ? mix(M.sprint(T, 5), { lean: 0.12, head: [0.05, 0, 0] }, M.carrega(T)) : M.sprint(T, 5));
  if (p.m > 0 && p.m < 3) fx.rastro(3, p.x, p.y, p.z, p.m === 2 ? 0 : 0, -1, 30, '#ff4a36', 16); if (no) fx.rastro(3, p.x, p.y, p.z, 1, 0, 26, '#ff8a3a', 14);
  if (T < TC) P('tobias', { T, x: 0, y: tobY(T), z: -0.2, rx: -1.2, expr: 'meme_grito' }, M.fall(T)); else { P('tobias', { T, x: p.x, y: p.y, z: p.z, expr: ex(T, 'protagonista_espanto', 79.9, 'surpreso_feliz', 80.7, 'gargalhada') }, { aL: [-0.2, 0.15], aR: [-0.35, 0.15], lL: -0.3, lR: -0.15, head: [0.2, -1.0, 0] }); noColo(L.leo, L.tobias); }
  if (no) { for (let k = 0; k < 620; k++) { const a = mod(hash(k * 1.7) + T * 1.6, 1), s = k % 2 ? 1 : -1; const d = a * 1.15; fx.agua(p.x - 1 - a * 15 + (hash(k * 5) - .5) * 1.4, -7 + (3.0 + 3.2 * hash(k * 3)) * d * 1.6 - 5.2 * d * d, s * (0.7 + a * (2.4 + 2.2 * hash(k * 11)))); } const e = T - TC; if (e < 0.8) for (let k = 0; k < 420; k++) { const a = hash(k) * 6.28, v = 3 + 9 * hash(k * 3); fx.agua(-1 + Math.cos(a) * v * e, -7 + (8 + 8 * hash(k * 7)) * e - 14 * e * e, Math.sin(a) * v * e); } } };
S(77.95, 78.62, 'p', [
  { palavra: 'FUUUM', t: 78.0, pos: [5.0, 3.2, ZL + 8.5], look: [0.4, 4.2, ZL - 8], f: 60, deriva: 0.2, wide: true }], salva,
  { light: 'frente', sfx: 'whoosh', livre: true, ono: [{ t: 78.14, d: 0.62, txt: 'FUUUM!', cor: '#FF4A36', y: 0.27 }], tremor: [{ t: 78.14, d: 0.5, a: 0.06 }, { t: 79.3, d: 0.4, a: 0.05 }], desc: 'Léo dispara no 12, salta da ponte e pega o Tobias a um palmo da água' });
S(78.62, 81.3, 'p', [
  { palavra: 'salto', t: 78.65, pos: [9.5, 14.5, -0.6], look: [0, 12.0, 5], f: 62, deriva: 0.02, wide: true },
  { palavra: 'peguei', t: 79.22, viagem: 0.45, pos: T => { const p = leoP(T), k = sm((T - 79.35) / 0.75), b = sm((T - 80.25) / 0.9); return [Math.max(11, p.x + 8.8), lerp(-2.4, p.y + lerp(5.4, 2.2, b), k), lerp(0.4, lerp(-1.6, -4.6, b), k)]; }, look: T => { const p = leoP(T), k = sm((T - 79.3) / 0.6); return [lerp(0, p.x, k), lerp(-2.2, p.y + 3.2, k), 0.7 * k]; }, f: 62, deriva: 0, wide: true }], salva,
  { light: 'frente', sfx: '', livre: true, tremor: [{ t: 79.3, d: 0.4, a: 0.05 }], desc: 'Léo salta da ponte e pega o Tobias a um palmo da água' });
// ================= 25–26. "Dessa vez, eu cheguei primeiro. E eu ainda abro os potes" =================
const ZF = 96, FK = [['nina', -4.3, 1.6, 0.75], ['caio', 5.9, 2.2, -0.75], ['lia', -6.4, 4.6, 0.8], ['beto', 7.4, 5.2, -0.8], ['rafa', -7.6, 0.4, 0.6]];
S(81.3, 84.5, 'p', [
  { palavra: 'dessa vez', t: 81.35, pos: [2.8, 2.4, ZF + 8.2], look: [0, 3.7, ZF], f: 58, deriva: 0.16, orb: -0.1 },
  { palavra: 'cheguei', t: 82.2, zo: 1.45, viagem: 0.65, pos: [-1.4, 3.3, ZF + 5.4], look: [0.5, 3.5, ZF], f: 56, deriva: 0.12 },
  { palavra: 'potes', t: 83.55, viagem: 0.95, pos: [0.8, 6.6, ZF + 12.5], look: [0, 3.0, ZF], f: 60, deriva: -0.12, wide: true }], (T, fx) => { const jar = T > 82.75; const e = SETS.p.extra.potes; const pulo = Math.abs(Math.sin(T * 7)) * 0.25 * (T < 83);
  for (let i = 0; i < 40; i++) { const a = -0.15 + (i / 39) * (PI + 0.3), r = 8.6 + 2.4 * (i % 3) + hash(i); let x = Math.cos(a) * r, z = ZF - Math.sin(a) * r * 0.8 + 1; if (Math.abs(x) > 11.6) continue; CROWD.add(i, mix(M.cheer(T * 0.9 + hash(i) * 4), { x, z, ry: Math.atan2(-x, ZF + 4 - z) }), i % 3 ? 'gargalhada' : 'feliz', 1); }
  P('tobias', { T, x: 2.75, y: pulo, z: ZF + 0.2, ry: -0.15, expr: ex(T, 'gargalhada', 82.1, 'feliz', 83.2, 'surpreso_feliz') }, M.idle(T), { aL: [-2.7, 0.3], aR: [-0.1, 0.5], head: [-0.15, 0.45, 0] });
  const ab = T > 83.1; const g = Math.sin(T * 24); P('leo', { T, x: -0.4, z: ZF, ry: 0, expr: ex(T, 'protagonista_confiante', 82.1, 'protagonista_gargalhada', 82.9, 'vitorioso', 83.9, 'protagonista_confiante') }, M.idle(T), ab ? { aL: [-1.25 + 0.08 * g, -0.42], aR: [-1.25 - 0.08 * g, -0.42], head: [0.1, 0, 0] } : { aL: [-0.1, 0.35], aR: [-2.75, 0.25] });
  setSel(L.leo, 12); setSel(L.tobias, 1); e.forEach((p, i) => { p.visible = jar && i < 6; p.scale.setScalar(1.7); p.userData.tampa.position.copy(p.userData.tampa.userData.p0); p.userData.tampa.rotation.set(0, 0, 0); });
  FK.forEach(([n, x, dz, ry], i) => { const ent = sm((T - 82.55 - i * 0.04) / 0.5); P(n, { T, x: lerp(x * 1.35, x, ent), z: ZF + dz, ry, expr: n === 'rafa' ? ex(T, 'envergonhado', 83.6, 'nervoso_sorrindo') : ex(T, 'meme_pidao', 83.5, 'surpreso_feliz'), visible: T > 82.3 }, ent < 1 ? M.walk(T, 2.4) : M.idle(T), { aL: [-1.35, -0.3], aR: [-1.35, -0.3], head: [0, 0, 0] }); setSel(L[n], 3); const g2 = L[n].group.position; const s = L[n].scale; e[i + 1].visible = jar && i + 1 < 6; e[i + 1].position.set(g2.x + Math.sin(ry) * 2.2 * s, 3.1 * s, g2.z + Math.cos(ry) * 2.2 * s); });
  const j = e[0]; j.visible = ab; j.position.set(-0.4, 2.2, ZF + 2.0); const dt = T - 83.72; if (dt > 0) { const c = j.userData.tampa; c.position.y += 5 * dt - 3.5 * dt * dt; c.position.x += 2.6 * dt; c.rotation.set(dt * 8, dt * 20, 0); for (let k = 0; k < 16; k++) if (dt < .4) fx.fagulha(-0.4 + (hash(k) - .5) * 4 * dt, 4.4 + 3 * dt * hash(k * 3), ZF + 2 + (hash(k * 5) - .5) * 4 * dt); } }, { sfx: '', desc: 'Léo chega primeiro; a turma faz fila com os potes' });
export const afterAct = null;

export { rota, sm, P, ex, fala, raia, fil, mod, corre, vento, W, V3, PI, U, solo, tip, blink, aberturaCrowd, turmaPonte, quedaTob, salva, saidaKid, filaEscola, fundoPatio, bando, passantes, sinoA, Z0, ZL, yCai, T_CAI };
