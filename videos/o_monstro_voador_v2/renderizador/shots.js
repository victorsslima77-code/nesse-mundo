// Plano de filmagem de "O monstro que ninguém pode olhar" (68,65 s): alvos ligados às palavras (words.json).
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1, setExpr } from './core.js';
import { CAST as L, CROWD, pose, M, mix, handW, headW, orienta, ponto, monstro, PRE, mistPre, soma, bate, osso, espelho, nasCostas } from './cast.js';
import { SETS, G, DIR, PLACA } from './sets.js';
export { setupCast } from './cast.js';
export const DUR = 68.645, SHOTS = [];
const PI = Math.PI, V3 = (x, y, z) => new THREE.Vector3(x, y, z), U = V3(0, 1, 0);
const sm = x => { x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10); };
const ra = (a, b, t) => clamp((t - a) / (b - a));
export const AVISOS = [];
function rota(alvos, o = {}) {
  const ev = (v, t) => V3(...(typeof v === 'function' ? v(t) : v)); const quat = (p, l) => new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(p, l, U));
  const K = alvos.map(a => { const k = { f: 55, roll: 0, deriva: 0.13, ...a }; k.deriva *= k.t < 0 ? 1 : 1.25; k.af = 1; return k; });
  K.forEach((k, i) => { if (!i) return; const a = K[i - 1]; const qa = quat(ev(a.pos, k.t), ev(a.look, k.t)), qb = quat(ev(k.pos, k.t), ev(k.look, k.t)); if (k.corte) { k.viagem = .001; return; } k.viagem = Math.max(k.viagem ?? 0.8, 0.45, qa.angleTo(qb) * 57.3 / 215); if (k.t - k.viagem < a.t + 0.2) k.viagem = Math.max(.4, k.t - a.t - .2); if (k.t - k.viagem < a.t + 0.05 && !o.livre) AVISOS.push(`pouso curto antes de "${k.palavra}" (${(k.t - k.viagem - a.t).toFixed(2)} s)`); });
  const pose_ = (k, t) => { const l = ev(k.look, t), p = ev(k.pos, t); const dt = clamp(t - k.t, -1.2, 4.5); p.sub(l).multiplyScalar(Math.exp(-k.deriva * dt) * k.af); if (k.orb) p.applyAxisAngle(U, k.orb * dt); p.add(l); return [p, quat(p, l)]; };
  const fn = (cam, t) => { let i = 0; while (i < K.length - 1 && t >= K[i + 1].t - K[i + 1].viagem) i++; const b = K[i], a = K[i - 1]; let [p, q] = pose_(b, t), r = b.roll, f = b.f;
    if (a && t < b.t) { const x = clamp((t - (b.t - b.viagem)) / b.viagem), s = sm(x), g = sm(x * 1.12); const [pa, qa] = pose_(a, t); p = pa.lerp(p, s); if (b.arco) p.addScaledVector(V3(...b.arco), Math.sin(PI * s)); q = qa.slerp(q, g); r = lerp(a.roll, r, s) + (b.rollV || 0) * Math.sin(PI * s); f = lerp(a.f, f, s); }
    cam.position.copy(p); cam.quaternion.copy(q); const n = (w, h) => Math.sin(t * w * 6.283 + h) * .6 + Math.sin(t * w * 2.3 * 6.283 + h * 2) * .4; const k = o.mao ?? 1; let tr = 0; for (const x of o.tremor || []) if (t > x.t && t < x.t + x.d) tr = Math.max(tr, x.a * (1 - (t - x.t) / x.d));
    cam.rotateY(n(.45, 0) * .011 * k + noise1(t * 22, 7) * tr); cam.rotateX(n(.55, 2) * .008 * k + noise1(t * 24, 8) * tr); cam.rotateZ((r + n(.35, 4) * .5) * PI / 180); return { f, r, wide: t > b.t - b.viagem * .5 ? b.wide : a?.wide }; };
  return [fn, K]; }
function S(t0, t1, set, light, alvos, act, o = {}) { const [cam, K] = rota(alvos, o); SHOTS.push(Object.assign({ t0, t1, set, light, cam, alvos: K, act: (lt, u, d, s, T) => act(T, s.fx, s.extra, s) }, o)); }
export function resetFx(set, T) { for (const s of Object.values(SETS)) s.fx.hideAll(); for (const a of [L.leo, L.pai, L.paik, L.nina, L.viz, L.avo, L.rui, L.lara]) a.group.quaternion.identity(); }
const blink = (t, s = 0) => ((t + 1.3 + s * 1.7) % 3.1) < 0.07;
const P = (n, b, ...mo) => { const g = pose(L[n], mix({ blink: blink(b.T ?? 0, n.length) }, ...mo, b)); L[n].group.updateMatrixWorld(true); return g; };
const ex = (T, ...l) => { let e = l[0]; for (let i = 1; i < l.length; i += 2) if (T >= l[i]) e = l[i + 1]; return e; };
const fala = (T, a, b) => T > a && T < b ? ['C', 'D', 'E', 'B', 'D', 'C', 'F', 'D'][Math.floor((T - a) / 0.09) % 8] : undefined;
const mod = (a, n) => ((a % n) + n) % n, face = (x, z, tx, tz) => Math.atan2(tx - x, tz - z), mv = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
const KN = (T, i = 0) => ({ lL: 1.42, lR: 1.5, y: -1.45, lean: .62 + .03 * Math.sin(T * 9 + i), head: [.48, 0, 0], aL: [-2.35, -.28], aR: [-2.35, -.28] });   // de joelhos, olhando para o chão
const OLHACEU = T => ({ head: [-.62, 0, 0], lean: -.16, aL: [-.5 + .05 * Math.sin(T * 15), .55], aR: [-.5 - .05 * Math.sin(T * 13), .55], lL: -.15, lR: .2 });
const ERGUE = (T, k = 1) => ({ aL: [-2.95 * k - .3 * (1 - k), .06], aR: [-2.95 * k - .3 * (1 - k), .06], lL: -.28 * k, lR: .30 * k, lean: -.06 * k + .012 * Math.sin(T * 22) });
// multidão na praça: posições fixas em volta da clareira
const PRACA = []; for (let i = 0; i < 40 && PRACA.length < 26; i++) { const a = i * 2.399, r = 3.6 + 1.55 * Math.sqrt(i) * 1.25, x = Math.cos(a) * r * 1.05, z = -4 + Math.sin(a) * r * .9; if (Math.hypot(x - 11, z + 14) < 5 || Math.hypot(x + 8.4, z + 11) < 4.6 || z > 6.5 || (x > -.5 && x < 7.5 && z > -4.5)) continue; PRACA.push([x, z, a * 1.7]); }
const povo = (T, fn, expr, fora) => PRACA.forEach(([x, z, a], i) => { if (fora && fora(x, z, i)) return; const o = fn(i, x, z, a); CROWD.add(i, Object.assign({ x, z, ry: a }, o), typeof expr === 'function' ? expr(i) : expr); });
const povoJoelho = (T, fora, expr = i => i % 3 ? 'olhos_fechados' : 'horrorizado') => povo(T, i => KN(T, i), expr, fora);
const vento = (fx, T, c, n = 50, R = 16, v = 46) => { for (let i = 0; i < n; i++) { const a = hash(i * 3.3) * 6.283, u = mod(hash(i * 1.9) + T * v / 40, 1), r = 2 + u * R * 1.6; fx.risco(c[0] + Math.cos(a) * r, .3 + hash(i * 7) * 5.5, c[2] + Math.sin(a) * r, Math.cos(a), .12, Math.sin(a), 2.8, .035, '#fff0dc', .5 * (1 - u)); } };
const poeira = (fx, T, c, n = 40, R = 9, k = 1) => { for (let i = 0; i < n; i++) { const a = hash(i * 2.7) * 6.283, u = mod(hash(i * 5.1) + T * .9, 1), r = 1.5 + u * R; fx.po(c[0] + Math.cos(a) * r, 1.0 + u * 2.0 * hash(i * 9) * k, c[2] + Math.sin(a) * r); } };
const nuvens = (fx, T, c, n = 26, R = 26, a = .9, s = 0) => { for (let i = 0; i < n; i++) { const q = hash(i * 3.1 + s) * 6.283, r = R * (.35 + .75 * hash(i * 1.7 + s)); fx.chama(c[0] + Math.cos(q) * r + Math.sin(T * .4 + i) * 1.2, c[1] - 9 + (hash(i * 5.3 + s) - .5) * R * .62, c[2] + (hash(i * 7.7 + s) - .35) * 14, 20 + 12 * hash(i), 13 + 8 * hash(i * 2), 2, a * (.75 + .25 * hash(i * 9)), i + s); } };
const presa = (av, T, n) => { const a = osso('dedos_e'), b = osso('dedos_d'), c = a.clone().add(b).multiplyScalar(.5), f = V3(0, 0, 1).applyQuaternion(L.mon.group.quaternion); c.addScaledVector(f, .4); P(n, { T, expr: n === 'avo' ? 'determinado' : 'gritando' }, M.flail(T)); orienta(L[n], c.toArray(), [.25 * Math.sin(T * 5), 1, .25], [f.x, .1, f.z]); return c; };
const V_ = { PRACA };
// ================= 1. "a cada trinta anos, um monstro leva pessoas para o céu. Quem vai nunca mais volta" (0–4,34) =================
const m1 = T => [-6.2 + .9 * T, 17.5 + 2.4 * T + 3.0 * Math.max(0, T - 1.9) ** 2, -25 - .8 * T];
S(0, 4.34, 'm', 'laranja', [
  { palavra: 'neste', t: -.2, pos: [3.4, 2.4, 36], look: [-1.0, 9.2, -10], f: 66, deriva: .9, wide: true },
  { palavra: 'mundo', t: .2, viagem: .45, pos: [1.9, 2.5, 20.4], look: [-1.3, 9.0, -10], f: 66, deriva: .10, wide: true },
  { palavra: 'monstro', t: 1.52, viagem: .8, arco: [2, 3, 0], pos: [4.5, 12, 3.5], look: T => { const m = m1(T); return [m[0] + .5, m[1] - .5, m[2]]; }, f: 60, deriva: .15, wide: true },
  { palavra: 'céu', t: 2.5, viagem: .6, arco: [2, 0, 2], pos: [6.5, 2.6, -7], look: T => { const m = m1(T); return [m[0] + .6, m[1] - 5, m[2]]; }, f: 64, deriva: .10, wide: true },
  { palavra: 'volta', t: 3.72, viagem: .75, arco: [2, 4, 4], pos: [5.5, 14.5, 25], look: T => [-1.5, lerp(13, 17, ra(3.2, 4.3, T)), -20], f: 70, deriva: -.10, wide: true }], (T, fx) => {
  monstro(soma(PRE.agarra, bate(T, 1.35, 30)), { c: m1(T), ry: .30, rx: -.12, s: 1.15, olho: 3 }); presa(L.viz, T, 'viz');
  const z = 8.6 + 2.0 * Math.min(T, 1.6); P('leo', { T, x: 2.5, z, ry: -.12, expr: ex(T, 'protagonista_medo', .9, 'protagonista_espanto') }, T < 1.6 ? M.corre(T, 2.3) : KN(T), T < 1.6 ? { head: [-.06, .1, 0], aL: [-.6 + .9 * Math.sin(T * 14.4), .35] } : {}); nasCostas(L.leo);
  povoJoelho(T, (x, z) => x > .2 && z > 0); nuvens(fx, T, [m1(4)[0], 62, -42], 20, 34, .8, 5); poeira(fx, T, [-5, 0, -18], 30, 12); for (let i = 0; i < 46; i++) fx.cinza((hash(i) - .5) * 44, mod(hash(i * 3) * 26 - T * 2.2, 26), -24 + 40 * hash(i * 7)); },
  { livre: true, sfx: '', desc: 'Quadro 0: o monstro sobe com um homem nas garras enquanto Léo foge com o espelho nas costas', bloom: .1, con: 1.55, vig: .42, luzCam: T => .85 });
// ================= 2. "Mas meu pai sobreviveu a ele e nunca explicou como" (4,34–6,98) =================
S(4.34, 6.98, 'm', 'dia', [
  { palavra: 'mas', t: 4.36, pos: [-1.4, 3.2, 13.5], look: [-5.2, 4.2, 4.6], f: 62, deriva: .22 },
  { palavra: 'sobreviveu', t: 5.1, viagem: .55, pos: [-6.6, 4.4, 11.4], look: [-5.0, 4.5, 5.0], f: 60, deriva: .12, orb: .10 },
  { palavra: 'explicou', t: 5.95, viagem: .6, pos: [4.4, 5.4, 15.4], look: [-2.8, 3.6, 5.4], f: 56, deriva: .12 }], (T) => {
  const v = sm(ra(5.75, 6.25, T)); P('pai', { T, x: -5.2, z: 4.8, ry: lerp(.75, -1.5, v), expr: ex(T, 'durao', 5.0, 'triste', 5.8, 'decepcionado') }, M.idle(T), { aL: [-.15, .05], aR: [-.15, .05], head: [.05 + .25 * v, 0, 0] });
  P('leo', { T, x: -.4, z: 6.8, ry: face(-.4, 6.8, -5.2, 4.8), expr: ex(T, 'protagonista_confiante', 5.9, 'confuso') }, M.idle(T), T > 5.5 ? { aL: [-.95 + .08 * Math.sin(T * 9), .5], aR: [-.95 - .08 * Math.sin(T * 9), .5] } : {}); nasCostas(L.leo);
  povo(T, i => M.idle(T + i), i => i % 2 ? 'sorriso' : 'feliz', (x, z) => x < -1 && z > -2 || z > -1); }, { desc: 'O pai calado desvia o olhar do Léo' });
// ================= 3. "E só existe uma regra: nunca olhe para cima" (6,98–9,5) =================
const np = [Math.sin(PLACA.ry), Math.cos(PLACA.ry)];
S(6.98, 9.5, 'm', 'dia', [
  { palavra: 'só', t: 6.98, pos: [PLACA.x + np[0] * 17 + 5, 8.4, PLACA.z + np[1] * 17 + 1], look: [PLACA.x, 4.6, PLACA.z], f: 62, deriva: .3 },
  { palavra: 'regra', t: 7.5, viagem: .5, pos: [PLACA.x + np[0] * 11.6, 4.2, PLACA.z + np[1] * 11.6], look: [PLACA.x, 4.5, PLACA.z], f: 64, deriva: .05 },
  { palavra: 'cima', t: 8.9, viagem: .8, arco: [0, 3, 2], pos: [3.8, 15.5, 4.5], look: [2.9, 0, -6.2], f: 60, deriva: .14, orb: .12, wide: true }], (T) => {
  povo(T, (i, x, z, a) => { const d = (T - 6.98) * 1.3 * (i % 2 ? 1 : -1); const X = x + Math.sin(a) * d, Z = z + Math.cos(a) * d; return { x: X, z: Z, ry: a + (i % 2 ? 0 : PI), ...M.walk(T + i * .3, 1.5, .45), head: [.62, 0, 0], lean: .16 }; }, i => i % 3 ? 'feliz' : 'sorriso', (x, z) => T < 8.45 && x < 1.5 && z > -13);
  if (T > 8.2) [[1.2, -3.4, .4], [4.4, -6.2, 2.6], [2.2, -8.4, 1.2], [5.0, -2.6, -2.2]].forEach(([x, z, a], i) => { const d = (T - 9) * 1.4; CROWD.add(29 + i, { x: x + Math.sin(a) * d, z: z + Math.cos(a) * d, ry: a, ...M.walk(T + i, 1.5, .45), head: [.62, 0, 0], lean: .16 }, 'sorriso'); });
  { const k = T - 6.98; CROWD.add(33, { x: -13.2 + .5 * k, z: -6.5 + 1.6 * k, ry: .3, ...M.walk(T, 1.6, .5), head: [.62, 0, 0], lean: .16 }, 'sorriso'); } }, { sfx: 'whoosh', desc: 'Placa da regra e a vila inteira andando de olho no chão', placa: true });
// ================= 4. "Um vizinho ergue o rosto por um segundo" (9,5–11,34) =================
const mg = (T) => T < 12.2 ? mv([-13, 62, -44], [2.4, 7.4, -6.2], easeIn(ra(10.6, 12.2, T)) * .55 + .45 * ra(10.6, 12.2, T)) : mv([2.4, 7.4, -6.2], [9, 64, -34], easeIn(ra(12.2, 13.7, T)) * .6 + .4 * ra(12.2, 13.7, T));
const vizSolo = T => P('viz', { T, x: 2.0, z: -2, ry: .25, expr: ex(T, 'nervoso', 10.0, 'surpreso_feliz', 10.7, 'espanto', 11.4, 'gritando') }, T < 9.95 ? { ...KN(T), aL: [-1.0, .1], aR: [-1.0, .1] } : T < 11.2 ? { lL: lerp(1.42, -.1, sm(ra(9.85, 10.15, T))), lR: lerp(1.5, .15, sm(ra(9.85, 10.15, T))), y: lerp(-1.45, 0, sm(ra(9.85, 10.15, T))), ...{ head: [-.60, 0, 0], lean: -.10, aL: [-.2, .2], aR: [-.2, .2] } } : OLHACEU(T));
S(9.5, 11.34, 'm', 'laranja', [
  { palavra: 'vizinho', t: 9.66, pos: [6.4, 3.0, 5.6], look: [2.0, 2.9, -2], f: 62, deriva: .2 },
  { palavra: 'ergue', t: 10.02, viagem: .4, pos: [4.2, 5.8, 2.9], look: [2.0, 4.5, -1.9], f: 58, deriva: .14, orb: .12 },
  { palavra: 'segundo', t: 10.82, viagem: .5, pos: [3.6, 1.5, 4.2], look: T => [lerp(2, mg(T)[0], .25), lerp(5, mg(T)[1], .42), lerp(-2, mg(T)[2], .4)], f: 64, deriva: .12 }], (T, fx) => {
  vizSolo(T); povoJoelho(T, (x, z) => Math.hypot(x - 3.2, z - 1) < 4.2 || Math.hypot(x - 2, z + 2) < 2.4); if (T > 10.5) monstro(soma(PRE.voo, bate(T, 1.5, 20)), { c: mg(T), ry: .35, rx: .45, olho: 5 }); else L.mon.group.visible = false; nuvens(fx, T, [-13, 66, -50], 14, 26, .8, 9); }, { desc: 'O vizinho ergue o rosto e algo desce das nuvens' });
// ================= 5. "O monstro mergulha e arranca ele do chão" (11,34–13,5) =================
S(11.34, 13.5, 'm', 'laranja', [
  { palavra: 'monstro', t: 11.42, pos: [-5.6, 2.0, 6.5], look: T => mv([2, 6, -2], mg(T), .62), f: 70, deriva: .12, wide: true },
  { palavra: 'arranca', t: 12.22, viagem: .5, arco: [0, 0, 2], pos: [8.4, 3.4, 8.2], look: T => { const m = mg(T); return [m[0] - .6, m[1] - 2.5, m[2]]; }, f: 68, deriva: .05, wide: true },
  { palavra: 'chão', t: 12.95, viagem: .5, pos: [5.5, 2.0, 3.4], look: T => { const m = mg(T); return [m[0], m[1] - 4, m[2]]; }, f: 60, deriva: .10, wide: true }], (T, fx) => {
  const m = mg(T), k = ra(11.9, 12.2, T), k2 = ra(12.2, 12.5, T); const pre = mistPre(PRE.mergulho, PRE.agarra, sm(ra(12.05, 12.28, T))); monstro(T < 11.9 ? pre : soma(pre, bate(T, 1.9, 32)), { c: m, ry: T < 12.2 ? .30 : lerp(.30, .7, k2), rx: lerp(1.0, -.1, sm(ra(12.2, 12.75, T))), olho: 5 });
  if (T < 12.2) vizSolo(T); else presa(L.viz, T, 'viz'); povoJoelho(T, (x, z) => Math.hypot(x - 2, z + 2) < 3.4 || Math.hypot(x - 5, z - 2) < 3.4 || Math.hypot(x + 5, z - 5) < 4); if (T > 11.9) { poeira(fx, T, [2, 0, -3], 70, 13); vento(fx, T, [2, 0, -3], 46); } },
  { sfx: 'whoosh', desc: 'O monstro mergulha e arranca o vizinho', tremor: [{ t: 12.15, d: .7, a: .05 }], bloom: .1 });
// ================= 6. "Meu nome é Léo, e todos riem de mim. Eu carrego nas costas o espelho pesado do meu avô" (13,5–17,85) =================
const zl = T => -64 + 2.3 * (T - 13.5), EY = () => SETS.e?.extra.y ?? .12;
const turma = (T, exprs, m) => { for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1, r = i >> 1; const x = s * (6.6 + (r % 2) * 2.2 + hash(i) * .6), z = -46 - r * 3.4 - hash(i * 3) * 1.2; CROWD.add(i + 4, { x, y: EY(), z, ry: s > 0 ? -PI / 2 + .25 : PI / 2 - .25, ...m(i) }, exprs(i)); } };
S(13.5, 17.85, 'e', 'dia', [
  { palavra: 'meu', t: 13.52, pos: T => [1.8, EY() + 2.2, zl(T) + 12], look: T => [0, EY() + 4.4, zl(T)], f: 58, deriva: .30 },
  { palavra: 'riem', t: 14.6, viagem: .6, pos: [3.6, 4.8, -50.5], look: [-4.9, 4.3, -57.6], f: 54, deriva: .14 },
  { palavra: 'costas', t: 15.95, viagem: .9, arco: [5.5, 2.2, 0], pos: T => [2.0, EY() + 4.6, zl(T) - 8.2], look: T => [.1, EY() + 3.3, zl(T)], f: 54, deriva: .16 },
  { palavra: 'avô', t: 17.1, viagem: .6, pos: T => [-5.4, EY() + 3.4, zl(T) + 5.2], look: T => [0, EY() + 3.0, zl(T) - .3], f: 68, deriva: .12 }], (T) => {
  const y = EY(); P('leo', { T, x: 0, y, z: zl(T), ry: 0, expr: ex(T, 'protagonista_durao', 14.3, 'envergonhado', 15.4, 'triste', 16.9, 'raiva_contida') }, M.walk(T, 1.25, .42), { lean: .26, head: [.12, .12 * Math.sin(T * 2), 0], aL: [-.75, -.18], aR: [-.75, -.18] }); nasCostas(L.leo);
  P('rui', { T, x: -5.0, y, z: -57.4, ry: face(-5, -57.4, .4, zl(T)), expr: ex(T, 'gargalhada', 15.2, 'meme_malvado') }, M.laugh(T), { aR: [-1.5 + .06 * Math.sin(T * 14), -.05] }); P('lara', { T, x: -7.4, y, z: -54.4, ry: face(-7.4, -54.4, .4, zl(T)), expr: 'gargalhada' }, M.laugh(T + .4));
  turma(T, i => i % 4 ? 'gargalhada' : 'meme_malvado', i => i % 3 ? M.laugh(T + i * .3) : { ...M.point(T), lean: -.08 + .05 * Math.sin(T * 15 + i) }); }, { sfx: 'whoosh', desc: 'Léo curvado sob o espelho no corredor de risadas' });
// ================= 7. "A borda tem três arranhões fundos de garra" (17,85–20,25) =================
const eL = (x, y, z) => [-x, EY() + 3.25 + y, -55.05 - z];
S(17.85, 20.25, 'e', 'dia', [
  { palavra: 'borda', t: 18.0, pos: () => eL(-1.4, .6, 5.4), look: () => eL(.25, .75, 0), f: 46, deriva: .3 },
  { palavra: 'arranhões', t: 18.72, viagem: .55, pos: () => eL(1.9, 1.9, 2.3), look: () => eL(.86, 1.22, .05), f: 44, deriva: .14, orb: .10 },
  { palavra: 'garra', t: 19.55, viagem: .6, pos: [3.6, 4.9, -50.0], look: [0, 4.1, -54.0], f: 64, deriva: .14 }], (T) => {
  const y = EY(); const k = sm(ra(19.0, 19.5, T)); P('leo', { T, x: 0, y, z: -54, ry: 0, expr: ex(T, 'protagonista_durao', 19.2, 'determinado') }, M.idle(T), { aR: [lerp(-.1, -2.7, k), lerp(.1, -.1, k)], head: [0, .62 * k, 0] }); nasCostas(L.leo); turma(T, i => i % 4 ? 'sorriso' : 'feliz', i => M.idle(T + i)); }, { desc: 'Os três arranhões de garra na moldura' });
// ================= 8. "Na véspera, meu pai mandou jogar aquilo fora" (20,25–24,13) =================
S(20.25, 24.13, 's', 'dia', [
  { palavra: 'véspera', t: 20.46, pos: [-9.5, 5.6, 12.4], look: [.6, 3.5, 4.6], f: 60, deriva: .2 },
  { palavra: 'fora', t: 21.6, viagem: .7, pos: [-1.2, 3.0, 11.2], look: [3.4, 4.2, 4.6], f: 64, deriva: .14 },
  { palavra: 'peso', t: 22.55, viagem: .5, pos: [-1.9, 3.7, 8.0], look: [3.4, 4.5, 4.7], f: 74, deriva: .14 },
  { palavra: 'Léo', t: 23.5, viagem: .55, pos: [3.0, 5.0, 8.8], look: [-3.0, 3.6, 5.4], f: 64, deriva: .14 }], (T) => {
  const ap = sm(ra(20.9, 21.3, T)), b = T > 22.2; P('pai', { T, x: 3.6, z: 4.6, ry: face(3.6, 4.6, -3.2, 5.4) + (b ? 0 : .25), expr: ex(T, 'bravo', 22.2, 'furioso', 23.6, 'raiva_contida'), viseme: fala(T, 22.2, 24.0) }, M.idle(T), b ? { aR: [-1.25 + .22 * Math.sin(T * 10), .1], aL: [-1.1 - .2 * Math.sin(T * 9), .25], lean: .16, head: [.1, 0, 0] } : { aR: [-.1, .1], aL: [-1.5 * ap, .95 * ap], head: [0, .35 * ap, 0] });
  P('leo', { T, x: -3.2, z: 5.4, ry: face(-3.2, 5.4, 3.6, 4.6), expr: ex(T, 'protagonista_espanto', 21.4, 'decepcionado', 23.1, 'triste') }, M.idle(T), { lean: .12, aL: [-.22, .02], aR: [-.22, .02] }); nasCostas(L.leo); }, { sfx: 'whoosh', desc: 'O pai aponta a porta e manda jogar o espelho fora' });
// ================= 9. "Você também acha que o vovô era louco?" (24,13–28,72) =================
S(24.13, 28.72, 's', 'dia', [
  { palavra: 'perguntei', t: 24.3, pos: [3.2, 4.6, 9.2], look: [-3.1, 3.8, 5.4], f: 62, deriva: .16 },
  { palavra: 'acha', t: 25.5, viagem: .7, pos: [2.2, 3.5, 7.4], look: [-3.2, 4.2, 5.4], f: 56, deriva: .10 },
  { palavra: 'louco', t: 26.25, viagem: .6, arco: [0, 1.2, 4.2], pos: [-7.4, 5.4, 8.4], look: [2.6, 4.0, 4.7], f: 58, deriva: .14 },
  { palavra: 'baixou', t: 27.05, viagem: .5, pos: [-1.4, 3.1, 7.8], look: [3.5, 4.2, 4.7], f: 74, deriva: .10 },
  { palavra: 'saiu', t: 28.02, viagem: .6, pos: [-7.0, 4.8, 11.8], look: [3.4, 3.4, 3.4], f: 66, deriva: .12 }], (T) => {
  const s = sm(ra(27.55, 27.9, T)), w = Math.max(0, T - 27.75) * 4.6, bx = sm(ra(26.85, 27.3, T)); P('pai', { T, x: 3.6 + w, z: 4.6 - w * .42, ry: lerp(face(3.6, 4.6, -3.2, 5.4), 1.95 - 2 * PI, s), expr: ex(T, 'surpreso', 26.6, 'triste', 27.2, 'decepcionado') }, w > 0 ? M.walk(T, 1.3, .45) : M.idle(T), { head: [.42 * bx, 0, 0], lean: .10 * bx });
  P('leo', { T, x: -3.2, z: 5.4, ry: face(-3.2, 5.4, 3.6, 4.6), expr: ex(T, 'triste', 25.0, 'nervoso', 26.3, 'protagonista_medo', 27.6, 'protagonista_choro'), viseme: fala(T, 25.09, 26.6) }, M.idle(T), { aL: [-.28 + .05 * Math.sin(T * 8), .05], aR: [-.28, .05], head: [-.06, 0, .05] }); nasCostas(L.leo); }, { desc: 'A pergunta sem resposta: o pai baixa o rosto e sai' });
// ================= 10. sirene, céu laranja, sombra, joelhos, Nina (28,72–37,05) plano-sequência =================
const ceuK = T => ['dia', 'laranja', sm(ra(30.5, 31.5, T))]; const gS = T => mv([24, 0, -6], [-18, 0, 4], ra(31.3, 32.85, T));
const nP = T => T < 35.55 ? mv([8.5, 0, -7.5], [1.6, 0, 1.8], ra(33.9, 35.55, T)) : mv([1.6, 0, 1.8], [1.0, 0, 3.0], easeOut(ra(35.55, 35.95, T)));
const ninaCena = (T, o = {}) => { const p = nP(T), q = T < 35.5; P('nina', { T, x: p[0], z: p[2], ry: q ? face(8.5, -7.5, 1.6, 1.8) : lerp(-.6, .1, ra(35.6, 36, T)), expr: ex(T, 'assustado_lado', 35.5, 'dor', 36.05, 'chocado', 36.6, 'horrorizado'), ...o }, q ? M.corre(T, 3) : T < 35.95 ? { y: -1.1, lL: 1.3, lR: 1.45, lean: lerp(.9, .35, ra(35.55, 35.95, T)), aL: [-1.6, .3], aR: [-1.6, .3], head: [.1, 0, 0] } : { y: -1.07, lL: 1.42, lR: 1.5, lean: -.02, head: [-.55 * sm(ra(35.95, 36.25, T)), 0, 0], aL: [-.5, .5], aR: [-.5, .5] }); };
S(28.72, 37.05, 'm', ceuK, [
  { palavra: 'dia', t: 28.9, pos: [8.6, 5.6, 16], look: [.6, 4.6, -6], f: 60, deriva: .16, wide: true },
  { palavra: 'sirene', t: 29.5, viagem: .5, pos: [-1.5, 9.0, -1.5], look: [-38, 21, -50], f: 56, deriva: .05 },
  { palavra: 'laranja', t: 31.1, viagem: .8, arco: [0, -1, 2], pos: [1.0, 2.0, 11.5], look: [1.5, 12.5, -16], f: 68, deriva: .12, wide: true },
  { palavra: 'sombra', t: 31.85, viagem: .6, arco: [2, 2, 0], pos: [5.5, 21, 14], look: [0, 0, -4.5], f: 62, deriva: .14, orb: .10, wide: true },
  { palavra: 'multidão', t: 32.95, viagem: .65, pos: [-5.2, 4.4, 5.8], look: [-1.2, .9, -3.0], f: 58, deriva: .16, wide: true },
  { palavra: 'chão', t: 34.2, viagem: .6, pos: [2.3, 1.3, 4.2], look: [-.9, 1.9, -1.8], f: 58, deriva: .14 },
  { palavra: 'Nina', t: 35.3, viagem: .75, arco: [1, 1.5, 2], pos: [4.6, 2.4, 9.0], look: T => [nP(T)[0], 1.9, nP(T)[2]], f: 54, deriva: .12 },
  { palavra: 'olhou', t: 36.15, viagem: .45, pos: [2.7, 4.4, 6.9], look: [1.0, 2.2, 3.0], f: 60, deriva: .14 }], (T, fx) => {
  const jo = i => 32.75 + .045 * (i % 14) + .2 * hash(i); povo(T, i => { const t0 = jo(i), k = sm(ra(t0, t0 + .28, T)); if (T < 29.5) return M.idle(T + i); if (k <= 0) return T < 30.6 ? { ...M.idle(T + i), y: .5 * Math.max(0, Math.sin(PI * ra(29.5 + .02 * i, 29.8 + .02 * i, T))), aL: [-1.3, .6], aR: [-1.3, .6], head: [0, .5 * Math.sin(T * 5 + i), 0] } : { ...M.idle(T + i), aL: [-.6, .5], aR: [-.6, .5], head: [.4, .3 * Math.sin(T * 4 + i), 0] }; const q = KN(T, i); return { lL: q.lL * k, lR: q.lR * k, y: q.y * k, lean: q.lean * k, head: [q.head[0] * k, 0, 0], aL: [q.aL[0] * k, q.aL[1] * k], aR: [q.aR[0] * k, q.aR[1] * k] }; }, i => T < 29.45 ? (i % 2 ? 'sorriso' : 'feliz') : T < 32.8 ? (i % 2 ? 'chocado' : 'horrorizado') : i % 3 ? 'olhos_fechados' : 'horrorizado', (x, z) => z > .4 || Math.hypot(x + 2.4, z - .6) < 2.6);
  [[-1.2, -1.5], [-3.8, -.8], [.3, -4.0], [-2.7, -3.6], [-5.6, -3.0]].forEach(([x, z], i) => { const k = sm(ra(32.7 + .07 * i, 33.0 + .07 * i, T)), q = KN(T, i), m = { ...M.idle(T + i * 2), head: [T > 30.6 ? .3 * k + .1 : 0, .3 * Math.sin(T * 3 + i), 0] }; CROWD.add(30 + i, { x, z, ry: .5 + i * 1.3, ...(k <= 0 ? m : { lL: q.lL * k, lR: q.lR * k, y: q.y * k, lean: q.lean * k, head: [.40 * k, 0, 0], aL: [-1.05 * k, .12], aR: [-1.05 * k, .12] }) }, T < 29.45 ? 'feliz' : T < 32.8 ? 'chocado' : i % 2 ? 'olhos_fechados' : 'horrorizado'); });
  if (T < 33.8) { const a = T > 29.5; P('nina', { T, x: 5.4, z: -.2, ry: face(5.4, -.2, 2.6, 0), expr: ex(T, 'feliz', 29.5, 'chocado') }, M.idle(T)); P('leo', { T, x: 2.8, z: .4, ry: a ? -1.2 : .9, expr: ex(T, 'protagonista_confiante', 29.5, 'protagonista_espanto', 32.8, 'protagonista_medo') }, T < 32.8 ? M.idle(T) : KN(T)); } else { ninaCena(T); P('leo', { T, x: 6.2, z: -3.2, ry: -.6, expr: 'protagonista_medo' }, KN(T)); } nasCostas(L.leo);
  if (T > 29.4 && T < 31) { const k = .5 + .5 * Math.sin((T - 29.4) * 13); fx.luz(-30, 22, -40, 500 * k, 0xff2010); for (let r = 0; r < 4; r++) { const u = mod((T - 29.4) * .9 + r * .25, 1), R = 2 + 24 * u; for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; fx.risco(-58 + Math.cos(a) * R, 31 + Math.sin(a) * R * .9, -70, -Math.sin(a), Math.cos(a), 0, R * .17, .6, '#ff2a10', 5 * (1 - u)); } } }
  if (T > 31.3 && T < 33.3) { const g = gS(T); monstro(soma(PRE.voo, bate(T, .9, 16)), { c: [g[0] + DIR.laranja.x * 88, DIR.laranja.y * 88, g[2] + DIR.laranja.z * 88], ry: -2.356, rx: .52, rz: 1.1, s: .5 }); }
  if (T > 35.5 && T < 36.6) poeira(fx, T, [1.2, 0, 2.6], 26, 3.4, .6); }, { desc: 'Plano-sequência: sirene, céu laranja, sombra alada, multidão de joelhos e o tropeço da Nina', sfx: 'whoosh', tint: T => T > 29.4 && T < 30.7 ? `rgba(255,40,20,${.10 + .09 * Math.sin((T - 29.4) * 13)})` : null, sombra: T => T > 31.3 && T < 33.4 ? V3(0, 0, -4) : null, luzCam: T => 1 - .8 * ra(31.3, 31.7, T) * (1 - ra(32.9, 33.4, T)) });
// ================= 11. "Os olhos do monstro brilharam entre as nuvens" (37,05–39,02) =================
const mN = [-1.5, 40, -40];
S(37.05, 39.02, 'm', 'laranja', [
  { palavra: 'olhos', t: 37.17, pos: [2.2, 1.4, 6.6], look: [-.4, 14, -11], f: 64, deriva: .12, wide: true },
  { palavra: 'brilharam', t: 37.85, viagem: .7, pos: [-.6, 40, -20], look: [mN[0], mN[1] + 4.2, mN[2]], f: 46, deriva: .20, wide: true }], (T, fx) => {
  ninaCena(T, { expr: 'horrorizado' }); povoJoelho(T, (x, z) => Math.hypot(x - 1.5, z - 4) < 4); const k = sm(ra(37.6, 37.95, T)); monstro(soma(soma(PRE.encara, { cabeca: [-34], braco: [0, -30] }), bate(T, .8, 8)), { c: mN, rx: .12, ry: .05, olho: .3 + 9 * k, s: 1 }); for (let i = 0; i < 34; i++) { const q = i * 2.4, r = 8.5 + 12 * hash(i * 1.7), z = mN[2] + (i % 3 ? -7 : 5) + 3 * hash(i); fx.chama(mN[0] + Math.cos(q) * r * 1.1 + Math.sin(T * .5 + i) * .9, mN[1] - 2 + Math.sin(q) * r - 3, z, 13 + 8 * hash(i), 9 + 6 * hash(i * 2), 2, .85, i); } for (let i = 0; i < 12; i++) fx.chama(mN[0] + (i - 5.5) * 2.6 + Math.sin(T * .6 + i), mN[1] - 11 + (i % 3) * 2.2, mN[2] + 6 + (i % 2) * 2, 13, 9, 2, .9, i + 50);
  if (k > .05) for (const q of [-1, 1]) { const e = ponto('cabeca', q * .45, 15.8, 1.62); for (let i = 0; i < 7; i++) fx.fagulha(e.x + q * .02 * i, e.y, e.z + .05 * i); fx.risco(e.x + 1.6 * k, e.y, e.z + .2, 1, 0, 0, 3.2 * k, .05, '#ff8a30', 1.6 * k); } }, { desc: 'Dois olhos em brasa acendem entre as nuvens', bloom: .28 });
// ================= 12. "Ele fechou as asas e mergulhou direto na Nina!" (39,02–41,25) =================
const mD = T => T < 39.5 ? mv(mN, [mN[0], mN[1] + 2.5, mN[2]], sm(ra(39.0, 39.5, T))) : mv([mN[0], mN[1] + 2.5, mN[2]], [.6, 13.6, -6.0], .35 * ra(39.5, 41.75, T) + .65 * easeIn(ra(39.5, 41.75, T)));
S(39.02, 41.25, 'm', 'laranja', [
  { palavra: 'fechou', t: 39.15, pos: [13, 37, -17], look: T => mD(T), f: 62, deriva: .16, wide: true },
  { palavra: 'mergulhou', t: 39.88, viagem: .5, pos: T => { const m = mD(T); return [m[0] + 7, m[1] + 15, m[2] - 25]; }, look: T => { const m = mD(T); return mv(m, [1, 0, 3], .30); }, f: 60, deriva: .10, wide: true },
  { palavra: 'Nina', t: 40.6, viagem: .5, pos: [3.3, 1.7, 8.8], look: T => mv([1, 2.6, 3], mD(T), .34), f: 66, deriva: .16, wide: true }], (T, fx) => {
  const k = sm(ra(39.1, 39.6, T)), a = ra(40.9, 41.5, T); monstro(T < 39.5 ? soma(mistPre(PRE.voo, PRE.mergulho, k), bate(T, 1.2, 14 * (1 - k))) : mistPre(PRE.mergulho, PRE.garras, sm(a)), { c: mD(T), ry: .10, rx: lerp(lerp(.1, 1.05, k), .25, sm(a)), olho: 6 }); ninaCena(T, { expr: ex(T, 'horrorizado', 40.6, 'gritando') }); povoJoelho(T, (x, z) => Math.hypot(x - 2, z - 5) < 4.2); if (T < 39.5) nuvens(fx, T, [mN[0], mN[1] + 8, mN[2] - 10], 14, 26, .8, 2);
  const m = mD(T); if (T > 39.5) for (let i = 0; i < 40; i++) { const q = i * 2.4, r = 3 + 8 * hash(i); fx.risco(m[0] + Math.cos(q) * r, m[1] + 4 + Math.sin(q) * r * .6 - 10 * hash(i * 3), m[2] + Math.sin(q) * r - 8 * hash(i * 5), -.06, .68, -.74, 5, .06, '#ffe6c8', .6); } }, { sfx: 'whoosh', desc: 'O monstro fecha as asas e mergulha na Nina', bloom: .14 });
// ================= 13. "Eu agarrei minha irmã e o vento nos derrubou. O espelho deslizou... as garras desciam" (41,25–45,7) =================
const mG = T => [.6 + .5 * Math.sin(T * 1.3), lerp(13.6, 17.5, sm(ra(41.8, 42.8, T))) - 2.6 * ra(43.8, 45.7, T), -6 - 1.0 * sm(ra(41.8, 42.8, T)) + 1.6 * ra(44, 45.7, T)];
const mEsp = T => mv([1.6, 2.2, 4.4], [-4.2, .16, 9.0], easeOut(ra(42.35, 44.3, T))); const abraco = (T, k) => {   // k: 0 de pé, 1 derrubados
  const c = mv([1.5, 0, 3.0], [2.0, 0, 5.4], easeOut(k)); P('leo', { T, x: c[0], z: c[2], ry: lerp(-1.1, -.2, k), expr: ex(T, 'protagonista_bravo', 42.0, 'protagonista_medo', 44.5, 'protagonista_espanto') }, { lL: lerp(1.1, 1.42, k), lR: lerp(.2, 1.5, k), y: lerp(-.8, -1.45, k), lean: lerp(.45, .8, k), aL: [-1.3, -.55], aR: [-1.3, -.55], head: [lerp(.1, -.35, k), .2 * Math.sin(T * 6), 0] });
  P('nina', { T, x: c[0] - 1.15 + .35 * k, z: c[2] + 1.05, ry: lerp(1.6, 2.6, k), expr: ex(T, 'gritando', 42.6, 'chorando_alto', 44.5, 'desesperado') }, { lL: 1.42, lR: 1.5, y: -1.07, lean: .30, aL: [-1.2, -.2], aR: [-1.2, -.2], head: [.1, 0, 0] }); };
S(41.25, 45.7, 'm', 'laranja', [
  { palavra: 'agarrei', t: 41.48, pos: [6.6, 2.7, 10.2], look: [1.2, 2.6, 3.0], f: 58, deriva: .2 },
  { palavra: 'vento', t: 42.2, viagem: .55, pos: [-5.2, 2.8, 13.2], look: T => mv([2.6, 2.2, 4.6], mG(T), .30), f: 72, deriva: .12, wide: true },
  { palavra: 'espelho', t: 43.4, viagem: .7, pos: [-7.8, 2.3, 13.4], look: T => { const p = mEsp(T); return [p[0] + 1.6, .8, p[2] - .8]; }, f: 60, deriva: .14 },
  { palavra: 'garras', t: 44.82, viagem: .65, pos: [-6.6, 2.9, 17.2], look: T => mv([-.6, .6, 6.5], mG(T), .36), f: 68, deriva: .12, wide: true }], (T, fx) => {
  const j = ra(41.25, 41.55, T), k = ra(42.2, 42.7, T); if (T < 41.55) { const p = mv([7.6, 0, 0], [2.0, 0, 3.0], j); P('leo', { T, x: p[0], z: p[2], y: 1.0 * Math.sin(PI * j), ry: face(7.6, 0, 2, 3), expr: 'protagonista_bravo' }, { aL: [-1.7, .25], aR: [-1.7, .25], lean: .7, lL: .6, lR: 1.0, head: [-.45, 0, 0] }); ninaCena(T, { expr: 'gritando' }); } else abraco(T, k);
  if (T < 42.35) nasCostas(L.leo); else { const u = ra(42.35, 42.9, T), p = mEsp(T), s = (T - 42.35) * 2.4 * Math.exp(-(T - 42.35) * .9); espelho([p[0], p[1] + 1.4 * Math.sin(PI * u) * (1 - u), p[2]], [0, Math.sin(PI / 2 * u) + .02, -(1 - u)], [Math.sin(s + .4), 0, -Math.cos(s + .4)]); if (T < 44.3) for (let i = 0; i < 14; i++) fx.po(p[0] + (hash(i) + T * 3 % 1) * 2.2, .2 + .5 * hash(i * 3), p[2] - (hash(i * 5)) * 2.2); }
  monstro(soma(T < 41.9 ? mistPre(PRE.mergulho, PRE.garras, sm(ra(40.9, 41.5, T))) : PRE.garras, bate(T, 1.5, T > 41.75 ? 34 : 8)), { c: T < 41.8 ? mD(T) : mG(T), ry: .10, rx: .25, olho: 5 }); povoJoelho(T, (x, z) => z > 1.5 || Math.hypot(x - 4.5, z - 2) < 3.5 || Math.hypot(x + 3, z - 4) < 4.5); if (T > 41.8) { vento(fx, T, [.6, 0, -2], 60, 18); poeira(fx, T, [.8, 0, -1], 60, 14); } }, { sfx: 'whoosh', desc: 'Léo protege a Nina, o vento derruba os dois e o espelho desliza', tremor: [{ t: 41.8, d: .8, a: .04 }], bloom: .1 });
// ================= 14. "Meu pai atravessou a praça correndo e gritou. Erga o espelho, Léo!" (45,7–49,25) =================
const zp = T => T < 47.15 ? 46 - 17 * (T - 45.7) : 46 - 17 * 1.45 - 2.2 * easeOut(ra(47.15, 47.55, T)); const pegaEsp = T => sm(ra(48.45, 48.95, T));
S(45.7, 49.25, 'm', 'laranja', [
  { palavra: 'pai', t: 45.95, pos: [2.4, 1.6, 13.5], look: T => [0, 3.4, zp(T)], f: 54, deriva: .10 },
  { palavra: 'gritou', t: 47.1, viagem: .5, pos: [-2.6, 3.8, 13.6], look: [.1, 4.2, 19.5], f: 68, deriva: .16 },
  { palavra: 'espelho', t: 48.38, viagem: .65, arco: [-2.5, .5, 0], pos: [-7.4, 2.8, 14.2], look: [-2.9, 1.9, 7.8], f: 66, deriva: .14 }], (T, fx) => {
  const r = T < 47.15; P('pai', { T, x: .1, z: zp(T), ry: PI, expr: ex(T, 'desesperado', 47.1, 'gritando'), viseme: T > 48 ? fala(T, 48.0, 49.1) : undefined }, r ? M.corre(T, 2.9) : { lL: -.35, lR: .4, lean: .20, aR: [-1.75 + .12 * Math.sin(T * 13), .25], aL: [-2.2 + .1 * Math.sin(T * 11), .45], head: [-.12, 0, 0] });
  const k = pegaEsp(T), a = sm(ra(47.6, 48.2, T)); P('leo', { T, x: lerp(2, -2.3, a), z: lerp(5.4, 7.0, a), ry: lerp(-.2, face(-2.3, 7, -4.2, 9), a), expr: ex(T, 'protagonista_espanto', 48.3, 'protagonista_bravo') }, { lL: 1.42, lR: 1.5, y: -1.45, lean: lerp(.6, .55, a), aL: [-1.2, .05], aR: [-1.2, .05], head: [-.2, 0, 0] }); P('nina', { T, x: 1.4, z: 6.6, ry: 2.6, expr: 'chorando_alto' }, { lL: 1.42, lR: 1.5, y: -1.07, lean: .3, aL: [-1.5, -.2], aR: [-1.5, -.2], head: [.2, 0, 0] });
  const p = mEsp(T); espelho([p[0] + .25 * k, p[1] + 1.1 * k, p[2] - .2 * k], [-.3 * k, 1, .55 * k], [Math.sin(.9), 0, -Math.cos(.9)]); monstro(soma(PRE.garras, bate(T, 1.5, 34)), { c: mG(T), ry: .1, rx: .25, olho: 5 }); povoJoelho(T, (x, z) => z > 1.5); vento(fx, T, [.6, 0, 0], 40, 20); if (T > 47.1) poeira(fx, T, [0, 0, 18.5], 24, 4, .6); }, { sfx: 'whoosh', desc: 'O pai corre pela estrada e grita', tint: null });
// ================= 15. flashback: "Há trinta anos fui eu quem olhou! Seu avô fez o monstro encarar o próprio rosto!" (49,25–53,0) =================
const mF = T => mv([-1, 34, -32], [0, 14.2, -11.5], easeOut(ra(49.25, 51.5, T)));
const avoErgue = (T, k) => { P('avo', { T, x: 0, z: -.6, ry: PI, expr: ex(T, 'determinado', 51.6, 'furioso') }, ERGUE(T, k)); const p = [0, lerp(3.2, 7.1, k), lerp(-1.6, -1.5, k)]; return p; };
S(49.25, 53.0, 'm', 'laranja', [
  { palavra: 'trinta', t: 49.45, pos: [-2.8, 2.0, -3.2], look: [.4, 3.1, 4.0], f: 56, deriva: .16 },
  { palavra: 'olhou', t: 50.22, viagem: .6, pos: [4.8, 1.6, 10.4], look: T => mv([0, 3, 2], mF(T), .40), f: 64, deriva: .12, wide: true },
  { palavra: 'avô', t: 51.08, viagem: .55, pos: [-5.6, 2.0, 5.6], look: [.3, 7.4, -4.6], f: 68, deriva: .14, orb: .08, wide: true },
  { palavra: 'rosto', t: 52.15, viagem: .6, pos: [3.9, 8.0, 2.4], look: T => { const m = mF(T); return [m[0] - .4, m[1] + 1.2, m[2] + 3]; }, f: 58, deriva: .14, wide: true }], (T, fx) => {
  P('paik', { T, x: .6, z: 4.2, ry: PI - .1, expr: ex(T, 'espanto', 50.3, 'meme_pavor') }, T < 50.9 ? OLHACEU(T) : { lL: 1.42, lR: 1.5, y: -1.07, lean: .1, aL: [-1.5, .4], aR: [-1.5, .4], head: [-.3, 0, 0] }); if (T < 50.15) P('paik', { T, x: .6, z: 4.2, ry: PI + .25, expr: 'espanto' }, OLHACEU(T));
  const k = sm(ra(50.75, 51.2, T)); if (T > 50.3) { const p = avoErgue(T, k); espelho(p, [0, .42, -1], [0, 1, .42], { rach: false, luz: .15 * k }); if (T < 50.9) P('avo', { T, x: lerp(-6, 0, sm(ra(50.3, 50.85, T))), z: -.6, ry: PI * .75, expr: 'determinado' }, M.corre(T, 2.8)); }
  const f = sm(ra(51.7, 52.0, T)); monstro(soma(mistPre(T < 51.0 ? mistPre(PRE.mergulho, PRE.garras, sm(ra(50.4, 51.0, T))) : PRE.garras, PRE.encara, f), bate(T, 1.3, 24)), { c: mF(T), rx: lerp(.8, .22, sm(ra(50.3, 51.2, T))), olho: 5 }); vento(fx, T, [0, 0, -4], 40, 18); poeira(fx, T, [0, 0, -5], 40, 13); povoJoelho(T, (x, z) => Math.hypot(x, z) < 5.4 || z > 1); }, { sfx: 'whoosh', grade: 'flash', memory: true, desc: 'Flashback: o avô ergue o espelho entre o menino e o monstro', flash: T => 1 - ra(49.25, 49.5, T), bloom: .1 });
// ================= 16. "O vidro rachou, e ele foi levado no meu lugar!" (53,0–55,37) =================
const mL = T => T < 54.0 ? mv(mF(53), [.3, 12.2, -7.5], sm(ra(53.1, 53.9, T))) : mv([.3, 12.2, -7.5], [4, 52, -30], easeIn(ra(54.0, 55.6, T)) * .6 + .4 * ra(54.0, 55.6, T));
S(53.0, 55.37, 'm', 'laranja', [
  { palavra: 'vidro', t: 53.12, pos: [-3.6, 9.0, -6.4], look: [.2, 6.9, -1.4], f: 56, deriva: .16 },
  { palavra: 'levado', t: 54.15, viagem: .6, arco: [-3, 0, 2], pos: [5.4, 1.8, 12.2], look: T => mv([0, 4, 1], mL(T), .52), f: 68, deriva: .08, wide: true }], (T, fx) => {
  const cr = T > 53.32, g = T > 54.0; if (!g) { avoErgue(T, 1); espelho([0, 7.1 - .25 * Math.sin(PI * ra(53.3, 53.6, T)), -1.5], [0, .42, -1], [0, 1, .42], { rach: cr, luz: cr ? .6 * (1 - ra(53.32, 53.7, T)) : .1 }); } else { const u = ra(54.0, 54.7, T); espelho([1.6 * u, lerp(7.1, .16, u * u), lerp(-1.5, 1.4, u)], [0, lerp(.42, 1, u), -(1 - u)], [Math.sin(u * 3), .2 * (1 - u), -Math.cos(u * 3)], { rach: true }); }
  if (cr && T < 54.1) for (let i = 0; i < 40; i++) { const d = T - 53.32; fx.caco(.4 + (hash(i) - .5) * 2 * (1 + d * 4), 7.4 + (hash(i * 3) - .3) * 5 * d * 2 - 9 * d * d, -1.8 - hash(i * 5) * 7 * d, i + T * 9, i * 2 + T * 7, .10 + .16 * hash(i * 7)); }
  monstro(soma(mistPre(PRE.garras, PRE.agarra, sm(ra(53.8, 54.2, T))), bate(T, 1.7, 30)), { c: mL(T), rx: lerp(.45, -.1, ra(53.9, 54.4, T)), ry: .4 * ra(54, 55, T), olho: 5 }); if (g) presa(L.avo, T, 'avo'); P('paik', { T, x: .9, z: 5.0, ry: PI - .3, expr: 'chorando_alto' }, { lL: -.2, lR: .25, aR: [-2.5 + .1 * Math.sin(T * 9), .15], aL: [-2.2, .35], head: [-.35, 0, 0], lean: -.05 }); povoJoelho(T, (x, z) => Math.hypot(x, z) < 5.4 || z > 1); vento(fx, T, [0, 0, -4], 40, 18); poeira(fx, T, [0, 0, -5], 30, 13); }, { grade: 'flash', memory: true, desc: 'O vidro racha e o avô é levado', flash: T => T > 53.3 ? .55 * (1 - ra(53.32, 53.55, T)) : 0, tremor: [{ t: 53.32, d: .4, a: .05 }], bloom: .12 });
// ================= 17. "De olhos fechados, ergui o espelho gigante para o céu" (55,37–57,75) =================
const mC = T => mv([-2, 32, -26], [0, 16.4, -8.2], T < 58.2 ? easeOut(ra(56.6, 58.2, T)) : 1);
const erguido = (T, k, luz = 0, o = {}) => { P('leo', { T, x: 0, z: 4, ry: PI, expr: o.expr || 'olhos_fechados', blink: false }, ERGUE(T, k), { head: [.05, 0, 0] }); if (!o.frente) { } espelho([0, lerp(1.35, 7.25, k), lerp(2.7, 3.5, k)], [0, lerp(.1, .62, k), -1], [0, 1, lerp(.1, .62, k)], { s: 1.15, luz, refl: o.refl }); P('nina', { T, x: .5, z: 6.5, ry: PI - .2, expr: ex(T, 'olhos_fechados', 61, 'surpreso_feliz') }, { aL: [-1.45, -.25], aR: [-1.45, -.25], lean: .12, head: [.12, 0, 0] }); P('pai', { T, x: -9.0, z: 4.4, ry: face(-9, 4.4, 0, 3), expr: ex(T, 'desesperado', 61, 'chocado') }, { aL: [-1.2, .5], aR: [-1.2, .5], lean: .1, lL: -.2, lR: .25, head: [-.1, 0, 0] }); };
S(55.37, 57.75, 'm', 'laranja', [
  { palavra: 'olhos', t: 55.5, pos: [1.5, 5.2, -1.4], look: [0, 4.55, 4], f: 52, deriva: .18 },
  { palavra: 'ergui', t: 56.3, viagem: .6, pos: [-4.4, 1.5, -2.2], look: [.1, 5.0, 4], f: 64, deriva: .12, orb: .08 },
  { palavra: 'céu', t: 57.25, viagem: .6, arco: [-3, 2, 0], pos: [-6.2, 3.2, 12], look: T => mv([0, 7, 3.5], mC(T), .45), f: 68, deriva: .14, wide: true }], (T, fx) => {
  erguido(T, sm(ra(56.05, 56.55, T)), .2 * ra(56.5, 57.5, T)); vento(fx, T, [0, 0, 2], 46, 18); poeira(fx, T, [0, 0, 0], 40, 13); povoJoelho(T, (x, z) => z > 0 || Math.hypot(x, z) < 5); if (T > 56.5) monstro(mistPre(PRE.mergulho, PRE.garras, sm(ra(57.2, 57.8, T))), { c: mC(T), rx: lerp(.95, .35, sm(ra(57.2, 57.9, T))), olho: 6 }); }, { desc: 'Léo de olhos fechados ergue o espelho' });
// ================= 18. "O monstro encarou os próprios olhos e congelou no ar!" (57,75–61,4) =================
const mZ = T => T < 59.1 ? mv(mC(T), [0, 14.6, -6.8], sm(ra(58.0, 58.9, T))) : [0, 14.6 + .12 * Math.sin(T * 40) * (1 - ra(59.2, 60, T)), -6.8];
S(57.75, 61.4, 'm', 'laranja', [
  { palavra: 'monstro', t: 57.9, pos: [2.9, 4.2, 10.6], look: T => mv([0, 7, 3.5], mZ(T), .62), f: 66, deriva: .14, wide: true },
  { palavra: 'olhos', t: 58.75, viagem: .6, pos: [1.5, 8.2, -5.0], look: [.05, 7.3, 3.5], f: 42, deriva: .12 },
  { palavra: 'congelou', t: 59.2, viagem: .45, pos: [8.2, 11.5, 6.0], look: [0, 14.8, -6.5], f: 60, deriva: .06, orb: .32, wide: true },
  { palavra: 'ar', t: 60.3, viagem: .7, pos: [-8.2, 3.6, 12.5], look: [0, 9.6, -2.5], f: 68, deriva: .10, orb: .22, wide: true }], (T, fx) => {
  const g = sm(ra(59.1, 59.45, T)), refl = T > 58.3 && T < 59.1; erguido(T, 1, refl ? 0 : .25 + .5 * g, { refl }); const e = sm(ra(58.0, 58.6, T)); monstro(T < 59.1 ? soma(mistPre(PRE.garras, PRE.encara, e), bate(T, 1.4, 20)) : mistPre(PRE.encara, PRE.congela, sm(ra(59.1, 59.35, T))), { c: mZ(T), rx: lerp(.35, .30, e), olho: T < 59.1 ? 6 : 3, gelo: g }); povoJoelho(T, (x, z) => z > 0 || Math.hypot(x, z) < 5 || Math.hypot(x - 5, z) < 3.5, i => T > 59.6 && i % 2 ? 'chocado' : 'olhos_fechados');
  if (g < 1) { vento(fx, T, [0, 0, 0], 40, 18); } if (T > 59.1) { const m = mZ(T); for (let i = 0; i < 70; i++) { const a = i * 2.4 + T * .35, r = 5 + 9 * hash(i); fx.brilho(m[0] + Math.cos(a) * r, m[1] - 9 + 20 * hash(i * 3), m[2] + Math.sin(a) * r); } for (let i = 0; i < 26; i++) fx.po(Math.cos(i) * 9 * hash(i * 2) + 0, .4 + 5 * hash(i * 5), Math.sin(i) * 9 * hash(i * 2)); } }, { sfx: 'whoosh', desc: 'O monstro vê os próprios olhos e congela no ar', flash: T => T > 59.1 ? .5 * (1 - ra(59.12, 59.4, T)) : 0, bloom: .14 });
// ================= 19. "SHIIING! BUUUM! Ele sumiu nas nuvens para sempre" (61,4–64,3) =================
const mX = T => T < 62.12 ? [0, 14.6, -6.8] : mv([0, 14.6, -6.8], [7, 118, -84], Math.pow(ra(62.12, 63.75, T), .8));
S(61.4, 64.3, 'm', T => ['laranja', 'dia', sm(ra(62.5, 63.5, T))], [
  { palavra: 'shiing', t: 61.48, pos: [12.5, 3.4, 7.0], look: [0, 10.0, -2.2], f: 70, deriva: .12, wide: true },
  { palavra: 'buuum', t: 62.14, viagem: .45, pos: [-4.6, 2.8, 14.5], look: T => mv([0, 8, 0], mX(T), .45 * (1 - .6 * ra(62.3, 63.2, T))), f: 68, deriva: -.10, wide: true },
  { palavra: 'nuvens', t: 63.2, viagem: .65, pos: [3.6, 1.9, 12.6], look: [1.2, 13.5, -14], f: 66, deriva: .12, wide: true }], (T, fx) => {
  const k = ra(61.45, 61.75, T), b = T > 62.12; erguido(T, b ? 1 - .35 * sm(ra(63, 63.6, T)) : 1, b ? 2 * (1 - ra(62.2, 62.8, T)) : 3 * k, { expr: T > 62.9 ? 'protagonista_espanto' : 'olhos_fechados' }); const m = mX(T); monstro(b ? soma(PRE.mergulho, { braco: [40], cabeca: [60], perna: [-30 + 20 * Math.sin(T * 20)] }) : PRE.congela, { c: m, rx: b ? -1.1 - (T - 62.12) * 5 : .30, rz: b ? (T - 62.12) * 4 : 0, olho: 3, gelo: 1 - ra(62.12, 62.3, T), s: 1 });
  const o = [0, 7.4, 3.2]; if (T > 61.45 && T < 62.9) { const d = V3(0, 13.2, -5.6).sub(V3(...o)), q = 1 - ra(62.5, 62.9, T); for (let i = 0; i < 30; i++) { const a = i * 2.4, r = (i % 6) * .2; fx.risco(o[0] + Math.cos(a) * r + d.x * 1, o[1] + Math.sin(a) * r + d.y * (b ? 5 : 1.15) * k, o[2] + d.z * (b ? 5 : 1.15) * k, d.x, d.y, d.z, d.length() * (b ? 5 : 1.15) * k, (.5 - r * .28) * q + .02, i % 3 ? '#fff2c0' : '#ffd060', .55 * q); } }
  if (b && T < 63.4) { const u = ra(62.12, 63.0, T), R = 3 + 46 * easeOut(u); for (let i = 0; i < 90; i++) { const a = i / 90 * 6.283; fx.risco(Math.cos(a) * R, 14.6 + Math.sin(a) * R * .12, -6.8 + Math.sin(a) * R, -Math.sin(a), 0, Math.cos(a), R * .08, .30 * (1 - u), '#fff0c8', 1.5 * (1 - u)); } for (let i = 0; i < 130; i++) { const a = i * 2.4, e = hash(i * 3) * 2 - 1, r = (4 + 30 * hash(i)) * easeOut(u); fx.fagulha(Math.cos(a) * r, 14 + e * r * .8, -6.8 + Math.sin(a) * r); } }
  if (T > 62.1) poeira(fx, T, [0, 0, 0], 70, 22); povo(T, i => T < 62.9 + .03 * i ? KN(T, i) : { ...M.idle(T + i), head: [-.4, 0, 0] }, i => T < 62.9 ? 'olhos_fechados' : i % 2 ? 'feliz' : 'chocado', (x, z) => z > 0 || Math.hypot(x, z) < 5); }, { sfx: 'whoosh', desc: 'O reflexo explode em luz e atira o monstro para as nuvens', ono: [{ t: 61.44, d: .62, txt: 'SHIIING!', cor: '#FFF1A8', y: .2 }, { t: 62.12, d: .62, txt: 'BUUUM!', cor: '#FF8A1F', y: .2 }], flash: T => T < 62.12 ? .25 * ra(61.95, 62.12, T) : .85 * (1 - ra(62.12, 62.45, T)), tremor: [{ t: 62.12, d: .9, a: .08 }], bloom: .2 });
// ================= 20. "Meu pai nos abraçou: Você honrou seu avô" (64,3–67,3) =================
S(64.3, 67.3, 'm', 'tarde', [
  { palavra: 'pai', t: 64.48, pos: [4.6, 4.4, 14.6], look: [0, 3.0, 3.6], f: 54, deriva: .16, orb: -.06 },
  { palavra: 'honrou', t: 65.95, viagem: .9, arco: [0, .4, .6], pos: [-1.6, 3.5, 12.6], look: [.15, 2.9, 3.6], f: 58, deriva: .13, orb: .05 },
  { palavra: 'avô', t: 66.55, viagem: .5, pos: [7.6, 3.0, 7.8], look: [6.1, 2.2, 2.6], f: 54, deriva: .12 }], (T, fx) => {
  const k = sm(ra(64.3, 64.8, T)), b_ = .05 * Math.sin(T * 3); P('pai', { T, x: 0, z: 3.2, ry: 0, expr: ex(T, 'chorando_alto', 65.5, 'choro', 66.1, 'aliviado'), viseme: fala(T, 65.7, 66.7) }, { lL: 1.42, lR: 1.5, y: -1.35, lean: .02, aL: [-.35 * k, lerp(1.5, .85, k) + b_], aR: [-.35 * k, lerp(1.5, .85, k) + b_], head: [-.04, -.25 * sm(ra(65.5, 65.9, T)), .05] });
  P('leo', { T, x: lerp(3.4, 1.95, k), z: 4.35, ry: lerp(-1.4, -.45, k), expr: ex(T, 'protagonista_choro', 65.5, 'aliviado', 66.1, 'feliz') }, { lL: 1.42, lR: 1.5, y: -1.45, lean: .02, side: .10 * k, aL: [-.5, .1], aR: [-.9, -.15], head: [-.02, .25, .16 * k] }); P('nina', { T, x: lerp(-3.2, -1.75, k), z: 4.3, ry: lerp(1.4, .45, k), expr: ex(T, 'choro', 65.1, 'feliz') }, M.idle(T), { aL: [-.9, -.15], aR: [-.4, .1], side: -.08 * k, head: [-.02, -.2, -.16 * k] });
  espelho([6.2, 2.15, 2.3], [.30, .20, 1], [0, 1, -.2]); for (let i = 0; i < 40; i++) fx.brilho((hash(i) - .5) * 22, mod(hash(i * 3) * 9 + T * .5, 9), -4 + 16 * hash(i * 7)); povo(T, i => i % 2 ? M.cheer(T + i * .2) : M.idle(T + i), 'feliz', (x, z) => z > -3); }, { grade: 'quente', desc: 'O pai abraça os dois; o espelho rachado ao lado', bloom: .1 });
// ================= 21. "E ninguém mais riu do meu espelho" (67,3–68,65) =================
S(67.3, 68.7, 'e', 'dia', [
  { palavra: 'ninguém', t: 67.42, pos: [2.4, 2.4, -47.5], look: [0, 4.6, -57], f: 60, deriva: .12 },
  { palavra: 'espelho', t: 68.2, viagem: .55, pos: [-3.0, 4.2, -46.5], look: [.1, 4.2, -55], f: 56, deriva: .14, orb: -.1 }], (T) => {
  const y = EY(); P('leo', { T, x: 0, y, z: -57 + 2.2 * (T - 67.3), ry: 0, expr: ex(T, 'protagonista_confiante', 68.0, 'protagonista_gargalhada') }, M.walk(T, 1.4, .5), { lean: -.04, head: [-.05, 0, 0] }); nasCostas(L.leo); P('rui', { T, x: -5.0, y, z: -54.4, ry: face(-5, -54.4, 0, -52), expr: 'surpreso_feliz' }, M.cheer(T)); P('lara', { T, x: 5.2, y, z: -56, ry: face(5.2, -56, 0, -52), expr: 'feliz' }, M.cheer(T + .5)); turma(T, i => i % 4 ? 'feliz' : 'sorriso', i => M.cheer(T + i * .21)); }, { desc: 'A escola aplaude o Léo e o espelho' });
