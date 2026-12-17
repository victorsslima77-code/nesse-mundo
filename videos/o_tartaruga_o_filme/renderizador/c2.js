import * as F from './f.js';
const { THREE, S, a, c, fr, frT, sg, k, fala, prop, naMao, pombo, lento, bate, N, conta, fantasma, L, CROWD, M, mix, setSel, setTrava, noColo, corKid, handW, SETS, POTES, B, rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, saidaKid, clamp, lerp, easeOut, easeIn, hash, noise1 } = F;
// CAP 2 — O MAIS RÁPIDO DA ESCOLA
const RX = 0, RZ = -60, Y = .1;
const roda = (T, o = {}) => { for (let i = 0; i < 46; i++) { const an = (i / 46) * PI * 2 + .07, r = 9.2 + 2.5 * (i % 3) + hash(i); const x = RX + Math.cos(an) * r * 1.15, z = RZ + Math.sin(an) * r * .9; if (o.fora && o.fora(x, z, an)) continue; if (Math.abs(x - 20) < 2 || Math.abs(x) > 17) continue; CROWD.add(i, mix(o.pula ? M.cheer(T * .9 + hash(i) * 4) : M.idle(T + i), { x, y: Y, z, ry: Math.atan2(RX - x, RZ - z) }, o.ri ? { lean: -.1, aL: [-.5, .4], aR: [-.4, .3] } : {}), o.pula || o.ri ? (i % 3 ? 'gargalhada' : 'feliz') : i % 4 ? 'sorriso' : 'chocado', 3); } };
// 12. na escola o máximo é três
S(56.95, 60.65, 'e', [
  a(57.1, 'escola', c([6.5, 6.2, -10], [0, 8.5, -60]), 50, { wide: true, deriva: .25 }),
  a(57.95, 'três', c([-1.4, 3.0, -33.8], [.2, 2.5, -29]), 38, { viagem: .7, deriva: .1 }),
  a(59.5, 'último', c([-4.6, 4.6, -37.5], [1.6, 3.7, -29]), 42, { viagem: .8 })], (T, fx) => {
  P('nina', { T, x: 0, y: .1, z: -29, ry: PI, expr: ex(T, 'sorriso', 58.1, 'entediado', 59.3, 'meme_pidao', 60.1, 'decepcionado') }, T < 58 ? M.dial(T, 1, 13) : M.idle(T)); N('nina', conta(T, 57.5, 1, 3));
  const nao = T > 59.4; P('prof', { T, x: 3.5, y: .1, z: -30.2, ry: -PI / 2, expr: ex(T, 'concentrado', 59.2, 'mal_humorado') }, { lean: nao ? 0 : .22, aR: nao ? [-2.2 + .18 * Math.sin(T * 13), .1] : [-.95 + .05 * Math.sin(T * 9), -.1], aL: [-.2, .15], head: [.2, .2 + (nao ? .15 * Math.sin(T * 13) : 0), 0] }); N('prof', 3);
  for (let i = 0; i < 14; i++) { const z = -25.4 + i * 2.7; CROWD.add(i, mix(M.idle(T + i), { x: .5 * Math.sin(i * 2.1), y: z < -24.6 ? .1 : z < -12 ? .6 : 0, z, ry: PI }), i % 3 ? 'sorriso' : 'chocado', 1); } for (let i = 0; i < 9; i++) { const z = -36 - mod(i * 5.3 + T * 4, 46); CROWD.add(20 + i, mix(M.walk(T + i, 1.6), { x: -3.6 - (i % 2) * 1.6, y: .1, z, ry: PI }), 'sorriso', 3); } }, { sfx: 'whoosh', desc: 'Na escola o máximo é três' });
// 13. o Rafa usa escondido
S(60.65, 64.15, 'e', [
  a(60.8, 'aluno', c([13.6, 3.6, -38.6], [8.6, 3.3, -30]), 42, { deriva: .14 }),
  a(62.0, 'escondido', c([10.6, 2.6, -33.4], [9.2, 2.2, -29.4]), 34, { viagem: .6 }),
  a(63.1, 'Rafa', c([11.6, 3.5, -35.2], [8.9, 4.0, -29.2]), 36, { viagem: .65, orb: .08 })], (T, fx) => {
  P('rafa', { T, x: 9.2, y: .1, z: -28.9, ry: PI - .25, expr: ex(T, 'olhando_esq', 61.5, 'travesso', 62.8, 'sorriso_malandro', 63.5, 'piscadinha') }, T < 62.6 ? M.dial(T, .8, 12) : M.idle(T), T > 62.6 ? { aL: [-.45, -.62], aR: [-.45, -.62], head: [-.05, .12, 0] } : { head: [.2, .4 * Math.sin(T * 4), 0] }); N('rafa', conta(T, 61.6, 3, 10)); if (T > 62) vento(fx, T, 9.2, -28.9, 1.9, 12, '#b060ff', 4);
  for (let i = 0; i < 10; i++) CROWD.add(i, mix(M.walk(T + i, 1.5), { x: -8 + (i % 4) * 3.2, y: .1, z: -33 - mod(i * 6 + T * 4, 40), ry: PI }), 'sorriso', 3); }, { sfx: '', desc: 'Rafa usa o dez escondido atrás da pilastra' });
// 14. campeão de tudo; não anda, aparece
const PT = [[64.15, 0, -72], [65.45, -6.6, -62], [66.0, 6.2, -66], [66.5, -1.0, -57]];
S(64.15, 67.5, 'e', [
  a(64.3, 'campeão', c([2.6, 1.5, -65.2], [-.2, 4.0, -72]), 46, { deriva: .14 }),
  a(65.75, 'anda', c([.6, 4.2, -48.5], [-.4, 3.0, -63]), 50, { viagem: .8, wide: true }),
  a(66.8, 'aparece', c([-2.8, 3.0, -51.6], [-.8, 3.7, -57]), 42, { viagem: .5 })], (T, fx) => { let i = 0; PT.forEach((p, j) => { if (T >= p[0]) i = j; }); const [t0, x, z] = PT[i]; const dt = T - t0;
  P('rafa', { T, x, y: .1, z, ry: i === 1 ? .5 : i === 2 ? -.5 : 0, expr: ex(T, 'vitorioso', 65.4, 'confiante', 66.5, 'sorriso_malandro') }, i === 0 ? { aL: [-2.8, .4], aR: [-2.8, .4], head: [-.15, 0, 0], lL: -.2, lR: .2 } : M.idle(T), i ? { aL: [-.45, -.62], aR: [-.45, -.62] } : {}); N('rafa', i ? 10 : 3);
  if (i && dt < .4) { const q = PT[i - 1]; for (let j = 0; j < 60; j++) { const u = hash(j); fx.po(lerp(q[1], x, u) + (hash(j * 3) - .5) * 2, .4 + 2.5 * hash(j * 5), lerp(q[2], z, u)); } const dx = x - q[1], dz = z - q[2], d = Math.hypot(dx, dz); if (dt < .22) fx.rastro(5, x, .1, z, dx / d, dz / d, d, '#b060ff', 22); }
  for (let j = 0; j < 30; j++) { const s = j % 2 ? 1 : -1; CROWD.add(j, mix(i === 0 ? M.cheer(T + hash(j) * 4) : M.idle(T + j), { x: s * (8.4 + (j % 3) * 1.6), y: .1, z: -84 + (j >> 1) * 2.4, ry: -s * 1.2 }), i === 0 ? 'gargalhada' : j % 3 ? 'chocado' : 'sorriso', 3); } }, { sfx: 'whoosh', desc: 'Campeão de tudo; ele aparece' });
// 15. VUM no meio do pátio e o discurso
S(67.5, 72.75, 'e', [
  a(67.62, 'VUM', c([-7.5, 3.2, -46.5], [.5, 3.2, -60]), 50, { wide: true, deriva: .12 }),
  a(69.0, 'pátio', c([3.0, 2.0, -51.5], [0, 3.6, -60]), 46, { viagem: .85 }),
  a(70.0, 'topete', c([1.4, 5.3, -56.0], [0, 5.0, -60]), 34, { viagem: .7, deriva: .1 }),
  a(71.6, 'sorriso', c([-1.9, 4.3, -55.9], [.1, 4.5, -60]), 36, { viagem: .8, orb: .1 })], (T, fx) => { const on = T > 67.66, dt = T - 67.66; roda(T, { fora: (x, z) => z > -56 && x > -9 && x < 8 });
  if (on) { P('rafa', { T, x: RX, y: Y, z: RZ, expr: ex(T, 'confiante', 69.4, 'piscadinha', 70.0, 'sorriso_malandro', 71.2, 'gargalhada', 72.2, 'confiante') }, M.idle(T), T > 69.3 && T < 70.6 ? { aR: [-2.85, .22 + .1 * Math.sin(T * 10)], aL: [.1, .35], head: [0, .15, .05] } : { aL: [.15, .42], aR: [.15, .42], lL: -.08, lR: .08 }); N('rafa', 10); if (dt < 1.0) { vento(fx, T, RX, RZ, 2.2 + 5 * dt, 40, '#b060ff', 6); for (let j = 0; j < 90; j++) { const q = hash(j) * 6.28, v = 3 + 9 * hash(j * 3); fx.po(RX + Math.cos(q) * v * dt, .4 + 2.5 * hash(j * 5) * (1 - dt * .4), RZ + Math.sin(q) * v * dt); } } } }, { sfx: 'whoosh', ono: [{ t: 67.64, d: .6, txt: 'VUM!', cor: '#C77DFF', x: .5, y: .24 }], tremor: [{ t: 67.64, d: .5, a: .05 }], desc: 'VUM: Rafa surge no meio do pátio' });
S(72.75, 80.15, 'e', [
  a(72.95, 'sexta', c([2.6, 2.0, -53.4], [-.3, 4.0, -60]), 44, { deriva: .13 }),
  a(74.4, 'escola inteira', c([-.6, 6.2, -67.5], [0, 3.2, -52]), 52, { viagem: .95, arco: [5, 2, 0], wide: true }),
  a(75.3, 'dez', c([-1.3, 2.9, -56.3], [0, 2.4, -60]), 36, { viagem: .75, arco: [-4, 1.4, 0] }),
  a(76.6, 'tempo', c([4.4, 4.8, -54.2], [-.2, 4.2, -60.4]), 42, { viagem: .7 }),
  a(77.8, 'ponte', c([-4.4, 2.2, -55], [.9, 4.0, -60]), 44, { viagem: .75 }),
  a(79.3, 'alegria', c([-9, 9.5, -44], [0, 2.4, -62]), 52, { viagem: .85, wide: true, deriva: -.1 })], (T, fx) => { const fest = T > 78.4; roda(T, { pula: fest || (T > 74.6 && T < 75.6), fora: (x, z) => (z > -55 && Math.abs(x) < 7.5 && T < 78.4) });
  P('rafa', { T, x: RX, y: Y, z: RZ, ry: T < 77.2 ? .25 * Math.sin(T * 1.4) : -.3, expr: ex(T, 'gargalhada', 74.2, 'determinado', 75.8, 'vitorioso', 77.4, 'travesso', 78.6, 'meme_malvado'), viseme: fala(T, 72.8, 73.9) || fala(T, 74.2, 75.3) || fala(T, 75.85, 78.2) }, M.idle(T), T < 74 ? { aL: [-2.5 + bate(T, .05), .7], aR: [-2.5, .7] } : T < 75.7 ? { aR: [-1.2, .5 + .3 * Math.sin(T * 5)], aL: [-.5, .5] } : T < 77.3 ? { aL: [-1.35, .5], aR: [-1.35, .5], lean: .08 } : T < 78.4 ? { aR: [-1.55, -.35], aL: [.15, .42], lean: .05, head: [0, -.2, 0] } : { aL: [-.45, -.62], aR: [-.45, -.62], head: [-.08, 0, 0] }); N('rafa', 10);
  P('caio', { T, x: 4.2, y: Y, z: -62, ry: .2, expr: fest ? 'gargalhada' : 'feliz' }, fest ? M.cheer(T) : M.idle(T)); N('caio', 3); }, { sfx: '', desc: 'Rafa convoca todo mundo para o dez' });
// 16. para na frente do Léo
const LP = [0, -49.5];
S(80.15, 86.0, 'e', [
  a(80.5, 'para', c([6.8, 3.6, -51.4], [0, 3.4, -51.6]), 46, { deriva: .12 }),
  a(81.6, 'tartaruga', c([3.9, 4.5, -48.6], [-.3, 4.2, -53.4]), 38, { viagem: .7 }),
  a(82.8, 'assistir', c([3.9, 4.4, -54.2], [-.3, 4.2, -49.5]), 38, { viagem: .75 }),
  a(84.3, 'Caio', c([4.4, 3.4, -49.6], [5.0, 3.3, -56.6]), 42, { viagem: .8 }),
  a(85.4, 'chão', c([3.6, 3.0, -49.9], [5.2, 1.7, -57.2]), 42, { viagem: .5 })], (T, fx) => { roda(T, { ri: T > 82.6, fora: (x, z) => z > -55.5 && Math.abs(x) < 10 }); const on = T > 80.35; const zr = lerp(RZ, LP[1] - 3.9, easeOut(k(T, 80.3, 80.5)));
  P('rafa', { T, x: 0, y: Y, z: zr, ry: 0, expr: ex(T, 'sarcastico', 81.4, 'meme_malvado', 82.5, 'gargalhada', 84, 'sorriso_malandro'), viseme: fala(T, 81.5, 83.1) }, M.idle(T), T > 82.5 && T < 84 ? M.laugh(T) : { aL: [.15, .42], aR: [.15, .42], lean: .1 }); N('rafa', 10); if (T < 80.7) fx.rastro(7, 0, Y, zr, 0, 1, 10, '#b060ff', 14);
  P('leo', { T, x: 0, y: Y, z: LP[1], ry: PI, expr: ex(T, 'protagonista_espanto', 81.4, 'protagonista_durao', 82.8, 'raiva_contida', 84, 'decepcionado') }, M.idle(T), { head: [.02, 0, 0] });
  const cai = sg(T, 84.9, .55); P('caio', { T, x: 5.2, y: Y + .5 * cai, z: -56.6, ry: -.35, rx: -1.35 * cai, expr: 'gargalhada' }, M.laugh(T), T > 83.2 ? { aL: [-.75, -.4], aR: [-.75, -.4], lean: .2 * Math.sin(T * 9) * (1 - cai) } : {}, cai > .4 ? { lL: -.9 + .5 * Math.sin(T * 15), lR: -.9 - .5 * Math.sin(T * 15), lean: 0 } : {}); N('caio', 3); }, { sfx: 'whoosh', desc: 'E você, tartaruga? Caio cai de tanto rir' });
// 17. o cadeado curioso
const face = (T, fx, o = {}) => { roda(T, { fora: (x, z) => z > -56 && Math.abs(x) < 9 }); };
S(86.0, 93.9, 'e', [
  a(86.3, 'Rafa', c([4.0, 4.2, -48.4], [-.3, 4.0, -53.4]), 40, { deriva: .12 }),
  a(87.6, 'cinto', c([2.3, 3.0, -51.9], [.1, 2.35, -49.9]), 34, { viagem: .8, deriva: .16 }),
  a(88.9, 'some', c([3.2, 4.6, -50.0], [-.2, 4.5, -53.4]), 34, { viagem: .85 }),
  a(90.4, 'curioso', c([7.2, 3.6, -51.6], [0, 3.6, -51.5]), 42, { viagem: .8 }),
  a(92.3, 'ninguém', c([3.5, 4.4, -53.3], [-.3, 4.3, -49.5]), 36, { viagem: .85 })], (T, fx) => { face(T, fx); const ab = sg(T, 86.8, .4) * (1 - sg(T, 91.0, .4)); const dedo = sg(T, 89.5, .35) * (1 - sg(T, 91.9, .4));
  P('rafa', { T, x: 0, y: Y, z: LP[1] - 3.9, ry: 0, expr: ex(T, 'sorriso_malandro', 86.9, 'confuso', 88.2, 'chocado', 89.3, 'desconfiado', 91.0, 'raiva_contida', 92.2, 'de_olho'), viseme: fala(T, 89.6, 90.9) || fala(T, 91.1, 92.1) }, M.idle(T), { lean: .05 + .22 * ab, head: [.15 + .25 * ab, 0, .06], aR: [lerp(.05, -.95, dedo), lerp(.35, 0, dedo)], aL: [.1, .3] }); N('rafa', 10);
  P('leo', { T, x: 0, y: Y, z: LP[1], ry: PI, expr: ex(T, 'protagonista_durao', 87.4, 'confuso', 89.6, 'protagonista_medo', 92.1, 'protagonista_durao', 93.4, 'triste'), viseme: fala(T, 92.2, 93.0) || fala(T, 93.5, 94.2) }, M.idle(T), T > 90 && T < 92 ? { aL: [-.5, -.45], aR: [-.5, -.45], head: [.3, 0, 0] } : {}); }, { sfx: '', desc: 'Rafa repara no cadeado' });
// 18. ninguém nasce trancado
S(93.9, 100.1, 'e', [
  a(94.2, 'perto', c([6.6, 4.3, -50.8], [0, 4.2, -50.9]), 36, { deriva: .16 }),
  a(95.9, 'trancado', c([3.1, 4.7, -49.2], [-.1, 4.5, -51.9]), 34, { viagem: .85, deriva: .1 }),
  a(97.5, 'VUM', c([6.6, 3.6, -45.6], [0, 3.6, -51]), 46, { viagem: .5, wide: true }),
  a(99.3, 'frase', c([2.2, 4.4, -54.8], [0, 4.2, -49.5]), 38, { viagem: 1.0, arco: [3, .6, 0], deriva: .14 })], (T, fx) => { face(T, fx); const z = lerp(LP[1] - 3.9, LP[1] - 2.35, sg(T, 94.3, .8)); const dt = T - 97.42;
  if (dt < 0) { P('rafa', { T, x: 0, y: Y, z, ry: 0, expr: ex(T, 'de_olho', 95.6, 'raiva_contida', 96.9, 'sorriso_malandro'), viseme: fala(T, 95.8, 97.2) }, T < 95.1 ? M.walk(T, 1, .3) : M.idle(T), { lean: .16, head: [.08, 0, .04], aL: [.2, .25], aR: [.2, .25] }); N('rafa', 10); } else if (dt < .9) { for (let j = 0; j < 70; j++) { const q = hash(j) * 6.28, v = 2 + 6 * hash(j * 3); fx.po(Math.cos(q) * v * dt, .4 + 3 * hash(j * 5), z + Math.sin(q) * v * dt - 4 * dt); } vento(fx, T, 0, z - 8 * dt, 2, 30, '#b060ff', 5); if (dt < .3) fx.rastro(7, 0, Y, z, 0, 1, 30, '#b060ff', 18); }
  P('leo', { T, x: 0, y: Y, z: LP[1], ry: PI, expr: ex(T, 'protagonista_medo', 95.8, 'chocado', 97.5, 'protagonista_espanto', 98.7, 'pensativo', 99.5, 'triste') }, M.idle(T), dt > 0 && dt < .7 ? { aL: [-1.5, .8], aR: [-1.5, .8], lean: -.22 } : T > 98.8 ? { aL: [-.5, -.45], aR: [-.5, -.45], head: [.42, 0, 0] } : { lean: -.06 }); }, { sfx: '', ono: [{ t: 97.4, d: .55, txt: 'VUM!', cor: '#C77DFF', x: .5, y: .24 }], tremor: [{ t: 97.4, d: .4, a: .04 }], desc: 'Ninguém nasce trancado, Léo' });
