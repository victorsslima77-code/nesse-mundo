// Plano de filmagem: "O ônibus que voou" (tempos da narração tratada, 100,22 s). Coordenadas three.js (ver sets.js).
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1 } from './core.js';
import { CAST, pose, M, mix, handW, headW } from './cast.js';
import { SETS } from './sets.js';
export { setupCast } from './cast.js';
const SM = u => u * 0.55 + ease(u) * 0.45;
function cam(keys, o = {}) {
  return (u) => { const e = (o.ease || SM)(u); const n = keys.length - 1; const x = e * n; const i = Math.min(n - 1, Math.floor(x)); const f = x - i; const a = keys[i], b = keys[i + 1];
    const L3 = (p, q) => [lerp(p[0], q[0], f), lerp(p[1], q[1], f), lerp(p[2], q[2], f)];
    return { p: L3(a[0], b[0]), l: L3(a[1], b[1]), f: lerp(a[2] ?? 55, b[2] ?? 55, f), r: lerp(a[3] || 0, b[3] || 0, f), shake: o.shake ?? 0.3 }; };
}
// câmera que acompanha um ponto móvel: off = deslocamento da câmera, lo = deslocamento do alvo
function follow(fn, off0, off1, lo = [0, 0, 0], f0 = 55, f1, r0 = 0, r1, sh = 0.35) { return (u, lt) => { const p = fn(u, lt); const e = SM(u);
  return { p: [p.x + lerp(off0[0], off1[0], e), p.y + lerp(off0[1], off1[1], e), p.z + lerp(off0[2], off1[2], e)], l: [p.x + lo[0], p.y + lo[1], p.z + lo[2]], f: lerp(f0, f1 ?? f0, e), r: lerp(r0, r1 ?? r0, e), shake: sh }; }; }
const P = (av, base, ...mo) => pose(av, mix(...mo, base));
const blink = (t, s = 0) => ((t + 1.3 + s * 1.7) % 3.1) < 0.06;
const talk = (T, a, b) => { if (T < a || T > b) return 'X'; const k = Math.floor((T - a) / 0.085); return ['C', 'D', 'E', 'B', 'D', 'C', 'F', 'D'][k % 8]; };
const ry = (dx, dz) => Math.atan2(dx, dz);
const face = (from, to) => ry(to[0] - from[0], to[1] - from[1]);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const X = () => CAST.x, Z = () => CAST.z;
const E = () => SETS.mundo.extra;
// ---------- rampa: perfil (z do mundo -> altura) ----------
const RZ0 = 21, RZ1 = -17, RH = 15;
export const rampY = z => { const t = clamp((RZ0 - z) / (RZ0 - RZ1)); return RH * Math.pow(t, 2.2) + 0.1; };
const rampSlope = z => { const t = clamp((RZ0 - z) / (RZ0 - RZ1)); return RH * 2.2 * Math.pow(t, 1.2) / (RZ0 - RZ1); };
// ---------- ônibus ----------
export const FLASH = T => T >= 74.05 && T < 82.45;   // lembrança: o ônibus está na garagem
export function busState(T) {
  let z = 79, y = 0, pitch = 0, roll = 0, sh = 0, x = 0;
  if (T < 55.4 || FLASH(T)) { z = 79; sh = T > 51.3 && T < 55.4 ? 0.06 : 0; }
  else if (T < 57.6) { const u = (T - 55.4) / 2.2; z = lerp(79, 56, 1 - Math.pow(1 - u, 2.2)); sh = 0.08; }      // sai da garagem e freia no pátio
  else if (T < 82.4) { z = 56; sh = 0.06; }                                                                    // espera, motor ligado (longe da rampa)
  else if (T < 83.4) { const u = (T - 82.4) / 1.0; z = lerp(56, 21, u * u * 0.7 + u * 0.3); sh = 0.1; }      // acelera rumo à rampa (35 de pista)
  else if (T < 87.4) { const u = (T - 83.4) / 4.0; z = lerp(21, -17, u * 0.85 + ease(u) * 0.15); y = rampY(z) - 0.1; pitch = Math.atan(rampSlope(z)); sh = 0.12; }
  else if (T < 90.2) { const s = (T - 87.4) / 2.8; z = lerp(-17, -128, s); y = 15.0 * (1 - s) + 4 * 48 * s * (1 - s); const dy = -15.0 + 4 * 48 * (1 - 2 * s), dz = 111; pitch = Math.atan2(dy, dz) * 0.85; roll = 0.06 * Math.sin(s * 6); }
  else { const u = clamp((T - 90.2) / 1.6); z = lerp(-128, -152, easeOut(u)); y = Math.max(0, 1.6 * Math.sin(u * Math.PI * 2) * (1 - u)); pitch = -0.08 * (1 - u) * Math.sin(u * 9); roll = 0.08 * (1 - u) * Math.sin(u * 7); sh = 0; }
  return { x, y, z, pitch, roll, sh };
}
function busAt(T) { const b = E().bus; const s = busState(T); b.visible = true; b.position.set(s.x + s.sh * noise1(T * 20, 1), s.y + s.sh * Math.abs(noise1(T * 23, 2)), s.z); b.rotation.set(s.pitch, Math.PI, s.roll, 'YXZ'); b.rotation.order = 'YXZ'; b.rotation.y = Math.PI; b.rotation.x = -s.pitch; b.rotation.z = s.roll; b.updateMatrixWorld(true); return s; }
const busPt = (T, lx, ly, lz) => { const b = E().bus; b.updateMatrixWorld(true); return V3(lx, ly, lz).applyMatrix4(b.matrixWorld); };   // ponto no espaço do ônibus (+z = frente original; ry=π)
function busLights(T, on) { for (const m of E().busLuz || []) m.emissiveIntensity = on ? 4 : 0.4; if (on) { const sp = SETS.mundo.fx.spots; [-3, 3].forEach((dx, i) => { const p = busPt(T, dx, 3.5, 17.5), q = busPt(T, dx * 1.6, 0, 60); sp[i].position.copy(p); sp[i].target.position.copy(q); sp[i].intensity = 90; }); } }
// ---------- skate do Léo ----------
function skateAt(x, y, z, r, tilt = 0) { const s = E().skate; s.visible = true; s.position.set(x, y, z); s.rotation.set(tilt, r, 0, 'YXZ'); }
// ---------- horda ----------
const STREET = []; for (let i = 0; i < 26; i++) STREET.push([-54 + (i % 9) * 13 + (hash(i * 3.7) - 0.5) * 8, -30 - Math.floor(i / 9) * 9 - hash(i * 5.1) * 6]);
function horde(T, pts, o = {}) { pts.forEach((p, k) => { const i = (k + (o.off || 0)) % Z().length; const av = Z()[i]; const ph = hash(i * 2.9) * 6;
  let [x, z] = p; const m = typeof o.modo === 'function' ? o.modo(k) : (o.modo || 'walk'); const alvo = o.olha || [x, z + 10];
  let rr = face([x, z], alvo) + (hash(i) - 0.5) * (o.spread ?? 0.5);
  if (o.vel) { const v = typeof o.vel === 'function' ? o.vel(k) : o.vel; const dt = T - (o.t0 ?? T); x += v[0] * dt * (0.8 + 0.4 * hash(i * 1.3)); z += v[1] * dt * (0.8 + 0.4 * hash(i * 1.3)); rr = ry(v[0], v[1]) + (hash(i) - 0.5) * 0.3; }
  if (o.to) { const u = clamp((T - o.to.t0) / o.to.d); const tp = o.to.pts(k); x = lerp(x, tp[0], u * (0.85 + 0.15 * hash(i))); z = lerp(z, tp[1], u * (0.85 + 0.15 * hash(i))); if (u > 0 && u < 1) rr = face(p, tp); }
  const base = { x, y: o.y ? o.y(x, z, k) : 0, z, ry: rr, expr: o.expr ? o.expr(k) : 'meme_olhos_vazios', blink: false };
  if (m === 'run') P(av, base, M.zrun(T * 1.1 + ph)); else if (m === 'reach') P(av, base, M.zreach(T + ph)); else if (m === 'idle') P(av, base, M.zwalk(T * 0.3 + ph, 0.4)); else P(av, base, M.zwalk(T + ph, o.f || 1.0));
}); }
// altura do entulho da barreira quebrada (os zumbis passam por cima dos blocos tombados)
export const entulhoY = (x, z) => { if (z < 23.5 || z > 37) return 0; const bump = (a, b, h, r) => h * clamp((x - a + r) / r) * clamp((b + r - x) / r); return Math.max(bump(60.4, 63.2, 2.3, 0.9), bump(54.5, 60.2, 0.4, 0.6)); };
// ---------- moradores ----------
function moradores(T, pts, o = {}) { pts.forEach(([x, z], k) => { const i = (k + (o.off || 0)) % X().length; const av = X()[i]; const ph = hash(i * 3.7) * 6;
  const alvo = o.olha || [0, 0]; const base = { x, y: o.y ?? 0, z, ry: face([x, z], alvo) + (hash(i) - 0.5) * 0.5, expr: o.expr ? o.expr(k) : 'neutro', blink: blink(T, i) };
  const m = o.modo ? o.modo(k) : 'idle';
  if (m === 'ri') P(av, base, M.laugh(T + ph), { aR: [-1.4, 0.05] }); else if (m === 'aponta') P(av, base, M.point(T + ph));
  else if (m === 'corre') { const v = typeof o.vel === 'function' ? o.vel(k) : (o.vel || [0, -6]); const dt = T - (o.t0 || 0); P(av, Object.assign(base, { x: x + v[0] * dt, z: z + v[1] * dt, ry: ry(v[0], v[1]) }), M.run(T * 1.1 + ph)); }
  else if (m === 'segura') P(av, base, M.segura(T + ph)); else if (m === 'encolhe') P(av, base, M.encolhe(T + ph));
  else if (m === 'senta') P(av, base, M.sit(), { lean: 0.1 * Math.sin(T * 7 + ph) }); else P(av, base, M.idle(T + ph)); }); }
const EXPR_RISO = ['gargalhada', 'meme_sorriso_amarelo', 'lingua', 'gargalhada', 'sorriso_malandro', 'feliz', 'gargalhada', 'sarcastico'];
const EXPR_MEDO = ['medo', 'horrorizado', 'desesperado', 'meme_pavor', 'chocado', 'assustado_lado', 'gritando', 'medo'];
export function resetFx(set, T) {
  const e = set.extra; set.fx.hideAll();
  for (const k of ['caixa', 'panela', 'radioF']) e[k].visible = false; e.skate.visible = false;
  e.bus.visible = true; const obra = T < 44.3 || (T >= 79.7 && T < 81.05); e.busObra.visible = obra; e.busFuga.visible = !obra;
  busAt(T); busLights(T, T > 51.3 && !FLASH(T));
  // roda dianteira solta no fim ("Só uma vez"): cai, vira e rola para longe
  for (const n of e.rodaSolta) { n.position.copy(n.userData.p0); n.quaternion.copy(n.userData.q0);
    const k = clamp((T - 97.42) / 0.35); if (k > 0) { const tt = T - 97.42; const d = Math.min(22, 13 * tt - 1.6 * tt * tt);
      const qa = new THREE.Quaternion().setFromAxisAngle(V3(1, 0, 0), -d / 1.6), qy = new THREE.Quaternion().setFromAxisAngle(V3(0, 1, 0), Math.PI / 2 * ease(k));
      n.quaternion.copy(qy.multiply(qa).multiply(n.userData.q0)); n.position.x = n.userData.p0.x - 1.2 * k - d; n.position.y = 1.6 + 0.4 * Math.abs(Math.sin(tt * 9)) * Math.exp(-tt * 2); } }
  // portão da garagem: cai em 55,6
  const gu = clamp((T - 55.55) / 0.45); e.portao.rotation.x = -Math.PI / 2 * easeIn(gu); e.portao.position.copy(e.portao.userData.p0); if (gu >= 1) e.portao.position.y = 0.2;
  // barreira leste: BAM (47,2 e 47,6); em 48,1 racha e dá lugar ao modelo quebrado (peças tombam, entulho voa para dentro)
  const quebrou = T >= 48.1 && !FLASH(T); e.bq.visible = quebrou;
  e.quebra.forEach((o, k) => { o.visible = !quebrou; o.position.copy(o.userData.p0); o.rotation.copy(o.userData.r0); const b1 = Math.exp(-Math.max(0, T - 47.18) * 9) * (T > 47.18 ? 1 : 0), b2 = Math.exp(-Math.max(0, T - 47.62) * 9) * (T > 47.62 ? 1 : 0);
    o.position.x -= (b1 + b2) * 0.6 * Math.sin(T * 60 + k); });
  if (quebrou) e.bqPecas.forEach((o, k) => { const d = o.userData; const h = hash(k * 1.37);
    if (d.pivo) { const u = clamp((T - 48.1 - h * 0.18) / 0.75); const f = u < 0.85 ? easeIn(u / 0.85) : 1 - 0.06 * Math.sin((u - 0.85) / 0.15 * Math.PI);
      o.position.copy(d.p1); o.quaternion.identity().slerp(d.q1, f); }
    else { const u = clamp((T - 48.15 - h * 0.3) / 0.6); const st = V3(63 + 0.5, 4 + 3 * h, d.p1.z); o.position.lerpVectors(st, d.p1, easeOut(u)); o.position.y += 3 * Math.sin(Math.PI * u) * (1 - u * 0.5);
      o.quaternion.copy(d.q1); o.rotateX((1 - u) * 6 * (h - 0.5)); } });
  // piscas do carro (alarme a partir de 44,3)
  const pk = T > 44.3 && T < 70 && Math.floor(T * 4) % 2 === 0; (e.piscas || []).forEach(o => o.material.emissiveIntensity = pk ? 6 : 0.2);
  // rampa: peças estalam e rangem quando o ônibus passa
  const bs = busState(T); e.pecas.forEach((o, k) => { o.position.copy(o.userData.p0); o.rotation.copy(o.userData.r0); const i = +o.name.split('_')[2];
    const zc = 21 - (i + 0.5) * 3.8; const near = T > 82.4 && T < 88.5 ? Math.exp(-Math.pow((bs.z - zc) / 6, 2)) : 0; o.position.y -= near * 0.35; o.rotation.z += near * 0.04 * Math.sin(T * 40 + k);
    if (i === 3 && o.name.endsWith('e') && T > 82.5) o.rotation.z += 0.05; });
  e.numFace.material.map = T < 19.55 ? e.numTex[1094] : e.numTex[1095];
  e.radioCh = 0; for (const m of CAST.bento.radioLuz) m.emissiveIntensity = 0.2;
  // todos a bordo: do embarque até o pouso, quem não tem papel no plano fica sentado no ônibus (visível pelos vidros)
  if (T >= 51.35 && T < 90.6 && !FLASH(T)) { drive(T, 'determinado'); leoSit(T, T < 82.4 ? 'determinado' : 'protagonista_medo');
    SEATS.forEach(([lx, lz], k) => { const p = busPt(T, lx, 2.5, lz); P(X()[k], { x: p.x, y: p.y, z: p.z, ry: Math.PI, rx: -busState(T).pitch, rz: busState(T).roll, expr: T < 82.4 ? EXPR_MEDO[k] : EXPR_MEDO[(k + 3) % 8], blink: blink(T, k + 5), head: [0, 0.25 * Math.sin(T * 0.7 + k), 0] }, { lL: -1.5, lR: -1.5, aL: [-0.5, 0.1], aR: [-0.5, 0.1] }, T > 82.4 ? M.segura(T) : {}); }); }
}
const SEATS = [[-1.85, -2.2], [1.85, -5.1], [-1.85, -8], [1.85, 0.7], [1.85, 3.6], [-1.85, -5.1], [1.85, -8], [-1.85, 0.7]];
export function radioW() { const bb = new THREE.Box3(); CAST.bento.group.updateMatrixWorld(true); for (const x of CAST.bento.meshes) if (/^mec_radio(?!_luz)/.test(x.name) || /^mec_radio(?!_luz)/.test(x.parent?.name || '')) bb.expandByObject(x); return bb.getCenter(new THREE.Vector3()); }
function radioOn(k) { for (const m of CAST.bento.radioLuz) m.emissiveIntensity = 0.2 + 5 * k; }
const BENTOBUS = T => busPt(T, 1.7, 2.3, 9);
const drive = (T, ex = 'determinado', extra = {}) => { const p = BENTOBUS(T); P(CAST.bento, Object.assign({ x: p.x, y: p.y, z: p.z, ry: Math.PI, rx: -busState(T).pitch, rz: busState(T).roll, expr: ex, blink: blink(T, 2) }, extra), M.dirige(T)); };
// ---------- planos ----------
export const SHOTS = [];
const S = (t0, t1, light, cm, act, o = {}) => SHOTS.push(Object.assign({ t0, t1, set: 'mundo', light, cam: cm, act }, o));
// cena com vários planos (mesma ação, câmeras diferentes): cams = [[t1, camFn, opts], ...]
const SC = (t0, light, act, cams, o = {}) => { let a = t0; for (const [b, cm, oo] of cams) { S(a, b, light, cm, act, Object.assign({}, o, oo || {})); a = b; } };

// ===== 1. QUADRO 0 (0,00–1,05): Léo desce a rampa de skate rumo à câmera; atrás, o muro gigante e a horda na rua =====
const leoRamp = T => { const k = clamp((T + 0.25) / 1.4); return { x: 1.0, y: rampY(-16.6) + 1.3 + 1.4 * Math.sin(k * Math.PI * 0.9), z: lerp(-15.8, -17.4, k) }; };
const Q0Z = Array.from({ length: 22 }, (_, k) => [-15 + (k % 6) * 6 + (hash(k * 1.7) - 0.5) * 3, -28 - Math.floor(k / 6) * 7.5 - hash(k * 2.3) * 3]);
const PICO = [[-22, -25], [-14, -24.8], [13, -25.2], [21, -24.6]];
S(0.0, 1.05, 'tarde', (u, lt) => { const p = leoRamp(lt); const e = easeOut(u); return { p: [p.x + lerp(4.6, 3.6, e), p.y + lerp(5.6, 4.8, e), p.z + lerp(9.0, 7.6, e)], l: [p.x - 2.0, p.y - 3.2, p.z - 20], f: lerp(80, 74, e), r: lerp(0.15, 0.07, e), shake: 0.45 }; },
(lt, u, d, set, T) => { const p = leoRamp(lt);
  skateAt(p.x, p.y - 0.1, p.z, 0.15, -0.35); P(CAST.leo, { x: p.x, y: p.y + 0.35, z: p.z, ry: Math.PI / 2 - 0.75, expr: 'protagonista_confiante', blink: false }, M.ollie(T), { aL: [-0.5, 1.35], aR: [-0.3, 1.2], head: [-0.3, 0.6, 0] });
  horde(T, PICO, { modo: 'reach', olha: [0, -10], y: () => 4.2, spread: 0.6, off: 22, expr: () => 'furioso' });
  horde(T, Q0Z, { modo: 'reach', olha: [0, -17], spread: 0.7, expr: k => k % 3 ? 'meme_olhos_vazios' : 'furioso' }); }, { con: 1.75, sat: 1.2, vig: 0.5, expMul: 1.1, mov: 'travelling para trás + push', desc: 'Quadro 0: Léo de skate na rampa; muro e horda ao fundo' });
// 2. (1,05–2,15) "zumbis tomaram a cidade": drone rasante sobre a rua do muro, horda andando
S(1.05, 2.15, 'tarde', cam([[[-70, 26, -14], [-20, 2, -44], 58, 0.12], [[-38, 18, -20], [10, 3, -46], 60, 0.04]]), (lt, u, d, set, T) => {
  horde(T, STREET, { modo: 'walk', vel: [3, 0], t0: 1.05 }); }, { wide: true, mov: 'drone rasante', sfx: 'whoosh', desc: 'A horda tomando a rua do muro' });
// 3. (2,15–3,55) "muro gigante cerca tudo": câmera baixa entre zumbis, tilt para cima até os holofotes
S(2.15, 3.55, 'tarde', cam([[[6, 1.6, -36], [8, 10, -60], 70, -0.14], [[2, 3.2, -40], [6, 44, -62], 66, -0.05]]), (lt, u, d, set, T) => {
  horde(T, [[2, -46], [9, -50], -3 < 0 ? [-6, -48] : 0, [14, -55], [-5, -55], [6, -55], [20, -57], [-10, -57]], { modo: k => k > 3 ? 'reach' : 'walk', olha: [5, -70], off: 4 }); }, { mov: 'tilt para cima', desc: 'O muro gigante visto de baixo' });
// 4. (3,55–4,45) "o único jeito de sair": Léo em cima da barricada olhando o muro (contra-plongée, push)
S(3.55, 4.45, 'tarde', cam([[[5, 13.8, -7], [0, 21, -22], 62, 0.1], [[4, 14.4, -9], [0, 21.5, -22], 56, 0.05]]), (lt, u, d, set, T) => {
  P(CAST.leo, { x: 0, y: rampY(-15), z: -15, ry: Math.PI + 0.25, expr: 'protagonista_durao', blink: blink(T) }, M.idle(T), { head: [-0.45, 0.1, 0], aR: [-2.4, 0.1] });
  horde(T, STREET.slice(0, 12), { modo: 'reach', olha: [0, -20] }); }, { mov: 'push-in', desc: 'Léo no alto da rampa aponta para o topo do muro' });
// 5. (4,45–5,45) "é escalar": ponto de vista subindo pelo muro, zumbis esticando os braços embaixo
S(4.45, 5.45, 'tarde', cam([[[-4, 10, -24], [-4, 18, -59], 62, 0.0], [[-4, 18, -40], [-4, 46, -60], 64, 0.18]]), (lt, u, d, set, T) => {
  horde(T, [[-8, -52], [-6, -55], [6, -55.5], [-12, -57.5], [9, -52], [-16, -55], [12, -57.5]], { modo: 'reach', olha: [-4, -40], off: 6 }); }, { mov: 'grua subindo + rolagem', desc: 'Subindo pelo muro, zumbis lá embaixo' });
// 6. (5,45–7,00) "o nosso mecânico passou três anos montando": garagem, Bento soldando o ônibus, faíscas (push)
const BW = [6.4, 0, 70];
S(5.45, 7.0, 'tarde', cam([[[15, 5, 66], [5, 4.5, 72], 60, 0.08], [[12.5, 5.2, 68.5], [5.4, 4.5, 72], 52, 0.02]]), (lt, u, d, set, T) => {
  P(CAST.bento, { x: BW[0], y: 0.3, z: BW[2], ry: -Math.PI / 2, expr: 'concentrado', blink: blink(T, 2) }, M.solda(T));
  const h = handW(CAST.bento, 'd').add(V3(-0.6, 0, 0)); set.fx.weld(h, T, 90); set.fx.glow(0, h, 2.2, 0x9fd8ff, 0.9); set.fx.light(0, h, 0x9fd8ff, 25 + 15 * Math.abs(Math.sin(T * 40)), 14); }, { mov: 'push-in', sfx: 'whoosh', desc: 'Bento soldando o ônibus' });
// 7. (7,00–8,55) "um ônibus escolar velho": órbita em volta do ônibus, Bento martelando no teto
S(7.0, 8.55, 'tarde', (u, lt) => { const a = lerp(0.9, 0.25, SM(u)); const r = 22; return { p: [r * Math.sin(a), lerp(9, 13, u), 79 - r * Math.cos(a) * 0.62], l: [0, 6, 79], f: 60, r: 0.06, shake: 0.25 }; }, (lt, u, d, set, T) => {
  P(CAST.bento, { x: 1.5, y: 10.75, z: 76, ry: 0.4, expr: 'determinado', blink: blink(T, 2) }, M.martela(T)); }, { mov: 'órbita', desc: 'O ônibus velho e remendado' });
// 8. (8,55–9,60) "Ninguém sabe por quê": moradores espiando da porta da garagem, cochichando (plano médio)
S(8.55, 9.6, 'tarde', cam([[[-4, 4.5, 44], [2, 4, 56], 52, -0.06], [[-2.5, 4.8, 46], [2, 4.2, 56], 48, -0.02]]), (lt, u, d, set, T) => {
  moradores(T, [[-1, 54.5], [2.2, 55], [5, 54.2]], { olha: [2, 70], expr: k => ['confuso', 'meme_desconfiado', 'pensativo'][k] });
  P(CAST.bento, { x: 3, y: 0.3, z: 66, ry: Math.PI, expr: 'durao', blink: blink(T, 2) }, M.idle(T)); }, { mov: 'push-in', desc: 'Moradores sem entender' });
// 9. (9,60–11,15) "E só existe uma regra:": placa de aviso no muro + zumbis embaixo virando a cabeça (push)
S(9.6, 11.15, 'dia', cam([[[-40, 9, -38], [-40, 12.5, -60], 56, 0.05], [[-40, 10.5, -44], [-40, 12.4, -60], 52, -0.03]]), (lt, u, d, set, T) => {
  horde(T, [[-46, -55], [-41, -57], [-35, -55.5], [-44, -51], [-37, -50]], { modo: 'idle', olha: [-40 + 20 * Math.sin(T * 2), -30], off: 8 }); }, { mov: 'push-in', sfx: 'whoosh', desc: 'Placa: SILÊNCIO! ELES SEGUEM O BARULHO' });
// 10. (11,15–12,35) "os zumbis perseguem": zumbis viram a cabeça para um barulho (plano médio, câmera baixa)
S(11.15, 12.35, 'dia', cam([[[18, 3.5, -30], [26, 5.5, -44], 58, 0.12], [[20, 3.3, -32.5], [26, 5.4, -44], 54, 0.08]]), (lt, u, d, set, T) => {
  const k = clamp((lt - 0.3) / 0.25); horde(T, [[22, -42], [27, -44], [31, -41], [25, -48], [30, -50]], { modo: 'idle', olha: [lerp(20, 60, k), lerp(-30, -45, k)], spread: 0.2, off: 2, expr: i => k > 0.5 ? 'furioso' : 'meme_olhos_vazios' }); }, { mov: 'push-in', desc: 'Zumbis virando a cabeça' });
// 11. (12,35–13,65) "o barulho mais alto": horda inteira girando para o mesmo lado (aéreo, pull-out)
S(12.35, 13.65, 'dia', cam([[[0, 38, -12], [5, 0, -42], 60, 0.0], [[-10, 48, -2], [5, 0, -42], 62, 0.1]]), (lt, u, d, set, T) => {
  horde(T, STREET, { modo: 'walk', olha: [60, -40], spread: 0.25, f: 1.3 }); }, { wide: true, mov: 'pull-out aéreo', desc: 'A horda inteira vira para o barulho' });
// 12. (13,65–14,55) "Uma panela caiu": morador em cima da barricada deixa a panela cair (meme)
const PAN0 = [-6.5, 15.4, -17.5];
S(13.65, 14.55, 'dia', cam([[[0, 12.5, -5], [-6, 16, -17], 58, -0.12], [[-1, 13, -7], [-6, 16, -17.5], 54, -0.05]]), (lt, u, d, set, T) => {
  P(X()[3], { x: -5.5, y: rampY(-15.5), z: -15.5, ry: Math.PI, expr: lt < 0.35 ? 'sorriso' : 'meme_arregalado', blink: false }, lt < 0.35 ? { aR: [-1.3, 0.1], aL: [-1.2, -0.1] } : { aR: [-0.9, 0.6], aL: [-0.9, 0.6], lean: 0.2, head: [0.4, 0, 0] });
  const pn = E().panela; pn.visible = true; const f = Math.max(0, lt - 0.35); pn.position.set(PAN0[0] - f * 3, PAN0[1] - 0.5 * 30 * f * f, PAN0[2] - f * 6); pn.rotation.set(f * 9, 0, f * 6); pn.scale.setScalar(0.9); }, { mov: 'push-in', desc: 'A panela escorrega da mão' });
// 13. (14,55–15,95) "e a horda inteira correu atrás dela": panela no asfalto (CLANG), horda correndo (aéreo + whip)
S(14.55, 15.95, 'dia', cam([[[-40, 22, -10], [-14, 0, -32], 60, 0.15], [[-26, 18, -12], [-14, 1, -34], 56, 0.04]]), (lt, u, d, set, T) => {
  const pn = E().panela; pn.visible = true; pn.position.set(-14, 0.4, -31); pn.rotation.set(0.2, 1, Math.sin(T * 20) * 0.2 * Math.exp(-lt * 3)); pn.scale.setScalar(0.9);
  horde(T, STREET, { modo: 'run', to: { t0: 14.6, d: 1.4, pts: k => [-14 + Math.cos(k * 2.4) * (3 + k * 0.35), -32 + Math.sin(k * 2.4) * (3 + k * 0.3)] }, expr: () => 'furioso' }); }, { wide: true, mov: 'drone + push', sfx: 'whoosh', ono: [{ t: 14.6, d: 0.55, txt: 'CLANG!', y: 0.3 }], desc: 'A horda corre atrás da panela' });
// 14. (15,95–17,45) "No bunker,": dentro do abrigo, moradores nos beliches e na mesa (plano aberto, travelling)
S(15.95, 17.45, 'dia', cam([[[-29, 7, 96], [-44, 4, 72], 66, 0.06], [[-30, 6.2, 88], [-42, 4.5, 66], 64, 0.0]]), (lt, u, d, set, T) => {
  moradores(T, [[-50, 75], [-38, 75], [-44, 85], [-34, 85], [-52, 85]], { olha: [-44, 80], modo: k => 'senta', expr: k => ['sorriso', 'neutro', 'cansado', 'feliz', 'pensativo'][k], off: 0, y: 0.4 });
  moradores(T, [[-30, 70], [-56, 68]], { olha: [-44, 80], modo: () => 'idle', off: 6, y: 0.4, expr: k => ['sorriso', 'confiante'][k] });
  P(X()[5], { x: -54, y: 2.0, z: 95, ry: -Math.PI / 2, expr: 'sonolento', blink: blink(T, 5) }, { lL: -1.5, lR: -1.5, lean: -0.3 }); }, { mov: 'travelling', desc: 'O abrigo por dentro' });
// 15. (17,45–19,15) "uma placa conta os dias desde que alguém tentou escalar": push na placa, morador ao lado
S(17.45, 19.15, 'dia', cam([[[-33, 6.5, 76], [-35, 6.2, 63], 60, 0.04], [[-34, 6.3, 71], [-35, 6.2, 63], 56, 0.0]]), (lt, u, d, set, T) => {
  P(X()[1], { x: -40.5, y: 0.4, z: 66.6, ry: face([-40.5, 66.6], [-35, 63]), expr: 'pensativo', blink: blink(T, 1) }, M.idle(T)); }, { mov: 'push-in', expMul: 0.85, desc: 'A placa de contagem' });
// 16. (19,15–20,55) "Mil e noventa e cinco": morador troca o número com o giz (1094 → 1095), push rápido
S(19.15, 20.55, 'dia', cam([[[-31.5, 5.8, 70], [-35, 5.8, 63], 54, -0.08], [[-33, 6.0, 67.5], [-35, 5.9, 63], 50, -0.02]]), (lt, u, d, set, T) => {
  P(X()[1], { x: -39.2, y: 0.4, z: 66.0, ry: face([-39.2, 66.0], [-35, 63.4]), expr: 'determinado', blink: blink(T, 1) }, { aR: [-1.9 + 0.1 * Math.sin(T * 14), -0.5], aL: [0.1, 0.1], head: [-0.1, 0.3, 0] }); }, { mov: 'push-in', expMul: 0.85, desc: '1095 dias' });
// 17. (20,55–21,85) "Meu nome é Léo": Léo no pátio, de skate, fala para a câmera (plano médio, órbita)
const LEOP = [18, 0, 8];
S(20.55, 21.85, 'dia', (u, lt) => { const a = lerp(0.55, 0.2, SM(u)); const r = 9; return { p: [LEOP[0] + r * Math.sin(a), 4.6, LEOP[2] + r * Math.cos(a)], l: [LEOP[0], 4.2, LEOP[2]], f: 50, r: 0.05, shake: 0.25 }; }, (lt, u, d, set, T) => {
  skateAt(LEOP[0] + 0.2, 0.1, LEOP[2] - 0.2, 0.4, 0);
  P(CAST.leo, { x: LEOP[0] - 1.5, y: 0, z: LEOP[2], ry: 0.4, expr: 'protagonista_confiante', viseme: talk(T, 20.6, 21.8), blink: blink(T) }, M.idle(T), { aL: [-0.2, 0.3], aR: [-1.0, -0.4] }); }, { mov: 'órbita', sfx: 'whoosh', desc: 'Léo se apresenta' });
// 18. (21,85–23,15) "e eu faço rampas de skate de qualquer coisa": Léo salta a mini rampa de porta (aberto, travelling)
const jumpP = T => { const u = clamp((T - 21.85) / 1.3); const x = lerp(46, 26, u); const z = lerp(28, 12, u); const air = u > 0.42 && u < 0.78 ? Math.sin((u - 0.42) / 0.36 * Math.PI) * 3.2 : 0; return { x, z, y: air + (u > 0.25 && u <= 0.42 ? (u - 0.25) / 0.17 * 1.6 : 0), u }; };
S(21.85, 23.15, 'dia', follow((u, lt) => { const p = jumpP(21.85 + lt); return V3(p.x, p.y, p.z); }, [3, 5, -10], [4, 6, -12], [0, 2.5, 0], 60, 62, -0.12, -0.02), (lt, u, d, set, T) => {
  const p = jumpP(T); const r = ry(-20, -16); skateAt(p.x, p.y + 0.1, p.z, r, p.y > 0.3 ? -0.3 : 0);
  P(CAST.leo, { x: p.x, y: p.y + 0.52, z: p.z, ry: r - 0.45, expr: p.y > 1 ? 'gargalhada' : 'protagonista_confiante', blink: blink(T) }, p.y > 0.8 ? M.ollie(T) : M.skate(T));
  moradores(T, [[30, 30], [40, 4]], { olha: [36, 20], modo: () => 'idle', off: 6 }); }, { mov: 'travelling', desc: 'Ollie na mini rampa' });
// 19. (23,15–23,85) "mesas,": Léo arrasta uma mesa (plano médio, whip)
S(23.15, 23.85, 'dia', cam([[[-28, 4, 38], [-36, 3, 30], 56, 0.14], [[-29.5, 4.2, 36.5], [-36, 3, 30], 52, 0.05]]), (lt, u, d, set, T) => {
  P(CAST.leo, { x: -34.5 + lt * 1.5, y: 0, z: 31, ry: Math.PI / 2 + 0.3, expr: 'determinado', blink: blink(T) }, M.walk(T, 1.4, 0.4), { aR: [-1.2, 0], aL: [-1.2, 0], lean: -0.15 }); }, { mov: 'push-in', desc: 'Mesas' });
// 20. (23,85–24,55) "portas,": Léo sobe a rampa de porta e manobra (câmera no chão)
S(23.85, 24.55, 'dia', cam([[[-44, 0.8, 8], [-40, 2.5, 0], 72, -0.2], [[-43, 1.2, 6], [-40, 3, 0], 70, -0.08]]), (lt, u, d, set, T) => {
  const x = lerp(-38, -42, lt / 0.7), y = 0.6 + Math.sin(lt / 0.7 * Math.PI) * 2.5; skateAt(x, y, 0, -Math.PI / 2, 0.25);
  P(CAST.leo, { x, y: y + 0.45, z: 0, ry: 0.6, expr: 'gargalhada', blink: false }, M.ollie(T)); }, { mov: 'contra-plongée', desc: 'Portas' });
// 21. (24,55–25,20) "placas.": prega uma placa de trânsito na rampa grande (detalhe com mão e martelo)
S(24.55, 25.2, 'dia', cam([[[11, 5.2, 13], [4.5, 3.6, 5], 54, 0.1], [[10, 5, 12], [4.5, 3.5, 5], 50, 0.04]]), (lt, u, d, set, T) => {
  P(CAST.leo, { x: 5.2, y: 0, z: 7.5, ry: Math.PI + 0.4, expr: 'concentrado', blink: blink(T) }, M.martela(T)); }, { mov: 'push-in', desc: 'Placas' });
// 22. (25,20–27,70) "A minha maior rampa ... apontada direto para o muro": grua do Léo no pé da rampa até ver a rampa alinhada ao muro
S(25.2, 27.7, 'dia', cam([[[4, 3.2, 32], [0, 5, 18], 60, 0.04], [[3, 22, 50], [0, 18, -40], 62, 0.0]]), (lt, u, d, set, T) => {
  skateAt(1.2, 0.1, 24, Math.PI, 0); P(CAST.leo, { x: 0, y: 0, z: 25.5, ry: Math.PI, expr: 'orgulhoso', blink: blink(T) }, M.idle(T), { aL: [-0.1, 0.4], aR: [-2.6, 0.1] }); }, { wide: true, mov: 'grua subindo', desc: 'A rampa apontada para o muro' });
// 23. (27,70–28,60) "Todo mundo riu": moradores rindo em roda (plano aberto)
const RODA = [[-8, 30], [-4, 32.5], [1, 33.5], [6, 32], [9.5, 29], [-10, 26]];
S(27.7, 28.6, 'dia', cam([[[0, 6, 14], [0, 4, 30], 60, 0.1], [[0, 5, 17], [0, 4, 30], 56, 0.03]]), (lt, u, d, set, T) => {
  moradores(T, RODA, { olha: [0, 20], modo: () => 'ri', expr: k => EXPR_RISO[k] }); P(CAST.leo, { x: 0, y: 0, z: 22, ry: 0, expr: 'meme_emburrado', blink: blink(T) }, M.idle(T)); }, { mov: 'push-in', desc: 'Todos riem' });
// 24. (28,60–30,45) "Ninguém pula aquilo de skate, Léo": morador aponta a rampa, rindo (plano médio, contra-plongée)
S(28.6, 30.45, 'dia', cam([[[3, 2.5, 24], [1, 5, 33.5], 56, -0.1], [[2.4, 3, 25.8], [1, 5.2, 33.5], 50, -0.04]]), (lt, u, d, set, T) => {
  moradores(T, RODA, { olha: [0, 0], modo: k => k === 2 ? 'aponta' : 'ri', expr: k => k === 2 ? 'sarcastico' : EXPR_RISO[k] });
  X()[2].face && 0; }, { mov: 'push-in', desc: '"Ninguém pula aquilo"' });
// 25. (30,45–31,95) "Só uma pessoa não riu": Bento atrás da roda, sério (rack: pull-out lateral)
S(30.45, 31.95, 'dia', cam([[[-20, 6, 31], [2, 5, 40], 50, 0.06], [[-18, 6.2, 32], [2, 5.4, 40], 46, 0.02]]), (lt, u, d, set, T) => {
  moradores(T, RODA, { olha: [0, 20], modo: () => 'ri', expr: k => EXPR_RISO[k + 1] });
  P(CAST.bento, { x: 2, y: 0, z: 40, ry: Math.PI, expr: 'durao', blink: blink(T, 2) }, M.cruza(T)); }, { mov: 'travelling lateral', desc: 'Bento não ri' });
// 26. (31,95–33,45) "o Seu Bento, o mecânico": Bento em plano médio, braços cruzados (push, contra-plongée)
S(31.95, 33.45, 'dia', cam([[[3.5, 3, 31], [2, 5.5, 40], 54, 0.08], [[3, 3.4, 33.5], [2, 5.6, 40], 50, 0.03]]), (lt, u, d, set, T) => {
  P(CAST.bento, { x: 2, y: 0, z: 40, ry: Math.PI - 0.15, expr: lt < 0.8 ? 'durao' : 'confiante', blink: blink(T, 2) }, M.cruza(T)); moradores(T, RODA.slice(1, 3), { olha: [0, 20], modo: () => 'ri' }); }, { mov: 'push-in', desc: 'Seu Bento' });
// 27. (33,45–34,95) "Ele olhou a rampa e disse:": por cima do ombro do Bento, a rampa enorme (OTS, tilt)
S(33.45, 34.95, 'dia', cam([[[4.5, 6.2, 44.5], [0, 5, 20], 60, 0.04], [[4, 6.8, 44], [0, 9, -10], 62, 0.0]]), (lt, u, d, set, T) => {
  P(CAST.bento, { x: 2, y: 0, z: 40, ry: Math.PI, expr: 'pensativo', blink: blink(T, 2) }, M.idle(T), { head: [-0.25, 0, 0] }); }, { mov: 'tilt sobre o ombro', desc: 'Bento olha a rampa' });
// 28. (34,95–36,75) "Tudo pode voar uma vez": Bento fala, meio sorriso (plano médio, contra-plongée, push)
S(34.95, 36.75, 'dia', cam([[[0.5, 3.2, 33.5], [2, 5.6, 40], 50, -0.06], [[1, 3.6, 34.8], [2, 5.7, 40], 46, -0.02]]), (lt, u, d, set, T) => {
  P(CAST.bento, { x: 2, y: 0, z: 40, ry: Math.PI + 0.2, expr: 'sorriso_malandro', viseme: talk(T, 35.5, 36.55), blink: blink(T, 2) }, M.idle(T), { aR: [-1.1, -0.2] });
  P(CAST.leo, { x: -1.2, y: 0, z: 35.5, ry: face([-1.2, 35.5], [2, 40]), expr: 'surpreso_feliz', blink: blink(T) }, M.idle(T)); }, { mov: 'push-in', desc: '"Tudo pode voar uma vez"' });
// 29. (36,75–37,95) "No cinto, ele levava um rádio": detalhe do rádio no cinto, luz piscando (push)
S(36.75, 37.95, 'dia', (u, lt) => { const r = radioW(); return { p: [r.x + lerp(4.2, 3.2, u), r.y + 1.4, r.z - lerp(3.2, 2.4, u)], l: [r.x, r.y + 0.3, r.z], f: 46, r: lerp(0.1, 0.03, u), shake: 0.25 }; }, (lt, u, d, set, T) => {
  P(CAST.bento, { x: 2, y: 0, z: 40, ry: Math.PI - 0.5, expr: 'neutro', blink: blink(T, 2) }, M.idle(T)); radioOn(Math.floor(T * 7) % 3 === 0 ? 0.4 : 0.05); }, { mov: 'push-in', close: false, desc: 'O rádio no cinto' });
// 30. (37,95–39,15) "que só chiava": Bento leva o rádio ao ouvido; moradores riem ao fundo (plano médio, órbita)
S(37.95, 39.15, 'dia', (u, lt) => { const a = lerp(-0.6, -0.2, SM(u)); return { p: [2 + 8 * Math.sin(a), 5, 40 - 8 * Math.cos(a)], l: [2, 4.8, 40], f: 50, r: 0.04, shake: 0.25 }; }, (lt, u, d, set, T) => {
  P(CAST.bento, { x: 2, y: 0, z: 40, ry: Math.PI - 0.3, expr: 'pensativo', blink: blink(T, 2) }, M.radio(T)); radioOn(0.3 + 0.2 * Math.sin(T * 30));
  moradores(T, [[-6, 46], [-9, 44]], { olha: [2, 40], modo: () => 'ri', expr: k => EXPR_RISO[k + 3] }); }, { mov: 'órbita', ono: [{ t: 38.2, d: 0.6, txt: 'CHHH...', y: 0.3, cor: '#cfe8ff' }], desc: 'O rádio que só chiava' });
// 31. (39,15–40,95) "Uma noite eu perguntei": garagem à noite, Léo na porta, Bento sob a lâmpada (aberto, push)
SC(39.15, 'noite', (lt, u, d, set, T) => {
  P(CAST.leo, { x: 10, y: 0.3, z: 62, ry: face([10, 62], [6.4, 72]), expr: 'pensativo', viseme: talk(T, 40.95, 42.25), blink: blink(T) }, M.idle(T), { aR: [-0.6, 0.2] });
  P(CAST.bento, { x: 6.4, y: 0.3, z: 72, ry: T < 42.9 ? -Math.PI / 2 : -Math.PI / 2 - 0.9, expr: T < 41 ? 'concentrado' : T < 42.9 ? 'neutro' : 'triste', blink: blink(T, 2) }, T < 41 ? M.solda(T) : M.idle(T), T > 42.9 ? { head: [0.1, -0.5, 0] } : {});
  if (T < 41) { const h = handW(CAST.bento, 'd').add(V3(-0.6, 0, 0)); set.fx.weld(h, T, 60); set.fx.light(0, h, 0x9fd8ff, 30, 14); } }, [
  [40.95, cam([[[17, 8, 94], [8, 4, 66], 62, 0.06], [[16, 7.5, 90], [8, 4, 66], 58, 0.02]]), { mov: 'push-in', sfx: 'whoosh', desc: 'Garagem à noite' }],
  // 32. (40,95–42,45) "Esse ônibus é pra quê, Seu Bento?": Léo fala (plano médio, push)
  [42.45, cam([[[7.5, 5, 69], [10, 4.6, 62], 50, -0.05], [[8, 5, 67.5], [10, 4.6, 62], 46, -0.02]]), { mov: 'push-in', desc: '"Esse ônibus é pra quê?"' }],
  // 33. (42,45–43,30) "Ele só olhou": Bento vira a cabeça, sério (médio, pull-out)
  [43.3, cam([[[12, 5.4, 66], [6.4, 5.2, 72], 48, 0.05], [[13, 5.6, 65], [6.4, 5.2, 72], 52, 0.02]]), { mov: 'pull-out', desc: 'Bento olha' }] ]);
// 34. (43,30–44,30) "para a placa": a placa à noite no abrigo, luz do lampião (push lento)
S(43.3, 44.3, 'noite', cam([[[-34, 6.5, 74], [-35, 6.2, 63], 58, -0.04], [[-34.6, 6.4, 70], [-35, 6.2, 63], 54, 0.0]]), (lt, u, d, set, T) => {
  P(X()[1], { x: -52, y: 2.0, z: 95, ry: Math.PI / 2, expr: 'olhos_fechados', blink: false }, { lL: -1.5, lR: -1.5, lean: -0.3 }); }, { mov: 'push-in', expMul: 0.85, desc: 'A placa à noite' });
// 35. (44,30–45,45) "Até que um alarme de carro disparou lá fora": carro piscando, câmera baixa (whip + push) — pôr do sol
S(44.3, 45.45, 'pordosol', cam([[[106, 3.5, 6], [84, 2.5, 30], 60, 0.18], [[102, 3.8, 10], [84, 2.6, 30], 56, 0.06]]), (lt, u, d, set, T) => {
  horde(T, [[110, 10], [116, 22], [104, 40], [120, 34]], { modo: 'walk', olha: [84, 30], off: 3, expr: () => 'furioso' }); }, { mov: 'whip + push', sfx: 'whoosh', ono: [{ t: 44.35, d: 0.8, txt: 'UÓÓ UÓÓ!', y: 0.28, cor: '#ff8a1f' }], desc: 'O alarme do carro' });
// 36. (45,45–47,15) "e a horda veio inteira": aéreo, horda correndo para a barricada leste
S(45.45, 47.15, 'pordosol', cam([[[150, 60, 70], [80, 0, 30], 58, 0.08], [[130, 44, 60], [74, 2, 30], 60, 0.0]]), (lt, u, d, set, T) => {
  horde(T, Array.from({ length: 26 }, (_, k) => [100 + (k % 6) * 6 + hash(k) * 4, 7 + Math.floor(k / 6) * 8 + hash(k * 3) * 3]), { modo: 'run', vel: [-7, 1.5], t0: 45.45, expr: () => 'furioso' }); }, { wide: true, mov: 'drone', desc: 'A horda corre para o bunker' });
// 37. (47,15–47,55) "BAM!": barricada por dentro tremendo, moradores recuam (plano médio, tremor)
const BAMcam = cam([[[56, 5, 12], [62, 5, 27], 60, 0.12], [[57, 5, 14], [62, 5, 28], 56, -0.05]], { shake: 1.3 });
const bamAct = (lt, u, d, set, T) => { moradores(T, [[58.5, 21], [55, 25], [47, 26]], { olha: [63, 30], modo: () => 'encolhe', expr: k => EXPR_MEDO[k] });
  horde(T, [[66, 22], [66, 30], [67, 38], [68, 26]], { modo: 'reach', olha: [50, 30], off: 9, expr: () => 'furioso' }); };
S(47.15, 47.55, 'pordosol', BAMcam, bamAct, { mov: 'tremor', ono: [{ t: 47.16, d: 0.35, txt: 'BAM!', y: 0.32, cor: '#ff3b30' }], desc: 'BAM' });
// 38. (47,55–48,10) "BAM!": de fora, zumbis batendo na barricada (câmera baixa)
S(47.55, 48.1, 'pordosol', cam([[[80, 2, 44], [64, 6, 30], 64, -0.15], [[78, 2.4, 42], [64, 6, 30], 60, -0.05]], { shake: 1.2 }), bamAct, { mov: 'push', ono: [{ t: 47.6, d: 0.4, txt: 'BAM!', y: 0.32, cor: '#ff3b30' }], desc: 'BAM 2' });
// 39. (48,10–49,30) "A barreira do bunker rachou": pedaços caem para dentro, zumbis entram (aberto, pull-out)
S(48.1, 49.3, 'pordosol', cam([[[54, 9, 8], [62, 4, 30], 58, 0.1], [[51, 12, 3], [61, 4, 30], 62, 0.02]], { shake: 0.9 }), (lt, u, d, set, T) => {
  horde(T, [[69, 26], [69, 31], [71, 35], [72, 28], [74, 32]], { modo: 'run', to: { t0: 48.45, d: 1.1, pts: k => [53 - k * 1.5, 26 + k * 2.4] }, off: 9, y: entulhoY, expr: () => 'furioso' });
  moradores(T, [[48, 22], [46, 52]], { modo: () => 'corre', vel: [-9, 1], t0: 48.1, expr: k => EXPR_MEDO[k + 2] }); set.fx.dustCloud(V3(62, 0, 30), clamp((T - 48.1) / 0.8), 8, 50, 5, 4); }, { mov: 'pull-out', ono: [{ t: 48.12, d: 0.5, txt: 'CRAAACK!', y: 0.3, cor: '#ffd23f' }], desc: 'A barreira racha' });
// 40. (49,30–50,25) "O Seu Bento gritou:": Bento na porta da garagem, gritando (médio, push rápido)
const GRITO = (lt, u, d, set, T) => { P(CAST.bento, { x: 9, y: 0, z: 56, ry: face([9, 56], [30, 30]), expr: 'gritando', viseme: talk(T, 50.25, 51), blink: false }, M.grita(T));
  moradores(T, [[22, 40], [28, 36], [16, 44], [32, 42]], { modo: () => 'corre', vel: [-4, 5], t0: 49.3, expr: k => EXPR_MEDO[k] }); };
S(49.3, 50.25, 'pordosol', cam([[[18, 4, 46], [9, 5.4, 56], 54, 0.1], [[15.5, 4.6, 49], [9, 5.4, 56], 48, 0.03]]), GRITO, { mov: 'push-in rápido', desc: 'Bento grita' });
// 41. (50,25–51,35) "Todo mundo para o ônibus!": moradores correndo para a garagem (câmera baixa, travelling)
S(50.25, 51.35, 'pordosol', cam([[[38, 5, 22], [10, 4, 50], 62, -0.12], [[33, 5.5, 26], [8, 4.4, 54], 60, -0.04]]), GRITO, { mov: 'travelling', desc: 'Todos para o ônibus' });
// 42. (51,35–52,55) "O motor rugiu": faróis acendem dentro da garagem, fumaça do escapamento (VRUUUM)
S(51.35, 52.55, 'pordosol', cam([[[-16, 3.5, 60.5], [0, 4.5, 66], 62, 0.14], [[-14, 4, 61.5], [0, 4.5, 66], 56, 0.05]], { shake: 0.8 }), (lt, u, d, set, T) => {
  set.fx.smokeTrail(busPt(T, 4.3, 12.4, -15.5), T, 60, 6); }, { mov: 'push-in', ono: [{ t: 51.4, d: 0.7, txt: 'VRUUUM!', y: 0.28, cor: '#ff8a1f' }], desc: 'O motor ruge' });
// 43. (52,55–53,80) "o barulho mais alto da cidade": zumbis no pátio viram para a garagem (médio)
S(52.55, 53.8, 'pordosol', cam([[[40, 4, 22], [46, 5, 32], 58, 0.12], [[41.5, 4.2, 24], [46, 5, 32], 52, 0.05]]), (lt, u, d, set, T) => {
  const k = clamp((lt - 0.2) / 0.3); horde(T, [[44, 32], [48, 29], [51, 35], [46, 37]], { modo: 'idle', olha: [lerp(80, 0, k), lerp(30, 70, k)], spread: 0.2, off: 9, expr: () => k > 0.5 ? 'furioso' : 'meme_olhos_vazios' }); }, { mov: 'push-in', desc: 'Zumbis viram para o motor' });
// 44. (53,80–55,40) "e todos os zumbis viraram para nós": aéreo do pátio, horda avançando para a garagem
S(53.8, 55.4, 'pordosol', cam([[[60, 46, -10], [10, 0, 50], 58, 0.0], [[44, 40, -2], [6, 0, 54], 60, 0.08]]), (lt, u, d, set, T) => {
  horde(T, Array.from({ length: 26 }, (_, k) => [28 + (k % 5) * 4 + hash(k) * 3, 6 + Math.floor(k / 5) * 6 + hash(k * 2) * 3]), { modo: 'run', vel: [-4.5, 3.5], t0: 53.8, expr: () => 'furioso' }); }, { wide: true, mov: 'drone', desc: 'A horda vem para nós' });
// 45. (55,40–56,45) "O ônibus derrubou o portão": o portão cai e o ônibus sai com os faróis (CRASH, câmera baixa)
S(55.4, 56.45, 'pordosol', cam([[[10, 1.6, 36], [0, 6, 58], 66, -0.18], [[8, 2, 33], [0, 6, 52], 70, -0.05]], { shake: 1.2 }), (lt, u, d, set, T) => {
  set.fx.dustCloud(V3(0, 0, 54), clamp((T - 55.6) / 0.6), 12, 70, 4, 7); horde(T, [[14, 46], [-12, 44], [20, 40]], { modo: 'run', vel: [0, -4], t0: 55.4, off: 14, expr: () => 'meme_pavor' }); }, { mov: 'contra-plongée', ono: [{ t: 55.6, d: 0.5, txt: 'CRASH!', y: 0.26, cor: '#ffd23f' }], desc: 'O portão cai' });
// 46. (56,45–57,60) "e acelerou pelo pátio": travelling ao lado do ônibus, zumbis saltando para os lados
S(56.45, 57.6, 'pordosol', follow((u, lt) => { const s = busState(56.45 + lt); return V3(s.x, 5, s.z); }, [16, 2.5, -6], [15, 3, -10], [0, 0, -4], 60, 62, 0.08, 0.02), (lt, u, d, set, T) => {
  const s = busState(T); horde(T, [[9, Math.min(48, s.z - 14)], [-10, Math.min(46, s.z - 18)], [12, Math.min(42, s.z - 24)]], { modo: 'run', vel: k => [k % 2 ? -6 : 6, 0], t0: 56.45, off: 17, expr: () => 'meme_pavor' }); }, { mov: 'travelling', sfx: 'whoosh', desc: 'O ônibus acelera pelo pátio' });
// 47. (57,60–58,80) "Foi aí que eu entendi": Léo na janela do ônibus, espanto (médio)
const LEOBUS = T => busPt(T, -2.05, 2.5, 3.6);
const leoSit = (T, ex, extra = {}, mo = {}) => { const p = LEOBUS(T); P(CAST.leo, Object.assign({ x: p.x, y: p.y, z: p.z, ry: Math.PI, rx: -busState(T).pitch, rz: busState(T).roll, expr: ex, blink: blink(T) }, extra), { lL: -1.5, lR: -1.5, aL: [-0.4, 0.1], aR: [-0.4, 0.1] }, mo); };
S(57.6, 58.8, 'pordosol', (u, lt) => { const p = LEOBUS(57.6 + lt); const c = busPt(57.6 + lt, lerp(1.2, 0.8, u), 6.0, lerp(7.6, 7.2, u)); return { p: [c.x, c.y, c.z], l: [p.x, p.y + 4.4, p.z], f: 64, r: lerp(0.08, 0.02, u), shake: 0.5 }; }, (lt, u, d, set, T) => {
  leoSit(T, 'protagonista_espanto', {}, { head: [-0.05, 0.6, 0] }); drive(T, 'determinado'); }, { mov: 'travelling', desc: 'Léo entende' });
// 48. (58,80–60,00) "para onde ele estava mirando": pelo para-brisa, a rampa lá na frente (POV, push)
S(58.8, 60.0, 'pordosol', (u, lt) => { const p = busPt(58.8 + lt, -0.5, 7.4, 5); return { p: [p.x, p.y, p.z], l: [0, 9, -20], f: lerp(62, 50, u), r: 0.02, shake: 0.6 }; }, (lt, u, d, set, T) => {
  drive(T, 'determinado');
  horde(T, [[3, 6], [-4, 2], [6, -2], [-6, -6]], { modo: 'idle', olha: [0, 40], off: 4, y: (x, z) => rampY(z), expr: () => 'furioso' }); }, { mov: 'POV push', desc: 'A rampa à frente' });
// 49. (60,00–61,30) "Era a minha rampa": câmera baixa diante da rampa, o ônibus vem por trás com os faróis (dolly)
S(60.0, 61.3, 'pordosol', cam([[[-16, 2, 10], [0, 6, 30], 64, 0.12], [[-12, 3, 4], [0, 8, 26], 60, 0.04]]), (lt, u, d, set, T) => {
  horde(T, [[3, 6], [-4, 2], [6, -2], [-6, -6], [1, -9]], { modo: 'idle', olha: [0, 40], off: 4, y: (x, z) => rampY(z), expr: () => 'furioso' }); }, { mov: 'dolly', desc: 'A minha rampa' });
// 50. (61,30–62,65) "Mas dezenas de zumbis bloqueavam a subida": aéreo da rampa cheia de zumbis
const RAMPZ = Array.from({ length: 16 }, (_, k) => [-6 + (k % 4) * 3.4 + hash(k) * 1.2, 14 - Math.floor(k / 4) * 4.4 - hash(k * 3) * 1.2]);
S(61.3, 62.65, 'pordosol', cam([[[24, 26, 30], [0, 6, 4], 56, 0.1], [[18, 30, 20], [0, 6, 2], 58, 0.0]]), (lt, u, d, set, T) => {
  horde(T, RAMPZ, { modo: 'reach', olha: [0, 40], off: 2, y: (x, z) => rampY(z), expr: () => 'furioso' }); }, { wide: true, mov: 'drone', desc: 'Zumbis bloqueiam a rampa' });
// 51. (62,65–64,00) zumbis encarando o ônibus (câmera baixa, push)
S(62.65, 64.0, 'pordosol', cam([[[12, 5, 20], [0, rampY(10) + 4, 8], 58, -0.1], [[10, 6, 17], [0, rampY(9) + 4.4, 6], 52, -0.04]]), (lt, u, d, set, T) => {
  horde(T, RAMPZ, { modo: 'reach', olha: [0, 40], off: 2, y: (x, z) => rampY(z), expr: () => 'furioso' }); }, { mov: 'push-in', desc: 'Zumbis encaram o ônibus' });
// 52. (64,00–65,10) "Eu liguei minha caixinha de som no máximo": Léo aperta o botão, luz acende (médio)
S(64.0, 65.1, 'pordosol', (u, lt) => { const p = LEOBUS(64 + lt); return { p: [p.x + 1.2, p.y + 4.4, p.z - lerp(4.4, 3.6, u)], l: [p.x, p.y + 3.9, p.z], f: 56, r: -0.06, shake: 0.4 }; }, (lt, u, d, set, T) => {
  leoSit(T, 'determinado', {}, { aR: [-1.2, 0.2], aL: [-1.1, -0.3], head: [0.35, 0, 0] });
  const c = E().caixa; c.visible = true; c.position.copy(handW(CAST.leo, 'd')).add(V3(0.6, -0.3, -0.6)); c.rotation.set(0, Math.PI, 0); E().caixaLuzM.emissiveIntensity = lt > 0.4 ? 6 : 0.3; }, { mov: 'push-in', desc: 'Liga a caixinha' });
// 53. (65,10–66,40) "e joguei pela janela": a caixa voa pela janela em câmera lenta (por fora)
const CAIXA_CHAO = [24, 0.5, 30];
const caixaVoo = T => { const u = clamp((T - 65.15) / 1.25); const a = busPt(65.15, -3.9, 6.6, 3.9); const b = V3(...CAIXA_CHAO);   // sai pela janela aberta e cai no pátio, longe da rampa
  return V3(lerp(a.x, b.x, u), lerp(a.y, b.y, u) + 9 * 4 * u * (1 - u), lerp(a.z, b.z, u)); };
S(65.1, 66.4, 'pordosol', (u, lt) => { const c = caixaVoo(65.1 + lt); return { p: [c.x + 3, c.y + 1.5, c.z + 5], l: [c.x, c.y, c.z], f: 52, r: 0.14 * Math.sin(lt * 2), shake: 0.3 }; }, (lt, u, d, set, T) => {
  const c = E().caixa; c.visible = true; c.position.copy(caixaVoo(T)); c.rotation.set(T * 4, T * 2, 0); E().caixaLuzM.emissiveIntensity = 6;
  const kj = clamp(lt / 0.3); leoSit(T, 'gritando', { head: [0, 0.5, 0] }, { aR: [lerp(-0.6, -2.3, kj), 0.05], aL: [-0.4, 0.15], lean: lerp(-0.05, 0.2, kj) }); }, { mov: 'acompanha', sfx: 'whoosh', desc: 'A caixa voa pela janela' });
// 54. (66,40–67,85) "A horda correu atrás do som": a caixa no chão tocando, zumbis descem da rampa atrás dela (aberto)
S(66.4, 67.85, 'pordosol', cam([[[54, 14, 4], [22, 2, 26], 58, -0.1], [[48, 18, 10], [18, 2, 24], 60, -0.02]]), (lt, u, d, set, T) => {
  const c = E().caixa; c.visible = true; c.position.set(...CAIXA_CHAO); c.rotation.set(0, 1.2, 0); E().caixaLuzM.emissiveIntensity = 6;
  const pts = RAMPZ.map(([x, z], k) => { const u = clamp((T - 66.4) / 1.5) * (0.85 + 0.15 * hash(k + 2)); const w = [clamp(x, -5, 5), 25], tg = [CAIXA_CHAO[0] + Math.cos(k * 2.4) * (3 + k * 0.3), CAIXA_CHAO[2] + Math.sin(k * 2.4) * (3 + k * 0.3)];
    return u < 0.4 ? [lerp(x, w[0], u / 0.4), lerp(z, w[1], u / 0.4)] : [lerp(w[0], tg[0], (u - 0.4) / 0.6), lerp(w[1], tg[1], (u - 0.4) / 0.6)]; });   // descem a rampa pela frente e correm até a caixa
  horde(T, pts, { modo: 'run', olha: [CAIXA_CHAO[0], CAIXA_CHAO[2]], spread: 0.3, off: 2, y: (x, z) => x > -9 && x < 9 && z < 21 ? rampY(z) : 0, expr: () => 'furioso' }); }, { wide: true, mov: 'drone', ono: [{ t: 66.45, d: 0.7, txt: 'TUNTS TUNTS!', y: 0.28, cor: '#3ddc6a' }], desc: 'A horda corre atrás do som' });
// 55. (67,85–69,45) "Então o rádio no cinto do Seu Bento chiou": Bento ao volante, ônibus de ré (médio)

S(67.85, 69.45, 'pordosol', (u, lt) => { const p = busPt(67.85 + lt, lerp(-3.5, -2.5, u), 8.4, lerp(21, 19.5, u)); const l = BENTOBUS(67.85 + lt); return { p: [p.x, p.y, p.z], l: [l.x, l.y + 3.4, l.z], f: 50, r: 0.05, shake: 0.4 }; }, (lt, u, d, set, T) => {
  drive(T, 'concentrado', { head: [0.1, 0.4, 0] }); radioOn(lt > 0.5 ? 0.5 + 0.4 * Math.sin(T * 40) : 0.05); }, { mov: 'push-in', desc: 'O rádio chia' });
// 56. (69,45–71,90) "e uma voz de menina saiu dele": detalhe do rádio aceso (CHHH), push lento
S(69.45, 71.9, 'pordosol', (u, lt) => { const r = radioW(); const c = busPt(69.45 + lt, lerp(3.2, 2.6, u), 7.6, lerp(19, 17.5, u)); const l = BENTOBUS(69.45 + lt); return { p: [c.x, c.y, c.z], l: [l.x, l.y + 3.6, l.z], f: lerp(46, 40, u), r: 0.04, shake: 0.3 }; }, (lt, u, d, set, T) => {
  drive(T, 'chocado'); const k = 0.6 + 0.4 * Math.sin(T * 50); radioOn(k); set.fx.glow(0, radioW(), 1.6 + 0.6 * k, 0xff7a20, 0.9); }, { mov: 'push-in', ono: [{ t: 69.5, d: 0.7, txt: 'CHHHH...', y: 0.3, cor: '#cfe8ff' }], desc: 'A voz no rádio' });
// 57. (71,90–74,05) "Pai? Tô vendo os faróis.": Bento em choque, depois emocionado; Léo olha (médio, órbita)
S(71.9, 74.05, 'pordosol', (u, lt) => { const p = busPt(71.9 + lt, lerp(5.2, 4.4, u), 6.6, lerp(17.5, 16.6, u)); const l = BENTOBUS(71.9 + lt); return { p: [p.x, p.y, p.z], l: [l.x, l.y + 4.6, l.z], f: 50, r: 0.03, shake: 0.3 }; }, (lt, u, d, set, T) => {
  drive(T, lt < 1.0 ? 'chocado' : 'meme_emocionado', { head: [0.15, -0.35, 0] }); radioOn(0.7); leoSit(T, 'espanto', {}, { head: [0, -0.5, 0] }); }, { mov: 'órbita', expMul: 0.85, desc: '"Pai? Tô vendo os faróis"' });
// ===== flashback (lembrança): 74,05–82,45 =====
const NINA_ESC = T => { const u = clamp((T - 74.05) / 3.0); return { x: 30, y: lerp(4, 41, u), z: -58.6 }; };
// 58. (74,05–75,50) "Há três anos, quem escalou o muro": noite, a menina subindo a corda (de baixo, tilt)
S(74.05, 75.5, 'flash', cam([[[26, 1.5, -44], [30, 10, -60], 62, 0.12], [[27, 2.5, -46], [30, 24, -60], 64, 0.06]]), (lt, u, d, set, T) => {
  const p = NINA_ESC(T); set.fx.rope.visible = true; set.fx.rope.position.set(30, 0, -59.2); set.fx.rope.scale.set(1, 46, 1);
  P(CAST.nina, { x: p.x, y: p.y, z: p.z, ry: Math.PI, expr: 'determinado', blink: blink(T, 4) }, M.escala(T)); }, { memory: true, mov: 'tilt para cima', sfx: 'whoosh', desc: 'Lembrança: a filha escala o muro' });
// 59. (75,50–77,00) "foi a filha dele": de cima, ela chegando ao topo, a cidade lá embaixo (plongée)
S(75.5, 77.0, 'flash', cam([[[36, 52, -50], [30, 36, -60], 58, -0.1], [[34, 50, -54], [30, 40, -60], 54, -0.04]]), (lt, u, d, set, T) => {
  const p = NINA_ESC(T); set.fx.rope.visible = true; set.fx.rope.position.set(30, 0, -59.2); set.fx.rope.scale.set(1, 46, 1);
  P(CAST.nina, { x: p.x, y: p.y, z: p.z, ry: Math.PI, expr: 'determinado', blink: blink(T, 4) }, M.escala(T)); }, { memory: true, mov: 'push-in', desc: 'Ela chega ao topo' });
// 60. (77,00–77,95) "E ela conseguiu": no topo do muro, de costas para a lua, acena (contra-plongée)
S(77.0, 77.95, 'flash', cam([[[34, 38, -54], [30, 45, -63], 60, 0.1], [[33, 37, -53], [30, 46, -63], 56, 0.04]]), (lt, u, d, set, T) => {
  P(CAST.nina, { x: 30, y: 43, z: -63, ry: 0.2, expr: 'feliz', blink: blink(T, 4) }, { aR: [-2.8 + 0.3 * Math.sin(T * 10), 0.3], aL: [0, 0.1] }); }, { memory: true, mov: 'push-in', desc: 'Ela conseguiu' });
// 61. (77,95–79,70) "Ninguém acreditou num rádio que chiava": no abrigo, Bento mostra o rádio e todos riem (lembrança)
S(77.95, 79.7, 'flash', cam([[[-30, 6, 86], [-43, 4.5, 78], 60, 0.06], [[-31.5, 5.8, 84], [-43, 4.5, 78], 56, 0.01]]), (lt, u, d, set, T) => {
  P(CAST.bento, { x: -43, y: 0.4, z: 74, ry: 0, expr: 'desesperado', blink: blink(T, 2) }, { aR: [-2.0, -0.2], aL: [-0.6, 0.3] }); radioOn(0.3);
  moradores(T, [[-50, 86.5], [-44, 87], [-38, 86.5], [-33, 74.5]], { olha: [-43, 74], modo: () => 'ri', expr: k => EXPR_RISO[k + 2], y: 0.4 }); }, { memory: true, mov: 'push-in', desc: 'Ninguém acreditou' });
// 62. (79,70–81,05) "Então ele montou um ônibus": sozinho, à noite, soldando (lembrança, órbita)
S(79.7, 81.05, 'flash', (u, lt) => { const a = lerp(1.2, 0.6, SM(u)); return { p: [6.4 + 11 * Math.sin(a), 5.5, 70 + 11 * Math.cos(a)], l: [6, 4.5, 70], f: 54, r: 0.05, shake: 0.25 }; }, (lt, u, d, set, T) => {
  P(CAST.bento, { x: BW[0], y: 0.3, z: BW[2], ry: -Math.PI / 2, expr: 'determinado', blink: blink(T, 2) }, M.solda(T));
  const h = handW(CAST.bento, 'd').add(V3(-0.6, 0, 0)); set.fx.weld(h, T, 90); set.fx.glow(0, h, 2.4, 0x9fd8ff, 0.9); set.fx.light(0, h, 0x9fd8ff, 30, 14); }, { memory: true, mov: 'órbita', desc: 'Montando o ônibus sozinho' });
// 63. (81,05–82,45) "para levar todo mundo até ela": ônibus pronto na garagem, Bento olha o rádio (lembrança, pull-out)
S(81.05, 82.45, 'flash', cam([[[8, 6, 64], [1, 5, 72], 54, 0.03], [[16, 10, 56], [0, 5, 76], 60, 0.0]]), (lt, u, d, set, T) => {
  P(CAST.bento, { x: 6, y: 0.3, z: 64.5, ry: Math.PI + 0.6, expr: 'aliviado', blink: blink(T, 2) }, M.radio(T)); radioOn(0.25); }, { memory: true, wide: true, mov: 'pull-out', desc: 'O ônibus pronto' });
// ===== volta ao presente =====
// 64. (82,45–83,35) "A rampa estalou": o ônibus dispara rumo à rampa; uma peça estala (câmera no chão, whip)
S(82.45, 83.35, 'pordosol', cam([[[-11, 1.2, 26], [0, 3, 34], 70, -0.2], [[-10, 1.4, 20], [0, 4, 10], 68, -0.06]], { shake: 0.9 }), (lt, u, d, set, T) => {
  horde(T, [[20, 26], [27, 27], [22, 33], [28, 32]], { modo: 'reach', olha: [24, 30], off: 2, expr: () => 'furioso' }); }, { mov: 'whip pan', sfx: 'whoosh', ono: [{ t: 82.5, d: 0.5, txt: 'CRAC!', y: 0.3, cor: '#ffd23f' }], desc: 'A rampa estala' });
// 65. (83,35–85,25) "As portas rangeram embaixo das rodas": rodas sobre as portas, detalhe baixo de lado (travelling)
S(83.35, 85.25, 'pordosol', (u, lt) => { const s = busState(83.35 + lt); const zc = s.z - 23; return { p: [5.5, rampY(zc) + 1.8, zc], l: [1.5, s.y + 2.0, s.z - 14], f: 62, r: lerp(-0.12, -0.04, u), shake: 0.8 }; }, (lt, u, d, set, T) => {
  drive(T, 'determinado'); }, { mov: 'travelling', ono: [{ t: 83.6, d: 0.8, txt: 'NHÉÉÉC!', y: 0.28, cor: '#ffd23f' }], desc: 'As portas rangem' });
// 66. (85,25–86,30) "Segura!": dentro do ônibus, todos se segurando, Bento grita (médio, tremor)
S(85.25, 86.3, 'pordosol', (u, lt) => { const p = busPt(85.25 + lt, -0.5, 7, -10); const l = busPt(85.25 + lt, 0.5, 4.6, 8); return { p: [p.x, p.y, p.z], l: [l.x, l.y, l.z], f: 66, r: 0.12 * Math.sin(lt * 3), shake: 1.0 }; }, (lt, u, d, set, T) => {
  drive(T, 'gritando', { viseme: talk(T, 85.3, 85.7) });
  [[-2.05, -2.2], [2.05, -5.1], [-2.05, -8], [2.05, 0.7]].forEach(([lx, lz], k) => { const p = busPt(T, lx, 2.5, lz); P(X()[k], { x: p.x, y: p.y, z: p.z, ry: Math.PI, rx: -busState(T).pitch, rz: busState(T).roll, expr: EXPR_MEDO[k] }, { lL: -1.5, lR: -1.5 }, M.segura(T)); });
  leoSit(T, 'protagonista_medo', {}, M.segura(T)); }, { mov: 'tremor', desc: '"Segura!"' });
// 67. (86,30–87,45) "O ônibus subiu a rampa": de lado, o ônibus subindo a rampa, peças voando (travelling)
S(86.3, 87.45, 'pordosol', follow((u, lt) => { const s = busState(86.3 + lt); return V3(0, s.y, s.z); }, [-30, 4, 4], [-30, 10, -2], [0, 4, 0], 58, 60, 0.1, 0.0), (lt, u, d, set, T) => {
  drive(T, 'determinado'); for (let k = 0; k < 4; k++) { const s = busState(T); set.fx.dustCloud(V3(0, rampY(s.z + 12), s.z + 14), 0.5, 4, 20, 2, k); } }, { wide: true, mov: 'travelling', desc: 'Subindo a rampa' });
// 68. (87,45–88,75) "voou por cima do muro": de baixo, na rua, o ônibus voando sobre o muro, zumbis olhando para cima
S(87.45, 88.75, 'pordosol', cam([[[34, 1.6, -28], [4, 28, -55], 72, 0.18], [[30, 1.8, -32], [2, 46, -66], 70, 0.06]], { shake: 0.6 }), (lt, u, d, set, T) => {
  horde(T, STREET, { modo: 'reach', olha: [0, -60], spread: 0.3, expr: k => k % 3 ? 'meme_arregalado' : 'chocado' }); }, { wide: true, mov: 'tilt para cima', sfx: 'whoosh', desc: 'O ônibus voa sobre o muro' });
// 69. (88,75–89,60) dentro do ônibus no ar: Léo na janela, o muro passando por baixo (médio)
S(88.75, 89.6, 'pordosol', (u, lt) => { const p = LEOBUS(88.75 + lt); return { p: [p.x + 8, p.y + 6.4, p.z - 2], l: [p.x, p.y + 4.6, p.z], f: 50, r: lerp(-0.2, -0.08, u), shake: 0.4 }; }, (lt, u, d, set, T) => {
  leoSit(T, lt < 0.4 ? 'protagonista_espanto' : 'protagonista_gargalhada', { head: [-0.1, 0.7, 0] }, { aR: [-2.5, 0.05], aL: [-0.6, 0.1] }); }, { mov: 'acompanha', desc: 'Léo no ar' });
// 70. (89,60–90,25) "e caiu do outro lado": do lado de fora, o ônibus descendo para a estrada (câmera baixa)
S(89.6, 90.25, 'pordosol', cam([[[16, 2, -150], [0, 14, -118], 64, 0.12], [[14, 1.6, -148], [0, 4, -128], 62, 0.04]]), (lt, u, d, set, T) => {
  P(CAST.nina, { x: -8, y: 0, z: -190, ry: 0, expr: 'espanto', blink: false }, M.idle(T)); }, { mov: 'tilt para baixo', desc: 'O ônibus cai do outro lado' });
// 71. (90,25–90,85) "BUUUUUM!": impacto, poeira, câmera treme
S(90.25, 90.85, 'pordosol', cam([[[24, 6, -146], [0, 4, -130], 62, 0.08], [[30, 9, -144], [0, 4, -132], 66, -0.06]], { shake: 2.4 }), (lt, u, d, set, T) => {
  set.fx.dustCloud(V3(0, 0, busState(T).z), clamp(lt / 0.5), 20, 220, 9, 11); }, { wide: true, mov: 'pull-out + tremor', ono: [{ t: 90.25, d: 0.6, txt: 'BUUUUUM!', y: 0.3, cor: '#ff8a1f' }], desc: 'BUUUUUM' });
// 72. (90,85–93,30) "Uma menina correu para os braços dele": Nina corre e abraça Bento (aberto → órbita)
const BEND = [8.5, -160];
SC(90.85, 'pordosol', (lt, u, d, set, T) => {
  set.fx.smokeTrail(busPt(T, 0, 6, 16), T, 30, 5, 3);
  const k = clamp((T - 90.9) / 1.4); const nx = lerp(10, BEND[0] - 1.0, k), nz = lerp(-196, BEND[1] - 1.4, k);
  P(CAST.bento, { x: BEND[0], y: 0, z: BEND[1], ry: k < 1 ? face(BEND, [nx, nz]) : Math.PI - 0.5, expr: k < 1 ? 'chocado' : 'chorando_alto', blink: blink(T, 2) }, k < 1 ? M.idle(T) : M.abraca(T));
  P(CAST.nina, { x: nx, y: 0, z: nz, ry: face([nx, nz], BEND), expr: k < 1 ? 'meme_emocionado' : 'chorando_alto', blink: blink(T, 4) }, k < 1 ? M.run(T) : M.abraca(T));
  const r = E().radioF; r.visible = true; r.position.copy(handW(CAST.nina, 'd')); r.scale.setScalar(0.8);
  P(CAST.leo, { x: 13, y: 0, z: -153, ry: face([13, -153], BEND), expr: 'feliz', blink: blink(T) }, M.idle(T)); }, [
  [92.05, cam([[[30, 7, -186], [3, 3, -182], 56, 0.06], [[26, 6, -180], [5, 3, -172], 56, 0.02]]), { wide: true, mov: 'travelling', desc: 'Nina corre' }],
  [93.3, (u, lt) => { const a = lerp(2.1, 1.4, SM(u)); return { p: [BEND[0] + 9 * Math.sin(a), 5.2, BEND[1] + 9 * Math.cos(a)], l: [BEND[0] - 0.6, 4.4, BEND[1] - 0.4], f: 50, r: 0.04, shake: 0.25 }; }, { mov: 'órbita', desc: 'O abraço' }] ]);
// 73. (93,30–95,30) "Eu disse, garoto.": Bento olha para o Léo, ainda abraçado (médio, push)
SC(93.3, 'pordosol', (lt, u, d, set, T) => {
  set.fx.smokeTrail(busPt(T, 0, 6, 16), T, 30, 5, 3);
  P(CAST.bento, { x: BEND[0], y: 0, z: BEND[1], ry: face(BEND, [13, -153]), expr: T < 95.4 ? 'sorriso' : 'piscadinha', viseme: talk(T, 93.95, 94.9) === 'X' ? talk(T, 95.45, 96.9) : talk(T, 93.95, 94.9), blink: blink(T, 2) }, { aL: [-1.3, -0.6], aR: [-0.3, 0.2] });
  P(CAST.nina, { x: BEND[0] - 1.5, y: 0, z: BEND[1] - 1.2, ry: face([BEND[0] - 1.5, BEND[1] - 1.2], BEND), expr: 'feliz', blink: blink(T, 4) }, M.abraca(T));
  P(CAST.leo, { x: 13, y: 0, z: -153, ry: face([13, -153], BEND), expr: T < 95.4 ? 'protagonista_confiante' : 'protagonista_gargalhada', blink: blink(T) }, M.idle(T)); }, [
  [95.3, cam([[[17, 3.4, -166], [8.5, 5.6, -160], 50, 0.06], [[16, 3.7, -165], [8.5, 5.6, -160], 46, 0.02]]), { mov: 'push-in', desc: '"Eu disse, garoto"' }],
  // 74. (95,30–97,35) "Tudo pode voar uma vez.": Léo sorri (contraplano, órbita) com o ônibus fumegando atrás
  [97.35, cam([[[10.6, 5, -159.6], [13, 4.6, -153], 52, 0.05], [[11.2, 4.8, -159.0], [13, 4.6, -153], 48, 0.02]]), { mov: 'órbita', desc: '"Tudo pode voar uma vez"' }] ]);
// 75. (97,35–98,70) "Só uma vez:": uma roda solta rola para longe, o capô solta fumaça (meme, aberto)
S(97.35, 98.7, 'pordosol', cam([[[26, 4, -140], [2, 4, -158], 58, -0.1], [[24, 4.5, -142], [2, 4, -158], 54, -0.03]]), (lt, u, d, set, T) => {
  set.fx.smokeTrail(busPt(T, 0, 6, 16), T, 70, 8, 3); set.fx.smokeTrail(busPt(T, 0, 6, 14), T + 0.5, 50, 7, 9);
  P(CAST.bento, { x: BEND[0], y: 0, z: BEND[1], ry: face(BEND, [0, -150]) , expr: 'meme_sorriso_amarelo', blink: blink(T, 2) }, M.idle(T), { aR: [-1.0, 0.6] });
  P(CAST.leo, { x: 13, y: 0, z: -153, ry: face([13, -153], [0, -150]), expr: 'meme_arregalado', blink: false }, M.idle(T)); }, { mov: 'push-in', ono: [{ t: 97.4, d: 0.6, txt: 'PUF!', y: 0.3, cor: '#cfcfcf' }], desc: 'O motor solta fumaça' });
// 76. (98,70–100,22) "o motor nunca mais ligou": grua subindo, todos rindo diante do ônibus quebrado, o muro e o pôr do sol atrás
S(98.7, 100.22, 'pordosol', cam([[[30, 8, -186], [4, 5, -150], 56, 0.04], [[44, 30, -210], [0, 14, -120], 62, 0.0]]), (lt, u, d, set, T) => {
  set.fx.smokeTrail(busPt(T, 0, 6, 16), T, 60, 9, 3);
  P(CAST.bento, { x: BEND[0], y: 0, z: BEND[1], ry: face(BEND, [30, -186]), expr: 'gargalhada', blink: blink(T, 2) }, M.laugh(T));
  P(CAST.nina, { x: BEND[0] - 1.6, y: 0, z: BEND[1] - 1.4, ry: face(BEND, [30, -186]), expr: 'gargalhada', blink: blink(T, 4) }, M.laugh(T));
  P(CAST.leo, { x: 13, y: 0, z: -153, ry: face([13, -153], [30, -186]), expr: 'protagonista_gargalhada', blink: blink(T) }, M.cheer(T));
  moradores(T, [[10, -146], [16, -148], [12, -168], [18, -164]], { olha: [30, -186], modo: () => 'ri', expr: k => EXPR_RISO[k] }); }, { wide: true, mov: 'grua subindo', desc: 'Todos riem diante do ônibus quebrado' });

// afastamento de câmera (medição de closes): fator por número do plano
const ZO = { 21: 1.35, 23: 1.45, 28: 1.6, 63: 1.6, 69: 1.45, 73: 1.35, 74: 1.6, 75: 1.45 };
const FO = { 27: 1.3, 32: 1.45, 52: 1.35 };
for (const [n, k] of Object.entries(FO)) SHOTS[n - 1].fo = k;
for (const [n, k] of Object.entries(ZO)) SHOTS[n - 1].zo = k;
