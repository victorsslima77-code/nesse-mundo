// Plano de filmagem: "A ração do submarino" (narração tratada, 75,70 s). Coordenadas three.js (ver sets.js).
import { THREE, clamp, lerp, ease, easeOut, easeIn, hash, noise1 } from './core.js';
import { CAST, pose, M, mix, handW, headW } from './cast.js';
import { SETS } from './sets.js';
export { setupCast } from './cast.js';
export const DUR = 75.70;
M.crawl = (t, f = 2.2) => { const s = Math.sin(t * f * Math.PI * 2); return { lean: 0, lL: 0.35 * s, lR: -0.35 * s, aL: [-1.35 - 0.35 * s, 0.1], aR: [-1.35 + 0.35 * s, 0.1], head: [-1.1, 0, 0] }; };
const SM = u => u * 0.55 + ease(u) * 0.45;
function cam(keys, o = {}) {
  return (u) => { const e = (o.ease || SM)(u); const n = keys.length - 1; const x = e * n; const i = Math.min(n - 1, Math.floor(x)); const f = x - i; const a = keys[i], b = keys[i + 1];
    const L3 = (p, q) => [lerp(p[0], q[0], f), lerp(p[1], q[1], f), lerp(p[2], q[2], f)];
    return { p: L3(a[0], b[0]), l: L3(a[1], b[1]), f: lerp(a[2] ?? 55, b[2] ?? 55, f), r: lerp(a[3] || 0, b[3] || 0, f), shake: o.shake ?? 0.3 }; };
}
const P = (av, base, ...mo) => pose(av, mix(...mo, base));
const blink = (t, s = 0) => ((t + 1.3 + s * 1.7) % 3.1) < 0.06;
const talk = (T, a, b) => { if (T < a || T > b) return 'X'; const k = Math.floor((T - a) / 0.085); return ['C', 'D', 'E', 'B', 'D', 'C', 'F', 'D'][k % 8]; };
const ry = (dx, dz) => Math.atan2(dx, dz);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const L = CAST;
const SUB = () => SETS.sub.extra, FAB = () => SETS.fab.extra, CAB = () => SETS.cab.extra, SUP = () => SETS.sup.extra, EXT = () => SETS.ext.extra;
const Y2 = 14.4;
// ---------------- mundo (estado só do tempo) ----------------
const T_SIRENE = 38.3, T_PORTAO = 41.0, T_GRADE_FAB = 32.9, T_ALAV = 63.6, T_SUP = 65.4, T_ESC = 67.2;
export function resetFx(set, T) {
  for (const s of Object.values(SETS)) s.fx.hideAll();
  const e = SUB(); const n = e.nodes;
  if (n.portao_escada) n.portao_escada.rotation.y = T < T_PORTAO ? Math.PI / 2 * 0.98 : lerp(Math.PI / 2 * 0.98, 0, easeOut(clamp((T - T_PORTAO) / 0.35)));
  if (n.porta_eclusa_volante) n.porta_eclusa_volante.rotation.z = 0;
  if (e.mar) { const m = e.mar.material; if (m.emissiveMap) m.emissiveMap.offset.x = T * 0.004; }
  e.fish.swarm(T, V3(-47, 8, 0), 12, 60, 1);
  for (const k of ['bolo', 'frango_travessa', 'fruteira', 'jarra_suco']) e[k].forEach(o => o.visible = false);
  e.tigela.visible = false;
  for (const k of ['boneMao', 'boneMaoTob', 'boneAceno', 'tigela', 'tigelaTob']) L[k].visible = false;
  if (L.tobias.bone) L.tobias.bone.visible = true;
  const f = FAB(); if (f.nodes.esteira_correia && f.nodes.esteira_correia.material.map) f.nodes.esteira_correia.material.map.offset.y = -T * 0.35;
  if (f.nodes.engrenagem_0) { f.nodes.engrenagem_0.rotation.z = T * 2.2; f.nodes.engrenagem_1.rotation.z = -T * 3.2; }
  if (f.nodes.grade_duto_fabrica) f.nodes.grade_duto_fabrica.rotation.z = T < T_GRADE_FAB ? 0 : -lerp(0, 1.6, easeIn(clamp((T - T_GRADE_FAB) / 0.35)));
  f.roach.reset(); f.tigela.visible = false;
  const c = CAB(); if (c.nodes.alavanca_subida) c.nodes.alavanca_subida.rotation.x = T < T_ALAV ? 0.44 : lerp(0.44, -0.95, easeOut(clamp((T - T_ALAV) / 0.5)));
  if (c.nodes.radar_tela) c.nodes.radar_tela.rotation.z = T * 1.5;
  if (c.nodes.grade_duto_cabine) c.nodes.grade_duto_cabine.rotation.x = T < 48.1 ? 0 : -lerp(0, 1.4, easeOut(clamp((T - 48.1) / 0.4)));
  const s = SUP(); s.tigela.visible = false;
  if (s.nodes.sub_escotilha_topo_tampa) s.nodes.sub_escotilha_topo_tampa.rotation.x = T < T_ESC ? 0 : -lerp(0, 1.9, easeOut(clamp((T - T_ESC) / 0.45)));
  if (s.water.material.normalMap) s.water.material.normalMap.offset.set(T * 0.01, T * 0.007);
  const x = EXT(); if (x.nodes.sub_helice) x.nodes.sub_helice.rotation.z = T * 3;
  x.fish.swarm(T, V3(-60, 10, -40), 70, 160, 0.6);
  e.crowdApi && hideCrowd(e); s.crowdApi && hideCrowd(s);
}
function hideCrowd(e) { for (let i = 0; i < e.crowd.N; i++) e.crowdApi.hide(i); e.crowdApi.commit(); }
// ---------------- multidão do submarino ----------------
// mode: 'normal' | 'panico' | 'tosse' | 'caidos' | 'olham' (olhando o casco)
// Cada chamada monta a lista de lugares possíveis; depois da ação do plano (afterAct), escolhe os que estão na frente
// da câmera e põe neles os figurantes da biblioteca (CAST.extras), até completar 5 figurantes no quadro.
let PEND = null;
const POBRE_COR = [['#7a7a72', '#4a4a46', '#c68b59', '#2a1d15'], ['#6e6458', '#3a3a3e', '#f1c9a5', '#5a3a22'], ['#5f6a72', '#4a4038', '#8d5a3b', '#1b1b1b'], ['#8a7a60', '#3e3e44', '#e0a878', '#6a4a2a'], ['#5a6058', '#46423c', '#a86b45', '#1e1410']];
const RICO_COR = [['#8a1e2e', '#1c1c2a', '#f1c9a5', '#2a1d15'], ['#e8d9a8', '#ded6c6', '#e0a878', '#d9a441'], ['#1e3e88', '#d8d2c0', '#c68b59', '#1b1b1b'], ['#6a2a7a', '#222228', '#f5d0b0', '#5a2a18'], ['#2a6a4a', '#1c1c2a', '#a86b45', '#1b1b1b']];
function crowdSub(T, mode = 'normal', o = {}) {
  const pan = mode === 'panico', tos = mode === 'tosse', cai = mode === 'caidos'; const L0 = []; const skip = o.skip || (() => false);
  const add = (x, y, z, ryv, m, rico = false) => { if (!skip(x, z, y)) L0.push({ x, y, z, ry: ryv, m, rico }); };
  const mo = (k) => cai && hash(k * 1.7) < 0.7 ? 'caido' : pan ? 'corre' : tos ? 'tosse' : mode === 'olham' ? 'olha' : 'parado';
  for (let k = 0; k < 12; k++) add((hash(k * 3.3) - 0.5) * 1.6, 0, -19 + k * 2.7, Math.PI, mo(k));
  for (const sx of [-1, 1]) for (const tz of [22, 10, -2, -14]) for (let k = 0; k < 2; k++) add(sx * 13 + (k ? 2.9 : -2.9) * 1.25, 0, tz + (k ? 2 : -2), k ? -Math.PI / 2 : Math.PI / 2, cai && hash(tz + k) < 0.6 ? 'caido' : pan ? 'corre' : tos ? 'tosse' : 'come');
  for (let k = 0; k < 18; k++) { const sx = k % 2 ? 1 : -1; add(sx * 23, 0, -26 + (k >> 1) * 6.1, sx > 0 ? Math.PI / 2 : -Math.PI / 2, mo(k + 40)); }
  for (let k = 0; k < 16; k++) { const sx = k % 2 ? 1 : -1, x = sx * (5.5 + hash(k * 4) * 2.5); const sp = (pan ? 9 : 2.2) * (0.7 + 0.6 * hash(k * 9)) * (k % 4 < 2 ? 1 : -1);
    const z = clamp(hash(k * 6.1) * 120 - 60 + (T - 30) * sp * 0.15, -66, 66); add(x, 0, z, sp > 0 ? 0 : Math.PI, cai && hash(k * 3.9) < 0.7 ? 'caido' : pan ? 'corre' : 'anda'); }
  if (!o.semRicos) for (const sx of [-1, 1]) for (const tz of [56, 38, 20, 2, -16, -34, -52]) for (let k = 0; k < 2; k++) add(sx * 17 + (k ? 3.6 : -3.6), Y2, tz + (k ? 2 : -2), k ? -Math.PI / 2 : Math.PI / 2, o.ricosTorcem ? 'torce' : 'brinda', true);
  PEND = { T, L: L0, n: o.n };
}
function deckCrowd(T, perto = false) { const s = SUP(); const L0 = [];
  for (let k = 0; k < 40; k++) { const z = -70 + (k / 40) * 130; const x = (hash(k * 3.1) - 0.5) * 10; if (z > -31 && z < 21 && Math.abs(x) < 6.5) continue; if (perto && Math.abs(z - 26) < 5 && Math.abs(x) < 5) continue;
    const yy = 12 + Math.sqrt(Math.max(0, 29 * 29 - x * x)) + s.sub.position.y - 0.05; L0.push({ x, y: yy, z, ry: hash(k) * 6.28, m: 'respira', rico: k % 2 === 0 }); }
  PEND = { T, L: L0 }; }
const MOV = { parado: T => M.idle(T), olha: T => mix(M.idle(T), { aR: [-2.0, 0.1] }), come: T => M.eat(T), tosse: T => M.cough(T), anda: T => M.walk(T, 1.4), corre: T => mix(M.run(T), { aL: [-2.6, 0.4], aR: [-2.4, 0.4] }),
  caido: T => M.collapse(0.85 + 0.1 * Math.sin(T)), torce: T => M.cheer(T), brinda: T => M.toast(T), respira: T => M.breathe(T) };
const EXPR = { parado: 'cansado', olha: 'triste', come: 'mal_humorado', tosse: 'dor', anda: 'neutro', corre: 'meme_pavor', caido: 'exausto', torce: 'gargalhada', brinda: 'gargalhada', respira: 'aliviado' };
function recolor(av, c) { for (const m of av.meshes) { const nm = m.material.name || ''; if (/fig_camiseta/.test(nm)) m.material.color.set(c[0]); else if (/fig_calca/.test(nm)) m.material.color.set(c[1]); else if (/fig_pele/.test(nm)) m.material.color.set(c[2]); else if (/fig_cabelo/.test(nm)) m.material.color.set(c[3]); } }
const _d = new THREE.Vector3(), _f = new THREE.Vector3();
// escolha estável: cada plano escolhe os lugares UMA vez (câmera no meio do plano) e os mantém até o fim
const ESCOLHA = new Map();
function visiveis(Lst, c) { const p = V3(...c.p); _f.set(c.l[0] - c.p[0], c.l[1] - c.p[1], c.l[2] - c.p[2]).normalize();
  const tanH = Math.tan((c.f || 55) * Math.PI / 360) * 0.5625;
  return Lst.map((s, idx) => { _d.set(s.x - p.x, s.y + 3 - p.y, s.z - p.z); const dist = _d.length(); const fw = _d.dot(_f); if (fw < 2.5) return null;
    const side = Math.sqrt(Math.max(0, dist * dist - fw * fw)); return side / fw < tanH * 1.2 ? { idx, dist } : null; }).filter(Boolean); }
export function afterAct(set, T) {
  if (!PEND) return; const sh = SHOTS.find(s => T < s.t1) || SHOTS[SHOTS.length - 1];
  const used = [...L.pobres, ...L.ricos].filter(a => a.group.visible).length; const n = Math.max(0, Math.min(PEND.n ?? 5, 5) - used);
  if (!ESCOLHA.has(sh)) {
    const cm = sh.cam(0.5, (sh.t1 - sh.t0) / 2, set); if (sh.zo) for (let k = 0; k < 3; k++) cm.p[k] = cm.l[k] + (cm.p[k] - cm.l[k]) * sh.zo;
    const v = visiveis(PEND.L, cm).filter(c => c.dist < (set === SETS.sup ? 220 : sh.wide ? 42 : 30)).sort((a, b) => a.dist - b.dist); let pick = [];
    if (sh.wide && v.length > n) {   // planos abertos: espalha (o mais distante dos já escolhidos)
      pick = [v[0]];
      while (pick.length < n) { let best = null, bd = -1; for (const c of v) { if (pick.includes(c)) continue; const s = PEND.L[c.idx];
          const md = Math.min(...pick.map(q => { const r = PEND.L[q.idx]; return Math.hypot(s.x - r.x, s.y - r.y, s.z - r.z); })); if (md > bd) { bd = md; best = c; } } pick.push(best); }
    } else pick = v.slice(0, n);
    ESCOLHA.set(sh, pick.map(c => c.idx));
  }
  ESCOLHA.get(sh).slice(0, n).forEach((idx, k) => { const s = PEND.L[idx]; if (!s) return; const av = L.extras[k]; recolor(av, (s.rico ? RICO_COR : POBRE_COR)[k % 5]);
    P(av, { x: s.x, y: s.y, z: s.z, ry: s.ry, expr: EXPR[s.m], blink: blink(T, k) }, MOV[s.m](T + k * 0.7)); });
  PEND = null;
}
function banquete(on = true) { const e = SUB(); let k = 0;
  for (const sx of [-1, 1]) for (const tz of [38, 20, 2]) { if (k >= 6) break;
    e.bolo[k].visible = on; e.bolo[k].position.set(sx * 17 - 16 + 2.5, Y2 + 3.65, tz - 3);
    e.frango_travessa[k].visible = on; e.frango_travessa[k].position.set(sx * 17 - 16 - 0.5, Y2 + 3.65, tz + 1.5);
    e.fruteira[k].visible = on; e.fruteira[k].position.set(sx * 17 - 16 - 3.2, Y2 + 3.65, tz + 4.5);
    e.jarra_suco[k].visible = on; e.jarra_suco[k].position.set(sx * 17 - 16 - 5.0, Y2 + 3.65, tz - 1);
    k++; } }
// ---------------- elenco nos cenários ----------------
const hideAll = () => { };
export const SHOTS = [];
const S = (t0, t1, set, light, cm, act, o = {}) => SHOTS.push(Object.assign({ t0, t1, set, light, cam: cm, act }, o));
const MEM = { memory: true, grade: 'quente' };
// ================= ABERTURA =================
// 1. (0–1,15) QUADRO 0: Léo colado na escotilha do andar de baixo, peixes lá fora, a cidade do submarino atrás; travelling rápido
S(0, 1.3, 'ext', 'ext', cam([[[-95, 4, 150], [0, 20, 20], 46, 0.14], [[-78, 10, 104], [0, 18, -25], 50, 0.04]], { ease: u => u, shake: 0.5 }), (lt, u, d, set, T) => {
  const e = EXT(); e.sub.position.set(0, 0, 0); e.sub.rotation.set(0, 0, 0); P(L.leo, { x: 0, y: -999, z: 0 }, {}); },
  { wide: true, expMul: 1.75, con: 1.35, mov: 'travelling rápido rente ao casco, de baixo', desc: 'Quadro 0: o submarino gigante por fora, a cidade acesa nas escotilhas' });
// 2. (1,30–2,84) "submarino que nunca sobe": corte para dentro: Léo colado na escotilha, peixes lá fora, moradores ao redor
S(1.3, 2.84, 'sub', 'sub', cam([[[-14.6, 6.6, -3.2], [-22.6, 5.6, 0.8], 56, 0.12], [[-16.2, 6.2, 2.6], [-22.8, 5.8, 0.2], 58, 0.05]]), (lt, u, d, set, T) => {
  crowdSub(T, 'olham', { skip: (x, z, y = 0) => y === 0 && x < -9 && Math.abs(z) < 7 });
  P(L.leo, { x: -21.9, z: 0.4, ry: ry(1, 0.15) - 0.15, expr: 'protagonista_espanto', blink: false }, M.idle(T), { head: [-0.12, 0.35, 0] });
  P(L.pobres[0], { x: -22.7, z: 4.6, ry: -Math.PI / 2, expr: 'chocado', blink: false }, M.idle(T), { aR: [-2.1, 0.0] }); },
  { mov: 'push-in, horizonte inclinado', desc: 'Léo na escotilha, mar com peixes' });
// 3. (2,84–4,54) "Lá em cima, alguma coisa contaminou o ar": crianças e adultos olham para cima pela escotilha; luz verde doentia lá em cima
S(2.84, 4.54, 'sub', 'sub', cam([[[-17.5, 1.2, -5.5], [-23.5, 9.5, 1.5], 58, -0.18], [[-18.5, 0.8, -3.5], [-26, 14, 1.0], 62, -0.28]]), (lt, u, d, set, T) => {
  crowdSub(T, 'olham', { skip: (x, z, y = 0) => y === 0 && x < -19 && Math.abs(z) < 6 });
  P(L.leo, { x: -22.3, z: 1.2, ry: -Math.PI / 2 + 0.2, expr: 'protagonista_medo', blink: false }, M.idle(T), { head: [-0.55, 0, 0] });
  P(L.pobres[2], { x: -23.0, z: -3.6, ry: -Math.PI / 2 - 0.2, expr: 'nervoso', blink: false }, M.idle(T), { head: [-0.6, 0, 0] }); },
  { tint: t => `rgba(90,200,60,${0.10 + 0.05 * Math.sin(t * 3)})`, mov: 'tilt para cima em contra-plongée com rolagem', desc: 'Todos olham para cima: o ar lá fora contaminado' });
// 4. (4,54–6,32) "meu irmão foi o único que teve coragem de sair": lembrança — Tobias gira o volante da eclusa e olha para trás
S(4.54, 6.32, 'sub', 'memoria', cam([[[3.5, 5.0, 56], [0, 5.0, 70], 54, 0.06], [[2.2, 5.2, 62], [0, 5.0, 71], 50, 0.0]]), (lt, u, d, set, T) => {
  P(L.tobias, { x: 1.2, z: 68.4, ry: lerp(0, Math.PI - 0.5, clamp(u * 1.6 - 0.6)), expr: 'determinado', blink: false }, mix(M.push(T), { aR: [-1.6, 0.1 + 0.4 * Math.sin(T * 5)], aL: [-1.5, -0.2 - 0.4 * Math.sin(T * 5)] }));
  SUB().nodes.porta_eclusa_volante.rotation.z = T * 2.5;
  P(L.leo, { x: -2.8, z: 60.5, ry: ry(0.4, 1), expr: 'protagonista_medo', blink: false }, M.idle(T), { aR: [-0.9, 0.2] }); }, Object.assign({ mov: 'push-in', desc: 'Lembrança: Tobias abre a eclusa' }, MEM));
// ================= REGRA =================
// 5. (6,32–7,72) "E só existe uma regra:": placa NUNCA SAIA sobre a eclusa, gente passando; Léo em primeiro plano olhando
S(6.32, 7.72, 'sub', 'sub', cam([[[5.5, 4.2, 47], [-0.5, 10.8, 70.5], 48, -0.1], [[3.8, 4.8, 51], [0, 11.0, 70.5], 44, -0.02]]), (lt, u, d, set, T) => {
  P(L.leo, { x: 4.8, z: 55.5, ry: ry(-0.3, 1), expr: 'protagonista_durao', blink: blink(T) }, M.idle(T), { head: [-0.3, 0, 0] });
  P(L.pobres[4], { x: lerp(-6, 4, u), z: 62, ry: Math.PI / 2, expr: 'mal_humorado', blink: false }, M.walk(T)); P(L.pobres[5], { x: lerp(6, -3, u), z: 65, ry: -Math.PI / 2, expr: 'cansado', blink: false }, M.walk(T + 0.4)); },
  { sfx: 'whoosh', mov: 'push-in em contra-plongée', desc: 'A placa da regra sobre a eclusa' });
// 6. (7,72–9,64) "nunca sair do submarino.": por fora, a eclusa abre no casco e um homem sai nadando com a lanterna (quebra a regra)
S(7.72, 9.64, 'ext', 'ext', cam([[[54, 4, 64], [31, 6, 78], 52, 0.12], [[60, 8, 72], [36, 8, 92], 56, 0.18]]), (lt, u, d, set, T) => {
  const e = EXT(); e.sub.position.set(0, 0, 0);
  const z = 76 + lt * 6, y = 6 + lt * 1.5; P(L.pobres[0], { x: lerp(44, 50, u), y, z, rx: -1.2, ry: 0.4, expr: 'determinado', blink: false }, M.swim(T));
  set.fx.glow(0, handW(L.pobres[0], 'd'), 7, 0xfff2c0, 1); set.fx.light(0, handW(L.pobres[0], 'd'), 0xfff0c8, 80, 40); },
  { mov: 'travelling acompanhando o nadador', desc: 'Um homem sai pela eclusa e nada para o escuro' });
// 7. (9,64–11,40) "Todos que saíram nunca voltaram.": a luz da lanterna some no escuro; famílias na escotilha olhando (de dentro)
S(9.64, 10.5, 'ext', 'ext', cam([[[40, 10, 92], [60, 6, 180], 54, 0.05], [[42, 10, 96], [64, 4, 200], 50, 0.0]]), (lt, u, d, set, T) => {
  const z = 88 + (T - 7.72) * 6; P(L.pobres[0], { x: 50 + (T - 7.72) * 2, y: 9, z, rx: -1.2, ry: 0.4, s: 1, expr: 'neutro' }, M.swim(T));
  const k = clamp(1 - u * 1.2); set.fx.glow(0, handW(L.pobres[0], 'd'), 3.5, 0xfff2c0, k); set.fx.light(0, handW(L.pobres[0], 'd'), 0xfff0c8, 80 * k, 40); },
  { mov: 'push-in lento para o escuro', desc: 'A lanterna some no escuro' });
S(10.5, 11.4, 'sub', 'sub', cam([[[16, 6.5, 26], [26, 7, 15], 52, 0.08], [[17.5, 6.2, 20], [27, 7, 10], 52, 0.03]], { ease: u => u }), (lt, u, d, set, T) => {
  crowdSub(T, 'olham', { skip: (x, z) => x > 19 && z > 8 && z < 26 });
  P(L.pobres[1], { x: 23.6, z: 13.2, ry: Math.PI / 2, expr: 'choro', blink: false }, M.idle(T), { aR: [-2.0, 0.1], head: [0.1, 0, 0] });
  P(L.pobres[2], { x: 23.4, z: 16.6, ry: Math.PI / 2 - 0.3, expr: 'triste', blink: false }, M.idle(T + 1), { aL: [-1.4, 0.4] }); },
  { mov: 'travelling lateral ao longo das escotilhas', desc: 'Famílias olham pelas escotilhas: ninguém volta' });
// 8. (11,40–12,95) "Mas o estranho é que o capitão": o capitão na cabine, de costas no periscópio, vira para a câmera (contra-plongée)
S(11.4, 12.95, 'cab', 'cab', cam([[[3.4, 1.6, -5.5], [0, 5.6, -0.6], 50, -0.14], [[2.4, 1.9, -4.2], [0, 5.8, -0.6], 46, -0.06]]), (lt, u, d, set, T) => {
  const k = easeOut(clamp(u * 1.6 - 0.3)); P(L.cap, { x: 0, z: -2.1, ry: lerp(0, Math.PI - 0.3, k), expr: k > 0.5 ? 'meme_malvado' : 'concentrado', blink: false }, M.peri(T), { aL: [lerp(-1.5, -0.2, k), 0.2], aR: [lerp(-1.5, -0.3, k), 0.2] }); },
  { sfx: 'whoosh', mov: 'push-in em contra-plongée', desc: 'O capitão no periscópio se vira' });
// 9. (12,95–14,40) "nunca deixa ninguém olhar pelo periscópio": Léo estica a mão para o periscópio; o capitão aponta a porta
S(12.95, 14.4, 'cab', 'cab', cam([[[-6.5, 6.2, -8.5], [0.5, 4.6, 0.5], 48, 0.1], [[-7.6, 6.4, -6.5], [0.5, 4.6, 0.5], 50, 0.16]]), (lt, u, d, set, T) => {
  const k = easeOut(clamp(u * 2));
  P(L.leo, { x: lerp(-2.6, -3.6, k), z: -2.2, ry: ry(1, 0.2), expr: k > 0.5 ? 'protagonista_medo' : 'curioso' === 0 ? 'x' : 'protagonista_confiante', blink: false }, k < 0.5 ? M.reach(T) : M.idle(T), { lean: -0.1 * k });
  P(L.cap, { x: 1.4, z: -2.0, ry: ry(-1, -0.2), expr: 'furioso', blink: false }, M.point(T), { aR: [-1.55, 0.25 + 0.4 * k] }); },
  { mov: 'órbita curta', desc: 'O capitão proíbe o periscópio' });
// ================= LÉO =================
// 10. (14,40–16,00) "Meu nome é Léo,": Léo anda para a câmera no corredor do andar de baixo, gente passando; câmera baixa recuando
const leoWalkZ = lt => lerp(-6, -12, lt / 1.6);
S(14.4, 16.0, 'sub', 'sub', (u, lt) => { const z = leoWalkZ(lt); return { p: [-6.4, 1.6, z - 6.5], l: [-6.2, 4.6, z + 1], f: 56, r: lerp(0.08, 0.02, u), shake: 0.35 }; }, (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z, y = 0) => y === 0 && x < -3 && x > -10 && z < 0 && z > -22 });
  P(L.leo, { x: -6.2, z: leoWalkZ(lt), ry: Math.PI, expr: 'protagonista_confiante', blink: blink(T) }, M.walk(T, 1.7), { aR: [-2.4, 0.4 + 0.3 * Math.sin(T * 9)] }); },
  { mov: 'travelling frontal recuando, câmera baixa', desc: 'Léo se apresenta andando no corredor' });
// 11. (16,00–17,00) "e eu sou o menor do submarino.": plongée: Léo pequeno entre adultos enormes na fila
S(16.0, 17.0, 'sub', 'sub', cam([[[0.5, 16.5, 3.5], [0.2, 0, -4.5], 56, 0.2], [[0.3, 14.5, 1.0], [0.2, 0, -4.5], 52, 0.35]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z, y = 0) => y === 0 && Math.abs(x) < 4 && z > -12 && z < 2 });
  P(L.leo, { x: 0.2, z: -4.5, ry: Math.PI, expr: 'nervoso_sorrindo', blink: false }, M.idle(T), { head: [-0.6, 0, 0] });
  L.pobres.slice(0, 4).forEach((av, k) => P(av, { x: [-2.2, 2.4, -1.6, 2.0][k], z: [-1.6, -2.4, -7.6, -7.2][k], ry: Math.PI + (k - 1.5) * 0.2, s: 1.18, expr: 'durao', blink: false }, M.idle(T + k))); },
  { mov: 'plongée girando (rolagem)', desc: 'Léo é o menor entre os adultos' });
// 12. (17,00–18,30) "Me chamam de rato dos dutos.": Léo sai da grade do duto no teto; adultos apontam e riem
S(17.0, 18.3, 'sub', 'sub', cam([[[-6.5, 2.2, -4.5], [-11, 9.8, -9], 56, -0.12], [[-6.2, 2.6, -2.5], [-11, 9.4, -8.5], 52, -0.2]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z, y = 0) => y === 0 && x < -2 && z > -2 && z < 12 });
  const k = easeOut(clamp(u * 1.4)); P(L.leo, { x: -11, y: lerp(8.4, 5.6, k), z: 8.2 - 1.2 * k, ry: Math.PI / 2 + 0.6, rx: 0.2, expr: 'envergonhado', blink: false }, M.hang(T));
  P(L.pobres[4], { x: -5.0, z: 4.5, ry: ry(-1, 0.6), expr: 'meme_malvado', blink: false }, M.laughPoint(T)); P(L.pobres[5], { x: -6.0, z: 1.0, ry: ry(-0.6, 1), expr: 'gargalhada', blink: false }, M.laugh(T)); },
  { mov: 'contra-plongée com rolagem', desc: 'Rato dos dutos: Léo pendurado na grade, adultos rindo' });
// 13. (18,30–20,20) "Lá em cima, os ricos comem bolo e frango.": travelling na mesa do banquete com lustres
S(18.3, 20.2, 'sub', 'sub', cam([[[11.2, Y2 + 6.2, 30], [17, Y2 + 3.6, 18], 52, -0.08], [[11.6, Y2 + 5.4, 14], [17, Y2 + 3.8, 2], 50, 0.04]], { ease: u => u }), (lt, u, d, set, T) => {
  crowdSub(T, 'normal'); banquete(true);
  L.ricos.forEach((av, k) => P(av, { x: k % 2 ? 20.4 : 13.6, y: Y2 - 0.4, z: [21, 18, 3.5, 0][k], ry: k % 2 ? -Math.PI / 2 : Math.PI / 2, expr: ['gargalhada', 'sorriso_malandro', 'feliz', 'gargalhada'][k], blink: blink(T, k) }, k % 2 ? M.eat(T + k) : M.toast(T + k))); },
  { sfx: 'whoosh', mov: 'travelling lateral', desc: 'O banquete dos ricos lá em cima' });
// 14. (20,20–21,60) "Aqui embaixo,": grua descendo do andar de cima pelo átrio até a fila dos pobres (os dois andares num plano)
S(20.2, 21.6, 'sub', 'sub', cam([[[8, Y2 + 9, 14], [0, Y2 + 2, -6], 54, 0.05], [[3.5, 3.5, 2], [0, 3, -16], 56, -0.04]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z, y = 0) => y === 0 && Math.abs(x) < 3 && z > -14 && z < -8 }); banquete(true);
  P(L.leo, { x: 0.3, z: -11.5, ry: Math.PI, expr: 'mal_humorado', blink: blink(T) }, M.idle(T));
  L.ricos.slice(0, 2).forEach((av, k) => P(av, { x: k ? 9.8 : -9.8, y: Y2, z: -4 + k * 3, ry: k ? -Math.PI / 2 : Math.PI / 2, expr: 'gargalhada', blink: false }, M.toast(T + k))); },
  { wide: true, mov: 'grua descendo pelo átrio', desc: 'Dos ricos lá em cima até a fila dos pobres embaixo' });
// 15. (21,60–22,55) "a gente come uma ração marrom": o dispensador despeja a ração na tigela do Léo
S(21.6, 22.55, 'sub', 'sub', cam([[[2.6, 5.4, -19.4], [0.2, 4.2, -23.5], 50, 0.1], [[1.6, 5.0, -19.8], [0.2, 4.0, -23.2], 46, 0.04]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z) => Math.abs(x) < 3 && z > -22 && z < -15 });
  P(L.leo, { x: 0.2, z: -19.6, ry: Math.PI, expr: 'nojo', blink: false }, M.take(1), { head: [0.3, 0, 0] }); L.tigela.visible = true;
  const h = handW(L.leo, 'e'); for (let k = 0; k < 10; k++) { const yy = 4.0 - ((T * 2.2 + k * 0.1) % 1) * 1.2; set.fx.puff(0.1 + noise1(T * 3, k) * 0.05, yy, -23.6 + k * 0.01); } },
  { mov: 'push-in no bico do dispensador', desc: 'A ração marrom cai na tigela' });
// 16. (22,55–23,55) "com gosto de meia velha": Léo prova e faz cara de nojo (close curto) + adulto ao lado
S(22.55, 23.5, 'sub', 'sub', cam([[[0.2, 5.2, -15.6], [0.2, 5.0, -19.6], 44, -0.06], [[0.4, 5.1, -16.6], [0.2, 5.0, -19.6], 40, 0.08]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z) => Math.abs(x) < 3 && z > -22 && z < -14 });
  P(L.leo, { x: 0.2, z: -19.6, ry: 0, expr: u < 0.35 ? 'concentrado' : 'nojo', blink: false }, M.eat(T * 0.6), { head: [0.1, 0.2, 0.1] }); L.tigela.visible = true; },
  { close: true, mov: 'push-out curto', desc: 'Léo prova a ração: nojo' });
// 17. (23,50–25,40) "Meu irmão Tobias odiava isso.": lembrança — Tobias empurra a tigela na mesa de ferro, Léo ao lado
S(23.5, 25.4, 'sub', 'memoria', cam([[[13, 6.4, 6.0], [13, 4.0, 13], 50, 0.06], [[11.4, 5.6, 7.4], [13.4, 4.4, 12.4], 48, -0.04]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { skip: (x, z) => x > 8 && x < 18 && z > 5 && z < 15 });
  const k = easeOut(clamp(u * 2 - 0.4));
  P(L.tobias, { x: 10.3, y: -0.3, z: 11.5, ry: Math.PI / 2, expr: k > 0.3 ? 'bravo' : 'mal_humorado', blink: false }, M.push(T), { aR: [lerp(-1.3, -1.7, k), 0.1], aL: [-0.9, 0.2], lean: 0.15 });
  P(L.leo, { x: 10.3, y: -0.3, z: 14.2, ry: Math.PI / 2, expr: 'triste', blink: blink(T) }, M.idle(T), { head: [0.1, -0.45, 0] });
  const tg = SUB().tigela; tg.visible = true; tg.position.set(lerp(-8 + 12.6, -8 + 13.6, k), 3.55, 11.5 + 0.0); },
  Object.assign({ mov: 'órbita lenta', desc: 'Lembrança: Tobias empurra a ração' }, MEM));
// 18. (25,40–26,80) "Na noite em que saiu,": lembrança — noite, eclusa, Tobias se ajoelha diante do Léo
S(25.4, 26.8, 'sub', 'memoria', cam([[[-6.5, 3.6, 58], [0, 4.8, 66], 46, 0.1], [[-5, 4.0, 60.5], [0, 4.6, 66], 44, 0.04]]), (lt, u, d, set, T) => {
  P(L.tobias, { x: 1.0, z: 66.5, ry: Math.PI + 0.25, expr: 'triste', blink: blink(T, 1) }, M.idle(T), { lean: 0.15, head: [0.35, 0, 0] });
  P(L.leo, { x: -0.6, z: 63.4, ry: 0.3, expr: 'protagonista_choro', blink: false }, M.idle(T)); },
  Object.assign({ light: 'memoria', dark: () => 0.85, mov: 'push-in', desc: 'Lembrança: a noite em que Tobias saiu' }, MEM));
// 19. (26,80–28,30) "ele me deu o boné amarelo dele": detalhe das mãos com o boné passando de um para o outro
S(26.8, 28.3, 'sub', 'memoria', cam([[[2.8, 3.2, 63.4], [0.3, 3.0, 65.0], 46, -0.12], [[2.2, 3.4, 63.0], [0.3, 3.0, 64.8], 40, -0.05]]), (lt, u, d, set, T) => {
  const k = easeOut(clamp(u * 1.8 - 0.2));
  P(L.tobias, { x: 1.0, z: 66.5, ry: Math.PI + 0.25, expr: 'sorriso', blink: false }, M.give(1), { lean: 0.2, head: [0.35, 0, 0] });
  L.tobias.bone.visible = false; L.boneMaoTob.visible = k < 0.5; L.boneMao.visible = k >= 0.5;
  P(L.leo, { x: -0.6, z: 63.4, ry: 0.3, expr: 'surpreso_feliz', blink: false }, M.take(k)); },
  Object.assign({ mov: 'push-in no boné', desc: 'O boné amarelo passa para o Léo' }, MEM));
// 20. (28,30–29,75) "Um dia eu volto pra te buscar.": Tobias fala (plano médio, 3/4), sorriso
S(28.3, 29.75, 'sub', 'memoria', cam([[[-2.2, 5.6, 61.2], [1.0, 4.5, 66.5], 50, 0.06], [[-1.8, 5.2, 62.4], [1.0, 4.5, 66.5], 46, 0.0]]), (lt, u, d, set, T) => {
  L.tobias.bone.visible = false;
  P(L.tobias, { x: 1.0, z: 66.5, ry: Math.PI + 0.35, expr: 'sorriso', viseme: talk(T, 28.34, 29.74), blink: blink(T) }, M.idle(T), { lean: 0.12, head: [0.3, 0, 0], aR: [-1.6, 0.4] });
  P(L.leo, { x: -0.6, z: 63.4, ry: 0.3, expr: 'protagonista_choro', blink: false }, M.idle(T)); L.boneMao.visible = true; },
  Object.assign({ mov: 'push-in lento', desc: 'Tobias promete voltar' }, MEM));
// 21. (29,75–30,40) a porta da eclusa fecha com o Tobias do outro lado; Léo de costas segura o boné
S(29.75, 30.4, 'sub', 'memoria', cam([[[-1.5, 3.8, 57], [0, 5, 71], 50, 0.0], [[-1.2, 4.0, 59], [0, 5, 71], 48, 0.0]]), (lt, u, d, set, T) => {
  P(L.leo, { x: -0.4, z: 64.5, ry: 0.05, expr: 'protagonista_choro', blink: false }, M.idle(T), { aR: [-0.6, 0.2] }); L.boneMao.visible = true; },
  Object.assign({ sfx: 'impacto', mov: 'push-in', desc: 'A porta da eclusa fecha' }, MEM));
// ================= CATÁSTROFE =================
// 22. (30,40–31,50) "Uma noite, eu entrei nos dutos": noite, Léo sobe a escada do beliche e empurra a grade do duto
S(30.4, 31.5, 'sub', 'subnoite', cam([[[-15, 3.0, -8], [-11, 9.8, -17.5], 56, 0.1], [[-14.5, 3.6, -11], [-11, 10.6, -18], 52, 0.2]]), (lt, u, d, set, T) => {
  crowdSub(T, 'normal', { semRicos: true, skip: (x, z) => x < -5 && z < -10 && z > -26 });
  const k = easeOut(clamp(u * 1.3)); P(L.leo, { x: -12.2, y: lerp(3.55, 4.6, k), z: -16.6, ry: Math.PI, expr: 'determinado', blink: false }, { aL: [-2.9, 0.15], aR: [-2.9 + 0.3 * Math.sin(T * 8), 0.15], lL: -0.5 * Math.max(0, Math.sin(T * 8)), lR: 0, head: [-0.5, 0, 0] }); L.boneMao.visible = false; },
  { mov: 'tilt para cima', desc: 'Léo entra no duto à noite' });
// 23. (31,50–32,55) "seguindo o cheiro da ração": dentro do duto, Léo engatinha para a câmera farejando
S(31.5, 32.55, 'duto', 'duto', (u, lt) => { const z = lerp(8, 2.4, u); return { p: [0.5, 1.4, z - 4.5], l: [0, 1.0, z + 1], f: 60, r: 0.08, shake: 0.35 }; }, (lt, u, d, set, T) => {
  const z = lerp(8, 2.4, u); P(L.leo, { x: 0, y: 1.0, z, ry: Math.PI, rx: 1.3, expr: 'concentrado', blink: false }, M.crawl(T));  },
  { mov: 'travelling frontal recuando', desc: 'Léo engatinha no duto seguindo o cheiro' });
// 24. (32,55–33,30) a grade cede sob o Léo (vista de dentro do duto, de cima)
S(32.55, 33.3, 'fab', 'fab', cam([[[3.5, 21, 6.5], [3.5, 0, 6.5], 60, 0.0], [[3.6, 19.5, 6.6], [3.6, 0, 6.6], 64, 0.6]], { shake: 1.0 }), (lt, u, d, set, T) => {
  const k = clamp((T - T_GRADE_FAB) / 0.5); P(L.leo, { x: 3.5, y: lerp(14.4, 6, easeIn(k)), z: 6.5, rx: 1.2 * k, ry: 0.4, expr: 'meme_pavor', blink: false }, k > 0 ? M.fall(T) : M.crawl(T));
  fabScene(T); }, { mov: 'plongée com giro', sfx: 'whoosh', desc: 'A grade cede e o Léo cai' });
// 25. (33,30–34,60) "E caí direto na cozinha do capitão.": Léo cai no chão da fábrica, poeira; câmera baixa
S(33.3, 34.6, 'fab', 'fab', cam([[[-3.5, 1.2, 12], [3.2, 2.5, 5.5], 56, -0.18], [[-2.0, 1.0, 10.8], [3.2, 1.6, 6.0], 54, -0.08]], { shake: 0.8 }), (lt, u, d, set, T) => {
  const k = clamp((T - 33.3) / 0.25); const land = T > 33.55;
  P(L.leo, { x: 3.5, y: land ? 0.6 : lerp(5, 0.6, k), z: 6.5, rx: land ? -1.3 + clamp((T - 33.8) / 0.6) * 1.2 : 0.8, ry: 0.6, expr: land ? 'dor' : 'meme_pavor', blink: false }, land ? M.lyingUp(clamp((T - 33.8) / 0.7)) : M.fall(T));
  if (land) set.fx.dustCloud(V3(3.5, 0.4, 6.5), clamp((T - 33.55) * 2), 3, 12, 1, 3); fabScene(T); },
  { ono: [{ t: 33.55, d: 0.4, txt: 'PÁ!', y: 0.3 }], mov: 'câmera baixa com tremor', desc: 'Léo cai no chão da fábrica' });
// 26. (34,60–35,95) "Milhares de baratas numa esteira,": esteira lotada de baratas, câmera rasante acompanhando
S(34.6, 35.95, 'fab', 'fab', cam([[[-12, 4.4, 3.4], [-4, 3.3, 0], 50, -0.14], [[-2, 4.2, 3.0], [6, 3.4, 0], 50, -0.06]], { ease: u => u }), (lt, u, d, set, T) => {
  fabScene(T); P(L.leo, { x: 0, y: -999, z: 0 }, {}); }, { sfx: 'whoosh', mov: 'travelling rasante lateral', desc: 'Milhares de baratas na esteira' });
// 27. (35,95–37,40) "virando a nossa comida": as baratas entram no moedor e sai a pasta nas latas; Léo horrorizado em primeiro plano
S(35.95, 37.4, 'fab', 'fab', cam([[[1.6, 5.4, 9.5], [8.4, 5.0, 0.5], 48, 0.06], [[3.0, 5.0, 8.0], [9.5, 4.6, 1.5], 46, 0.14]]), (lt, u, d, set, T) => {
  fabScene(T); P(L.leo, { x: 3.4, z: 5.8, ry: ry(0.6, -1), expr: 'horrorizado', blink: false }, M.idle(T), { lean: -0.15, aL: [-1.0, 0.4], aR: [-1.0, 0.4] });
  for (let k = 0; k < 18; k++) set.fx.puff(5.2 + 0.0 * k, 4.6 - ((T * 2 + k * 0.06) % 1) * 1.6, 0.0); },
  { mov: 'push-in por cima do ombro', desc: 'As baratas viram a ração' });
// 28. (37,40–38,30) "Eu ia gritar,": close curto, mãos na boca
S(37.4, 38.3, 'fab', 'fab', cam([[[3.9, 5.2, 9.0], [3.4, 5.0, 5.8], 42, 0.1], [[3.8, 5.1, 8.4], [3.4, 5.0, 5.8], 38, 0.16]]), (lt, u, d, set, T) => {
  fabScene(T); P(L.leo, { x: 3.4, z: 5.8, ry: ry(0.1, 1), expr: 'meme_grito', blink: false }, M.mouth(T)); }, { close: true, mov: 'push-in rápido', desc: 'Léo tapa a boca' });
// 29. (38,30–39,60) "mas as sirenes tocaram.": sirene vermelha girando no andar de baixo; multidão assusta
S(38.3, 39.6, 'sub', 'alarme', cam([[[-17, 7, 66], [-4.8, 8, 71.2], 40, 0.2], [[-6, 4.5, 52], [-2, 8, 71.2], 56, -0.1]]), (lt, u, d, set, T) => {
  crowdSub(T, 'panico', { semRicos: true }); P(L.pobres[3], { x: -3.5, z: 62, ry: Math.PI, expr: 'meme_pavor', blink: false }, M.run(T)); },
  { sfx: 'whoosh', ono: [{ t: 38.35, d: 0.5, txt: 'UÓÓÓ!', y: 0.26, cor: '#E8332A' }], mov: 'whip pan + pull-out', desc: 'As sirenes tocam' });
// 30. (39,60–40,95) "Os filtros de ar quebraram.": cano do teto estoura soltando fumaça; pessoas tossindo
S(39.6, 40.95, 'sub', 'alarme', cam([[[-6, 3.5, -2], [-15, 10.5, -14], 56, 0.1], [[-7.5, 3.0, -4.5], [-15, 9.5, -14], 58, 0.22]], { shake: 0.9 }), (lt, u, d, set, T) => {
  crowdSub(T, 'tosse', { semRicos: true }); const k = clamp((T - 39.7) / 0.6);
  for (let i = 0; i < 6; i++) { const a = hash(i) * 6.28, r = hash(i * 3) * 3.5 * k * (1 + hash(i * 7)); set.fx.mist(-15 + Math.cos(a) * r * 0.6, 11.4 - hash(i * 2) * 6 * k, -14 + Math.sin(a) * r + noise1(T, i) * 0.5); }
  P(L.pobres[2], { x: -11.5, z: -9.5, ry: ry(-0.5, -1), expr: 'dor', blink: false }, M.cough(T)); }, { ono: [{ t: 39.65, d: 0.4, txt: 'PSSSHH!', y: 0.28, cor: '#d8dde6' }], mov: 'tilt para cima com rolagem', desc: 'O filtro estoura' });
// 31. (40,95–42,25) "As portas do andar de baixo se trancaram,": o portão da escada bate; pobres sobem correndo e ficam presos
S(40.95, 42.25, 'sub', 'alarme', cam([[[-2.0, Y2 + 4.5, 33], [-6, Y2 + 0.5, 24], 54, -0.08], [[-1.4, Y2 + 3.4, 31.5], [-6.2, Y2 - 2, 22], 56, -0.2]], { shake: 0.7 }), (lt, u, d, set, T) => {
  crowdSub(T, 'panico', { semRicos: true }); const k = clamp((T - 41.1) / 0.6);
  P(L.pobres[4], { x: -6.2, y: lerp(10.5, 12.6, k), z: lerp(22.5, 25.5, k), ry: 0, expr: 'desesperado', blink: false }, M.run(T), { aL: [-2.4, 0.3], aR: [-2.2, 0.2] });
  P(L.pobres[5], { x: -6.2, y: lerp(7.5, 10.4, k), z: lerp(18.5, 22, k), ry: 0, expr: 'meme_pavor', blink: false }, M.run(T + 0.3)); },
  { ono: [{ t: 41.05, d: 0.4, txt: 'CLANG!', y: 0.3 }], mov: 'plongée com rolagem', desc: 'O portão tranca o andar de baixo' });
// 32. (42,25–43,65) "e o capitão anunciou:": o capitão pega o microfone no console, sorrindo (luz vermelha)
S(42.25, 43.65, 'cab', 'cabalarme', cam([[[-3.0, 4.0, 1.5], [1.2, 5.4, 6.6], 52, 0.1], [[-2.4, 4.4, 2.6], [1.2, 5.6, 6.6], 48, 0.04]]), (lt, u, d, set, T) => {
  P(L.cap, { x: 1.2, z: 5.6, ry: ry(-0.4, -1), expr: 'meme_malvado', blink: false }, M.mic(T)); }, { mov: 'push-in', desc: 'O capitão pega o microfone' });
// 33. (43,65–44,95) "O ar que sobrou é dos ricos.": capitão fala ao microfone, plano médio em contra-plongée
S(43.65, 44.95, 'cab', 'cabalarme', cam([[[0.2, 3.0, 1.2], [1.2, 5.8, 5.6], 46, -0.12], [[0.6, 3.4, 2.2], [1.2, 5.9, 5.6], 44, -0.05]]), (lt, u, d, set, T) => {
  P(L.cap, { x: 1.2, z: 5.6, ry: ry(-0.5, -1), expr: 'sarcastico', viseme: talk(T, 43.68, 44.9), blink: false }, M.mic(T)); }, { mov: 'push-in em contra-plongée', desc: 'O ar que sobrou é dos ricos' });
// 34. (44,95–46,85) "As pessoas caíam nos corredores.": travelling no corredor de baixo, gente caída, fumaça, luz vermelha
S(44.95, 46.85, 'sub', 'alarme', cam([[[6.8, 4.4, -30], [6.2, 1.5, -12], 56, 0.1], [[6.4, 3.6, -16], [6.0, 1.2, 4], 54, 0.16]], { ease: u => u }), (lt, u, d, set, T) => {
  crowdSub(T, 'caidos', { semRicos: true }); P(L.pobres[1], { x: 5.0, z: lerp(-14, -10, u), ry: Math.PI, expr: 'exausto', blink: false }, M.collapse(clamp(u * 1.4)));
  for (let i = 0; i < 25; i++) set.fx.mist(-12 + hash(i) * 24, 0.5 + hash(i * 3) * 2, -40 + hash(i * 7) * 50); }, { mov: 'travelling frontal', desc: 'Pessoas caem nos corredores' });
// 35. (46,85–48,20) "Eu rastejei pelos dutos até a cabine dele.": duto vermelho, Léo engatinha rápido; câmera atrás dele
S(46.85, 48.2, 'duto', 'dutoalarme', (u, lt) => { const z = lerp(-4, -17, u); return { p: [0.8, 2.2, z + 5.2], l: [0, 0.9, z - 2], f: 62, r: -0.1 + 0.15 * u, shake: 0.6 }; }, (lt, u, d, set, T) => {
  P(L.leo, { x: 0, y: 1.0, z: lerp(-4, -17, u), ry: Math.PI, rx: 1.3, expr: 'determinado', blink: false }, M.crawl(T, 3.2)); }, { sfx: 'whoosh', mov: 'travelling por trás', desc: 'Léo rasteja pelo duto vermelho' });
// 36. (48,20–49,15) a grade da cabine abre e o Léo espia (de dentro da cabine)
S(48.2, 49.15, 'cab', 'cabalarme', cam([[[-6.2, 7.0, -4.5], [-9, 10.2, -11.6], 50, 0.12], [[-6.8, 7.4, -6.2], [-9, 10.2, -11.6], 46, 0.05]]), (lt, u, d, set, T) => {
  P(L.leo, { x: -9, y: 0, z: -9.5, ry: 0.3, expr: 'desconfiado', blink: false }, M.idle(T), { head: [-0.2, 0.3 * Math.sin(T * 3), 0] });
  P(L.cap, { x: 6, z: -6, ry: ry(1, 0.4), expr: 'meme_malvado', blink: false }, M.mic(T)); }, { mov: 'push-in', desc: 'Léo espia da grade da cabine' });
// 37. (49,15–50,30) "No painel,": Léo se esgueira atrás do console, câmera baixa lateral
S(49.15, 50.3, 'cab', 'cabalarme', cam([[[-9, 2.0, 2.5], [-2.5, 2.4, 6.5], 54, -0.1], [[-7, 2.2, 3.4], [0, 3.4, 7.2], 52, -0.04]]), (lt, u, d, set, T) => {
  P(L.leo, { x: lerp(-5.5, -1.8, u), y: 1.0, z: 5.6, ry: Math.PI / 2, rx: 1.3, expr: 'concentrado', blink: false }, M.crawl(T, 1.8)); }, { mov: 'travelling lateral baixo', desc: 'Léo engatinha até o painel' });
// 38. (50,30–51,22) "uma luz verde piscava:": detalhe da luz verde piscando
S(50.3, 51.22, 'cab', 'cabalarme', cam([[[2.4, 5.8, 5.3], [2.9, 5.2, 7.9], 40, 0.1], [[2.6, 5.5, 6.0], [2.9, 5.2, 7.9], 34, 0.18]]), (lt, u, d, set, T) => {
  P(L.leo, { x: 0.6, z: 5.4, ry: Math.PI - 0.3, expr: 'espanto', blink: false }, M.idle(T)); }, { luzAr: t => Math.sin(t * 14) > 0 ? 1.6 : 0.2, mov: 'push-in', desc: 'A luz verde pisca' });
// 39. (51,22–53,30) "ar lá fora, limpo.": o painel AR LÁ FORA / LIMPO, com o Léo de costas em primeiro plano (pausa da revelação)
S(51.22, 53.3, 'cab', 'cabalarme', cam([[[-0.6, 5.6, 2.6], [0, 4.4, 7.7], 50, 0.02], [[-0.3, 5.2, 4.4], [0, 4.3, 7.7], 44, -0.03]]), (lt, u, d, set, T) => {
  P(L.leo, { x: -0.8, z: 4.6, ry: 0.05, expr: 'chocado', blink: false }, M.idle(T), { head: [0.15, 0, 0] }); }, { luzAr: t => Math.sin(t * 14) > 0 ? 1.6 : 0.2, mov: 'push-in lento', desc: 'O painel: ar lá fora, limpo' });
// 40. (53,30–54,85) "O ar nunca esteve contaminado.": Léo vira para a câmera, chocado; órbita
S(53.3, 54.85, 'cab', 'cabalarme', cam([[[2.8, 5.0, 1.4], [-0.3, 5.0, 5.0], 52, 0.15], [[-1.8, 5.2, 1.0], [-0.3, 5.0, 5.0], 50, -0.05]]), (lt, u, d, set, T) => {
  P(L.leo, { x: -0.8, z: 4.6, ry: lerp(0.05, ry(-0.6, -1), easeOut(clamp(u * 2))), expr: 'chocado', blink: false }, M.idle(T)); }, { mov: 'órbita', desc: 'O ar nunca esteve contaminado' });
// 41. (54,85–56,40) "O capitão mentia para continuar mandando.": capitão no balcão de cima, ricos brindando, pobres caídos embaixo; grua
S(54.85, 56.4, 'sub', 'alarme', cam([[[-6, 3.0, -4], [3, Y2 + 4.5, 10], 54, -0.12], [[-2, 7.5, -10], [4, Y2 + 4.5, 12], 56, -0.02]]), (lt, u, d, set, T) => {
  crowdSub(T, 'caidos', { ricosTorcem: true }); banquete(true);
  P(L.cap, { x: 8.0, y: Y2, z: 12, ry: ry(-1, -0.3), expr: 'meme_malvado', blink: false }, M.laugh(T), { aL: [-2.6, 0.3] });
  L.ricos.slice(0, 2).forEach((av, k) => P(av, { x: 7.6 + k * 0.5, y: Y2, z: 15 + k * 3, ry: ry(-1, 0), expr: 'gargalhada', blink: false }, M.toast(T + k))); },
  { wide: true, mov: 'grua subindo', desc: 'O capitão e os ricos riem lá em cima' });
// 42. (56,40–57,65) "Olhei pelo periscópio,": Léo sobe na cadeira e encosta o olho no periscópio
S(56.4, 57.65, 'cab', 'cabalarme', cam([[[-3.6, 4.4, -4.2], [0, 5.4, -1.0], 50, 0.1], [[-2.6, 5.0, -3.4], [0, 5.6, -1.0], 46, 0.04]]), (lt, u, d, set, T) => {
  const k = easeOut(clamp(u * 1.6)); P(L.leo, { x: 0, y: lerp(0, 0.45, k), z: lerp(-3.2, -1.95, k), ry: 0, expr: 'determinado', blink: false }, M.peri(T), { aL: [lerp(-1.5, -1.97, k), 0.02], aR: [lerp(-1.5, -1.97, k), 0.02], lean: 0.08, head: [-0.05, 0, 0] }); },
  { mov: 'push-in', desc: 'Léo olha pelo periscópio' });
// 43. (57,65–59,10) "e lá estava ele.": visão do periscópio: o mar e a ilha ao longe, zoom
S(57.65, 59.1, 'sup', 'dia', cam([[[0, 46, -20], [0, 4, -600], 22, 0.0], [[0, 46, -20], [-8, 4, -600], 10, 0.0]], { shake: 0.15 }), (lt, u, d, set, T) => {
  supScene(T, 'fundo'); P(L.tobias, { x: -8, y: 0.5, z: -612, ry: 0, expr: 'feliz', blink: false }, M.wave(T)); L.tobias.bone.visible = false; L.boneAceno.visible = true; },
  { peri: t => 1, mov: 'zoom de periscópio', desc: 'Pelo periscópio: o mar e a ilha' });
// 44. (59,10–60,30) "Um boné amarelo,": dentro da mira: alguém acena com um boné amarelo na praia
S(59.1, 60.3, 'sup', 'dia', cam([[[-8, 6.0, -585], [-8, 4.6, -612], 16, 0.0], [[-8, 5.8, -592], [-8, 4.8, -612], 14, 0.0]], { shake: 0.2 }), (lt, u, d, set, T) => {
  supScene(T, 'fundo'); P(L.tobias, { x: -8, y: 0.5, z: -612, ry: 0, expr: 'feliz', blink: blink(T) }, M.wave(T)); L.tobias.bone.visible = false; L.boneAceno.visible = true; },
  { peri: t => 1, mov: 'push-in na mira', desc: 'Um boné amarelo acenando' });
// 45. (60,30–61,80) "acenando numa ilha.": a praia da ilha, Tobias acena; atrás dele, outros que saíram (vivos!)
S(60.3, 61.8, 'sup', 'dia', cam([[[-4, 4.0, -596], [-8, 4.6, -612], 52, -0.06], [[-10.5, 3.2, -598], [-8, 4.8, -612], 50, 0.06]]), (lt, u, d, set, T) => {
  supScene(T, 'ilha'); P(L.tobias, { x: -8, y: 0.5, z: -612, ry: 0.15, expr: 'gargalhada', blink: blink(T) }, M.wave(T)); L.tobias.bone.visible = false; L.boneAceno.visible = true;
  P(L.pobres[0], { x: -14, y: 0.5, z: -619, ry: 0.4, expr: 'feliz', blink: false }, M.wave(T + 0.5)); P(L.pobres[2], { x: -2.5, y: 0.5, z: -621, ry: -0.3, expr: 'sorriso', blink: false }, M.cheer(T)); },
  { mov: 'órbita na praia', desc: 'Tobias e os que saíram estão vivos na ilha' });
// 46. (61,80–63,05) "Meu irmão.": Léo se afasta do periscópio com lágrimas e sorriso (plano médio)
S(61.8, 63.05, 'cab', 'cabalarme', cam([[[0.6, 5.6, -6.4], [0, 5.2, -2.4], 48, 0.06], [[0.4, 5.4, -5.6], [0, 5.2, -2.4], 44, 0.0]]), (lt, u, d, set, T) => {
  P(L.leo, { x: 2.5, z: -3.2, ry: ry(4.5, 2.2), expr: 'protagonista_choro', blink: false }, M.idle(T), { aL: [-1.2, 0.3] }); }, { mov: 'push-in lento', desc: 'Meu irmão' });
// 47. (63,05–63,90) "Puxei a alavanca": o capitão entra gritando ao fundo; Léo agarra a alavanca
S(63.05, 63.9, 'cab', 'cabalarme', cam([[[10.5, 6.4, 3.2], [7.6, 5.0, 8.2], 52, 0.18], [[9.6, 6.0, 4.2], [7.6, 4.8, 8.2], 48, 0.1]]), (lt, u, d, set, T) => {
  P(L.leo, { x: 7.9, z: 6.4, ry: 0, expr: 'determinado', blink: false }, M.reach(T), { aR: [-1.8, 0.1], aL: [-1.8, -0.1] });
  P(L.cap, { x: lerp(-2, 1.5, u), z: -3, ry: ry(1, 1), expr: 'furioso', blink: false }, M.run(T)); }, { sfx: 'whoosh', mov: 'push-in', desc: 'Léo agarra a alavanca; o capitão corre' });
// 48. (63,90–65,05) "...de subida com toda a força.": Léo puxa a alavanca com o corpo inteiro (contra-plongée)
S(63.9, 65.05, 'cab', 'cabalarme', cam([[[6.6, 1.8, 2.8], [7.8, 5.4, 7.4], 52, -0.2], [[6.0, 1.6, 3.6], [7.8, 5.6, 7.4], 50, -0.3]], { shake: 0.8 }), (lt, u, d, set, T) => {
  const k = easeOut(clamp((T - T_ALAV) / 0.5)); P(L.leo, { x: 7.9, z: lerp(6.6, 5.9, k), ry: 0, expr: 'meme_grito', blink: false }, M.pull(T, k)); }, { mov: 'contra-plongée com rolagem', desc: 'Léo puxa a alavanca' });
// ================= CLÍMAX =================
// 49. (65,05–66,10) "O submarino furou a superfície,": por baixo, o submarino sobe rápido para a luz
S(65.05, 66.1, 'ext', 'ext', cam([[[-120, -40, 40], [0, 40, 0], 56, 0.12], [[-110, -20, 30], [0, 90, -10], 60, 0.25]], { shake: 0.8 }), (lt, u, d, set, T) => {
  const e = EXT(); e.sub.position.set(0, lt * 70, 0); e.sub.rotation.set(-0.12, 0, 0);
  for (let i = 0; i < 50; i++) set.fx.mist(-20 + hash(i) * 40, (hash(i * 3) * 60 + lt * 70) - 20, -80 + hash(i * 5) * 160); },
  { sfx: 'whoosh', mov: 'contra-plongée com rolagem', desc: 'O submarino sobe para a luz' });
// 50. (66,10–67,25) "e a escotilha abriu.": acima da água: o submarino explode para fora do mar com espuma
S(66.1, 67.25, 'sup', 'pordosol', cam([[[-140, 14, 120], [0, 20, -10], 54, 0.08], [[-120, 18, 96], [0, 34, -6], 56, 0.02]], { shake: 0.9 }), (lt, u, d, set, T) => {
  supScene(T, 'emerge'); }, { wide: true, mov: 'pull-out com tremor', desc: 'O submarino rompe a superfície' });
// 51. (67,25–68,45) FWOOSH: a escotilha do topo abre, ar entra, Léo sai com o boné na mão
S(67.25, 68.45, 'sup', 'pordosol', cam([[[10, 40, 4], [0, 34, -6], 54, 0.15], [[14, 44, 10], [0, 37, -6], 60, 0.05]], { shake: 1.0 }), (lt, u, d, set, T) => {
  supScene(T, 'boiando'); const k = easeOut(clamp((T - 67.4) / 0.6)); P(L.leo, { x: 0, y: lerp(29, 35.2, k), z: -4.5, ry: 0.3, expr: 'protagonista_gargalhada', blink: false }, M.breathe(T)); L.boneMao.visible = true;
  for (let i = 0; i < 12; i++) { const a = hash(i) * 6.28, r = hash(i * 2) * 6 * k; set.fx.mist(Math.cos(a) * r, 34.5 + hash(i * 3) * 10 * k, -4.5 + Math.sin(a) * r); } },
  { ono: [{ t: 67.3, d: 0.85, txt: 'FWOOOSH!', y: 0.3, cor: '#7fd8ff' }], flash: t => clamp(1 - (t - 67.3) / 0.35) * 0.6, mov: 'crane subindo', desc: 'A escotilha abre: FWOOSH' });
// ================= FINAL =================
// 52. (68,45–71,25) "Pela primeira vez, todo mundo respirou o mesmo ar.": o convés lotado, ricos e pobres juntos, pôr do sol; grua aberta
S(68.45, 71.25, 'sup', 'pordosol', cam([[[-40, 30, 60], [0, 14, 0], 52, 0.05], [[-90, 70, 110], [0, 12, -20], 54, -0.02]], { ease: u => u }), (lt, u, d, set, T) => {
  supScene(T, 'boiando'); deckCrowd(T); P(L.leo, { x: 0, y: 35.2, z: -4.5, ry: 0.4, expr: 'protagonista_gargalhada', blink: blink(T) }, M.breathe(T)); },
  { wide: true, mov: 'grua subindo + pull-out', desc: 'Todos respiram o mesmo ar' });
// 53. (71,25–73,05) "Eu disse que voltava.": Tobias chega no convés (de barco) e abraça o Léo; Tobias fala
S(71.25, 73.05, 'sup', 'pordosol', cam([[[8.5, 16.1, 41], [1.5, 14.8, 26], 48, 0.06], [[6.0, 15.6, 36], [1.5, 15.1, 26], 46, -0.02]]), (lt, u, d, set, T) => {
  supScene(T, 'boiando'); deckCrowd(T, true); const k = easeOut(clamp(u * 1.8));
  P(L.leo, { x: 0.2, y: 11.0, z: 26.6, ry: ry(0.4, -1), expr: 'protagonista_gargalhada', blink: false }, M.hug(T)); L.boneMao.visible = false;
  P(L.tobias, { x: lerp(3.4, 1.4, k), y: 11.0, z: lerp(23.4, 25.0, k), ry: ry(-0.4, 1), expr: 'feliz', viseme: talk(T, 71.76, 72.7), blink: false }, M.hug(T)); },
  { mov: 'push-in', desc: 'Tobias volta e abraça o Léo' });
// 54. (73,05–74,45) "E a ração de barata?": Léo segura a tigela de ração e olha para ela, desconfiado
S(73.05, 74.45, 'sup', 'pordosol', cam([[[-5, 14.4, 33.8], [0, 15.1, 26.8], 46, -0.08], [[-4, 14.6, 32.0], [0, 15.0, 26.8], 42, 0.0]]), (lt, u, d, set, T) => {
  supScene(T, 'boiando'); deckCrowd(T, true); P(L.leo, { x: 0, y: 11.0, z: 26.8, ry: ry(-0.5, 1), expr: 'meme_desconfiado', blink: false }, M.take(1), { head: [0.3, 0, 0] }); L.tigela.visible = true;
  P(L.tobias, { x: 2.8, y: 11.0, z: 25.0, ry: ry(-1, 0.5), expr: 'sorriso_malandro', blink: blink(T) }, M.idle(T)); }, { mov: 'push-in', desc: 'E a ração?' });
// 55. (74,45–75,70) "Virou comida de peixe.": Léo arremessa a ração no mar; peixes pulam
S(74.45, 75.7, 'sup', 'pordosol', cam([[[-10, 16.6, 45], [6, 6, 41], 50, 0.06], [[-14, 20.6, 53], [8, 4, 45], 54, 0.1]]), (lt, u, d, set, T) => {
  supScene(T, 'boiando'); deckCrowd(T, true); const k = clamp(u * 2.2);
  P(L.leo, { x: 0, y: 11.0, z: 27.2, ry: ry(1, 0.8), expr: 'protagonista_gargalhada', blink: false }, M.throw(k));
  P(L.tobias, { x: 2.6, y: 11.0, z: 25.4, ry: ry(1, 0.8), expr: 'gargalhada', blink: false }, M.cheer(T));
  for (let i = 0; i < 40; i++) { const f = clamp(u * 2.2 - 0.4); set.fx.puff(lerp(2, 9 + hash(i) * 3, f), lerp(13, 0.2, f * f) + hash(i * 3) * 0.3, lerp(28, 43 + hash(i * 2) * 4, f)); }
  const s = SUP(); s.fish.swarm(T, V3(10, -0.5, 45), 4, 30, 3); for (let i = 0; i < 6; i++) { const ph = (T * 1.6 + i * 0.37) % 1; s.fish.place(30 + i, 8 + i * 0.8, -0.5 + 3 * Math.sin(Math.PI * ph), 43 + (i % 3) * 1.5, i, 1.2, T); } s.fish.commit(); },
  { mov: 'pull-out', desc: 'A ração vira comida de peixe' });
// ---------------- enquadramentos corrigidos (órbita em torno de um ponto) ----------------
// oc(c, az0, az1, d0, d1, h0, h1, f, r0, r1): câmera em c + (sin az·d, h, cos az·d), olhando c
function oc(c, az0, az1, d0, d1, h0, h1, f = 50, r0 = 0, r1, o = {}) { return (u) => { const e = (o.ease || SM)(u); const az = lerp(az0, az1, e), d = lerp(d0, d1, e), h = lerp(h0, h1, e);
  const cc = typeof c === 'function' ? c(u) : c; return { p: [cc[0] + Math.sin(az) * d, cc[1] + h, cc[2] + Math.cos(az) * d], l: cc, f: o.f1 ? lerp(f, o.f1, e) : f, r: lerp(r0, r1 ?? r0, e), shake: o.shake ?? 0.3 }; }; }
const PI = Math.PI, H2 = PI / 2;
const FIX = {
  1: oc([-22.6, 5.6, 0.6], H2 + 0.45, H2 + 0.1, 10.5, 9.0, 0.2, 0.0, 58, 0.12, 0.05),
  2: oc([-23.5, 8.5, 1.0], H2 + 0.9, H2 + 0.6, 8, 7, -6.5, -7, 60, -0.18, -0.28),
  3: oc([0.8, 4.8, 68.4], PI + 0.35, PI + 0.15, 11, 8.5, 0.6, 0.3, 50, 0.06, 0),
  4: cam([[[1.5, 3.0, 45], [0.5, 10.6, 71], 48, -0.1], [[0.8, 3.4, 49], [0, 10.8, 71], 46, -0.02]]),
  5: oc((u) => [lerp(44, 50, u), 8.5, 76 + u * 11.5], -0.9, -0.5, 16, 13, 1.5, 1.0, 50, 0.12, 0.18, { ease: u => u }),
  6: cam([[[58, 11, 100], [75, 7, 180], 54, 0.05], [[60, 11, 104], [80, 5, 200], 50, 0.0]]),
  7: oc([23.4, 5.0, 15], -H2 - 0.5, -H2 - 0.2, 9, 8, 0.6, 0.4, 50, 0.08, 0.03),
  8: oc([0, 4.6, -2.1], PI + 0.75, PI + 0.5, 8, 6.5, -1.2, -0.8, 50, -0.14, -0.06),
  9: oc([-1.0, 4.4, -2.1], -H2 - 0.7, -H2 - 0.4, 12, 10.5, 1.5, 1.2, 50, 0.1, 0.16),
  11: oc([0.2, 0, -4.5], 0.3, 0.9, 1.5, 1.2, 24, 20, 52, 0.2, 0.4),
  12: oc([-8.5, 5.5, 6.0], -0.75, -0.5, 15, 13, -1.5, -1.2, 54, -0.08, -0.14),
  13: cam([[[12.5, Y2 + 8.5, 34], [17, Y2 + 3.5, 22], 50, -0.08], [[12.5, Y2 + 7.5, 16], [17, Y2 + 3.5, 4], 50, 0.04]], { ease: u => u }),
  15: oc([0.2, 4.0, -21.5], 0.45, 0.25, 7.5, 6.0, 1.8, 1.4, 50, 0.1, 0.04),
  16: oc([0.2, 5.4, -19.6], 0.25, 0.05, 4.6, 5.2, 0.1, 0.1, 50, -0.06, 0.08),
  17: oc([11.0, 4.2, 12.8], H2 + 0.5, H2 + 0.2, 9.5, 8.5, 1.6, 1.2, 48, 0.06, -0.04),
  18: oc([0.2, 3.8, 65], -H2 - 0.2, -H2 + 0.1, 10, 8.5, 0.6, 0.4, 46, 0.1, 0.04),
  19: oc([0.2, 3.6, 65], -H2 + 0.35, -H2 + 0.15, 7.0, 6.0, 0.8, 0.6, 46, -0.12, -0.05),
  20: oc([1.0, 5.4, 66.5], PI + 1.1, PI + 0.9, 7.5, 6.5, 0.4, 0.3, 46, 0.06, 0),
  21: oc([-0.4, 5.0, 66], PI, PI, 11, 9, 0.6, 0.6, 48, 0, 0),
  22: oc([-11.5, 8.0, -17], -0.7, -0.45, 10, 9, -3.0, -2.5, 54, 0.1, 0.2),
  23: (u) => { const z = lerp(8, 2.4, u); return { p: [0.5, 1.9, z - 11.5], l: [0, 1.2, z - 4.5], f: 56, r: 0.08, shake: 0.35 }; },
  35: (u) => { const z = lerp(-4, -17, u); return { p: [0.7, 2.5, z + 4.0], l: [0, 1.0, z - 4], f: 60, r: -0.1 + 0.15 * u, shake: 0.6 }; },
  24: oc([3.5, 10.0, 6.5], 0.9, 1.1, 9, 8, -6.5, -6.0, 60, 0.0, 0.5, { shake: 1.0 }),
  25: cam([[[6.5, 2.4, 12.5], [3.5, 1.2, 6.5], 54, -0.18], [[6.0, 2.0, 11.5], [3.5, 1.0, 6.5], 52, -0.08]], { shake: 0.8 }),
  27: cam([[[2.2, 8.0, 9.8], [8, 4.5, 0.5], 50, 0.06], [[2.6, 7.4, 9.4], [8.5, 4.2, 0.5], 48, 0.14]]),
  26: cam([[[-12, 7.2, 4.2], [-5, 3.3, 0], 50, -0.14], [[-1, 7.0, 4.0], [6, 3.4, 0], 50, -0.06]], { ease: u => u }),
  29: cam([[[-14, 7, 62], [-4.8, 8, 71.2], 44, 0.2], [[-6, 4.5, 50], [-2, 7, 71.2], 56, -0.1]]),
  30: oc([-13, 7.5, -12], -0.9, -0.6, 12, 10, -3.5, -4.0, 56, 0.1, 0.22, { shake: 0.9 }),
  31: cam([[[-3.0, Y2 + 7, 34], [-6.2, 9, 19], 52, -0.08], [[-3.5, Y2 + 6, 32.5], [-6.2, 8.5, 19], 50, -0.2]], { shake: 0.7 }),
  32: oc([1.2, 5.0, 5.6], PI + 0.7, PI + 0.4, 8, 6.5, 0.6, 0.3, 50, 0.1, 0.04),
  33: oc([1.2, 5.4, 5.6], PI + 0.3, PI + 0.5, 6.0, 5.2, -1.2, -0.9, 48, -0.12, -0.05),
  34: oc([5.5, 2.5, -12], -0.35, -0.1, 13, 11, 4.5, 3.5, 54, 0.1, 0.16),
  36: oc([-9, 5.0, -9.5], 0.6, 0.35, 11, 9.5, 1.2, 0.8, 50, 0.12, 0.05),
  37: oc([-1.5, 1.4, 5.6], PI - 0.5, PI - 0.25, 8, 7, 1.2, 1.6, 54, -0.1, -0.04),
  38: oc([2.9, 5.2, 7.9], PI + 0.3, PI + 0.15, 4.5, 3.6, 0.6, 0.5, 42, 0.1, 0.18),
  39: cam([[[-3.8, 6.4, 1.4], [0, 4.4, 7.6], 48, 0.02], [[-3.0, 6.0, 2.4], [0, 4.4, 7.6], 44, -0.03]]),
  40: cam([[[-4.8, 5.8, 0.8], [-0.8, 5.0, 4.6], 50, 0.15], [[-3.0, 5.6, 0.2], [-0.8, 5.0, 4.6], 48, -0.05]]),
  42: oc([0, 5.0, -2.3], -H2 - 0.6, -H2 - 0.3, 8.5, 7.0, 0.8, 0.5, 50, 0.1, 0.04),
  46: cam([[[7.6, 5.8, -0.6], [2.5, 5.2, -3.2], 46, 0.06], [[6.8, 5.6, -1.0], [2.5, 5.2, -3.2], 42, 0]]),
  47: oc([7.9, 4.6, 7.0], PI + 0.9, PI + 0.6, 9, 7.5, 2.5, 2.0, 52, 0.18, 0.1),
  48: oc([7.9, 4.2, 6.6], PI + 0.6, PI + 0.4, 7.5, 6.5, -2.4, -2.6, 52, -0.2, -0.3, { shake: 0.8 }),
  49: cam([[[-170, -5, 60], [0, 40, 0], 56, 0.12], [[-160, 0, 50], [0, 90, -10], 60, 0.25]], { shake: 0.8 }),
  55: cam([[[-12, 14.5, 22], [0, 14, 27.5], 48, 0.06], [[-15, 16, 20], [4, 11, 33], 52, 0.1]]),
};
for (const [i, f] of Object.entries(FIX)) SHOTS[+i].cam = f;
const ZO = {2: 1.0, 7: 1.5, 15: 2.2, 17: 1.45, 18: 1.4, 19: 1.8, 20: 2.2, 27: 1.0, 33: 1.25, 39: 2.2, 40: 2.05, 42: 1.45, 46: 1.3, 47: 1.3, 48: 1.2, 54: 1.7};
for (const [i, z] of Object.entries(ZO)) SHOTS[+i].zo = z;
// ---------------- auxiliares dos cenários ----------------
function fabScene(T) { const f = FAB(); const R = f.roach;
  for (let i = 0; i < 900; i++) { const x = -14 + ((hash(i * 1.3) * 26 + T * 0.35 * 5.2) % 26); const z = (hash(i * 2.7) - 0.5) * 2.9; R.add(x, 3.32 + hash(i * 4) * 0.05, z, -Math.PI / 2 + (hash(i * 5) - 0.5) * 1.4, 0.8 + hash(i * 9) * 0.5); }
  for (let i = 0; i < 240; i++) { const a = hash(i * 7.1) * 6.28, r = Math.sqrt(hash(i * 3.3)) * 3.2; R.add(-14 + Math.cos(a) * r, 9.6 + hash(i) * 2.2, Math.sin(a) * r, a + T * (hash(i) - 0.5), 0.9 + hash(i) * 0.4, hash(i * 2) - 0.5); }
  for (let i = 0; i < 160; i++) { const x = -17.5 + hash(i * 3) * 16, z = 13.4 - hash(i * 5) * 0.2; R.add(x + Math.sin(T * 2 + i) * 0.3, 0.6 + hash(i * 11) * 10, z, 0, 0.9, -Math.PI / 2); }
  R.commit(); }
function supScene(T, mode) { const s = SUP();
  if (mode === 'emerge') { const k = clamp((T - 66.1) / 1.15); s.sub.position.set(0, lerp(-55, -30, easeOut(k)) + 2 * Math.sin(T * 3), 0); s.sub.rotation.set(lerp(-0.18, 0.03, k), 0, 0);
    const SP = s.sub.position.y + 41; for (let i = 0; i < 260; i++) { const a = hash(i) * 6.28, r = 26 + hash(i * 2) * 14; const zz = (hash(i * 3) - 0.5) * 200; SETS.sup.fx.mist(Math.cos(a) * r * 0.6, Math.max(0, SP * hash(i * 5) * 1.2), zz); } }
  else if (mode === 'fundo') { s.sub.position.set(0, -200, 0); }
  else if (mode === 'ilha') { s.sub.position.set(0, -200, 0); }
  else { s.sub.position.set(0, -30 + 0.4 * Math.sin(T * 0.8), 0); s.sub.rotation.set(0.01 * Math.sin(T * 0.7), 0, 0.012 * Math.sin(T * 0.9)); }
  s.fish.swarm(T, V3(0, -6, 0), 60, 20, 0.5); }
