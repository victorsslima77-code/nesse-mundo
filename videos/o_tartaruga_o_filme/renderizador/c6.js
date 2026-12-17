import * as F from './f.js';
const { THREE, S, a, c, fr, frT, sg, k, fala, prop, naMao, pombo, lento, bate, N, conta, fantasma, L, CROWD, M, mix, setSel, setTrava, noColo, corKid, handW, SETS, POTES, B, rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, saidaKid, clamp, lerp, easeOut, easeIn, hash, noise1 } = F;
// CAP 6 — O ÚLTIMO DIA
const est = (o) => SETS.m.extra.est(o); const YM = 1.64;
export const sobe = (T, n, t0, t1) => k(T, t0, t1);
S(285.2, 288.15, 'p', [a(285.4, 'sexta', c([-62, 92, 168], [0, 4, 4]), 34, { wide: true, deriva: .14 }), a(287.4, 'plano', c([-2, 30, 78], [-19, 25, 38]), 36, { viagem: 1.5, wide: true, deriva: .2 })], (T, fx) => { for (let i = 0; i < 40; i++) corre(fx, i, raia(i), 0, 150 - mod(i * 5.7 + T * 12, 130), -1, T, 'sorriso', 3, 2, 5); }, { light: 'dia', sfx: 'whoosh', desc: 'Sexta-feira, último dia de aula' });
S(288.15, 289.95, 'm', [a(288.25, 'sobe', c([-3.4, 4.8, 1.6], [7.5, 2.6, 3.6]), 40, { deriva: .12 }), a(289.5, 'trava', c([7.2, 4.2, -.6], [1.0, 6.0, -6.8]), 48, { viagem: .7 })], (T) => { est({ T, num: 1, leds: 1, tubo: .05, verde: 2 }); const u = k(T, 288.15, 289.3); P('iris', { T, x: lerp(8, 2.8, u), y: (z => z > .9 ? 0 : z > .1 ? .58 : z > -.7 ? 1.12 : 1.64)(lerp(4.2, -4.4, u)), z: lerp(4.2, -4.4, u), ry: -PI + .55 * (1 - sg(T, 289.1, .3)), expr: ex(T, 'determinado', 289.4, 'protagonista_espanto') }, u < 1 ? M.run(T, 2.6, .9) : M.idle(T), u >= 1 ? { aL: [-1.7, .1], aR: [-1.7, .1], head: [-.3, 0, 0] } : {}); N('iris', 3); }, { sfx: '', desc: 'A Íris sobe na torre para travar a máquina' });
S(289.95, 294.45, 'p', [
  a(290.2, 'aviso', c([-2.4, 2.6, 103.4], [.6, 3.5, 112]), 42, { deriva: .13 }),
  a(292.0, 'defeito', c([1.4, 4.5, 106.4], [.1, 4.5, 111.8]), 32, { viagem: .85 }),
  a(293.3, 'eu', c([.9, 2.9, 107.6], [0, 2.4, 111.2]), 30, { viagem: .5, deriva: .18 })], (T, fx) => { P('leo', { T, x: 0, z: 112, ry: PI, expr: ex(T, 'protagonista_confiante', 291.8, 'de_olho', 293.0, 'nervoso_sorrindo') }, M.idle(T), T < 291.5 ? { aL: [-2.35, -.35], aR: [-2.35, -.35], head: [-.1, 0, 0], lean: -.05 } : { head: [.35 * sg(T, 292.6), 0, 0] }); for (let i = 0; i < 10; i++) { const s = i % 2 ? 1 : -1; corre(fx, i, s * (6.4 + (i % 3) * 2), 0, 40 + mod(i * 13 - 46 * T, 130), -1, T, 'sorriso', 3, 4, 10); } }, { desc: 'O plano só tinha um defeito: o Léo, no um' });
// cinco da manhã até o meio-dia
const zD = T => 168 - 1.3 * (T - 294.45);
S(294.45, 299.65, 'p', [
  a(294.7, 'cinco', { pos: T => [4.6, 1.5, zD(T) - 8], look: T => [-.2, 3.8, zD(T) + 2] }, 44, { deriva: .1 }),
  a(296.6, 'meio-dia', { pos: T => [-7, 12.5, zD(T) - 17], look: T => [0, 1.8, zD(T) + 6] }, 46, { viagem: 1.0, wide: true }),
  a(298.6, 'mão', { pos: T => [.2, 3.4, zD(T) - 8.0], look: T => [.1, 3.1, zD(T)] }, 40, { viagem: 1.0, arco: [-6, 1, 0] })], (T, fx) => { const z = zD(T); P('leo', { T, x: -1.6, z, ry: PI, expr: ex(T, 'determinado', 296.4, 'cansado', 298, 'exausto') }, lento(T, .8), { aR: [-.06, .17], lean: T > 296.6 ? .14 : .04 }); P('tobias', { T, x: 1.65, z, ry: PI, expr: ex(T, 'sorriso', 298.4, 'nervoso') }, lento(T + .4, .95), { aL: [-.06, .17], head: [-.05, T > 297 ? .4 : 0, 0] }); for (let i = 0; i < 12; i++) { const s = i % 2 ? 1 : -1; corre(fx, i, s * (6.6 + (i % 3) * 2), 0, 60 + mod(i * 13 - 46 * T, 150), -1, T, 'sorriso', 3, 4, 10); } }, { sfx: 'whoosh', desc: 'Saiu às cinco; ao meio-dia ainda estava na avenida' });
// é uma armadilha!
export const multL = (T, o = {}) => { for (let i = 0; i < 54; i++) { const x = raia(i) * 1.05, z = 92 + fil(i) * 5.2 + hash(i * 3) * 1.6; if (o.fora && o.fora(x, z, i)) continue; CROWD.add(i, mix(o.mo ? o.mo(i) : M.idle(T + i), { x, z, ry: PI + (o.vira ? o.vira(x, z) : 0) }), o.ex ? o.ex(i) : i % 3 ? 'sorriso' : 'gargalhada', o.n ?? 3); } };
S(299.65, 307.1, 'p', [
  a(299.9, 'não gira', c([2.6, 3.4, 76.5], [-1.2, 4.0, 85]), 40, { deriva: .13 }),
  a(301.2, 'armadilha', c([-5.6, 5.0, 79.5], [2.6, 3.0, 96]), 46, { viagem: .7, wide: true }),
  a(302.4, 'voz', c([-.6, 4.4, 79.6], [-1.5, 4.5, 85]), 34, { viagem: .65 }),
  a(304.6, 'Caio', c([6.8, 4.1, 85.4], [4.4, 4.2, 92.5]), 36, { viagem: .95 }),
  a(306.2, 'um', c([3.4, 3.8, 80.0], [.8, 3.5, 89]), 44, { viagem: .75 })], (T, fx) => { multL(T, { fora: (x, z, i) => (Math.abs(x) < 2.4 && z < 100) || (x > 1.8 && x < 8.6 && z < 95), vira: (x, z) => z < 108 ? .0 : 0, mo: i => T > 303.4 && i % 2 ? M.laugh(T + i) : M.idle(T + i) });
  const g = T > 299.69 && T < 303.1; P('leo', { T, x: -1.6, z: 85, ry: PI + (T > 303.8 ? -2.3 * sg(T, 303.8, .5) : 0), expr: ex(T, 'gritando', 302.2, 'desesperado', 303.2, 'exausto', 304.4, 'triste', 306.4, 'decepcionado') }, M.idle(T), g ? { aL: [-2.5 + .35 * Math.sin(T * 10), .55], aR: [-2.5 - .35 * Math.sin(T * 10), .55], lean: -.06, head: [-.12, .25 * Math.sin(T * 4), 0] } : { lean: T < 304 ? .25 : .05 });
  P('tobias', { T, x: 1.4, z: 85.6, ry: PI + (T > 304 ? -2.4 * sg(T, 304, .5) : 0), expr: ex(T, 'gritando', 303, 'triste') }, M.idle(T), g ? { aL: [-2.6, .4 + bate(T, .2)], aR: [-2.6, .4] } : {});
  P('caio', { T, x: 4.8, z: 92.4, ry: PI + .35, expr: ex(T, 'sorriso', 304.0, 'gargalhada', 305.7, 'meme_malvado'), viseme: fala(T, 305.75, 306.9) }, T > 304 && T < 305.6 ? M.laugh(T) : M.idle(T), T > 305.6 ? { aR: [-1.45, .05], lean: .08 } : {}); N('caio', 3); }, { sfx: '', desc: 'É uma armadilha! Mas quem escuta a tartaruga?' });
// sinal e contagem
S(307.1, 308.1, 'e', [a(307.2, 'sinal', c([4.5, 47.5, -101], [0, 49.5, -121]), 40, { deriva: .35, wide: true })], (T) => B.sinoA(.45 * Math.sin((T - 307.1) * 9)), { sfx: 'whoosh', desc: 'O sinal toca' });
const CN = [[310.2, '5'], [310.84, '4'], [311.5, '3'], [312.16, '2'], [312.8, '1']];
S(308.1, 313.1, 'm', [
  a(308.3, 'torre', c([.6, 3.0, 1.5], [0, 4.2, 15]), 46, { deriva: .16 }),
  a(309.5, 'braços', c([-4.0, 4.2, 18.6], [.2, 4.6, 14.4]), 42, { viagem: 1.0, arco: [-2.2, 1.5, 0], deriva: .12 }),
  a(310.9, 'quatro', c([2.6, 4.9, 19.2], [.1, 4.7, 14.4]), 34, { viagem: .5 }),
  a(312.2, 'dois', c([.3, 4.7, 18.4], [0, 4.7, 14.4]), 30, { viagem: .55, deriva: .26 })], (T, fx) => { est({ T, num: 1, leds: 1, tubo: .05, verde: 2 }); const b = sg(T, 308.8, .5); const i = CN.findIndex(([t]) => T < t); const n = T < 310.2 ? 0 : i < 0 ? 5 : i; P('rafa', { T, x: 0, y: 0, z: 14.4, ry: 0, expr: ex(T, 'sorriso_malandro', 309.2, 'gargalhada', 310.1, 'gritando', 312.5, 'meme_malvado') }, M.idle(T), { aL: [-2.7 * b, .5 * b + .1], aR: [-2.7 * b + (n ? .35 * Math.max(0, Math.sin(T * 9.6)) : 0), .5 * b + .1], lean: -.06 * b, head: [-.08, 0, 0] }); N('rafa', 10); }, { num: CN.map(([t, txt], i) => ({ t, d: i < 4 ? CN[i + 1][0] - t - .02 : .34, txt, cor: ['#ffffff', '#fff1b0', '#FFD23F', '#FF8A1F', '#FF4A36'][i], x: .22, y: .34 })), tremor: CN.map(([t]) => ({ t, d: .25, a: .02 })), desc: 'No alto da torre, Rafa conta: cinco, quatro, três, dois, um' });
// VUM
const O1 = T => T - 315.74 + 43.46;
S(313.1, 319.2, 'p', [
  a(313.2, 'clique', c([1.0, 2.8, 64.2], [0, 2.35, 67.6]), 36, { deriva: .16 }),
  a(314.6, 'mil', c([-3, 13.5, 47], [0, 2, 86]), 52, { viagem: .85, wide: true, deriva: .16 }),
  a(315.7, 'VUM', c([-.8, 1.5, 53], [.2, 3.9, 80]), 56, { viagem: .6, wide: true }),
  a(317.3, 'avenida', c([-1.5, 4.2, 96], [7, 2.6, 74]), 52, { viagem: .9, wide: true }),
  a(318.5, 'ponte', c([0, 12, 70], [0, 6, 0]), 48, { viagem: .85, wide: true, deriva: .24 })], (T, fx) => { B.bando(O1(T), fx); if (T < 317) { const dt = Math.max(0, T - 315.8), z = 68 - 44 * dt ** 1.3; P('nina', { T, x: 0, z, ry: PI, expr: ex(T, 'sorriso', 313.6, 'gargalhada') }, dt > 0 ? M.sprint(T) : M.dial(T, T < 313.8 ? 1.2 : 0, 14)); N('nina', conta(T, 313.2, 3, 10, .3)); if (dt > 0) fx.rastro(77, 0, 0, z, 0, -1, 14, '#ff7ab0', 9); } }, { ot: 44, sfx: 'whoosh', ono: [{ t: 315.74, d: .6, txt: 'VUM!', cor: '#39FF88', x: .5, y: .24 }], tremor: [{ t: 315.74, d: .6, a: .05 }], desc: 'Mil seletores no dez: VUM' });
// o seletor mestre acorda; Íris puxa
export const puxa = (T, n, x, z, y, o = {}) => { const g = bate(T, .05); P(n, { T, x, y, z, ry: PI + (o.ry || 0), expr: o.expr }, M.idle(T), { aL: [-1.75 + g, .12], aR: [-1.75 - g, .12], lean: o.lean ?? -.22 + g, lL: -.45, lR: .25, head: [-.15, 0, g] }, o.extra || {}); };
S(319.2, 325.05, 'm', [
  a(319.4, 'lá em cima', c([-8, 4.2, 7.5], [.8, 7.6, -7.4]), 50, { wide: true, deriva: .15 }),
  a(320.8, 'acorda', c([2.8, 8.6, 1.6], [0, 8.6, -7.4]), 42, { viagem: .85, deriva: .2 }),
  a(322.1, 'puxa', c([9.4, 4.2, .6], [3.6, 5.0, -6]), 42, { viagem: .85 }),
  a(323.4, 'não se mexe', c([10.8, 5.9, -4.4], [4.2, 5.6, -5.4]), 38, { viagem: .8 }),
  a(324.4, 'treme', c([-6, 7.5, 9], [0, 6.5, -6]), 52, { viagem: .7, wide: true })], (T, fx) => { const n = T < 319.9 ? 1 : Math.min(10, Math.floor(1 + 9 * k(T, 319.9, 321.2))); est({ T, num: n, cor: n > 3 ? '#39ff88' : '#ffb02e', leds: n, tubo: .05 + .35 * k(T, 320, 325), verde: 8 + 22 * k(T, 320, 322), ang: -.05 * k(T, 320, 320.4) + .004 * Math.sin(T * 50) }); const f = T > 321.7; puxa(T, 'iris', 4.6, -5.2, YM, { expr: ex(T, 'chocado', 321.6, 'determinado', 322.6, 'dor', 323.6, 'furioso', 324.3, 'horrorizado'), lean: f ? undefined : 0 }); N('iris', 3); if (T > 320) for (let j = 0; j < 22; j++) { const w = hash(j + Math.floor(T * 14)) * 6.28; fx.fagulha(5.8 * Math.cos(w), 8.6 + 5.8 * Math.sin(w), -6.4 + hash(j)); } if (T > 324) for (let j = 0; j < 60; j++) { const y = 19 - mod(hash(j) * 19 + (T - 324) * 16, 19); fx.po(-14 + 28 * hash(j * 3), y, -10 + 20 * hash(j * 5)); } }, { sfx: 'whoosh', tremor: [{ t: 320.0, d: .6, a: .03 }, { t: 324.0, d: 1.1, a: .05 }], desc: 'O seletor gigante acorda; a Íris puxa e ele não se mexe' });
S(325.05, 326.4, 'p', [a(325.1, 'ponte', c([-52, 3, 6], [0, 7.5, 0]), 46, { wide: true, deriva: .3 })], (T, fx) => { for (let i = 0; i < 70; i++) fx.agua(-13 + 26 * hash(i), lerp(8, -7, mod(hash(i * 3) + T * 1.1, 1)), (i % 2 ? 1 : -1) * (1.5 + hash(i * 7))); }, { light: 'lateral', ot: T => T - 325.05 + 46.95, sfx: 'whoosh', tremor: [{ t: 325.1, d: 1.3, a: .015 }], desc: 'A ponte começa a abrir' });
S(326.4, 331.2, 'm', [
  a(326.55, 'para', c([2.4, 5.6, 2.0], [4.6, 5.7, -4.4]), 40, { deriva: .14 }),
  a(328.0, 'cair', c([1.6, 5.2, -2.6], [-.4, 4.0, 13]), 46, { viagem: .9 }),
  a(329.2, 'nem pisca', c([-1.6, 4.5, 9.6], [.1, 4.6, 14.4]), 34, { viagem: .8, deriva: .13 }),
  a(330.4, 'frearem', c([1.0, 4.8, 10.4], [0, 4.7, 14.4]), 30, { viagem: .7, deriva: .16 })], (T, fx) => { est({ T, num: 10, cor: '#39ff88', leds: 10, tubo: .4 + .06 * (T - 326), verde: 9, ang: .004 * Math.sin(T * 50) }); P('iris', { T, x: 4.6, y: YM, z: -4.4, ry: -.25, expr: 'gritando' }, M.idle(T), { aL: [-2.4 + bate(T, .06), .6], aR: [-1.4, .3], lean: .12 }); N('iris', 3); const v = sg(T, 328.1, .5); P('rafa', { T, x: 0, y: 0, z: 14.4, ry: PI * v, expr: ex(T, 'gargalhada', 328.6, 'entediado', 329.9, 'sarcastico'), viseme: fala(T, 330.0, 331.0) }, M.idle(T), T > 329.8 ? { aL: [-.75, .6], aR: [-.75, .6] } : { aL: [.1, .4], aR: [.1, .4] }); N('rafa', 10); }, { desc: 'Rafa, para! É só eles frearem' });
S(331.2, 333.6, 'p', [
  a(331.3, 'mas', c([.8, 3.4, 37], [0, 3.6, 62]), 46, { deriva: .16, wide: true }),
  a(332.7, 'frear', c([-1.0, .8, 38.5], [1.4, 3.8, 60]), 56, { viagem: .7, deriva: .14, wide: true })], (T, fx) => B.bando(T - 331.2 + 48.66, fx), { ot: 50, desc: 'No dez, ninguém consegue frear' });
