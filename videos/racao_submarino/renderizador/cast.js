// Elenco de "A ração do submarino": Léo (protagonista), Tobias (irmão: figurante + cabelo `repicado` castanho + boné amarelo),
// o capitão (antagonista: `capitao` + cabelo `franja_lateral` grisalho) e figurantes em primeiro plano (pobres de roupa
// gasta, ricos de roupa fina). Multidões ao fundo em InstancedMesh (sets.js).
import { THREE, makeAvatar, pose, M, mix, setExpr, clamp, hash, AV_SRC, lerp } from './core.js';
import { itemClone } from './sets.js';
export const CAST = {};
export function hairDestaque(av, estilo, cor) {
  let src = null; AV_SRC.cab.scene.traverse(n => { if (!src && n.name === 'cabelo_' + estilo) src = n; });
  const h = src.clone(true); h.position.set(0, 0, 0); h.rotation.set(0, 0, 0); h.scale.set(1, 1, 1);
  h.traverse(n => { if (!n.isMesh) return; n.material = n.material.clone(); if (cor && n.material.name === 'cab_' + estilo) n.material.color = new THREE.Color(cor);
    n.material.roughness = 0.55; n.material.metalness = 0; n.castShadow = true; n.receiveShadow = true; n.frustumCulled = false; n.layers.enable(1); n.layers.enable(2); av.heads.push(n); });
  for (const m of av.meshes) if (/^cabelo/.test(m.name)) m.visible = false;
  av.root.updateMatrixWorld(true); av.root.add(h); av.root.updateMatrixWorld(true); av.bones.cabeca.attach(h); av.hairD = h;
}
function bone(av) {   // boné amarelo na cabeça (o prop já está nas coordenadas do avatar)
  const b = itemClone('bone_amarelo'); b.position.set(0, 0, 0);
  b.traverse(n => { if (n.isMesh) { n.layers.enable(1); n.layers.enable(2); n.frustumCulled = false; av.heads.push(n); } });
  av.root.updateMatrixWorld(true); av.root.add(b); av.root.updateMatrixWorld(true); av.bones.cabeca.attach(b); av.bone = b; return b;
}
function handLocal(av) { av.root.updateMatrixWorld(true);
  av.hand = { e: av.bones.braco_e.worldToLocal(new THREE.Vector3(1.5, 2.05, 0.05)), d: av.bones.braco_d.worldToLocal(new THREE.Vector3(-1.5, 2.05, 0.05)) }; }
export function handW(av, lado = 'd') { av.group.updateMatrixWorld(true); return av.bones[lado === 'd' ? 'braco_d' : 'braco_e'].localToWorld(av.hand[lado].clone()); }
export function headW(av) { av.group.updateMatrixWorld(true); return av.bones.cabeca.localToWorld(new THREE.Vector3(0, 0.7, 0)); }
// objeto preso à mão (osso do braço), posição local na palma
export function centered(obj) { obj.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(obj); const c = bb.getCenter(new THREE.Vector3()); const g = new THREE.Group(); obj.position.sub(c); g.add(obj); g.userData.size = bb.getSize(new THREE.Vector3()); return g; }
function inHand(av, obj, lado = 'd', off = [0, -0.1, 0.3]) { av.root.updateMatrixWorld(true); const bn = av.bones[lado === 'd' ? 'braco_d' : 'braco_e'];
  obj.position.copy(av.hand[lado]).add(new THREE.Vector3(...off)); bn.add(obj); obj.traverse(n => { if (n.isMesh) { n.layers.enable(1); n.frustumCulled = false; } }); return obj; }
// poses extras (convenções do core: perna x<0 = para frente; braço x<0 = para frente/cima; tronco x>0 = inclina para frente)
M.hang = (t) => ({ aL: [-3.0, 0.12], aR: [-3.0, 0.12], lL: 0.25 * Math.sin(t * 3), lR: -0.25 * Math.sin(t * 3 + 0.6), lean: 0.05, head: [-0.45, 0, 0] });
M.lyingUp = (k) => ({ lean: lerp(-1.35, -0.1, k), lL: lerp(-1.5, -0.2, k), lR: lerp(-1.4, -0.1, k), hip: lerp(-1.9, 0, k), aR: [lerp(-2.2, -1.4, k), 0], aL: [lerp(-0.2, 0, k), 0.4] });
M.crawl = (t, f = 2.2) => { const s = Math.sin(t * f * Math.PI * 2); return { lean: 0, lL: 0.35 * s, lR: -0.35 * s, aL: [-1.35 - 0.35 * s, 0.1], aR: [-1.35 + 0.35 * s, 0.1], head: [-1.1, 0, 0] }; };
M.fall = (t) => ({ aL: [-2.7 + 0.5 * Math.sin(t * 13), 0.9], aR: [-2.5 - 0.5 * Math.sin(t * 13), 0.9], lL: -0.8 + 0.4 * Math.sin(t * 11), lR: 0.3, lean: -0.3, head: [-0.4, 0, 0] });
M.mouth = (t) => ({ aL: [-2.15, -0.55], aR: [-2.15, -0.55], lean: -0.12, head: [0.05, 0, 0] });
M.cough = (t) => { const s = Math.abs(Math.sin(t * 9)); return { lean: 0.35 + 0.25 * s, aR: [-1.9, -0.3], aL: [-0.4, 0.2], head: [0.3 + 0.2 * s, 0, 0], hip: -0.1 * s }; };
M.collapse = (k) => ({ lean: lerp(0.2, 1.2, k), hipX: 0, lL: lerp(-0.2, -1.5, k), lR: lerp(-0.1, -1.4, k), hip: lerp(0, -1.4, k), aL: [lerp(-0.5, -1.4, k), 0.3], aR: [lerp(-1.8, -0.4, k), 0.2], head: [lerp(0.3, 0.6, k), 0, 0] });
M.lying = (t) => ({ lean: 0, aL: [-0.2, 0.5], aR: [-2.8, 0.2], lL: 0.05, lR: -0.1, head: [0, 0.4, 0] });
M.pull = (t, k = 1) => ({ aL: [-1.25 + 0.5 * k, 0.05], aR: [-1.25 + 0.5 * k, -0.05], lean: -0.6 * k + 0.25, lL: -0.8 * k, lR: 0.45 * k, hip: -0.3 * k, head: [0.2 - 0.4 * k, 0, 0] });
M.reach = (t) => ({ aR: [-2.4 + 0.08 * Math.sin(t * 6), 0.05], aL: [-0.5, 0.3], lean: 0.05, head: [-0.3, 0, 0] });
M.give = (k) => ({ aR: [lerp(-0.3, -1.45, k), 0.0], aL: [-0.1, 0.1], lean: 0.12 * k, head: [0.25, 0, 0] });
M.take = (k) => ({ aR: [lerp(-0.2, -1.35, k), -0.05], aL: [lerp(-0.2, -1.3, k), 0.05], lean: 0.05, head: [0.25, 0, 0] });
M.eat = (t) => { const s = Math.max(0, Math.sin(t * 6)); return { aR: [-1.6 - 0.6 * s, -0.25], aL: [-1.0, 0.15], lean: 0.08, head: [0.15 - 0.15 * s, 0, 0] }; };
M.toast = (t) => ({ aR: [-2.6, 0.15 + 0.1 * Math.sin(t * 5)], aL: [-0.2, 0.1], lean: -0.1, head: [-0.25, 0, 0] });
M.disgust = (t) => ({ lean: -0.25, aR: [-1.3, 0.2], aL: [-1.1, 0.4], head: [-0.2, 0.35, 0.1] });
M.push = (t) => ({ aR: [-1.55, 0.05], aL: [-1.55, -0.05], lean: 0.2, head: [0, 0, 0] });
M.breathe = (t) => { const s = Math.sin(t * 2.2); return { aL: [-2.5 + 0.2 * s, 0.6], aR: [-2.5 - 0.2 * s, 0.6], lean: -0.25, head: [-0.45, 0, 0], hip: 0.05 * s }; };
M.mic = (t) => ({ aR: [-1.7, -0.35], aL: [-0.3, 0.2], lean: 0.1, head: [0.05, 0, 0] });
M.wave = (t) => ({ aR: [-2.8, 0.3 + 0.35 * Math.sin(t * 9)], aL: [0.1, 0.1] });
M.hug = (t) => ({ aL: [-1.45, -0.8], aR: [-1.45, -0.8], lean: 0.08, head: [0.08, 0.35, 0] });
M.throw = (k) => ({ aR: [lerp(0.6, -2.4, k), lerp(0.2, -0.1, k)], aL: [-0.6, 0.3], lean: lerp(-0.2, 0.35, k), lL: -0.6, lR: 0.4, head: [0, 0, 0] });
M.peri = (t) => ({ aL: [-1.5, 0.25], aR: [-1.5, -0.25], lean: 0.25, head: [0.05, 0, 0] });
M.laughPoint = (t) => { const s = Math.sin(t * 16); return { lean: -0.15 + 0.05 * s, aR: [-1.55, 0.05], aL: [-0.4, 0.6], head: [-0.3 + 0.08 * s, 0, 0] }; };
const POBRES = [['#7a7a72', '#4a4a46', '#c68b59', 'cabelo_curto', '#2a1d15'], ['#6e6458', '#3a3a3e', '#f1c9a5', 'cabelo_longo', '#5a3a22'], ['#5f6a72', '#4a4038', '#8d5a3b', 'cabelo_cacheado', '#1b1b1b'],
  ['#8a7a60', '#3e3e44', '#e0a878', 'cabelo_curto', '#6a4a2a'], ['#5a6058', '#46423c', '#a86b45', 'cabelo_longo', '#1e1410'], ['#7a6a6a', '#383c42', '#f5d0b0', 'cabelo_cacheado', '#8a5a2a']];
const RICOS = [['#8a1e2e', '#1c1c2a', '#f1c9a5', 'cabelo_curto', '#2a1d15'], ['#e8d9a8', '#f0e8d8', '#e0a878', 'cabelo_longo', '#d9a441'], ['#1e3e88', '#e8e2d0', '#c68b59', 'cabelo_cacheado', '#1b1b1b'], ['#6a2a7a', '#222228', '#f5d0b0', 'cabelo_longo', '#5a2a18']];
export function setupCast() {
  CAST.leo = makeAvatar('prot', { name: 'leo' }); handLocal(CAST.leo);
  CAST.tobias = makeAvatar('fig', { name: 'tobias', hair: 'cabelo_curto', expr: 'confiante', scale: 1.12, colors: { camiseta: '#5f7a5a', calca: '#3e4a5a', pele: '#c68b59', cabelo: '#4a2c18', sapato: '#2a2420' } });
  for (const m of CAST.tobias.meshes) if (/^cabelo/.test(m.name)) m.visible = false; bone(CAST.tobias); handLocal(CAST.tobias);   // cabelo raspado: só o boné
  CAST.cap = makeAvatar('cap', { name: 'capitao', expr: 'meme_malvado', scale: 1.08 }); hairDestaque(CAST.cap, 'franja_lateral', '#9a9a9e'); handLocal(CAST.cap);
  
  CAST.pobres = POBRES.map(([cam, cal, pele, hair, cab], i) => { const av = makeAvatar('fig', { name: 'pobre' + i, hair, expr: 'triste', scale: 1.25 + 0.08 * (i % 3), colors: { camiseta: cam, calca: cal, pele, cabelo: cab, sapato: '#2a2620' } }); handLocal(av); return av; });
  CAST.ricos = RICOS.map(([cam, cal, pele, hair, cab], i) => { const av = makeAvatar('fig', { name: 'rico' + i, hair, expr: 'gargalhada', scale: 1.25 + 0.06 * (i % 2), colors: { camiseta: cam, calca: cal, pele, cabelo: cab, sapato: '#141414' } }); handLocal(av); return av; });
  CAST.extras = [['cabelo_curto'], ['cabelo_longo'], ['cabelo_cacheado'], ['cabelo_curto'], ['cabelo_longo']].map(([hair], i) => { const av = makeAvatar('fig', { name: 'extra' + i, hair, expr: 'neutro', scale: 1.22 + 0.06 * (i % 3), colors: { camiseta: '#777', calca: '#444', pele: '#c68b59', cabelo: '#2a1d15', sapato: '#2a2620' } }); handLocal(av); return av; });
  // props de mão
  const cb = () => { const g = centered(itemClone('bone_amarelo')); g.rotation.set(-0.5, 0, 0); return g; };
  CAST.boneMao = inHand(CAST.leo, cb(), 'd', [0.0, -0.15, 1.05]); CAST.boneMao.visible = false;
  CAST.boneMaoTob = inHand(CAST.tobias, cb(), 'd', [0.0, -0.15, 1.05]); CAST.boneMaoTob.visible = false;
  CAST.boneAceno = inHand(CAST.tobias, cb(), 'd', [0.0, 0.2, 1.0]); CAST.boneAceno.visible = false;
  CAST.tigela = inHand(CAST.leo, centered(itemClone('racao_tigela')), 'e', [0, -0.2, 0.55]); CAST.tigela.visible = false;
  CAST.tigelaTob = inHand(CAST.tobias, centered(itemClone('racao_tigela')), 'e', [0, -0.2, 0.55]); CAST.tigelaTob.visible = false;
}
export { pose, M, mix, setExpr };
