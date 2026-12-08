// Elenco de "O ônibus que voou": Léo (protagonista), Seu Bento (mecânico, cabelo repicado grisalho), Nina (filha do Bento,
// figurante + ondulado_flor castanho + jaqueta verde), moradores do bunker (figurantes) e a horda (zumbis com cores variadas).
import { THREE, makeAvatar, pose, M, mix, setExpr, clamp, hash, AV_SRC, lerp } from './core.js';
export const CAST = {};
const PELES = ['#f1c9a5', '#e0a878', '#c68b59', '#a86b45', '#8d5a3b', '#6b4430', '#f5d0b0', '#b97a50'];
const CORES = ['#b23a3a', '#2f6aa8', '#3f8a46', '#c9a227', '#7a3a8e', '#c86a1e', '#2a8f9a', '#8a8a8a', '#5c6bc0', '#6d4c41'];
const CALCAS = ['#263238', '#37474f', '#3e2723', '#1a237e', '#4e342e', '#212121', '#455a64', '#5d4037'];
const CABELOS = ['#1b1b1b', '#3e2723', '#5d4037', '#d9a441', '#8d6e63', '#212121', '#a1662f'];
const HAIRS = ['cabelo_curto', 'cabelo_longo', 'cabelo_cacheado'];
const ZPELE = ['#7d9c74', '#8aa07a', '#6f8e6a', '#93a585', '#7a9488', '#88a06c', '#6c8a78'];
const ZROUPA = ['#a85a5a', '#5a7aa8', '#9a9a5a', '#7a7a7a', '#a87a4a', '#5a8a6a', '#8a5a8a', '#c0b8a8', '#4a5a6a', '#9a6a5a'];
export function hairDestaque(av, estilo, cor) {
  let src = null; AV_SRC.cab.scene.traverse(n => { if (!src && n.name === 'cabelo_' + estilo) src = n; });
  const h = src.clone(true); h.position.set(0, 0, 0); h.rotation.set(0, 0, 0); h.scale.set(1, 1, 1);
  h.traverse(n => { if (!n.isMesh) return; n.material = n.material.clone(); if (cor && n.material.name === 'cab_' + estilo) n.material.color = new THREE.Color(cor);
    n.material.roughness = 0.55; n.material.metalness = 0; n.castShadow = true; n.receiveShadow = true; n.frustumCulled = false; n.layers.enable(1); n.layers.enable(2); av.heads.push(n); });
  for (const m of av.meshes) if (/^cabelo/.test(m.name)) m.visible = false;
  av.root.updateMatrixWorld(true); av.root.add(h); av.root.updateMatrixWorld(true); av.bones.cabeca.attach(h);
  h.name = 'cabelo_destaque'; av.hairD = h;
}
function handLocal(av) { av.root.updateMatrixWorld(true);
  av.hand = { e: av.bones.braco_e.worldToLocal(new THREE.Vector3(1.5, 2.05, 0.05)), d: av.bones.braco_d.worldToLocal(new THREE.Vector3(-1.5, 2.05, 0.05)) }; }
export function handW(av, lado = 'd') { av.group.updateMatrixWorld(true); return av.bones[lado === 'd' ? 'braco_d' : 'braco_e'].localToWorld(av.hand[lado].clone()); }
export function headW(av) { av.group.updateMatrixWorld(true); return av.bones.cabeca.localToWorld(new THREE.Vector3(0, 0.7, 0)); }
// poses extras
M.zwalk = (t, f = 1.0) => { const s = Math.sin(t * f * Math.PI * 2); return { lL: -0.4 * s, lR: 0.4 * s, aL: [-1.45 + 0.12 * s, 0.05], aR: [-1.4 - 0.12 * s, -0.05], lean: 0.28, hip: 0.05 + 0.06 * Math.abs(Math.cos(t * f * Math.PI * 2)), head: [0.15, 0.25 * Math.sin(t * 0.7), 0.15 * s] }; };
M.zrun = (t, f = 2.0) => { const s = Math.sin(t * f * Math.PI * 2); return { lL: -0.8 * s - 0.1, lR: 0.8 * s - 0.1, aL: [-1.6 + 0.25 * s, 0.1], aR: [-1.5 - 0.25 * s, -0.1], lean: 0.45, hip: 0.15 + 0.25 * Math.abs(Math.cos(t * f * Math.PI * 2)), head: [0.05, 0, 0.1 * s] }; };
M.zreach = (t) => ({ aL: [-2.6 + 0.2 * Math.sin(t * 5), 0.15], aR: [-2.5 + 0.2 * Math.cos(t * 4.6), -0.1], lean: -0.15, head: [-0.45, 0.1 * Math.sin(t * 2), 0] });
M.skate = (t) => ({ lL: -0.25, lR: 0.35, lLz: 0.12, lRz: 0.1, aL: [-0.2, 1.0 + 0.1 * Math.sin(t * 3)], aR: [0.3, 0.9 + 0.1 * Math.cos(t * 3)], lean: 0.08, hip: -0.25, head: [0, 0.2, 0] });
M.ollie = (t) => ({ lL: -1.0, lR: -0.7, aL: [-0.6, 1.2], aR: [-0.4, 1.1], lean: 0.2, hip: -0.5, head: [-0.1, 0.1, 0] });
M.solda = (t) => ({ aL: [-1.3, -0.3], aR: [-1.35, -0.2], lean: 0.25, head: [0.3, 0, 0], lL: -0.2, lR: 0.15 });
M.martela = (t) => ({ aR: [-1.6 - 0.9 * Math.abs(Math.sin(t * 9)), 0.0], aL: [-1.0, -0.3], lean: 0.2, head: [0.35, 0, 0] });
M.dirige = (t) => ({ lL: -1.57, lR: -1.57, aL: [-1.25 + 0.06 * Math.sin(t * 6), -0.25], aR: [-1.25 - 0.06 * Math.sin(t * 6), -0.25], lean: 0.08 });
M.grita = (t) => ({ aR: [-2.2, 0.4], aL: [-0.4, 0.3], lean: -0.1, head: [-0.2, 0, 0] });
M.cruza = (t) => ({ aL: [-1.25, -1.0], aR: [-1.25, -1.0], lean: -0.03, head: [0.05, 0, 0] });
M.radio = (t) => ({ aL: [-1.9, -0.55], aR: [0.1, 0.1], head: [0.25, 0.3, 0], lean: 0.05 });
M.abraca = (t) => ({ aL: [-1.45, -0.75], aR: [-1.45, -0.75], lean: 0.08, head: [0.08, 0.3, 0] });
M.escala = (t) => { const s = Math.sin(t * 4); return { aL: [-2.9 + 0.35 * s, 0.25], aR: [-2.9 - 0.35 * s, -0.25], lL: -0.9 - 0.4 * s, lR: -0.9 + 0.4 * s, lean: 0.1, head: [-0.5, 0, 0] }; };
M.segura = (t) => ({ aL: [-2.6, 0.5], aR: [-2.6, 0.5], lean: 0.2, hip: -0.2, head: [-0.2, 0, 0], lL: -0.6, lR: -0.6 });
M.joga = (t, k) => ({ aR: [lerp(-0.4, -2.6, k), lerp(0.2, -0.3, k)], aL: [-0.4, 0.2], lean: lerp(-0.1, 0.25, k), head: [0, 0.3, 0] });
M.encolhe = (t) => ({ aL: [-1.9, -0.7], aR: [-1.9, -0.7], head: [0.35, 0, 0], lean: 0.25, hip: -0.5, lL: -1.2, lR: -1.2 });
export function setupCast() {
  CAST.leo = makeAvatar('prot', { name: 'leo' }); handLocal(CAST.leo);
  CAST.bento = makeAvatar('mec', { name: 'bento', scale: 1.06, expr: 'durao' }); hairDestaque(CAST.bento, 'repicado', '#a9a9a6'); handLocal(CAST.bento);
  CAST.nina = makeAvatar('fig', { name: 'nina', scale: 1.0, hair: 'cabelo_longo', expr: 'feliz', colors: { camiseta: '#3d6b45', calca: '#2b2b33', pele: '#e0a878', cabelo: '#4a2c1c', sapato: '#3a2a20' } });
  hairDestaque(CAST.nina, 'ondulado_flor', '#5a3420'); handLocal(CAST.nina);
  CAST.x = [];
  for (let i = 0; i < 10; i++) { const av = makeAvatar('fig', { name: 'morador' + i, hair: HAIRS[i % 3], expr: 'neutro', scale: 0.92 + hash(i * 3.3) * 0.16,
    colors: { camiseta: CORES[i % CORES.length], calca: CALCAS[i % CALCAS.length], pele: PELES[(i * 3) % PELES.length], cabelo: CABELOS[(i * 5) % CABELOS.length], sapato: i % 2 ? '#d0d0d0' : '#303030' } }); handLocal(av); CAST.x.push(av); }
  CAST.z = [];
  for (let i = 0; i < 26; i++) { const av = makeAvatar('zum', { name: 'zumbi' + i, expr: 'meme_olhos_vazios', scale: 0.94 + hash(i * 7.1) * 0.14,
    colors: { pele: ZPELE[i % ZPELE.length], camiseta: ZROUPA[(i * 3) % ZROUPA.length], calca: ZROUPA[(i * 7 + 2) % ZROUPA.length] } }); CAST.z.push(av); }
}
export { pose, M, mix, setExpr };
