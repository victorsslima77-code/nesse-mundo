import * as F from './f.js';
const { THREE, S, a, c, fr, frT, sg, k, fala, prop, naMao, pombo, lento, bate, N, conta, fantasma, L, CROWD, M, mix, setSel, setTrava, noColo, corKid, handW, SETS, POTES, B, rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, saidaKid, clamp, lerp, easeOut, easeIn, hash, noise1 } = F;
// CAP 4 — A PRAIA
const alt = (x, z) => SETS.d.extra.alt(x, z); const Q = (x, z, dy = 0) => [x, alt(x, z) + dy, z];
const pr = (p, l) => ({ pos: T => { const q = typeof p === 'function' ? p(T) : p; return [q[0], alt(q[0], q[2]) + q[1], q[2]]; }, look: T => { const q = typeof l === 'function' ? l(T) : l; return [q[0], alt(q[0], q[2]) + q[1], q[2]]; } });  // alturas relativas à areia
const D = (n, T, x, z, ry, expr, ...mo) => P(n, { T, x, z, y: alt(x, z) - .04, ry, expr }, ...mo);
const senta = (n, T, x, z, ry, expr, o = {}) => P(n, { T, x, z, y: alt(x, z) - 1.5 * L[n].scale, ry, expr }, M.sit(), { lean: -.06, aL: [-.35, .22], aR: [-.35, .22], hip: .015 * Math.sin(T * 2.1) }, o);
// Íris na porta
S(143.95, 147.85, 's', [
  a(144.1, 'dia seguinte', c([9.5, 4.8, 7.4], [17.0, 3.9, 1.2]), 44, { deriva: .12 }),
  a(145.2, 'porta', c([14.4, 4.5, 6.6], [19.2, 4.2, 1.0]), 38, { viagem: .7 }),
  a(146.5, 'devagar', c([13.2, 4.8, 5.0], [19.2, 4.6, 1.0]), 32, { viagem: .7, deriva: .12 })], (T) => {
  P('iris', { T, x: 19.4, z: .8, ry: -PI / 2 + .25, expr: ex(T, 'sorriso', 145.6, 'feliz', 146.2, 'olhando_dir', 146.9, 'timido'), viseme: fala(T, 146.2, 147.5) }, M.idle(T), T < 145.6 ? { aR: [-2.6, .3 + .2 * Math.sin(T * 12)] } : { aL: [.25, -.2], aR: [.25, -.2], head: [0, 0, .08] }); N('iris', 1);
  P('leo', { T, x: 14.2, z: 1.2, ry: PI / 2 - .1, expr: ex(T, 'protagonista_espanto', 145.8, 'surpreso_feliz') }, M.idle(T)); }, { sfx: 'whoosh', desc: 'Íris aparece na porta do Léo' });
// chegada na praia
const zA = T => 46 - 2.2 * (T - 147.85);
S(147.85, 149.4, 'd', [a(148.0, 'praia', pr([4, 7.5, 60], [10, 4.5, 20]), 48, { wide: true, deriva: .22 })], (T, fx) => { const z = zA(T); D('leo', T, 10, z, PI, 'feliz', M.walk(T, 1.3, .42)); D('iris', T, 14, z, PI, 'feliz', M.walk(T + .3, 1.3, .42), { aL: [-2.6, .4], aR: [-2.6, .4] }); D('tobias', T, 6.4, z - 2, PI, 'gargalhada', M.walk(T, 2, .6)); N('iris', 1); }, { sfx: 'whoosh', desc: 'Léo leva os dois para a praia' });
// o mar no dez: um borrão azul
S(149.4, 152.3, 'd', [
  a(149.5, 'mar', { pos: T => [-70 + 8 * (T - 149.4) + 34 * Math.max(0, T - 149.9) ** 1.35, 4.4, 5], look: T => [-60 + 8 * (T - 149.4) + 34 * Math.max(0, T - 149.9) ** 1.35, 3.2, -14] }, 52, { deriva: 0, wide: true })], (T, fx) => { const x = -60 + 8 * (T - 149.4) + 34 * Math.max(0, T - 149.9) ** 1.35; const q = k(T, 149.9, 150.8); for (let i = 0; i < 90 * q; i++) fx.risco(x + (hash(i + Math.floor(T * 24)) - .5) * 50, 1 + 11 * hash(i * 3), -3 - 14 * hash(i * 7), -1, 0, 0, 16 + 20 * hash(i), .05 + .12 * hash(i * 5), i % 3 ? '#7fe0f5' : '#ffffff'); }, { smear: T => 46 * k(T, 149.9, 151), marV: 4, desc: 'No dez o mar é um borrão azul' });
// no um, cada onda tem um desenho
S(152.3, 157.0, 'd', [
  a(152.5, 'onda', { pos: [3, 2.1, 4.5], look: [12, 2.0, -16] }, 46, { deriva: .06, orb: .04 }),
  a(153.9, 'desenho', { pos: [9, 3.2, 3.5], look: [4, 1.4, -9] }, 42, { viagem: .95, deriva: .06 }),
  a(155.2, 'Íris', pr([6.2, 3.1, 4.5], [13.5, 2.6, 13]), 42, { viagem: .9 }),
  a(156.4, 'nascerem', pr([18.5, 5.2, 21], [10, 1.8, -4]), 46, { viagem: .9, deriva: .1 })], (T) => { senta('iris', T, 13.5, 13, PI, ex(T, 'surpreso_feliz', 155.4, 'feliz', 156.2, 'surpreso_feliz'), { lean: .12, aL: [-.95, -.45], aR: [-.95, -.45], head: [-.1, .12 * Math.sin(T * .9), 0] }); N('iris', 1); senta('leo', T, 18.3, 14, PI + .25, 'sorriso', { head: [0, -.5, 0] }); }, { marV: .8, desc: 'No um, cada onda tem um desenho; Íris encantada' });
// três cocos gelados
const LG = [8, 22], IG = [12.4, 22], TG = [3.2, 20.5];
S(157.0, 162.5, 'd', [
  a(157.2, 'Tobias', pr([7.6, 4.2, 12.6], [5.4, 2.7, 21.5]), 44, { deriva: .12 }),
  a(158.4, 'cocos', pr([8.2, 3.4, 15.0], [3.4, 2.9, 20.5]), 36, { viagem: .7 }),
  a(159.8, 'quiosque', pr([3, 6.0, 15], [-18, 5.0, 56]), 34, { viagem: .95, wide: true }),
  a(161.3, 'dois segundos', pr([8.8, 3.4, 13.0], [4.2, 2.7, 20.8]), 42, { viagem: .7 })], (T, fx, lt, set) => {
  senta('leo', T, ...LG, PI, ex(T, 'sorriso', 158.6, 'protagonista_confiante', 161.4, 'protagonista_espanto'), T < 158.8 ? { head: [0, .6, 0], aR: [-1.3, .5] } : T > 161.2 ? { head: [0, .6, 0] } : { head: [0, -.5, 0] }); senta('iris', T, ...IG, PI, ex(T, 'feliz', 161.4, 'surpreso_feliz'), { head: [0, .4 * (T < 158.8 || T > 161.2), 0] }); N('iris', 1);
  const vai = T > 159.0 && T < 160.98; const u = T < 160 ? k(T, 159.05, 159.35) : 1 - k(T, 160.75, 160.98); const x = lerp(TG[0], -20, u), z = lerp(TG[1], 57, u); if (T < 159.35 || T > 160.75) D('tobias', T, x, z, vai ? (T < 160 ? -.56 : PI - .56) : PI * .86, ex(T, 'sorriso', 158.5, 'piscadinha', 160.9, 'feliz'), vai ? M.sprint(T, 5) : M.idle(T), vai ? {} : T > 160.98 ? { aL: [-1.35, .1], aR: [-1.35, .1] } : { head: [-.1, -.5, 0] }); N('tobias', vai ? 10 : 1);
  if (vai) { const d = [-23.2, 36.5], l = Math.hypot(...d); for (let j = 0; j < 60; j++) { const q = hash(j), X = lerp(TG[0], -20, q), Z = lerp(TG[1], 57, q); fx.po(X + (hash(j * 3) - .5) * 2, alt(X, Z) + .4 + 2.2 * hash(j * 5) * Math.min(1, T - 159), Z); } if (T < 159.4 || T > 160.7) for (let j = 0; j < 14; j++) fx.risco(-20, alt(-20, 57) + .6 + 3 * hash(j), 57 + (hash(j * 3) - .5) * 3, d[0] / l, -.02, d[1] / l, l, .05 + .06 * hash(j * 5), j % 3 ? '#39ff88' : '#ffffff'); }
  if (T > 160.98) { const t = L.tobias; naMao(prop(set, 'coco', 0), t, 'e', [0, -.1, -.5]); naMao(prop(set, 'coco', 1), t, 'd', [0, -.1, -.5]); const o = prop(set, 'coco', 2); const h = handW(t, 'e'), g = handW(t, 'd'); o.position.set((h.x + g.x) / 2, h.y + .85, (h.z + g.z) / 2 - .35); for (let j = 0; j < 12; j++) fx.po(TG[0] + (hash(j) - .5) * 4, alt(...TG) + .4 + (T - 161) * hash(j * 3) * 2, TG[1] + (hash(j * 7) - .5) * 4); } }, { desc: 'Tobias busca três cocos e volta em dois segundos' });
S(162.5, 167.1, 'd', [
  a(162.7, 'fila', pr([5.6, 3.8, 13.6], [7.0, 2.7, 22]), 42, { deriva: .12 }),
  a(163.8, 'não', pr([6.6, 3.5, 15.2], [3.2, 3.3, 20.5]), 34, { viagem: .7 }),
  a(165.5, 'tênis', pr([6.4, 1.7, 17.2], [3.0, .8, 21.0]), 34, { viagem: .7, deriva: .16 }),
  a(166.6, 'fumaça', pr([6.8, 3.0, 14.8], [3.4, 2.5, 20.6]), 40, { viagem: .6 })], (T, fx, lt, set) => {
  senta('leo', T, ...LG, PI, ex(T, 'confuso', 163.7, 'de_olho', 165.6, 'sorriso'), { head: [0, .6, 0], aL: [-1.2, .1] }); senta('iris', T, ...IG, PI, 'feliz', { aL: [-1.2, .1], head: [0, .3, 0] }); N('iris', 1); naMao(prop(set, 'coco', 0), L.leo, 'e', [0, 0, -.5]); naMao(prop(set, 'coco', 1), L.iris, 'e', [0, 0, -.5]);
  const es = sg(T, 165.0, .4); D('tobias', T, ...TG, PI * .84, ex(T, 'sorriso', 163.5, 'assobiando', 165.1, 'nervoso_sorrindo', 166.3, 'meme_sorriso_amarelo'), M.idle(T), { aR: [-1.35, 0], aL: [.2, .1], lL: .75 * es, head: [0, -.3, .05] }); naMao(prop(set, 'coco', 2), L.tobias, 'd', [0, 0, -.5]); const p = L.tobias.group.position; for (let j = 0; j < 10; j++) { const u = mod(T * .7 + j / 10, 1); fx.po(p.x + .4 + (hash(j) - .5) * .5, p.y + .5 + u * 2.0, p.z + .9 + .3 * hash(j * 3)); } }, { desc: 'Tinha fila? Não. E esconde o tênis soltando fumaça' });
S(167.1, 170.2, 'd', [
  a(167.3, 'percebido', pr([4.6, 3.2, 15.2], [8.0, 2.7, 22]), 36, { deriva: .12 }),
  a(169.0, 'ela', pr([9.6, 3.1, 15.6], [12.4, 2.7, 22]), 32, { viagem: .95, deriva: .16, orb: -.06 })], (T, fx, lt, set) => { senta('leo', T, ...LG, PI, ex(T, 'sorriso', 168.2, 'surpreso_feliz'), { head: [0, -.65 * sg(T, 167.8), .06], aL: [-1.2, .1] }); senta('iris', T, ...IG, PI, ex(T, 'sorriso', 169.2, 'feliz'), { aL: [-1.2, .1], head: [-.08, .15 * Math.sin(T), 0] }); N('iris', 1); naMao(prop(set, 'coco', 0), L.leo, 'e', [0, 0, -.5]); naMao(prop(set, 'coco', 1), L.iris, 'e', [0, 0, -.5]); D('tobias', T, ...TG, PI, 'entediado', M.idle(T)); }, { desc: 'Léo só olhava para ela' });
// pôr do sol
const LS = [8.6, 17], IS = [12.2, 17]; const casal = (T, eL, eI, oL = {}, oI = {}) => { senta('leo', T, ...LS, PI, eL, oL); senta('iris', T, ...IS, PI, eI, oI); N('iris', 1); };
S(170.2, 171.8, 'd', [a(170.3, 'sol', pr([10.4, 4.6, 31], [10.4, 3.4, 0]), 34, { wide: true, deriva: .14 })], T => casal(T, 'sorriso', 'sorriso', { aL: [-.1, .42], aR: [-.1, .3] }, { aR: [-.1, .2], aL: [-.1, .3] }), { light: 'tarde', marV: .6, sfx: 'whoosh', desc: 'O sol começa a descer' });
S(171.8, 175.7, 'd', [
  a(172.0, 'mão', pr([10.4, 2.1, 11.6], [10.4, .85, 17]), 30, { deriva: .14 }),
  a(174.0, 'sempre passei', pr([9.6, 3.1, 10.4], [12.0, 2.7, 17]), 32, { viagem: .9, deriva: .12 })], (T) => { const m = sg(T, 171.8, .7); casal(T, ex(T, 'sorriso', 172.5, 'protagonista_espanto', 173.3, 'envergonhado'), ex(T, 'sorriso', 172.0, 'timido', 173.2, 'triste', 174.6, 'aliviado'), { aL: [-.1, .42], aR: [-.1, .3], head: [0, -.5 * (T > 172.6), 0] }, { aR: [-.1, lerp(.2, .46, m)], aL: [-.1, .3], head: [-.05, .35 * (T > 173.2 && T < 174.4), 0] }); }, { light: 'tarde', marV: .6, desc: 'As mãos se encostam' });
S(175.7, 180.7, 'd', [
  a(175.9, 'ficado nele', pr([13.6, 2.9, 10.8], [11.2, 2.7, 17]), 34, { deriva: .1, orb: .06 }),
  a(177.8, 'coração', pr([6.6, 3.0, 11.4], [8.5, 2.5, 17]), 32, { viagem: .9 }),
  a(179.9, 'um', pr([10.0, 3.4, 11.6], [8.9, 2.6, 17]), 32, { viagem: .8, deriva: .1 })], (T, fx) => { casal(T, ex(T, 'sorriso', 177.2, 'chocado', 178.6, 'nervoso_sorrindo'), ex(T, 'aliviado', 176.6, 'sorriso'), { aL: [-.1, .42], head: [0, T < 178 ? -.45 : 0, 0], hip: T > 177.4 && T < 179 ? .05 * Math.max(0, Math.sin(T * 18)) : 0 }, { aR: [-.1, .46], head: [-.05, 0, .1] }); }, { light: 'tarde', marV: .6, num: [{ t: 178.1, d: .75, txt: '10', cor: '#39ff88', x: .24, y: .34 }, { t: 179.85, d: .75, txt: '1', cor: '#ffb02e', x: .24, y: .34 }], desc: 'O coração foi parar no dez; o resto continuou no um' });
S(180.7, 184.66, 'd', [
  a(180.9, 'coragem', pr([7.0, 3.0, 11.2], [8.7, 2.75, 17]), 30, { deriva: .14 }),
  a(183.0, 'dizer', pr([10.4, 3.2, 10.0], [10.4, 2.5, 17]), 34, { viagem: .95, deriva: .2 })], (T) => casal(T, ex(T, 'nervoso', 181.3, 'olhos_fechados', 182.0, 'determinado', 182.5, 'timido'), ex(T, 'sorriso', 182.6, 'surpreso_feliz'), { head: [0, T > 182.3 ? -.6 : 0, 0], aL: [-.1, .42] , viseme: fala(T, 182.6, 184.5) }, { head: [0, T > 182.5 ? .6 : 0, 0], aR: [-.1, .46] }), { light: 'tarde', marV: .6, desc: 'Íris, eu preciso te dizer uma coisa' });
// VUM: Rafa
const RS = [10.4, 9.6]; const LB = [8.2, 17.4], IB = [13.6, 17.8];
const pe = (T, eL, eI, oL, oI) => { D('leo', T, ...LB, PI - .1, eL, M.idle(T), oL); D('iris', T, ...IB, PI + .25, eI, M.idle(T), oI); N('iris', 1); };
S(184.66, 190.15, 'd', [
  a(184.8, 'VUM', pr([2.6, 4.2, 21.5], [10.6, 3.0, 12]), 48, { wide: true, deriva: .14 }),
  a(186.8, 'topete', pr([13.4, 2.2, 14.8], [10.3, 3.6, 9.6]), 36, { viagem: .9, deriva: .14 }),
  a(188.1, 'sorriso', pr([8.7, 4.8, 13.6], [10.4, 4.6, 9.6]), 30, { viagem: .7 }),
  a(189.2, 'Rafa', pr([11.6, 4.0, 14.8], [10.3, 3.9, 9.6]), 38, { viagem: .6, deriva: .2 })], (T, fx) => { const dt = T - 184.7, s = sg(T, 185.0, .5);
  if (T < 185.5) { P('leo', { T, x: LB[0], z: LB[1], y: alt(...LB) - 1.5 * (1 - s), ry: PI, expr: 'meme_pavor' }, s < 1 ? { lL: -1.57 * (1 - s), lR: -1.57 * (1 - s), aL: [-2, .6], aR: [-2, .6], lean: -.3 * (1 - s) } : M.idle(T)); P('iris', { T, x: IB[0], z: IB[1], y: alt(...IB) - 1.45 * (1 - s), ry: PI, expr: 'chocado' }, { lL: -1.57 * (1 - s), lR: -1.57 * (1 - s), aL: [-2, .6], aR: [-2, .6], lean: -.3 * (1 - s) }); } else pe(T, ex(T, 'protagonista_medo', 188.6, 'protagonista_bravo'), ex(T, 'chocado', 187.6, 'horrorizado'), T < 187 ? { aL: [-1.8, -.2], aR: [-1.8, -.2] } : {}, T < 186.4 ? { aL: [-1.8, -.2], aR: [-1.8, -.2] } : {});
  if (dt > 0) { D('rafa', T, ...RS, .12, ex(T, 'confiante', 186.6, 'sorriso_malandro', 188.9, 'travesso'), M.idle(T), T > 186.6 && T < 187.7 ? { aR: [-2.85, .22 + .1 * Math.sin(T * 10)] } : { aL: [-.45, -.62], aR: [-.45, -.62] }); N('rafa', 10); if (dt < 1.9) for (let j = 0; j < 260; j++) { const q = hash(j) * 6.28, v = 2 + 10 * hash(j * 3), y = alt(...RS) + .3 + (9 + 9 * hash(j * 7)) * dt - 9 * dt * dt; if (y > alt(...RS)) fx.po(RS[0] + Math.cos(q) * v * dt, y, RS[1] + Math.sin(q) * v * dt); } if (dt < .4) for (let j = 0; j < 26; j++) fx.risco(RS[0], alt(...RS) + .4 + 4.5 * hash(j), RS[1] + (hash(j * 3) - .5) * 3, 1, 0, .1, 36, .06 + .1 * hash(j * 5), j % 3 ? '#b060ff' : '#ffffff'); } }, { light: 'tarde', sfx: 'whoosh', ono: [{ t: 184.68, d: .6, txt: 'VUM!', cor: '#C77DFF', x: .5, y: .22 }], tremor: [{ t: 184.68, d: .7, a: .07 }], desc: 'VUM: a areia explode e surge o Rafa' });
S(190.15, 195.4, 'd', [
  a(190.4, 'três palavras', pr([15.6, 3.9, 14.4], [9.6, 3.6, 11.4]), 44, { deriva: .12 }),
  a(192.6, 'bom trabalho', pr([12.4, 4.4, 13.9], [10.3, 4.4, 9.6]), 32, { viagem: .95, deriva: .16 }),
  a(194.2, 'bom trabalho?', pr([6.8, 4.5, 13.0], [8.1, 4.4, 17.4]), 32, { viagem: .7, deriva: .12 }),
  a(195.1, 'Íris', pr([10.6, 4.4, 13.4], [12.6, 4.2, 17.6]), 38, { viagem: .55 })], (T) => { pe(T, ex(T, 'protagonista_bravo', 192.9, 'chocado', 194.3, 'protagonista_espanto'), ex(T, 'chocado', 193.2, 'horrorizado', 194.6, 'triste'), { head: [0, T > 194.4 ? -.7 : 0, 0] }, { head: [0, .1, 0], aL: [-.6, .4], aR: [-.6, .4] }); D('rafa', T, ...RS, .1 + .4 * (T > 192.3), ex(T, 'sorriso_malandro', 192.6, 'travesso', 193.9, 'gargalhada'), M.idle(T), T > 192.4 && T < 194 ? { aR: [-1.35, .3], lean: .06, head: [0, .25, .06] } : { aL: [-.45, -.62], aR: [-.45, -.62] }, { viseme: fala(T, 192.74, 193.9) }); N('rafa', 10); }, { light: 'tarde', desc: 'Bom trabalho, maninha' });
// puxa o cadeado
const RP = [8.15, 14.2];
S(195.4, 200.1, 'd', [
  a(195.7, 'agarra', pr([14.4, 3.5, 13.0], [8.2, 3.0, 15.8]), 38, { deriva: .12 }),
  a(196.8, 'puxa', pr([11.6, 2.6, 15.0], [8.3, 2.3, 16.2]), 30, { viagem: .6 }),
  a(198.3, 'duas mãos', pr([14.2, 3.7, 14.0], [8.2, 3.2, 15.6]), 38, { viagem: .8 }),
  a(199.6, 'nada', pr([11.6, 4.4, 17.2], [8.2, 4.1, 14.0]), 34, { viagem: .65 })], (T, fx) => { const f1 = T > 196.1 && T < 197.3, f2 = T > 198.0 && T < 199.4; const g = bate(T, .05), ent = easeOut(k(T, 195.45, 195.75)); const ag = T > 195.8 && T < 199.9;
  D('leo', T, ...LB, PI, ex(T, 'protagonista_espanto', 196.2, 'dor', 197.4, 'protagonista_bravo', 198.1, 'dor', 199.5, 'protagonista_durao'), M.idle(T), { lean: f1 || f2 ? .16 + g : 0, aL: [-.9, .7], aR: [-.9, .7], lL: -.25, lR: .25, head: [.1, 0, g] }); D('iris', T, ...IB, PI + .9, ex(T, 'horrorizado', 197.6, 'gritando'), M.idle(T), { aL: [-1.6, .2], aR: [-1.6, .2] }); N('iris', 1);
  D('rafa', T, lerp(RS[0], RP[0], ent), lerp(RS[1], RP[1], ent), 0, ex(T, 'determinado', 196.2, 'raiva_contida', 197.3, 'confuso', 198.0, 'furioso', 199.5, 'meme_raiva'), M.idle(T), ag ? { aL: f2 || T > 197.9 ? [-.78, -.36] : [.2, .4], aR: [-.78, -.36], lean: f1 || f2 ? -.12 - (f2 ? .14 : 0) + g : .12, lL: f2 ? -.55 : -.1, lR: f2 ? .2 : .1, head: [.25, 0, g] } : {}); N('rafa', 10); if (f1 || f2) { for (let j = 0; j < (f2 ? 26 : 14); j++) fx.fagulha(LB[0] + .2 + (hash(j + Math.floor(T * 30)) - .5) * 1.3, alt(...LB) + 2.5 + (hash(j * 3 + T) - .5) * 1.2, LB[1] - 1.0 - .4 * hash(j * 7)); for (let j = 0; j < 8; j++) fx.po(RP[0] + (hash(j + Math.floor(T * 12)) - .5) * 2, alt(...RP) + .3, RP[1] + .4); } }, { light: 'tarde', tremor: [{ t: 196.1, d: 1.1, a: .02 }, { t: 198.0, d: 1.3, a: .035 }], desc: 'Rafa puxa o cadeado com as duas mãos: nada' });
S(200.1, 207.45, 'd', [
  a(200.4, 'cadeado', pr([11.4, 3.9, 17.0], [8.2, 4.1, 13.2]), 36, { deriva: .12 }),
  a(202.2, 'serve', pr([10.6, 2.9, 14.6], [8.3, 2.4, 16.9]), 28, { viagem: .85, deriva: .14 }),
  a(203.6, 'mais rápido', pr([10.9, 4.5, 16.6], [8.1, 4.5, 13.0]), 30, { viagem: .8, deriva: .16 }),
  a(205.4, 'trancou', pr([11.8, 4.3, 12.4], [8.1, 4.2, 17.4]), 34, { viagem: .85 }),
  a(206.7, 'mãe', pr([13.4, 3.6, 15.0], [8.1, 3.8, 15.2]), 40, { viagem: .75 })], (T) => { D('leo', T, ...LB, PI, ex(T, 'protagonista_durao', 203.4, 'confuso', 204.6, 'protagonista_espanto', 206.4, 'chocado'), M.idle(T), {}); D('iris', T, ...IB, PI + .9, ex(T, 'horrorizado', 204, 'desesperado'), M.idle(T), {}); N('iris', 1);
  D('rafa', T, 8.15, 13.0, 0, ex(T, 'mal_humorado', 201.4, 'de_olho', 203.2, 'raiva_contida', 204.7, 'sorriso_malandro', 206.3, 'meme_malvado'), M.idle(T), T < 203 ? { aR: [-1.0 + .05 * Math.sin(T * 6), 0], aL: [.1, .3] } : T < 204.7 ? { aL: [-.45, -.62], aR: [-.45, -.62] } : { aR: [-1.45, -.1], aL: [.1, .35], lean: .1 }, { viseme: fala(T, 200.2, 202.6) || fala(T, 203.2, 204.7) || fala(T, 204.9, 206.1) || fala(T, 206.4, 207.3) }); N('rafa', 10); }, { light: 'tarde', desc: 'Quer saber quem trancou você? Pergunta para a sua mãe' });
// Íris chora; Léo vira as costas
const zV = T => 18.6 + .8 * (T - 210.2);
S(207.45, 212.6, 'd', [
  a(207.6, 'chora', pr([10.2, 4.2, 13.2], [13.4, 4.2, 17.8]), 32, { deriva: .14 }),
  a(209.2, 'não sabia', pr([17.0, 3.8, 13.6], [10.6, 3.6, 17.6]), 40, { viagem: .9 }),
  a(211.3, 'costas', { pos: T => [7.2, alt(7.2, 27) + 3.6, zV(T) + 8.2], look: T => [9.2, alt(9, 18) + 3.7, zV(T)] }, 38, { viagem: 1.1, arco: [6, 1.5, 3] })], (T, fx) => { const v = sg(T, 209.9, .5); D('iris', T, IB[0], IB[1], lerp(PI + .9, -PI / 2, sg(T, 208.4, .4)), ex(T, 'choro', 208.5, 'chorando_alto', 210.4, 'choro'), M.idle(T), T > 208.5 ? { aR: [-1.35, .1], aL: [-1.1, .3], lean: .1 } : { aL: [-1.75, -.3], aR: [-1.75, -.3], head: [.25, 0, 0] }, { viseme: fala(T, 208.65, 210) }); N('iris', 1);
  D('leo', T, LB[0], T < 210.2 ? LB[1] + .6 * v : zV(T), PI * (1 - v), ex(T, 'chocado', 208.6, 'triste', 210.1, 'raiva_contida', 211.4, 'protagonista_choro'), v > 0 ? lento(T) : M.idle(T), { head: [.2 * v, 0, 0] }); if (T < 208.1) { const dt = Math.max(0, T - 207.55); if (dt <= 0) D('rafa', T, 8.15, 13, 0, 'sorriso_malandro', M.idle(T)); else for (let j = 0; j < 60; j++) fx.po(8.15 + (hash(j) - .5) * 10 * dt, alt(8.15, 13) + .4 + 3 * hash(j * 3), 13 - 10 * dt * hash(j * 5)); } }, { light: 'tarde', desc: 'Íris chora; Léo vira as costas' });
// ir embora com raiva no um
const zW = T => 21.5 + .95 * (T - 212.6);
S(212.6, 219.45, 'd', [
  a(212.8, 'sabe', { pos: T => [5.4, alt(5.4, 30) + 3.2, zW(T) + 5.4], look: T => [8.8, alt(8.4, 24) + 4.1, zW(T)] }, 38, { deriva: .08 }),
  a(215.4, 'um', { pos: T => [10.6, alt(10, 27) + 2.6, zW(T) + 4.2], look: T => [8.3, alt(8.4, 24) + 2.4, zW(T)] }, 32, { viagem: .95, deriva: .1 }),
  a(217.4, 'vinte minutos', { pos: [-14, 12, 42], look: [9, 4.5, 25] }, 40, { viagem: 1.3, wide: true, deriva: .05 })], (T, fx, lt, set) => { D('leo', T, 8.4, zW(T), 0, ex(T, 'raiva_contida', 214.0, 'protagonista_bravo', 215.6, 'mal_humorado', 217, 'meme_emburrado'), lento(T, .75), { aL: [.5 * Math.sin(T * 4.7), .22], aR: [-.5 * Math.sin(T * 4.7), .22], lean: .2, head: [.12, 0, 0] });
  D('iris', T, IB[0], IB[1], -.4, 'choro', M.idle(T), { head: [.2, 0, 0] }); N('iris', 1); if (T > 215.8) for (let i = 0; i < 3; i++) pombo(set, i, 12.5 + i * 1.3, alt(12 + i, 20 + 2.4 * (T - 215.8)), 19 + 2.4 * (T - 215.8) + i, 0, T); for (let j = 0; j < 5; j++) fx.po(8.4 + (hash(j) - .5), alt(8.4, zW(T)) + .3, zW(T) - .8 - hash(j * 3)); }, { light: 'tarde', marV: .6, desc: 'Ir embora com raiva, no um' });
