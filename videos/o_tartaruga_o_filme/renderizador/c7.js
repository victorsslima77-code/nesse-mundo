import * as F from './f.js';
const { THREE, S, a, c, fr, frT, sg, k, fala, prop, naMao, pombo, lento, bate, N, conta, fantasma, L, CROWD, M, mix, setSel, setTrava, noColo, corKid, handW, SETS, POTES, B, rota, sm, P, ex, raia, fil, mod, corre, vento, V3, PI, solo, tip, Z0, ZL, saidaKid, clamp, lerp, easeOut, easeIn, hash, noise1 } = F;
// CAP 7 — O RESGATE (encenação do curta, recronometrada)
const XL = -1.6, XT = 1.65; const LN = T => Math.max(0, T);
S(333.6, 340.2, 'p', [
  a(333.9, 'Tobias', c([.8, 3.7, ZL - 8.4], [0, 3.4, ZL]), 40, { deriva: .13 }),
  a(335.0, 'mão', c([.9, 3.0, ZL - 6.4], [.1, 2.1, ZL]), 34, { viagem: .7, deriva: .12 }),
  a(336.1, 'desculpa', c([-.6, 4.3, ZL - 5.4], [1.4, 3.5, ZL]), 34, { viagem: .7 }),
  a(337.7, 'cinto', c([XT + .6, 2.1, ZL - 3.4], [XT, 1.7, ZL - .4]), 32, { viagem: .8, deriva: .13 }),
  a(339.5, 'dez', c([XT - 1.4, 2.0, ZL - 4.6], [XT - .2, 3.0, ZL]), 42, { viagem: .65, deriva: .18 })], (T, fx) => { B.passantes(T, fx); const so = sg(T, 334.4, .45), n = T < 338.65 ? conta(T, 337.9, 1, 9, .7) : T < 339.6 ? 10 : 10;
  P('leo', { T, x: XL, z: ZL, ry: PI, expr: ex(T, 'protagonista_medo', 334.6, 'protagonista_espanto', 338.7, 'chocado') }, M.idle(T), { aR: [lerp(0, -.7, so), .17], head: [.12, -.5, 0] });
  P('tobias', { T, x: XT, z: ZL, ry: PI, expr: ex(T, 'nervoso', 334.3, 'triste', 335.9, 'aliviado', 337.0, 'determinado'), viseme: fala(T, 336, 336.8) }, T > 337.2 ? mix(M.dial(T, T < 338.7 ? 1.2 : 0, 15), T > 339 ? { head: [-.05, 0, 0] } : {}) : M.idle(T), T < 337.2 ? { aL: [0, lerp(.17, .05, so)], head: [-.1, lerp(.3, T > 335.8 ? .6 : 0, so), 0] } : {}); N('tobias', n); if (T > 338.65) vento(fx, T, XT, ZL, 2, 24, '#39ff88', 4.4); }, { num: [{ t: 339.6, d: .55, txt: '10', cor: '#39ff88', x: .24, y: .34 }], ot: 60, desc: 'Tobias solta a mão e gira até o dez' });
S(340.2, 342.0, 'p', [a(340.3, 'nunca', c([XT + 2.6, 1.1, ZL - 6], [XT - .5, 3.1, ZL]), 44, { deriva: .16, orb: -.1 })], (T, fx) => { B.passantes(T, fx, 8); P('tobias', { T, x: XT, z: ZL, ry: PI, expr: 'protagonista_confiante' }, { aL: [.35, .28], aR: [.35, .28], lean: .1, lL: -.25, lR: .3, hip: -.06, head: [-.08, 0, 0] }); N('tobias', 10); vento(fx, T, XT, ZL, 2.3, 34, '#39ff88', 4.6); P('leo', { T, x: XL - .5, z: ZL + .6, ry: PI, expr: 'protagonista_espanto' }, M.idle(T), { aR: [-.5, .5], aL: [-.5, .5], lean: -.1, head: [.1, -.45, 0] }); }, { ot: 60, desc: 'O meu irmão nunca foi lento' });
const mx = T => 33 + 2.0 * (T - 342); const tM = T => T < 342.5 ? lerp(-5, 26.5, easeOut(k(T, 342, 342.45))) : T < 343.5 ? 26.5 : lerp(26.5, mx(T), sg(T, 343.5, .6));
S(342.0, 344.6, 'e', [
  a(342.1, 'todo dia', c([34.2, 4.3, -10.5], [26, 3.2, -15.9]), 44, { deriva: .14 }),
  a(343.1, 'um', c([30.2, 2.5, -13.4], [26.8, 2.3, -15.4]), 34, { viagem: .65 }),
  a(344.1, 'comigo', { pos: T => [mx(T) + 8, 4.4, -11.4], look: T => [mx(T) - .3, 3.9, -17] }, 40, { viagem: .7 })], (T, fx) => { const x = tM(T), co = T < 342.45, an = T > 343.5; P('leo', { T, x: mx(T), y: .6, z: -18.6, ry: PI / 2, expr: 'aliviado' }, M.walk(T, 1.25, .42), { aR: an ? [-.06, .17] : [.1, .1], head: [.05, an ? -.4 : 0, 0] }); P('tobias', { T, x, y: .6, z: -15.4, ry: PI / 2, expr: ex(T, 'determinado', 342.6, 'piscadinha', 343.4, 'feliz') }, co ? M.sprint(T) : an ? M.walk(T, 1.9, .5) : M.dial(T, 1.2, 14), an ? { aL: [-.06, .17] } : {}); N('tobias', co ? 10 : conta(T, 342.7, 10, 1, .5)); if (co) fx.rastro(5, x, .6, -15.4, 1, 0, 22, '#39ff88', 12, .8); }, { light: 'memoria', grade: 'quente', memory: true, sfx: 'whoosh', desc: 'Todo dia ele girava para o um só para andar comigo' });
S(344.6, 345.72, 'e', [a(344.7, 'tênis', { pos: T => [24.4 + 2 * (T - 344.6), 1.4, -14.4], look: T => [28.8 + 2 * (T - 344.6), 1.35, -15.4] }, 28, { deriva: .2 })], (T, fx, lt, set) => { const x = 29 + 2 * (T - 344.6); P('tobias', { T, x, y: .6, z: -15.4, ry: PI / 2, expr: 'sorriso' }, M.walk(T + .25, 1.15, .95)); for (const [b, i] of [['perna_e', 0], ['perna_d', 1]]) { const o = prop(set, 'furo', i); L.tobias.group.updateMatrixWorld(true); const bn = L.tobias.bones[b], q = new THREE.Quaternion(); bn.getWorldQuaternion(q); o.position.copy(bn.localToWorld(new THREE.Vector3(0, 2.012, .06))); o.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -PI / 2)); o.scale.setScalar(.95); } for (let j = 0; j < 5; j++) fx.po(x - 1 - hash(j) * 2, .9 + hash(j * 3), -15.4); }, { light: 'memoria', grade: 'quente', memory: true, desc: 'O tênis furado' });
S(345.72, 347.2, 'd', [a(345.8, 'cocos', { pos: [7.6, 5.6, 13.4], look: [3.6, 4.5, 20.6] }, 34, { deriva: .22 })], (T, fx, lt, set) => { const y = set.extra.alt(3.2, 20.5); P('tobias', { T, x: 3.2, y, z: 20.5, ry: PI * .84, expr: 'nervoso_sorrindo' }, M.idle(T), { aL: [-1.35, .1], aR: [-1.35, .1] }); naMao(prop(set, 'coco', 0), L.tobias, 'e', [0, -.1, -.5]); naMao(prop(set, 'coco', 1), L.tobias, 'd', [0, -.1, -.5]); for (let j = 0; j < 20; j++) fx.po(3.2 + (hash(j) - .5) * 4, y + .4 + (T - 345.6) * hash(j * 3), 20.5 + (hash(j * 7) - .5) * 4); }, { grade: 'quente', memory: true, desc: 'Os cocos em dois segundos' });
S(347.2, 348.75, 'p', [a(347.3, 'cara', c([XL + 1.3, 4.6, ZL - 5.2], [XL, 4.5, ZL]), 32, { deriva: .24 })], (T, fx) => { B.passantes(T, fx, 8); P('leo', { T, x: XL, z: ZL, ry: PI, expr: ex(T, 'protagonista_espanto', 347.9, 'protagonista_choro') }, M.idle(T), { head: [.05, -.4, 0] }); P('tobias', { T, x: XT, z: ZL, ry: PI, expr: 'determinado' }, M.idle(T), { lean: .2, lL: -.4, lR: .4 }); N('tobias', 10); vento(fx, T, XT, ZL, 2.2, 30, '#39ff88', 4.6); }, { ot: 60, desc: 'Estava tudo na minha cara' });
// ele vira um risco verde
const zt = T => T < 351.7 ? 165 - 44 * (T - 348.75) : lerp(35, 8, sg(T, 351.7, .45)); const Ot = T => T - 353.58 + 61.2;
const chT = T => lerp(58.8, 60.6, k(T, 348.75, 351.8)) ;
const multC = (T, fx) => { for (let i = 0; i < 60; i++) { const x = raia(i), z = 150 - 40 * (T - 348.75) * .55 - fil(i) * 8.5 - 4 + (i % 3); if (z < 26) continue; corre(fx, i, x, 0, z, -1, T, i % 2 ? 'gargalhada' : 'sorriso', 10, 3, 12); } };
S(348.75, 351.75, 'p', [
  a(348.9, 'risco', { pos: T => [.5, 6.9, zt(T) - 10], look: T => [0, 2.6, zt(T) + 1.5] }, 48, { deriva: .05, wide: true }),
  a(350.4, 'cem', { pos: T => [-3.6, 3.2, zt(T) - 6.5], look: T => [0, 2.6, zt(T) + 1.5] }, 44, { viagem: .7, orb: .1, wide: true }),
  a(351.2, 'mil', { pos: T => [4.2, 2.0, zt(T) - 5.5], look: T => [-.4, 2.7, zt(T) + 1] }, 46, { viagem: .5, wide: true })], (T, fx) => { multC(T, fx); P('tobias', { T, x: 0, z: zt(T), ry: PI, expr: ex(T, 'determinado', 350.6, 'furioso') }, M.sprint(T, 4.8)); N('tobias', 10); fx.rastro(5, 0, 0, zt(T), 0, -1, 26, '#39ff88', 16, .8); }, { ot: 62, sfx: 'whoosh', desc: 'Ele vira um risco verde e passa por mil' });
S(351.75, 356.1, 'p', [
  a(352.0, 'frente', { pos: [4.2, 15.4, -1.5], look: [0, 11.8, 12] }, 46, { deriva: .12, wide: true }),
  a(353.0, 'braços', c([1.8, 14.2, 2.2], [0, 12.6, 8.4]), 40, { viagem: .7 }),
  a(354.2, 'um', c([3.2, 14.6, 13.4], [0, 13.1, 8.2]), 40, { viagem: .7, arco: [3, 1, 0] }),
  a(355.3, 'gira', c([5.8, 17.2, 21], [-.4, 9.5, 2]), 48, { viagem: .8, wide: true })], (T, fx) => { const tb = lerp(61.0, 61.95, k(T, 352.2, 356.1)); B.turmaPonte(tb, fx); const z = T < 352.2 ? zt(T) : 8, y = solo(z, T); P('tobias', { T, x: 0, y, z, ry: T < 352.1 ? PI : lerp(PI, 0, sg(T, 352.1, .25)), expr: ex(T, 'determinado', 352.4, 'gritando'), viseme: undefined }, T < 352.2 ? M.sprint(T, 4.8) : M.para(T), T > 354.2 ? { aL: [-2.5 + .4 * Math.sin(T * 12), .5], aR: [-2.5 - .4 * Math.sin(T * 12), .5] } : {}); N('tobias', 10); }, { ot: 62, desc: 'A ponte! Gira para o um!' });
S(356.1, 360.95, 'p', [
  a(356.2, 'gira', c([4.2, 15.6, -4.6], [-.2, 12.0, 14]), 48, { deriva: .13, wide: true }),
  a(357.4, 'gritam', c([7.5, 15.0, -.5], [1.5, 10.6, 6.5]), 50, { viagem: .8, wide: true }),
  a(358.6, 'Caio', c([-8.0, 18.2, -5.0], [-3.0, 15.4, 2.0]), 42, { viagem: .75 }),
  a(360.3, 'parou', c([0, 19.5, -10], [0, 11.5, 10]), 48, { viagem: .85, wide: true, deriva: -.1 })], (T, fx) => { const tb = T < 357.6 ? lerp(61.95, 62.75, k(T, 356.1, 357.6)) : 62.75 + (T - 357.6); B.turmaPonte(tb, fx); P('tobias', { T, x: 0, y: solo(8, T), z: 8, ry: 0, expr: 'gritando' }, M.para(T)); N('tobias', 10);
  const zc = T < 357.9 ? 12 : lerp(12, 1.35, easeOut(k(T, 357.0, 358.4))), bz = k(T, 358.4, 359.9); P('caio', { T, x: -3.5, y: solo(zc, T), z: zc, ry: PI, expr: ex(T, 'meme_pavor', 359.6, 'horrorizado') }, T < 358.3 ? M.freia(T) : { aL: [-.4 + .9 * Math.sin(T * 14), 1.3], aR: [-.4 - .9 * Math.sin(T * 14), 1.3], lean: .22 * Math.sin(T * 7) * (1 - bz * .6), lL: -.3, lR: .5 * (1 - bz), head: [.3, 0, 0] }); N('caio', conta(T, 356.3, 10, 1, .6)); }, { ot: 62, tremor: [{ t: 356.9, d: .8, a: .03 }], desc: 'A turma gira e freia na beirada' });
// menos o Tobias
const Oq = T => T < 363.6 ? lerp(63.3, 65.15, k(T, 360.95, 363.6)) : 65.15 + (T - 363.6) * .95;
S(360.95, 363.55, 'p', [
  a(361.1, 'Tobias', c([1.6, 17.0, 13.5], [0, 13.0, 4.5]), 40, { deriva: .13 }),
  a(362.8, 'escorrega', c([2.0, 17.8, 9.8], [0, 13.6, 3.0]), 42, { viagem: .9, deriva: .15 })], (T, fx) => B.quedaTob(Oq(T), fx), { ot: Oq, desc: 'Menos o Tobias: ele escorrega' });
S(363.55, 364.85, 'p', [
  a(363.6, 'cai', { pos: T => [3.4, -3.0, -.4], look: T => [0, B.yCai(Math.max(Oq(T), 65.15)) + 2.4, .2] }, 52, { deriva: .1, wide: true })], (T, fx) => B.quedaTob(Oq(T), fx), { ot: Oq, sfx: 'whoosh', desc: 'E cai' });
S(364.85, 369.0, 'p', [
  a(365.1, 'eu', c([-2.6, 3.4, ZL - 6.4], [.4, 4.0, ZL]), 40, { deriva: .16 }),
  a(366.9, 'um', c([.8, 2.9, ZL - 3.6], [0, 2.3, ZL - .5]), 32, { viagem: .7 }),
  a(368.2, 'chegar', c([2.8, 6.4, ZL + 10], [.4, 4.9, 45]), 40, { viagem: .85, arco: [5, 2, 0], wide: true })], (T, fx) => { B.turmaPonte(67 + (T - 364.85), fx); P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'protagonista_medo', 366.6, 'protagonista_choro', 367.8, 'desesperado') }, M.idle(T), T > 367.5 ? { aR: [-1.55, .02], aL: [-.4, .4], lean: .2, head: [-.1, 0, 0] } : { aL: [-.5, .4], aR: [-.5, .4] }); }, { ot: 67, desc: 'Do outro lado da avenida, no um' });
// agarra o cadeado
const puxaoL = (T, fx, on, I = 22) => { if (!on) return; for (let j = 0; j < I; j++) { const w = hash(j + Math.floor(T * 30)) * 6.28, r = .35 + hash(j * 3 + Math.floor(T * 30)) * .8; fx.fagulha(Math.cos(w) * r, 2.15 + Math.sin(w) * r, ZL - .95); } };
S(369.0, 374.4, 'p', [
  a(369.3, 'agarro', c([1.3, 3.1, ZL - 4.6], [0, 2.8, ZL - .4]), 36, { deriva: .13 }),
  a(370.5, 'giro', c([-2.9, 2.2, ZL - 4.6], [.2, 3.7, ZL]), 38, { viagem: .55 }),
  a(371.75, 'giro', c([.6, 3.0, ZL - 3.5], [0, 2.4, ZL - .5]), 32, { viagem: .5 }),
  a(373.3, 'voz', c([2.4, 4.4, ZL - 5.6], [0, 4.2, ZL]), 34, { viagem: .75, deriva: .14 })], (T, fx) => { B.turmaPonte(72 + (T - 369), fx); const f = (T > 370.3 && T < 371.05) || (T > 371.6 && T < 372.1); P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'protagonista_medo', 370.2, 'protagonista_bravo', 371.1, 'dor', 371.6, 'furioso', 372.15, 'desesperado', 373.2, 'olhos_fechados') }, f ? M.forca(T) : M.dial(T, .15, 5), T > 372.4 ? { head: [.3, 0, 0], lean: .1 } : {}); setSel(L.leo, 1, f ? .14 * Math.sin(T * 30) : 0); puxaoL(T, fx, f); }, { ot: 72, tremor: [{ t: 370.3, d: .7, a: .03 }, { t: 371.6, d: .5, a: .035 }], desc: 'Giro, nada; giro, nada; e a voz da mãe' });
const memS = { grade: 'quente', memory: true };
S(374.4, 381.5, 's', [
  a(374.6, 'potes', c([2.6, 4.7, .6], [-.1, 4.2, -7.3]), 38, { deriva: .13 }),
  a(376.6, 'todo dia', c([-3.6, 4.4, -.6], [0, 3.5, -5.4]), 38, { viagem: 1.0, deriva: .12 }),
  a(378.4, 'apertado', c([1.2, 4.8, -.9], [0, 4.0, -6.2]), 34, { viagem: .95, deriva: .15 }),
  a(380.4, 'arrependeu', c([.6, 4.9, -1.6], [0, 4.6, -7.3]), 30, { viagem: .95, deriva: .13 })], (T, fx, lt, set) => { const ap = T > 377.2 && T < 379.4, g = Math.sin(T * 22); P('mae', { T, x: 0, z: -7.35, ry: 0, expr: ex(T, 'sorriso', 376.2, 'aliviado', 377.4, 'determinado', 379.5, 'triste', 380.6, 'choro'), viseme: fala(T, 374.5, 375.9) }, M.idle(T), ap ? { lean: .18, aL: [-1.36 + .08 * g, -.28], aR: [-1.36 - .08 * g, -.28], head: [.3, 0, bate(T, .02)] } : T < 376.2 ? { aL: [-1.35, .15], aR: [-1.35, .15] } : { aL: [-1.36, -.28], aR: [-1.36, -.28], head: [.25, 0, 0] }); if (ap) set.extra.potes[3].userData.tampa.rotation.y = -.5 * Math.sin(T * 9); }, { ...memS, sfx: 'whoosh', desc: 'Todo dia, cada dia mais apertado' });
S(381.5, 383.15, 's', [a(381.6, 'potes', c([3.4, 4.5, 1.2], [0, 3.6, -6]), 38, { deriva: .18 })], (T, fx, lt, set) => { const g = Math.sin(T * 26); P('leo', { T, x: 0, z: -7.35, expr: ex(T, 'determinado', 382.5, 'protagonista_gargalhada') }, { lean: .22, aL: [-1.28 + .12 * g, -.22], aR: [-1.28 - .12 * g, -.22], head: [.2, .1 * g, 0] }); P('mae', { T, x: -6.6, z: -3.4, ry: 1.1, expr: 'feliz' }, M.idle(T)); [3, 2, 4].forEach((i, j) => { const dt = T - (382.0 + j * .3), q = set.extra.potes[i].userData.tampa; if (dt > 0) { q.position.y = q.userData.p0.y + 7.5 * dt - 5.5 * dt * dt; q.rotation.set(dt * 9, dt * 22, 0); if (q.position.y < -1.6) q.position.y = -9; } }); }, { ...memS, desc: 'Então ela me deu potes' });
S(383.15, 384.6, 'p', [a(383.3, 'mão', c([-.5, 4.6, ZL - 5.0], [.1, 4.1, ZL - .6]), 34, { deriva: .22 })], (T, fx) => { B.turmaPonte(73, fx); P('leo', { T, x: 0, z: ZL, ry: PI, expr: ex(T, 'protagonista_choro', 383.9, 'determinado') }, M.idle(T), { aL: [-1.6, -.3], aR: [-1.6, -.3], head: [.15, 0, 0] }); }, { ot: 72, desc: 'A chave sempre foi a minha mão' });

// ---- É só um pote, Léo (trecho do teste) ----
{ const OFF = 384.6, OW = 70, TC0 = 3.34;
const Sx = (t0, t1, set, al, act, o) => S(t0 + OFF, t1 + OFF, set, al.map(q => ({ ...q, t: q.t + OFF, ...(typeof q.pos === 'function' ? { pos: T => q.pos(T - OFF), look: T => q.look(T - OFF) } : {}) })), (T, fx) => act(T - OFF, fx), { ...o, ot: 72, ono: (o.ono || []).map(q => ({ ...q, t: q.t + OFF })), num: (o.num || []).map(q => ({ ...q, t: q.t + OFF })), tremor: (o.tremor || []).map(q => ({ ...q, t: q.t + OFF })) });
const N10 = 5.04, N11 = 5.60, N12 = 6.10, TF = 6.55;
const nL = T => T < N10 ? 1 : T < N11 ? 10 : T < N12 ? 11 : 12;
const gira = T => (T > 1.74 && T < 2.2) || (T > 2.6 && T < TC0);
const leoZ = T => ZL - 62 * clamp((T - TF) / 0.85) ** 1.7;
function leo(T, fx) {
  B.turmaPonte(T + OW, fx); const c = T - TC0; setSel(L.leo, nL(T));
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
Sx(0, 6.5, 'p', [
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
Sx(6.5, 7.5, 'p', [
  { palavra: 'FUUUM', t: 6.5, pos: T => [4.6, 3.0, ZL + 8.5 - 26 * clamp((T - 6.62) / 0.78) ** 1.8], look: T => [0, 4.0, Math.min(ZL - 4, leoZ(T) - 6)], f: 62, deriva: 0.1, wide: true }], leo,
  { light: 'frente', livre: true, sfx: 'whoosh', ono: [{ t: 6.56, d: 0.7, txt: 'FUUUUM!', cor: '#FF4A36', x: 0.5, y: 0.2 }], tremor: [{ t: 6.55, d: 0.6, a: 0.05 }], desc: 'Léo dispara no 12' });
}
// o mundo inteiro para
const TF0 = 392.1; const cong = 72.0;
const multF = fx => B.turmaPonte(cong, fx);
const gotas = (fx, n, cx, cy, cz, r) => { for (let j = 0; j < n; j++) fx.agua(cx + (hash(j) - .5) * r, cy + (hash(j * 3) - .5) * r * .6, cz + (hash(j * 7) - .5) * r); };
S(392.1, 396.35, 'p', [
  a(392.3, 'para', c([5.4, 7.0, 87], [-.6, 3.4, 60]), 46, { wide: true, deriva: .1 }),
  a(393.9, 'gotas', c([2.8, 3.9, 69.4], [-.3, 4.3, 76.5]), 38, { viagem: 1.0, deriva: .12, wide: true }),
  a(395.2, 'pombos', c([3.6, 4.3, 71.0], [-1.6, 5.3, 66.0]), 36, { viagem: .95, deriva: .14 })], (T, fx, lt, set) => { multF(fx); gotas(fx, 90, .4, 4.2, 73, 7); for (let i = 0; i < 5; i++) pombo(set, i, -.4 - 1.5 * (i % 3), 4.7 + .9 * (i % 2) + i * .2, 67.4 - i * .9, PI * .8, 2.13, 0, 1); for (let i = 0; i < 8; i++) CROWD.add(70 + i, mix(M.sprint(i * .37), { x: (i % 2 ? 1 : -1) * (6 + (i % 3) * 2), z: 46 + i * 2.3, ry: PI }), 'chocado', 10); const z = 78 - 1.2 * (T - 392.1); P('leo', { T, x: 0, z, ry: PI, expr: 'protagonista_espanto' }, M.walk(T * .6, 1, .6), { head: [-.05, .35 * Math.sin(T), 0] }); N('leo', 12); fx.rastro(3, 0, 0, z, 0, -1, 8, '#ff4a36', 10); }, { ot: cong, tint: () => 'rgba(90,150,255,0.10)', desc: 'O mundo inteiro para: gotas e pombos parados no ar' });
const zp = T => 50 - 5.2 * (T - 396.35);
S(396.35, 398.35, 'p', [
  a(396.5, 'dessa vez', { pos: T => [3.4, 2.6, zp(T) - 8.5], look: T => [-1.6, 3.8, zp(T)] }, 42, { deriva: .1 }),
  a(397.7, 'passo por eles', { pos: T => [4.2, 4.6, zp(T) + 5.5], look: T => [-3.2, 4.8, zp(T) - 3] }, 44, { viagem: .8 })], (T, fx, lt, set) => { multF(fx); for (let i = 0; i < 4; i++) pombo(set, i, -4.4 - 1.3 * (i % 2), 4.2 + .9 * (i % 2) + .2 * i, 44 - i * 2.2, PI, 1.1 + i, 0, 1); for (let i = 0; i < 8; i++) CROWD.add(70 + i, mix(M.sprint(i * .37), { x: (i % 2 ? 1 : -1) * (6.4 + (i % 3) * 2), z: 50 - i * 2.6, ry: PI }), i % 2 ? 'chocado' : 'gargalhada', 10); P('leo', { T, x: 0, z: zp(T), ry: PI, expr: ex(T, 'protagonista_confiante', 397.4, 'protagonista_gargalhada') }, M.run(T, 1.5, .9), { head: [-.05, -.5, 0] }); N('leo', 12); fx.rastro(3, 0, 0, zp(T), 0, -1, 14, '#ff4a36', 14); }, { ot: cong, tint: () => 'rgba(90,150,255,0.08)', desc: 'Dessa vez, sou eu que passo por eles' });
// atravessa, pula e agarra
const Os = T => T < 399.6 ? lerp(78.05, 78.82, k(T, 398.35, 399.6)) : T < 401.2 ? lerp(78.82, 79.3, k(T, 399.6, 401.2)) : 79.3 + (T - 401.2) * .75;
const LPx = (T, dx, dy, dz) => { const t = Os(T); const ty = tip(78).y, tz = tip(78).z; if (t < 78.82) { const z = lerp(ZL, tz + .5, clamp((t - 78.14) / .68) ** 1.6); return [dx, B.solo(z, 78) + dy, z + dz]; } if (t < 79.3) { const q = (t - 78.82) / .48; return [lerp(0, -1.2, q) + dx, lerp(ty, -6, q * q) + 1.2 * Math.sin(PI * q) + dy, lerp(tz + .5, 0, q) + dz]; } return [-1.2 + 21 * (t - 79.3) + dx, -6.5 + dy, dz]; };
S(398.35, 399.62, 'p', [a(398.4, 'atravesso', { pos: T => LPx(T, 3.4, 3.6, 10), look: T => LPx(T, -.2, 3.6, -5) }, 50, { deriva: .05, wide: true })], (T, fx) => B.salva(Os(T), fx), { ot: Os, sfx: 'whoosh', tremor: [{ t: 398.4, d: .9, a: .03 }], desc: 'Atravessa a avenida' });
S(399.62, 401.25, 'p', [a(399.7, 'pulo', { pos: [10.5, 14.2, -2.2], look: T => LPx(T, -.4, 2.8, 0) }, 50, { deriva: .03, wide: true })], (T, fx) => { B.salva(Os(T), fx); gotas(fx, 160, 0, 2, 0, 12); }, { ot: Os, desc: 'Pula no vazio' });
S(401.25, 403.25, 'p', [
  a(401.35, 'agarro', { pos: T => LPx(T, 11, 2.4, 3.5), look: T => LPx(T, 0, 3.0, 0) }, 44, { deriva: .04, wide: true }),
  a(402.6, 'palmo', { pos: T => LPx(T, 8.4, 1.5, -4.6), look: T => LPx(T, .2, 3.2, 0) }, 40, { viagem: .8, deriva: .06, arco: [2, .8, 0] })], (T, fx) => B.salva(Os(T), fx), { ot: Os, sfx: 'whoosh', tremor: [{ t: 401.25, d: .4, a: .05 }], desc: 'Agarra o Tobias a um palmo da água' });
// na margem
const MG = [0, 0, 66];
S(403.25, 409.6, 'p', [
  a(403.5, 'olho', c([2.8, 4.7, 73.4], [-.2, 4.1, 67]), 36, { deriva: .13 }),
  a(405.1, 'demorou', c([-2.4, 4.9, 71.8], [-.8, 4.3, 67.2]), 32, { viagem: .75 }),
  a(406.6, 'aperto', c([6.6, 3.8, 70.2], [0, 3.6, 66.6]), 38, { viagem: .8 }),
  a(408.8, 'um', c([3.4, 4.8, 71.0], [0, 4.2, 66]), 34, { viagem: .95, deriva: .14 })], (T, fx) => { B.turmaPonte(74 + (T - 403), fx); const ab = sg(T, 405.9, .5); P('leo', { T, x: MG[0], z: MG[2], ry: 0, expr: ex(T, 'protagonista_medo', 403.9, 'protagonista_espanto', 405.0, 'protagonista_gargalhada', 406.2, 'olhos_fechados', 407.7, 'aliviado'), viseme: fala(T, 407.75, 409.4) }, M.idle(T), ab < .05 ? M.carrega(T) : { aL: [-1.15, -.25 * ab], aR: [-1.15, -.25 * ab], head: [.2, 0, .08 * ab], lean: .05 }); N('leo', 12);
  if (T < 405.9) { P('tobias', { T, x: 0, z: 0, expr: ex(T, 'olhos_fechados', 403.45, 'piscadinha', 404.4, 'sorriso'), viseme: fala(T, 404.71, 405.5) }, { aL: [-.2, .15], aR: [-.35, .15], lL: -.3, lR: -.15, head: [.2, -1.0, 0] }); noColo(L.leo, L.tobias); } else P('tobias', { T, x: MG[0], y: .15 + .12 * Math.abs(Math.sin(T * 3)), z: MG[2] + 1.75, ry: PI, expr: 'feliz' }, M.idle(T), { aL: [-1.2, -.3], aR: [-1.2, -.3], head: [.1, .35, 0] }); fantasma('tobias'); fantasma('leo'); N('tobias', 10); for (let j = 0; j < 8; j++) { const u = mod(T * .9 + j / 8, 1); fx.agua(MG[0] + (hash(j) - .5) * 3, 3 - 3 * u, MG[2] + .8 + hash(j * 3)); } }, { ot: 72, desc: 'Você demorou. É que eu vim do um' });
