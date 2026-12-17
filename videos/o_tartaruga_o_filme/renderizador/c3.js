import * as F from './f.js';
const { THREE, S, a, c, fr, frT, sg, k, fala, prop, naMao, pombo, lento, bate, N, conta, fantasma, L, CROWD, M, mix, setSel, setTrava, noColo, corKid, handW, SETS, POTES, B, rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, saidaKid, clamp, lerp, easeOut, easeIn, hash, noise1 } = F;
// CAP 3 — ÍRIS
const cs = (p, l) => c([p[0], p[1] + .5, p[2]], [l[0], l[1] + .8, l[2]]);
const YS = .6, IR = [5.0, -20.0], LE = [-1.2, -18.4];
S(100.1, 106.1, 'e', [
  a(100.3, 'saída', c([-11, 5.4, 5], [0, 5.4, -28]), 50, { wide: true, deriva: .18 }),
  a(101.7, 'risco', c([1.5, 4.2, 1.5], [40, 3.2, -8]), 52, { viagem: .85, wide: true, deriva: .2 }),
  a(102.9, 'tartaruga', cs([5.8, 4.0, -8.2], [.3, 3.6, -17]), 42, { viagem: .85 }),
  a(104.9, 'ninguém', cs([-4.2, 8.0, -5.5], [-.6, 2.2, -19.5]), 44, { viagem: .9, wide: true, deriva: -.08 })], (T, fx) => { const To = T - 100.1 + 29.2;
  for (let i = 0; i < 44; i++) { const q = saidaKid(i, To); if (!q) continue; if (Math.abs(q.x - LE[0]) < 2.4 && Math.abs(q.z - LE[1]) < 3) continue; if (T > 103.3 && q.x < 14) continue; const y = q.z < -24.6 ? .1 : q.z < -12 ? .6 : 0; CROWD.add(i, mix(M.sprint(T + i * .3), { x: q.x, y, z: q.z, ry: q.ry }), i % 3 ? 'gargalhada' : 'sorriso', 10); fx.rastro(i, q.x, y, q.z, q.dx, q.dz, 17, corKid(i).camiseta, 6); }
  const rx = lerp(-34, 60, k(T, 102.0, 104.1) ** 1.0); if (T > 102 && T < 104.1) { const para = T > 102.45 && T < 103.4; const x = T < 102.45 ? lerp(-30, 2.7, easeOut(k(T, 102, 102.45))) : para ? 2.7 : 2.7 + 70 * (T - 103.4) ** 1.3; P('rafa', { T, x, y: .6, z: -14.6, ry: para ? PI + .75 : PI / 2, expr: 'gargalhada', viseme: fala(T, 102.6, 103.5) }, para ? M.laugh(T) : M.sprint(T), para ? { aR: [-1.5, .05] } : {}); N('rafa', 10); if (!para) fx.rastro(77, x, .6, -14.6, 1, 0, 18, '#b060ff', 12); }
  P('leo', { T, x: LE[0], y: YS, z: LE[1], ry: T < 102 ? PI / 2 - .5 : .45, expr: ex(T, 'protagonista_medo', 102.6, 'triste', 104.2, 'decepcionado') }, M.idle(T), T < 102.2 ? { aL: [-1.3, .4], aR: [-1.3, .4], head: [.1, .3 * Math.sin(T * 9), 0] } : T > 104.4 ? { aL: [-.7, .65], aR: [-.7, .65], lean: -.08 } : {}); for (let j = 0; j < 30; j++) if (T > 103.6) fx.po((hash(j) - .5) * 26, .5 + .8 * hash(j * 3), -15 + 8 * (hash(j * 7) - .5)); }, { sfx: 'whoosh', desc: 'Na saída a turma some; Tchau, tartaruga!' });
// Íris no portão
S(106.1, 114.1, 'e', [
  a(106.4, 'sobrou', cs([-4.4, 3.4, -11.8], [1.8, 3.3, -19.6]), 44, { deriva: .12 }),
  a(108.3, 'menina', cs([2.2, 3.2, -13.6], [5.1, 3.2, -20]), 42, { viagem: .95 }),
  a(109.95, 'Íris', cs([4.0, 4.4, -16.2], [5.0, 4.4, -20]), 36, { viagem: .8, deriva: .16 }),
  a(111.4, 'engraçada', cs([7.8, 4.0, -15.8], [4.8, 4.1, -20]), 38, { viagem: .7, orb: -.1 }),
  a(113.1, 'defeito', cs([5.0, 4.9, -16.4], [4.9, 4.5, -20]), 36, { viagem: .8, deriva: .2 })], (T, fx) => {
  P('iris', { T, x: IR[0], y: YS, z: IR[1], ry: lerp(-.1, -.35, sg(T, 110.6)), expr: ex(T, 'sorriso', 109.9, 'feliz', 111.2, 'lingua', 111.8, 'travesso', 112.9, 'sorriso') }, M.idle(T), T > 111.2 && T < 111.9 ? { aL: [-2.5, .5], aR: [-2.5, .5], head: [0, 0, .16 * Math.sin(T * 9)] } : T > 109.8 && T < 111 ? { aR: [-2.6, .35 + .2 * Math.sin(T * 11)] } : { aL: [.2, .12], aR: [.2, .12], head: [0, -.1, .06] }); N('iris', T > 111.9 && T < 112.9 ? 3 : 3); if (T > 111.9 && T < 112.8) vento(fx, T, IR[0], IR[1], 1.9, 16, '#ffd23f', 4.5);
  P('leo', { T, x: LE[0], y: YS, z: LE[1], ry: lerp(.45, PI / 2 + .3, sg(T, 107.3)), expr: ex(T, 'decepcionado', 107.2, 'protagonista_espanto', 109.8, 'surpreso_feliz') }, M.idle(T), {}); for (let j = 0; j < 14; j++) { const u = mod(T * .22 + hash(j), 1); fx.risco(-12 + 34 * u, 5 - 4 * u + Math.sin(T * 2 + j), -23 + 8 * hash(j * 3), Math.cos(T * 3 + j), .3, Math.sin(T * 3 + j), .34, .16, '#8fd05a'); } }, { sfx: '', desc: 'Sobrou a Íris, parada no portão' });
S(114.1, 115.65, 'e', [a(114.2, 'gêmea', c([3.2, 4.5, -14.4], [3.2, 4.2, -20]), 40, { deriva: .22 })], (T, fx) => { const p = { aL: [-.45, -.62], aR: [-.45, -.62], head: [0, 0, .07] };
  P('iris', { T, x: IR[0], y: YS, z: IR[1], ry: -.12, expr: ex(T, 'sorriso', 114.6, 'sorriso_malandro') }, M.idle(T), p); N('iris', 3); if (T > 114.42) { P('rafa', { T, x: 1.2, y: YS, z: IR[1], ry: .12, expr: 'sorriso_malandro' }, M.idle(T), p); N('rafa', 10); if (T < 114.9) vento(fx, T, 1.2, IR[1], 2.1, 26, '#b060ff', 5); } }, { sfx: '', desc: 'Irmã gêmea do Rafa' });
// pose e tropeço em câmera lenta
S(115.65, 120.85, 'e', [
  a(115.9, 'pose', cs([2.2, 2.2, -13.6], [-1.2, 3.8, -18.4]), 42, { deriva: .16 }),
  a(117.3, 'tropeço', { pos: [1.2, 2.6, -11.6], look: T => [lerp(-.6, 1.2, k(T, 117.2, 120.5)), lerp(4.0, 2.2, k(T, 117.2, 120.5) ** 1.5), -18.4] }, 42, { viagem: .7 }),
  a(119.0, 'quatro segundos', { pos: [6.0, 3.0, -11.8], look: T => [lerp(-.4, 1.8, k(T, 117.2, 120.5)), lerp(4.0, 1.8, k(T, 117.2, 120.5) ** 1.5), -18.4] }, 40, { viagem: .9 }),
  a(120.4, 'cair', c([5.2, 2.4, -12.2], [2.0, 1.5, -18.4]), 40, { viagem: .6 })], (T, fx) => { const q = k(T, 117.2, 120.5), r = 1.5 * q ** 1.7; const s = Math.sin(T * 5);
  if (T < 117.1) P('leo', { T, x: LE[0], y: YS, z: LE[1], ry: .7, expr: ex(T, 'protagonista_confiante', 116.5, 'piscadinha') }, M.idle(T), { aR: [-2.5, -.35], aL: [.1, .5], lean: -.08, head: [-.1, -.2, .1], lL: -.12, lR: .25 });
  else { P('leo', { T, x: LE[0], y: YS + .48 * Math.sin(r), z: LE[1], ry: PI / 2, rx: r, expr: ex(T, 'protagonista_espanto', 118.3, 'meme_pavor', 119.6, 'meme_grito', 120.5, 'meme_nocaute') }, { aL: [-1.2 - 1.4 * q + .35 * s, .8 - .3 * q], aR: [-1.2 - 1.4 * q - .35 * s, .8 - .3 * q], lL: .5 * Math.sin(T * 3) * (1 - q), lR: -.5 * Math.sin(T * 3) * (1 - q) + .3, head: [-.6 * q, -.35, 0] }); fantasma('leo', T > 119.9); if (T > 120.45) for (let j = 0; j < 46; j++) { const e = T - 120.45, w = hash(j) * 6.28; fx.po(2 + Math.cos(w) * (2 + 5 * hash(j * 3)) * e * 2.4, .9 + hash(j * 5) * 1.4, LE[1] + Math.sin(w) * (2 + 4 * hash(j * 3)) * e * 2.4); } }
  P('iris', { T, x: IR[0] + 1.2, y: YS, z: IR[1] - .6, ry: -1.1, expr: ex(T, 'sorriso', 117.5, 'confuso', 119.2, 'chocado') }, M.idle(T), T > 119 ? { aL: [-2.4, -.3], aR: [-2.4, -.3] } : {}); N('iris', 3);
  if (T > 117.3) pombo(SETS.e, 0, -6.4 + 1.9 * (T - 117.3), YS, -15.2, PI / 2, T); }, { sfx: '', tremor: [{ t: 120.47, d: .3, a: .03 }], desc: 'Léo faz pose e demora quatro segundos para cair' });
// ela ri e estende a mão
const IP = [4.6, -18.4];
S(120.85, 128.5, 'e', [
  a(121.0, 'ri', cs([1.0, 3.0, -14.6], [4.6, 4.2, -18.5]), 40, { deriva: .13 }),
  a(122.2, 'não ri de mim', cs([6.8, 3.4, -10.4], [2.6, 2.9, -18.4]), 46, { viagem: .8 }),
  a(123.2, 'mão', cs([2.6, 3.0, -10.8], [2.6, 2.4, -18.4]), 40, { viagem: .6 }),
  a(125.3, 'um', cs([1.9, 4.6, -15.6], [4.8, 4.5, -18.5]), 36, { viagem: .95 }),
  a(127.1, 'ninguém', cs([4.2, 4.6, -15.9], [1.0, 4.5, -18.4]), 36, { viagem: .85, deriva: .14 })], (T, fx) => { const le = sg(T, 123.6, 1.0), r = 1.5 * (1 - le); const pega = sg(T, 122.8, .4) * (1 - sg(T, 125.0, .4));
  P('leo', { T, x: lerp(LE[0], 1.0, le), y: YS + .48 * Math.sin(r), z: LE[1], ry: PI / 2, rx: r, expr: ex(T, 'meme_nocaute', 121.8, 'envergonhado', 123.4, 'protagonista_espanto', 125.2, 'surpreso_feliz', 126.4, 'surpreso_feliz') }, le > .95 ? M.idle(T) : { aL: [-2.6, .5], aR: [-1.6 - .6 * (1 - le), .1], head: [-.5 * (1 - le), -.2, 0] }, le > .95 ? { head: [.05, -.1, 0], aR: [lerp(0, -1.3, pega), 0] } : {}); fantasma('leo', r > .5);
  P('iris', { T, x: IP[0], y: YS, z: IP[1], ry: -PI / 2, expr: ex(T, 'gargalhada', 121.9, 'feliz', 123.2, 'sorriso', 124.7, 'olhando_dir', 125.4, 'sorriso'), viseme: fala(T, 124.3, 126.1) }, T < 122.2 ? mix(M.laugh(T), { lean: .05 + .05 * Math.sin(T * 14), aL: [-.6, -.3], aR: [-.6, -.3] }) : M.idle(T), T > 122.2 ? { lean: .32 * pega * (1 - le), aL: [lerp(0, -1.15, pega), 0], aR: [.05, .12], head: [.3 * pega * (1 - le), .1, .06] } : {}); N('iris', 3); }, { sfx: '', desc: 'Íris estende a mão: como é andar no um?' });
// "dá tempo de escutar as coisas"; ela gira para o um
S(128.5, 135.0, 'e', [
  a(128.8, 'assim', cs([4.0, 4.0, -15.2], [.9, 4.2, -18.4]), 38, { deriva: .12 }),
  a(130.5, 'escutar', cs([-2.6, 3.4, -13.0], [2.6, 5.0, -19]), 46, { viagem: .95 }),
  a(131.9, 'em volta', cs([1.6, 4.1, -14.4], [4.8, 4.3, -18.4]), 38, { viagem: .8 }),
  a(133.2, 'cinto', c([1.9, 2.9, -17.0], [4.0, 2.6, -18.4]), 34, { viagem: .7 }),
  a(134.5, 'um', c([1.4, 2.8, -17.3], [3.95, 2.6, -18.4]), 30, { viagem: .5 })], (T, fx) => {
  P('leo', { T, x: 1.0, y: YS, z: LE[1], ry: PI / 2 - .25, expr: ex(T, 'pensativo', 129.6, 'sorriso', 131.6, 'protagonista_confiante'), viseme: fala(T, 128.6, 129.1) || fala(T, 130, 131.2) }, M.idle(T), T > 129.8 && T < 131.7 ? { aL: [-2.5, -.28], head: [-.15, .2, -.14] } : { head: [0, -.1, 0] }); fantasma('leo', false);
  P('iris', { T, x: IP[0], y: YS, z: IP[1], ry: -PI / 2, expr: ex(T, 'olhando_dir', 131.3, 'espanto', 132.6, 'concentrado', 134.0, 'olhos_fechados') }, T > 132.6 && T < 134 ? M.dial(T, .9, 9) : M.idle(T), T > 131.4 && T < 132.6 ? { head: [-.15, .8 * Math.sin((T - 131.4) * 5), 0] } : {}); N('iris', T < 133.2 ? 3 : T < 133.65 ? 2 : 1); for (let j = 0; j < 10; j++) { const u = mod(T * .16 + hash(j), 1); fx.risco(-10 + 30 * u, 5.6 - 4 * u + .6 * Math.sin(T * 2 + j), -22 + 8 * hash(j * 3), Math.cos(T * 3 + j), .3, Math.sin(T * 3 + j), .34, .16, '#8fd05a'); } }, { sfx: '', desc: 'Íris gira o seletor até o um' });
// passarinho
const BR = [13.2, 2.45, -23.7];
S(135.0, 139.9, 'e', [
  a(135.3, 'olhos', cs([2.0, 4.6, -16.6], [4.6, 4.75, -18.5]), 30, { deriva: .2 }),
  a(137.1, 'passarinho', c([11.6, 3.5, -20.4], [13.2, 3.15, -23.7]), 28, { viagem: 1.0, deriva: .2 }),
  a(139.0, 'sempre', cs([9.6, 4.0, -13.6], [3.4, 4.1, -18.6]), 40, { viagem: .95 })], (T, fx, lt, set) => { const b = prop(set, 'passaro'); b.position.set(BR[0], BR[1] + .12 * Math.abs(Math.sin(T * 7)), BR[2]); b.scale.setScalar(.85); b.rotation.set(0, -.5 + .3 * Math.sin(T * 2), 0); b.userData.cab.rotation.x = -.35 * Math.abs(Math.sin(T * 14)); for (let j = 0; j < 3; j++) { const u = mod(T * .7 + j / 3, 1); if (T > 136) fx.fagulha(BR[0] - .4 - u * 1.6, BR[1] + 1 + u * 1.6, BR[2] + .6 + .4 * Math.sin(u * 9)); }
  P('iris', { T, x: IP[0], y: YS, z: IP[1], ry: lerp(-PI / 2, PI - .9, sg(T, 136.0, .6)), expr: ex(T, 'olhos_fechados', 135.25, 'surpreso_feliz', 136.6, 'surpreso_feliz', 138.6, 'feliz'), viseme: fala(T, 136.7, 138) }, M.idle(T), { aR: T > 136.5 ? [-1.5, .1] : [0, .1], aL: [-.3, -.2], head: [-.12, 0, .05] }); N('iris', 1);
  P('leo', { T, x: 1.0, y: YS, z: LE[1], ry: PI / 2 + .25, expr: ex(T, 'sorriso', 138.2, 'protagonista_confiante'), viseme: fala(T, 138.5, 139.6) }, M.idle(T), { head: [0, 0, .06] }); }, { sfx: '', desc: 'Tem passarinho nessa rua? Sempre teve' });
// os três andando
const w3 = T => 14 + 1.7 * (T - 139.9);
S(139.9, 143.95, 'e', [
  a(140.1, 'fomos', { pos: T => [w3(T) + 9, 3.9, -9.6], look: T => [w3(T), 3.9, -17] }, 44, { deriva: .12 }),
  a(141.7, 'eu, ela', { pos: T => [w3(T) + 6.6, 3.8, -15.6], look: T => [w3(T), 4.5, -17.2] }, 42, { viagem: .9 }),
  a(143.0, 'vela', { pos: T => [w3(T) + 3.8, 4.9, -7.6], look: T => [w3(T) - 2.0, 3.9, -16.0] }, 44, { viagem: .7 })], (T, fx) => { const x = w3(T);
  P('leo', { T, x, y: YS, z: -19.0, ry: PI / 2, expr: ex(T, 'sorriso', 141.6, 'envergonhado', 142.6, 'sorriso') }, M.walk(T, 1.15, .42), { head: [0, -.35 * (T > 141), 0] }); P('iris', { T, x, y: YS, z: -15.0, ry: PI / 2, expr: ex(T, 'feliz', 141.4, 'sorriso') }, M.walk(T + .3, 1.15, .42), { head: [-.1, .35 * (T > 140.8), .05] }); N('iris', 1);
  P('tobias', { T, x: x - 4.4, y: YS, z: -13.6, ry: PI / 2, expr: ex(T, 'assobiando', 142.3, 'entediado', 143.1, 'piscadinha') }, M.walk(T, 1.5, .45), T > 142.2 ? { aR: [-1.35, 0], aL: [0, .1] } : {}); if (T > 142.1) { const h = handW(L.tobias, 'd'); for (let j = 0; j < 8; j++) fx.fagulha(h.x + .1, h.y + .5 + .12 * j * hash(j + Math.floor(T * 20)), h.z + (hash(j * 3 + T) - .5) * .1); } }, { sfx: '', desc: 'Eu, ela e o Tobias segurando vela' });
