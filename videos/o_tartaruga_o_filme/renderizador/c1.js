import * as F from './f.js';
const { S, a, c, fr, frT, sg, k, fala, prop, naMao, pombo, resetFx, lento, bate, N, conta, L, CROWD, M, mix, setSel, corKid, handW, SETS, POTES, B, rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, clamp, lerp, easeOut, hash, noise1 } = F;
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
  { palavra: 'trancou', t: 7.45, viagem: 1.0, arco: [0, 1.5, 0], pos: [0, 5.2, ZL - 15], look: [0, 6.2, ZL], f: 50, deriva: -0.1, wide: true }], (T, fx) => {
  P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'raiva_contida', 6.6, 'determinado', 7.4, 'protagonista_durao') }, M.dial(T, T < 7.2 ? 0.6 : 0.1, 12), { head: [T < 6.6 ? 0.3 : 0.05, 0, 0] });
  for (let i = 0; i < 26; i++) { const z = 50 + mod(i * 9 - 44 * T, 110), s = i % 2 ? 1 : -1; corre(fx, i, s * (6.4 + (i % 3) * 2.0), 0, z, -1, T, 'sorriso', 10, 6, 18); } }, { light: 'frente', sfx: '', desc: 'Léo agarra o cadeado' });
// 4. como funciona: 3 corre, 7 vira vento, 10 ninguém para
const Zd = 92;
const trio = (T, fx) => {
  const p3 = Math.max(0, T - 9.35), p7 = Math.max(0, T - 11.05), p10 = Math.max(0, T - 12.65);
  if (T < 12.6) { P('lia', { T, x: -6.2, z: Zd + 9 * p3, expr: ex(T, 'sorriso', 9.3, 'feliz') }, p3 ? M.run(T, 2.2, .8) : M.dial(T, 1.2, 12)); N('lia', conta(T, 8.75, 1, 3)); }
  if (T < 13.2) { P('caio', { T, x: 0, z: Zd + 24 * p7 ** 1.3, expr: ex(T, 'travesso', 11, 'gargalhada') }, p7 ? M.sprint(T) : T > 10.1 ? M.dial(T, 1.2, 13) : M.idle(T)); N('caio', conta(T, 10.35, 1, 7)); if (p7) { fx.rastro(2, 0, 0, Zd + 24 * p7 ** 1.3, 0, 1, 18, '#59e0ff', 14); vento(fx, T, 0, Zd + 2 + 20 * p7, 3.2, 26, '#bfefff'); } }
  if (T < 13.0) { P('beto', { T, x: 6.2, z: Zd + 60 * p10 ** 1.2, expr: ex(T, 'confiante', 11.9, 'vitorioso', 12.6, 'chocado') }, p10 ? M.sprint(T, 5) : T > 11.8 ? M.dial(T, 1.3, 14) : M.idle(T)); N('beto', conta(T, 12.1, 1, 10)); if (p10) fx.rastro(4, 6.2, 0, Zd + 60 * p10 ** 1.2, 0, 1, 34, '#39ff88', 18); } };
S(8.66, 12.98, 'p', [
  a(8.75, 'três', c([-9.5, 2.5, Zd + 5.6], [-5.9, 2.3, Zd]), 40, { deriva: .1 }),
  a(9.75, 'corre', c([-2.2, 3.6, Zd + 14], [-5.6, 2.9, Zd + 3]), 46, { viagem: .7, deriva: .16 }),
  a(10.6, 'sete', c([2.2, 2.6, Zd + 4.6], [.1, 2.4, Zd]), 40, { viagem: .6 }),
  a(11.4, 'vento', c([-4.2, 2.0, Zd - 5], [1.5, 3.0, Zd + 18]), 52, { viagem: .55, wide: true }),
  a(12.4, 'dez', c([8.6, 2.5, Zd + 4.4], [6.2, 2.4, Zd]), 40, { viagem: .75 })], trio, { sfx: '', desc: 'Três corre, sete vira vento, dez dispara' });
const betoZ = T => 190 - 34 * (T - 12.98);
S(12.98, 15.28, 'p', [
  a(13.05, 'ninguém', { pos: T => [2.4, 2.2, betoZ(T) - 9.5], look: T => [0, 3.4, betoZ(T)] }, 50, { deriva: .04 }),
  a(14.4, 'nem você', { pos: T => [-3.0, 3.6, betoZ(T) - 6.0], look: T => [.2, 4.0, betoZ(T)] }, 44, { viagem: .6, deriva: .06 })], (T, fx) => { const z = betoZ(T);
  P('beto', { T, x: 1.2 * Math.sin(T * 3), z, ry: PI, expr: ex(T, 'desesperado', 14.1, 'meme_grito') }, M.sprint(T, 5), { aL: [-2.5 + .5 * Math.sin(T * 13), .8], aR: [-2.4 - .5 * Math.sin(T * 11), .8], lean: -.12 }); N('beto', 10); fx.rastro(4, 0, 0, z, 0, -1, 24, '#39ff88', 16); for (let i = 0; i < 14; i++) fx.po((hash(i) - .5) * 4, .4, z + 2 + 8 * hash(i * 3));
  for (let i = 0; i < 14; i++) { const s = i % 2 ? 1 : -1; CROWD.add(40 + i, mix(M.idle(T + i), { x: s * (14.5 + (i % 3)), y: .35, z: 100 + i * 7, ry: -s * PI / 2, aL: [-2.4, -.3], aR: [-2.4, -.3] }), i % 3 ? 'chocado' : 'meme_pavor', 3); } }, { sfx: 'whoosh', desc: 'No dez ninguém consegue parar, nem você' });
// 5. Meu nome é Léo
const lx = T => Z0 - 0.5 * (T - 15.28);
S(15.28, 20.1, 'p', [
  a(15.6, 'Léo', c([-2.6, 2.0, Z0 - 7.4], [.6, 3.5, Z0]), 42, { deriva: .16 }),
  a(16.9, 'um', c([.7, 2.9, Z0 - 4.6], [0, 2.3, Z0 - 1.2]), 36, { viagem: .7, deriva: .1 }),
  a(18.2, 'só', c([2.6, 4.2, Z0 - 6.4], [-.2, 4.2, Z0 - 1.6]), 38, { viagem: .75 }),
  a(19.3, 'desde sempre', c([-7, 9.5, Z0 - 15], [1.5, 2.6, Z0 + 4]), 46, { viagem: .95, wide: true, deriva: -.1 })], (T, fx) => {
  P('leo', { T, x: 0, z: lx(T), ry: PI, expr: ex(T, 'protagonista_confiante', 16.6, 'triste', 17.6, 'decepcionado', 18.6, 'protagonista_durao') }, T < 16.4 ? mix(M.idle(T), { aR: [-2.7, .4 + .22 * Math.sin(T * 11)], aL: [0, .1], head: [-.04, 0, .05] }) : lento(T), T > 17.5 && T < 18.6 ? { aL: [-.75, .65], aR: [-.75, .65] } : {});
  for (let i = 0; i < 22; i++) { const s = i % 2 ? 1 : -1, z = 60 + mod(i * 11 - 46 * T, 130); corre(fx, i, s * (6.6 + (i % 3) * 1.9), 0, z, -1, T, 'sorriso', 10, 5, 16); } }, { sfx: '', desc: 'Léo se apresenta e anda no um' });
// 6. atravessando a rua enquanto a cidade vive o dia inteiro
const rx = T => -9 + 1.35 * (T - 20.1);
S(20.1, 25.25, 'p', [
  a(20.3, 'cidade', c([10, 8.5, 80], [-2, 2.2, 60]), 46, { wide: true, deriva: .12 }),
  a(21.9, 'trabalhar', c([-3.0, 2.6, 71], [-5.2, 3.1, 61]), 44, { viagem: .9, deriva: .1 }),
  a(24.2, 'rua', { pos: T => [rx(T) + 5.4, 2.4, 67.5], look: T => [rx(T) - .4, 3.3, 61.5] }, 42, { viagem: .9 })], (T, fx) => {
  P('leo', { T, x: rx(T), z: 61.5, ry: PI / 2, expr: ex(T, 'protagonista_durao', 22.6, 'entediado', 24, 'exausto') }, lento(T), { head: [0, T > 24 ? -.5 : 0, 0] });
  const onda = Math.floor((T - 20.1) / 1.25), ida = onda % 2 ? -1 : 1; for (let i = 0; i < 30; i++) { const u = (T - 20.1 - onda * 1.25) / 1.25, z = 61.5 - ida * (70 - 170 * u + (i % 10) * 5); const x = raia(i) * 1.02; if (Math.abs(x - rx(T)) < 3.1) continue; corre(fx, i + onda * 7, x, 0, z, ida, T, i % 4 ? 'sorriso' : 'gargalhada', 10, 5, 15); } }, { sfx: 'whoosh', desc: 'A cidade vai e volta; o Léo ainda atravessa a rua' });
// 7. pombos e velhinha
S(25.25, 29.35, 'p', [
  a(25.5, 'pombos', { pos: T => [-5.4, 1.1, 92 - .5 * (T - 25.25)], look: T => [-12.6, 1.9, 96 - .5 * (T - 25.25)] }, 42, { deriva: .1 }),
  a(27.6, 'velhinha', { pos: T => [-7.4, 3.6, 87.5], look: T => [-13.2, 3.3, 95.6] }, 40, { viagem: .9, deriva: .12 }),
  a(28.8, 'frente', c([-8.6, 3.0, 86.6], [-14.2, 3.4, 92.8]), 40, { viagem: .6 })], (T, fx, lt, set) => { const z = 97 - .5 * (T - 25.25);
  P('leo', { T, x: -14.4, y: .35, z, ry: PI, expr: ex(T, 'protagonista_durao', 26.0, 'de_olho', 27.2, 'confuso', 28.3, 'protagonista_espanto') }, lento(T), { head: [T < 27 ? .4 : 0, T < 27 ? -.5 : T > 27.4 ? -.45 : 0, 0] });
  for (let i = 0; i < 5; i++) pombo(set, i, -12.2 - .7 * (i % 2), .35, 101.5 + i * 1.5 - 3.3 * (T - 25.25), PI, T);
  const zv = 104 - 4.4 * Math.max(0, T - 26.5); const par = T > 28.35; if (T > 26.4) { P('velha', { T, x: -12.0, y: .35, z: Math.max(zv, 95.4), ry: par ? PI + .9 : PI, expr: ex(T, 'mal_humorado', 28.3, 'bravo') }, par ? M.idle(T) : M.walk(T, 2.6, .4), par ? { aR: [-2.3 + .25 * Math.sin(T * 16), .1], lean: .12 } : { lean: .2 }); N('velha', 2); } }, { sfx: '', desc: 'Pombos ultrapassam o Léo; a velhinha no dois manda sair da frente' });
// 8. mil vezes por dia; mãos fortes
const LX = 2.2, LZ = -50;
S(29.35, 36.28, 'e', [
  a(29.6, 'giro', fr([LX, .1, LZ], -24, 7.2, 1.7, 3.5, .7), 42, { deriva: .12 }),
  a(30.5, 'mil', fr([LX, .1, LZ], 12, 3.6, 2.9, 2.35), 36, { viagem: .7 }),
  a(32.3, 'lugar', fr([LX, .1, LZ], 48, 7.0, 4.6, 3.4), 42, { viagem: .8, orb: .1 }),
  a(34.2, 'mãos', fr([LX, .1, LZ], -10, 5.4, 4.3, 4.1), 38, { viagem: .8 }),
  a(35.3, 'demais', fr([LX + .2, .1, LZ + 1.6], 96, 8.0, 3.6, 3.5), 42, { viagem: .6, arco: [3.5, 1.2, 1] })], (T, fx) => { B.fundoPatio(T, fx); const ap = T > 35.1, kk = k(T, 35.1, 35.25);
  P('leo', { T, x: LX, y: .1, z: LZ, expr: ex(T, 'protagonista_durao', 29.9, 'protagonista_bravo', 31.5, 'dor', 32.5, 'exausto', 33.9, 'protagonista_espanto', 34.9, 'protagonista_confiante', 35.7, 'nervoso_sorrindo') }, ap ? { aR: [-1.42 * kk + bate(T, .05), 0], aL: [0, .1], lean: .05 } : T > 33.7 ? { aL: [-1.75 + .06 * Math.sin(T * 8), -.28], aR: [-1.75 - .06 * Math.sin(T * 8), -.28], head: [.2, .12 * Math.sin(T * 5), 0] } : M.dial(T, T < 31.9 ? 1.7 : .3, T < 31.9 ? 17 : 5));
  setSel(L.leo, 1, T > 29.7 && T < 31.9 ? .1 * Math.sin(T * 17) : 0); const dor = T > 35.5;
  if (T > 34.5) { P('beto', { T, x: lerp(LX - 14, LX, easeOut(k(T, 34.8, 35.2))), y: .1, z: LZ + 3.2, ry: PI, expr: dor ? 'meme_grito' : 'sorriso' }, dor ? { aR: [-1.42 + bate(T, .04), 0], aL: [-2.6, .8 + bate(T, .15)], lean: -.1, lL: -.7 * Math.abs(Math.sin(T * 12)), head: [-.2, bate(T, .1), 0], hip: .12 * Math.abs(Math.sin(T * 12)) } : { aR: [-1.42, 0], aL: [0, .1] }); N('beto', 3); } }, { sfx: 'whoosh', desc: 'Léo gira o seletor mil vezes; as mãos ficam fortes demais' });
// 9. Léo, abre os potes!
const TPO = [39.75, 40.35, 41.45, 40.95, 41.7, 41.85, 41.6];
S(36.28, 42.1, 's', [
  a(36.5, 'Léo', c([5.4, 5.4, 6.4], [-2.8, 3.8, -5]), 46, { deriva: .12 }),
  a(37.3, 'potes', c([-1.6, 4.8, -.4], [-7.7, 4.5, -3.4]), 40, { viagem: .6 }),
  a(38.7, 'todo santo dia', c([3.6, 4.0, 1.4], [-.6, 3.5, -6]), 46, { viagem: .8 }),
  a(39.85, 'picles', { pos: T => [lerp(-4.0, .4, sg(T, 39.8, 1.6)), 4.1, 2.6], look: T => [lerp(-3.7, -.4, sg(T, 39.8, 1.6)), 3.6, -3.4] }, 42, { viagem: .5, deriva: .02 }),
  a(41.6, 'prego', c([2.2, 5.2, 6.0], [-.4, 4.5, -5]), 46, { viagem: .42, deriva: .18 })], (T, fx) => { const p = SETS.s.extra.potes, ax = T < 39.5 ? -.6 : lerp(-3.9, .2, sg(T, 39.6, 1.7));
  TPO.forEach((tp, i) => { const dt = T - tp, q = p[i].userData.tampa; if (dt > 0) { q.position.y = q.userData.p0.y + 7.5 * dt - 5.5 * dt * dt; q.position.x += (hash(i) - .5) * 2.4 * dt; q.rotation.set(dt * 9, dt * 22, dt * 5); if (q.position.y < -1.6) q.position.y = -9; for (let j = 0; j < 8; j++) if (dt < .35) fx.fagulha(p[i].position.x + (hash(j + i) - .5) * 3 * dt, 3.9 + dt * 3 * hash(j * 3), p[i].position.z + (hash(j * 7) - .5) * 3 * dt); } else if (dt > -.22) q.rotation.y = (dt + .22) * 16; });
  const g = Math.sin(T * 26); P('leo', { T, x: ax, z: -7.35, expr: ex(T, 'protagonista_espanto', 37.6, 'protagonista_confiante', 39.4, 'determinado', 41.5, 'protagonista_gargalhada') }, T > 39.4 && T < 41.6 ? { lean: .22, aL: [-1.28 + .12 * g, -.22], aR: [-1.28 - .12 * g, -.22], head: [.2, .1 * g, 0] } : T >= 41.6 ? { aL: [-2.7, .5], aR: [-2.7, .5], head: [-.15, 0, 0] } : mix(M.idle(T), { head: [.1, -.3, 0] }));
  P('mae', { T, x: -7.7, z: -3.4, ry: 1.25, expr: ex(T, 'sorriso', 37.8, 'feliz', 40.2, 'surpreso_feliz'), viseme: fala(T, 36.44, 37.5) }, M.idle(T), { aR: [-1.35 + .1 * Math.sin(T * 6), 0], aL: [-.3, .2] }); }, { sfx: 'whoosh', desc: 'A mãe pede e o Léo abre todos os potes' });
// 10. cada dia mais apertado: a mãe fecha com força; Léo não entende
S(42.1, 46.0, 's', [
  a(42.3, 'fecha', c([2.8, 4.6, .2], [-.2, 4.1, -6.4]), 42, { deriva: .14 }),
  a(43.5, 'apertado', c([1.2, 4.1, -.6], [0, 3.6, -4.6]), 34, { viagem: .6, deriva: .16 }),
  a(44.9, 'por quê', c([-2.0, 4.6, 1.6], [2.6, 4.3, -7.4]), 42, { viagem: .85 })], (T, fx, lt, set) => { const p = set.extra.potes, pt = p[3]; const g = Math.sin(T * 22); const x0 = -4.2, z0 = -5.2; pt.userData.x ??= pt.position.x; pt.userData.z ??= pt.position.z; const on = T < 44.2; const q = pt.userData.tampa; q.rotation.y = on ? -.5 * Math.sin(T * 9) : 0;
  P('mae', { T, x: pt.userData.x, z: -7.3, ry: 0, expr: ex(T, 'determinado', 43.2, 'dor', 44.2, 'aliviado', 45.0, 'nervoso_sorrindo') }, on ? { lean: .18, aL: [-1.36 + .08 * g, -.28], aR: [-1.36 - .08 * g, -.28], head: [.3, 0, bate(T, .02)] } : M.idle(T), on ? {} : { aR: [-2.5, .1], head: [0, .3, 0] }); if (on) for (let j = 0; j < 6; j++) fx.fagulha(pt.position.x + (hash(j + Math.floor(T * 30)) - .5) * 1.2, 4 + .3 * hash(j * 3), pt.position.z + (hash(j * 7 + T) - .5));
  P('leo', { T, x: 4.6, z: -7.4, ry: -.5, expr: ex(T, 'de_olho', 44.4, 'confuso', 45.3, 'pensativo') }, M.idle(T), { head: [.05, -.5, .12 * sg(T, 44.5)], aR: T > 44.5 ? [-2.7, .14] : [0, .1], aL: [0, .1] }); }, { sfx: '', desc: 'A mãe fecha o pote cada dia mais apertado; o Léo estranha' });
// 11. Tobias espera na esquina; o tênis furado
const wT = T => 20 + 1.5 * (T - 49.3);
S(46.0, 51.1, 'e', [
  a(46.2, 'Tobias', fr([24.5, .6, -15.4], -62, 7.2, 3.0, 2.9, -.6), 42, { deriva: .13 }),
  a(47.2, 'irmãozinho', fr([24.5, .6, -15.4], -40, 5.4, 3.3, 3.2), 40, { viagem: .7 }),
  a(48.4, 'um', fr([24.5, .6, -15.4], -70, 3.6, 2.2, 1.75), 34, { viagem: .65 }),
  a(49.9, 'esquina', c([26, 4.4, -5.5], [20.5, 3.0, -17]), 44, { viagem: .9 }),
  a(50.8, 'mão', { pos: T => [wT(T) + 6.0, 2.9, -13.6], look: T => [wT(T) + .6, 2.3, -17] }, 34, { viagem: .6 })], (T, fx) => { const ch = sg(T, 50.1, .5); const x = lerp(16, 22.6, k(T, 46, 50.1));
  P('leo', { T, x, y: .6, z: -18.6, ry: PI / 2, expr: ex(T, 'triste', 48.8, 'aliviado', 50.2, 'sorriso') }, T < 50.1 ? lento(T, .8) : M.idle(T), { aR: [-.06, lerp(.1, .17, ch)], head: [.05, -.35 * ch, 0] });
  const vira = T < 49.8 ? -PI / 2 : PI / 2; P('tobias', { T, x: lerp(24.5, 22.6, sg(T, 49.2, .9)), y: .6, z: -15.4, ry: lerp(-PI / 2, PI / 2, sg(T, 49.6, .5)), expr: ex(T, 'feliz', 48, 'sorriso', 49.8, 'feliz') }, T > 49.2 && T < 50.1 ? M.walk(T, 1.8, .4) : M.idle(T), T < 47.6 ? { aR: [-2.6, .3 + .25 * Math.sin(T * 12)] } : { aL: [-.06 * ch, lerp(.1, .17, ch)], head: [-.15 * ch, .3 * ch, 0] });
  for (let i = 0; i < 6; i++) { const q = -60 + mod(i * 29 + T * 44, 170); CROWD.add(50 + i, mix(M.sprint(T + i), { x: q, y: 0, z: -3 + (i % 5) * 2.2, ry: PI / 2 }), 'sorriso', 10); fx.rastro(i, q, 0, -3 + (i % 5) * 2.2, 1, 0, 14, corKid(50 + i).camiseta, 5); } }, { sfx: 'whoosh', desc: 'Tobias espera o Léo na esquina e segura a mão dele' });
const wF = T => 26 + 1.9 * (T - 51.1);
S(51.1, 56.95, 'e', [
  a(51.4, 'tênis', { pos: T => [wF(T) - 4.4, 1.5, -12.4], look: T => [wF(T) + .1, 1.0, -15.4] }, 36, { deriva: .1 }),
  a(53.3, 'furado', { pos: T => [wF(T) - 5.0, 1.15, -14.3], look: T => [wF(T) - .2, 1.35, -15.4] }, 28, { viagem: .7, deriva: .12 }),
  a(55.2, 'como', { pos: T => [wF(T) + 6.6, 3.7, -11.5], look: T => [wF(T) - .2, 3.6, -17] }, 42, { viagem: .95 })], (T, fx, lt, set) => { const x = wF(T), w = M.walk(T, 1.15, T < 54.6 ? .95 : .5);
  P('leo', { T, x, y: .6, z: -18.6, ry: PI / 2, expr: ex(T, 'de_olho', 54.6, 'confuso', 55.8, 'pensativo') }, M.walk(T + .3, 1.15, .42), { aR: [-.06, .17], head: [.32, -.7, T > 54.6 ? .14 : 0] });
  P('tobias', { T, x, y: .6, z: -15.4, ry: PI / 2, expr: ex(T, 'sorriso', 54.8, 'nervoso_sorrindo', 55.9, 'assobiando') }, w, { aL: [-.06, .17], head: T > 54.8 ? [-.1, -.4, 0] : [0, .2, 0] });
  for (const [b, i] of [['perna_e', 0], ['perna_d', 1]]) { const av = L.tobias, o = prop(set, 'furo', i); av.group.updateMatrixWorld(true); const bn = av.bones[b]; const v = new F.THREE.Vector3(0, 2.012, .06); const q = new F.THREE.Quaternion(); bn.getWorldQuaternion(q); o.position.copy(bn.localToWorld(v)); o.quaternion.copy(q).multiply(new F.THREE.Quaternion().setFromAxisAngle(new F.THREE.Vector3(1, 0, 0), -PI / 2)); o.scale.setScalar(.95); } 
  for (let j = 0; j < 5; j++) { const u = mod(T * 1.2 + j / 5, 1); fx.po(x - .6 - u * 1.6, .8 + u * 1.1, -15.4 + (hash(j) - .5) * .8); } }, { sfx: '', desc: 'O tênis do Tobias, furado na sola' });
