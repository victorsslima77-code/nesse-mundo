// "O seletor travado: o filme" — planos do filme (30 fps, 16:9). Tempos do filme (words.json). Reaproveita a encenação do curta (base.js).
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1 } from './core.js';
import { CAST as L, CROWD, pose, M, mix, setSel, setTrava, noColo, corKid, handW } from './cast.js';
import { SETS, POTES } from './sets.js';
import * as B from './base.js';
export { setupCast } from './cast.js';
const { rota, sm, P, ex, fala, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL } = B;
export const DUR = 523.73, SHOTS = [], ABRE = true;
// o.ot(T) = tempo do curta usado pelas funções reaproveitadas (ponte, queda...); o.crac = instante em que a trava quebra
function S(t0, t1, set, alvos, act, o = {}) { const [cam, K] = rota(alvos, o); SHOTS.push(Object.assign({ t0, t1, set, cam, alvos: K, act: (lt, u, d, s, T) => act(T, s.fx, lt) }, o)); }
export function resetFx(set, T, sh) { B.resetFx(set, sh?.ot ? sh.ot(T) : 0, sh?.crac !== undefined ? (sh.ot ? sh.ot(sh.crac) : 0) : 1e9); }
// ================= CAP 1 — O CADEADO =================
// 1. plano-sequência: o mundo inteiro voa no 10; o Léo parado, com o "1" e o cadeado
const pass = (T, fx, o = {}) => { for (let i = 0; i < 44; i++) { const z = 34 + mod(fil(i) * 14 + (i % 6) * 5.1 + T * 40, 100); const x0 = raia(i), x = Math.abs(x0) < 5 ? Math.sign(x0) * 5.6 : Math.abs(x0) < 8 ? Math.sign(x0) * 8.2 : x0 * 1.1; if (o.livre && o.livre(x, z, T)) continue; corre(fx, i, x, 0, z, 1, T, i % 4 === 1 ? 'gargalhada' : 'sorriso', 10, 7, 18); } };
S(0, 4.28, 'p', [
  { palavra: 'neste', t: -0.2, pos: [1.2, 2.0, 121.5], look: [0.5, 3.3, Z0], f: 46, deriva: 1.0 },
  { palavra: 'mundo', t: 0.16, viagem: 0.45, pos: [2.5, 2.3, Z0 + 7.6], look: [1.5, 3.2, Z0], f: 44, deriva: 0.14, orb: 0.05 },
  { palavra: 'seletor', t: 1.46, viagem: 0.75, pos: [3.2, 3.0, 109.4], look: [4.8, 2.35, 104.6], f: 40, deriva: 0.12 },
  { palavra: 'cinto', t: 2.40, viagem: 0.7, arco: [0, 1.2, 0], pos: [2.2, 7.2, 113.5], look: [8.0, 2.0, 150], f: 52, deriva: 0.2, wide: true },
  { palavra: 'cadeado', t: 3.46, viagem: 0.7, pos: [-0.9, 2.95, Z0 + 3.3], look: [-0.2, 2.2, Z0 + 0.6], f: 36, deriva: 0.16 }], (T, fx) => {
  pass(T, fx, { livre: (x, z, t) => (x > 0 && x < 9 && t < 2.1 && z > 101) || (x < 0 && x > -7 && t > 2.6 && z > 104 && z < 122) || (Math.abs(x) < 9 && t < 0.9 && z > 112) });
  P('leo', { T, x: 0, z: Z0, expr: ex(T, 'protagonista_medo', 1.0, 'triste', 2.9, 'protagonista_durao') }, M.idle(T), T > 3.0 ? { aL: [0, 0.12], aR: [0, 0.12], head: [0.35, 0, 0] } : { aL: [0.02, 0.06], aR: [0.02, 0.06], head: [0.05, 0.1 * Math.sin(T * 2), 0] });
  if (T < 0.9) for (const [n, sx, dz] of [['caio', -1, 0], ['beto', 1, -1.2]]) { const z = 104.5 + dz + 36 * T; P(n, { T, x: sx * 4.9 + (sx > 0 ? 1.2 : 0), z, expr: 'gargalhada' }, M.sprint(T + (sx > 0 ? 0.125 : 0.01), 4.2)); setSel(L[n], 10); fx.rastro(sx + 40, sx * 5.1, 0, z, 0, 1, 26, '#39ff88', 12); }
  const n = Math.round(lerp(1, 9, clamp((T - 1.35) / 0.6))), sai = T > 2.05, z = sai ? 104 + 31 * (T - 2.05) ** 1.05 : 104;
  P('nina', { T, visible: T > 0.75, x: 5 + 2.2 * sm((T - 2.05) / 0.35), z, expr: ex(T, 'travesso', 1.9, 'gargalhada') }, sai ? M.sprint(T) : M.dial(T, 1.3, 14)); setSel(L.nina, n); if (sai) fx.rastro(99, 8, 0, z, 0, 1, 16, '#ff7ab0', 9); },
  { livre: true, sfx: '', desc: 'A turma voa no 10; o Léo parado com o 1 e o cadeado' });
// 2. o dia da ponte: Tobias cai
const OQ = T => T - 4.28 + 65.0;
S(4.28, 5.92, 'p', [
  { palavra: 'irmão', t: 4.4, pos: [3.4, 17.0, -2.6], look: [0, 13.0, 4.0], f: 50, deriva: 0.14 },
  { palavra: 'caiu', t: 5.1, viagem: 0.5, pos: [2.2, 21.0, 4.5], look: T => [0, Math.max(-5, B.yCai(Math.max(OQ(T), B.T_CAI)) + 1), 0.6], f: 54, deriva: 0.06, wide: true }], (T, fx) => B.quedaTob(OQ(T), fx), { ot: OQ, livre: true, light: 'frente', sfx: 'whoosh', tremor: [{ t: 4.45, d: 0.4, a: 0.03 }], desc: 'O dia em que o Tobias caiu da ponte' });
// 3. "eu descobri quem me trancou": Léo agarra o cadeado + título
S(5.92, 8.66, 'p', [
  { palavra: 'descobri', t: 6.2, pos: [-1.6, 2.9, ZL - 4.4], look: [0.1, 3.5, ZL], f: 42, deriva: 0.2 },
  { palavra: 'título', t: 7.45, viagem: 1.0, arco: [0, 1.5, 0], pos: [0, 5.2, ZL - 15], look: [0, 6.2, ZL], f: 50, deriva: -0.1, wide: true }], (T, fx) => {
  P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'raiva_contida', 6.6, 'determinado', 7.4, 'protagonista_durao') }, M.dial(T, T < 7.2 ? 0.6 : 0.1, 12), { head: [T < 6.6 ? 0.3 : 0.05, 0, 0] });
  for (let i = 0; i < 26; i++) { const z = 50 + mod(i * 9 - 44 * T, 110), s = i % 2 ? 1 : -1; corre(fx, i, s * (6.4 + (i % 3) * 2.0), 0, z, -1, T, 'sorriso', 10, 6, 18); } }, { light: 'frente', sfx: '', titulo: { t: 7.15, d: 1.5 }, desc: 'Título: O SELETOR TRAVADO — O FILME' });
