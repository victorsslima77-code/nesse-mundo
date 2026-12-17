// Núcleo do renderizador "Neste Mundo" — Cheguei mil anos cedo demais (base: O seletor travado)
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { HDRLoader } from 'three/addons/loaders/HDRLoader.js';
import * as SU from 'three/addons/utils/SkeletonUtils.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { OBB } from 'three/addons/math/OBB.js';

export { THREE };
const P = new URLSearchParams(location.search);
export const W = parseInt(P.get('w') || '1080'), H = parseInt(P.get('h') || '1920');
export const SC = W / 1080;
const BASE = 'http://app.local/';

// ---------------- renderer ----------------
export const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.AgXToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;
export const out = document.createElement('canvas'); out.width = W; out.height = H;
export const octx = out.getContext('2d');
document.body.appendChild(out);

// ---------------- util ----------------
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
export const easeOut = t => 1 - Math.pow(1 - t, 3);
export const easeIn = t => t * t * t;
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const B2T = (x, y, z) => new THREE.Vector3(x, z, -y);     // Blender -> three
export function hash(n) { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); }
export function noise1(t, seed = 0) { const i = Math.floor(t), f = t - i; const a = hash(i + seed * 57), b = hash(i + 1 + seed * 57); const u = f * f * (3 - 2 * f); return a + (b - a) * u - 0.5; }
export function lerpV(a, b, t) { return new THREE.Vector3(lerp(a.x ?? a[0], b.x ?? b[0], t), lerp(a.y ?? a[1], b.y ?? b[1], t), lerp(a.z ?? a[2], b.z ?? b[2], t)); }
const loader = new GLTFLoader();
const texLoader = new THREE.TextureLoader();
export async function glb(path) { return loader.loadAsync(BASE + path); }
export function tex(path, rep = 1, srgb = true) { const t = texLoader.load(BASE + path); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }

// junta malhas estáticas por material (milhares de peças -> poucas chamadas)
export function mergeStatic(root, opts = {}) {
  root.updateMatrixWorld(true);
  const groups = new Map(); const keep = [];
  root.traverse(o => {
    if (!o.isMesh) return;
    if (opts.keep && opts.keep(o)) { keep.push(o); return; }
    const g = o.geometry.clone().applyMatrix4(o.matrixWorld);
    const k = o.material.uuid;
    if (!groups.has(k)) groups.set(k, { mat: o.material, geos: [] });
    groups.get(k).geos.push(g);
  });
  const grp = new THREE.Group();
  for (const { mat, geos } of groups.values()) {
    const needUV = geos.some(g => g.attributes.uv), needCol = geos.some(g => g.attributes.color);
    for (const g of geos) {
      for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv', 'color'].includes(k)) g.deleteAttribute(k);
      const n = g.attributes.position.count;
      if (needUV && !g.attributes.uv) g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(n * 2), 2));
      if (!needUV && g.attributes.uv) g.deleteAttribute('uv');
      if (needCol && !g.attributes.color) g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 4).fill(1), 4));
      if (needCol && g.attributes.color && g.attributes.color.itemSize === 3) {
        const c3 = g.attributes.color.array, c4 = new Float32Array(n * 4);
        for (let i = 0; i < n; i++) { c4[i * 4] = c3[i * 3]; c4[i * 4 + 1] = c3[i * 3 + 1]; c4[i * 4 + 2] = c3[i * 3 + 2]; c4[i * 4 + 3] = 1; }
        g.setAttribute('color', new THREE.BufferAttribute(c4, 4));
      }
      if (!g.index) g.setIndex([...Array(n).keys()]);
    }
    const m = mergeGeometries(geos, false); if (!m) continue;
    const mesh = new THREE.Mesh(m, mat);
    mesh.castShadow = opts.cast !== false && !(opts.noCast && opts.noCast(mat)); mesh.receiveShadow = true;
    if (mat.map) mat.map.anisotropy = 8;
    if (opts.matFix) opts.matFix(mat);
    grp.add(mesh);
  }
  for (const o of keep) { o.updateMatrixWorld(true); const m = o.matrixWorld.clone(); o.removeFromParent(); o.matrix.copy(m); o.matrix.decompose(o.position, o.quaternion, o.scale); grp.add(o); }
  return grp;
}

// ---------------- céu / ambiente ----------------
let HDR = null; export let ENV = null;
const pmrem = new THREE.PMREMGenerator(renderer);
export async function loadEnv() {
  HDR = await new HDRLoader().loadAsync(BASE + 'lib/blouberg.hdr');
  HDR.mapping = THREE.EquirectangularReflectionMapping;
  ENV = pmrem.fromEquirectangular(HDR).texture;
}
export function skyHDR() { return HDR; }
export function canvasSky(kind) {
  const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d');
  if (kind === 'noite') {
    const g = x.createLinearGradient(0, 0, 0, 1024); g.addColorStop(0, '#0a1430'); g.addColorStop(0.45, '#1c3266'); g.addColorStop(0.52, '#2c4a7e'); g.addColorStop(1, '#0c1222');
    x.fillStyle = g; x.fillRect(0, 0, 2048, 1024);
    for (let i = 0; i < 700; i++) { const yy = hash(i * 3.1) * 480, xx = hash(i * 7.7) * 2048, r = 0.6 + hash(i) * 1.4; x.fillStyle = `rgba(255,255,255,${0.4 + hash(i * 1.3) * 0.6})`; x.beginPath(); x.arc(xx, yy, r, 0, 7); x.fill(); }
    // lua cheia grande
    const mx = 1024 + 120, my = 300; const rg = x.createRadialGradient(mx, my, 10, mx, my, 160); rg.addColorStop(0, 'rgba(255,250,220,0.9)'); rg.addColorStop(0.35, 'rgba(200,220,255,0.25)'); rg.addColorStop(1, 'rgba(120,150,255,0)');
    x.fillStyle = rg; x.fillRect(mx - 200, my - 200, 400, 400);
    x.fillStyle = '#fff6d8'; x.beginPath(); x.arc(mx, my, 46, 0, 7); x.fill();
    x.fillStyle = 'rgba(200,190,160,0.5)'; [[-12, -8, 10], [14, 10, 8], [5, -18, 6], [-6, 16, 7]].forEach(([a, b, r]) => { x.beginPath(); x.arc(mx + a, my + b, r, 0, 7); x.fill(); });
  } else if (kind === 'pordosol') {
    const g = x.createLinearGradient(0, 0, 0, 1024); g.addColorStop(0, '#3a5c9a'); g.addColorStop(0.3, '#7d86b8'); g.addColorStop(0.44, '#f3a46a'); g.addColorStop(0.5, '#ffd08a'); g.addColorStop(0.56, '#e98a5a'); g.addColorStop(1, '#4a3a4a');
    x.fillStyle = g; x.fillRect(0, 0, 2048, 1024);
    const sx = 1024, sy = 470; const rg = x.createRadialGradient(sx, sy, 5, sx, sy, 300); rg.addColorStop(0, 'rgba(255,245,200,1)'); rg.addColorStop(0.15, 'rgba(255,200,120,0.7)'); rg.addColorStop(1, 'rgba(255,150,80,0)');
    x.fillStyle = rg; x.fillRect(0, 0, 2048, 1024);
    x.filter = 'blur(6px)';
    for (let i = 0; i < 40; i++) { const cx = hash(i * 5.3) * 2048, cy = 200 + hash(i * 2.9) * 260; x.fillStyle = `rgba(255,${170 + hash(i) * 60 | 0},${140 + hash(i * 3) * 50 | 0},0.35)`; x.beginPath(); x.ellipse(cx, cy, 80 + hash(i * 9) * 160, 12 + hash(i * 4) * 18, 0, 0, 7); x.fill(); }
  }
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return t;
}

// ---------------- kit de rosto ----------------
let KIT = null; const IMG = new Map();
export async function loadFaceKit(extra = []) {
  KIT = await (await fetch(BASE + 'lib/rosto/expressoes.json')).json();
  const need = new Set(['lib/rosto/marcas_prot.png']);
  const add = v => { if (!v) return; (Array.isArray(v) ? v : [v]).forEach(p => need.add('lib/rosto/' + p)); };
  const usados = (await Promise.all(['shots.js', 'cast.js'].map(f => fetch(BASE + f).then(r => r.text())))).join(' '); for (const k of Object.keys(KIT.presets)) { if (k !== 'neutro' && !usados.includes(`'${k}'`)) continue; const p = KIT.presets[k]; for (const c of Object.values(p)) add(c); }
  for (const v of Object.values(KIT.visemas)) add(v);
  add('camadas/olhos/0020.png'); 
  await Promise.all([...need].map(p => new Promise(res => { const im = new Image(); im.onload = () => { IMG.set(p, im); res(); }; im.onerror = () => res(); im.src = BASE + p; })));
}
function drawFace(ctx, preset, opts) {
  ctx.clearRect(0, 0, 1024, 520);
  if (preset === 'sombra') {   // rosto escondido na sombra do capuz: preto com dois olhos roxos
    ctx.fillStyle = 'rgba(8,5,12,0.97)'; ctx.fillRect(0, 0, 1024, 520);
    for (const x of [400, 624]) { const g = ctx.createRadialGradient(x, 230, 2, x, 230, 46); g.addColorStop(0, 'rgba(235,200,255,1)'); g.addColorStop(0.35, 'rgba(170,80,255,0.9)'); g.addColorStop(1, 'rgba(120,40,200,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, 230, 46, 22, 0, 0, 7); ctx.fill(); }
    return; }
  const p = Object.assign({}, KIT.presets[preset] || KIT.presets['neutro']);
  if (opts.viseme && KIT.visemas[opts.viseme]) p.boca = KIT.visemas[opts.viseme];
  if (opts.blink) { p.olhos = 'camadas/olhos/0020.png'; delete p.cilios; }
  for (const k of KIT.ordem_camadas) {
    if (k === 'marcas') { if (opts.marcas) { const im = IMG.get(opts.marcas); im && ctx.drawImage(im, 0, 0, 1024, 520); } continue; }
    const v = p[k]; if (!v) continue;
    for (const s of (Array.isArray(v) ? v : [v])) { const im = (opts.fogo && s.startsWith('camadas/olhos/') && IMG.get('lib/nilo/olhos/' + s.slice(14))) || IMG.get('lib/rosto/' + s); if (im) ctx.drawImage(im, 0, 0, 1024, 520); }
    if (k === 'olhos' && opts.raiva) { const im = IMG.get('lib/nilo/labaredas.png'); im && ctx.drawImage(im, 0, 0, 1024, 520); }
  }
}

// ---------------- avatares ----------------
const AV_SRC = {};
export async function loadAvatars() {
  AV_SRC.prot = await glb('lib/protagonista.glb');
  AV_SRC.fig = await glb('lib/figurante.glb');
  AV_SRC.cab = await glb('lib/cabelos_destaque.glb');
  for (const [k, f] of [['pai', 'pai'], ['mon', 'monstro_voador'], ['esp', 'espelho_avo']]) AV_SRC[k] = await glb(`lib/${f}.glb`);
}
export function faceTexture(preset) { const c = document.createElement('canvas'); c.width = 1024; c.height = 520; drawFace(c.getContext('2d'), preset, {}); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 4; return t; }
export const AVATARS = [];
export { AV_SRC };
export function makeAvatar(kind, o = {}) {
  const root = SU.clone(AV_SRC[kind].scene);
  const bones = {}; const meshes = []; const heads = [];
  root.traverse(n => {
    if (n.isBone) bones[n.name] = n;
    if (n.isMesh) {
      n.castShadow = true; n.receiveShadow = true; n.frustumCulled = false;
      meshes.push(n);
    }
  });
  const av = { kind: kind === 'pai' ? 'pai' : kind, root, bones, meshes, rest: {}, name: o.name || kind, expr: o.expr || (kind === 'prot' ? 'protagonista_durao' : 'neutro'), scale: o.scale || 1 };
  for (const [k, b] of Object.entries(bones)) av.rest[k] = { q: b.quaternion.clone(), p: b.position.clone() };
  // materiais
  const colors = o.colors || {}; const av_radio = [];
  for (const m of meshes) {
    const nm = (m.material && m.material.name) || '';
    let mat = m.material.clone();
    if (kind === 'fig') {
      const map = { fig_pele: colors.pele, fig_camiseta: colors.camiseta, fig_calca: colors.calca, fig_cabelo: colors.cabelo, fig_sapato: colors.sapato };
      if (map[nm]) mat.color = new THREE.Color(map[nm]);
    }
    if (kind === 'zum') {   // horda: a camisa e a calça têm textura clara neutra; a cor do material tinge
      if (nm === 'zum_pele' && colors.pele) mat.color = new THREE.Color(colors.pele);
      if (/^zum_camisa/.test(nm) && colors.camiseta) mat.color = new THREE.Color(colors.camiseta);
      if (/^zum_calca/.test(nm) && colors.calca) mat.color = new THREE.Color(colors.calca);
      if (nm === 'zum_cabelo' && colors.cabelo) mat.color = new THREE.Color(colors.cabelo);
    }
    if (/radio_luz/.test(nm)) { mat.toneMapped = false; av_radio.push(mat); }
    if (kind === 'cap' && /^cp_(frente|costas|lado|manga|branco)/.test(nm)) mat.color = new THREE.Color(0.8, 0.8, 0.79);
    if (kind === 'cap' && /^cp_ouro/.test(nm)) { mat.color.multiplyScalar(0.75); mat.metalness = 0.3; mat.roughness = 0.55; }
    if (kind === 'dem') { mat.envMapIntensity = 0.8; if (/brasa|olho/.test(nm)) mat.toneMapped = true; mat.userData.e0 = mat.emissiveIntensity; } else if (mat.isMeshStandardMaterial) { mat.roughness = Math.max(mat.roughness, 0.55); mat.metalness = 0; mat.envMapIntensity = 0.7; }
    m.material = mat;
    if (/^(cabelo_curto|cabelo_longo|cabelo_cacheado)/.test(m.name)) m.visible = m.name.startsWith(o.hair || 'cabelo_curto');
    if (/^(cabeca|cabelo|pescoco|rosto|arm_elmo|arm_viseira|chifre)/.test(m.name)) heads.push(m);
  }
  // rosto: canvas com camadas do kit
  const fc = document.createElement('canvas'); fc.width = 1024; fc.height = 520;
  const fctx = fc.getContext('2d'); const ftex = new THREE.CanvasTexture(fc); ftex.colorSpace = THREE.SRGBColorSpace; ftex.anisotropy = 8; ftex.flipY = false;   // UV do glTF
  const rosto = meshes.find(m => m.name.startsWith('rosto'));
  if (rosto) {
    rosto.material = new THREE.MeshStandardMaterial({ map: ftex, transparent: true, roughness: 0.8, metalness: 0, envMapIntensity: 0.3, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false });
    rosto.castShadow = false; rosto.renderOrder = 2;
  }
  av.face = { ctx: fctx, tex: ftex, key: '' }; av.radioLuz = av_radio;
  av.marcas = kind === 'prot' ? 'lib/rosto/marcas_prot.png' : null; av.fogo = kind === 'nilo';
  if (false) {
    const c = AV_SRC.casco.scene.clone(true);
    c.traverse(n => { if (n.isMesh) { n.castShadow = true; n.receiveShadow = true; n.material = n.material.clone(); if (n.material.map) n.material.map.anisotropy = 8; meshes.push(n); } });
    root.updateMatrixWorld(true);
    c.position.set(0, 3.0, -0.47); root.add(c); root.updateMatrixWorld(true);
    bones.tronco.attach(c); av.casco = c;
  }
  // camadas para máscaras: 1 = personagem, 2 = cabeça
  for (const m of meshes) { m.layers.enable(1); }
  for (const m of heads) { m.layers.enable(2); }
  av.heads = heads;
  av.group = new THREE.Group(); av.group.add(root); av.group.scale.setScalar(av.scale);
  setExpr(av, av.expr);
  AVATARS.push(av);
  return av;
}
const kindSemRosto = av => av.kind === 'dem';
export function setExpr(av, name, opts = {}) {
  if (kindSemRosto(av)) return; const key = name + '|' + (opts.viseme || '') + '|' + (opts.blink ? 1 : 0) + (opts.raiva ? 'r' : '');
  if (av.face.key === key) return; av.face.key = key;
  drawFace(av.face.ctx, name, { viseme: opts.viseme, blink: opts.blink, marcas: av.marcas, fogo: av.fogo, raiva: opts.raiva });
  av.face.tex.needsUpdate = true;
}
const _e = new THREE.Euler(), _q = new THREE.Quaternion();
function rot(av, bone, x = 0, y = 0, z = 0) {
  const b = av.bones[bone]; if (!b) return;
  _e.set(x, y, z, 'XYZ'); _q.setFromEuler(_e);
  b.quaternion.copy(av.rest[bone].q).multiply(_q);
}
// pose: legs x<0 = para frente; braços x<0 = para frente/cima; abrir braço: e +z, d -z; tronco x>0 = inclina para frente; cabeça x>0 = olha para baixo
export function pose(av, p) {
  const g = av.group;
  g.visible = p.visible !== false;
  g.position.set(p.x || 0, (p.y || 0), p.z || 0);
  g.rotation.set(p.rx || 0, p.ry || 0, p.rz || 0, p.order || 'YXZ');
  g.scale.setScalar(av.scale * (p.s || 1));
  av.root.rotation.set(0, p.roll || 0, 0);
  rot(av, 'quadril', p.hipX || 0, 0, 0);
  if (p.hip) g.position.y += p.hip * av.scale * (p.s || 1);
  rot(av, 'tronco', p.lean || 0, p.twist || 0, p.side || 0);
  const h = p.head || [0, 0, 0]; rot(av, 'cabeca', h[0], h[1], h[2]);
  av.bones.cabeca.position.copy(av.rest.cabeca.p);
  if (p.neck) av.bones.cabeca.position.y += p.neck;
  if (av.neckExt) { av.neckExt.visible = !!p.neck; if (p.neck) { av.neckExt.scale.set(1, p.neck + 0.3, 1); } }
  const aL = p.aL || [0, 0], aR = p.aR || [0, 0];
  rot(av, 'braco_e', aL[0], aL[2] || 0, -aL[1]); rot(av, 'braco_d', aR[0], aR[2] || 0, aR[1]);   // +z abre o braço (medido)
  rot(av, 'perna_e', p.lL || 0, 0, p.lLz || 0); rot(av, 'perna_d', p.lR || 0, 0, -(p.lRz || 0));
  if (p.expr !== undefined || p.viseme || p.blink !== undefined) setExpr(av, p.expr || av.expr, { viseme: p.viseme, blink: p.blink, raiva: p.raiva });
  if (av.bones.antebraco_e) { rot(av, 'antebraco_e', p.fL || 0, 0, 0); rot(av, 'antebraco_d', p.fR || 0, 0, 0); rot(av, 'canela_e', p.cL || 0, 0, 0); rot(av, 'canela_d', p.cR || 0, 0, 0); }
}

// ---------------- movimentos ----------------
export const M = {
  idle(t, o = {}) { return { lean: 0.02 + 0.015 * Math.sin(t * 2.1), head: [0.03 * Math.sin(t * 1.3), 0.08 * Math.sin(t * 0.7 + 1), 0], aL: [0.05 * Math.sin(t * 2.1), 0.08], aR: [0.05 * Math.sin(t * 2.1 + 1), 0.08], hip: 0.02 * Math.sin(t * 4.2) }; },
  walk(t, f = 1.6, amp = 0.55) { const s = Math.sin(t * f * Math.PI * 2); return { lL: -amp * s, lR: amp * s, aL: [amp * 0.9 * s, 0.1], aR: [-amp * 0.9 * s, 0.1], hip: 0.08 + 0.12 * Math.abs(Math.cos(t * f * Math.PI * 2)), lean: 0.06, head: [0, 0, 0.03 * s] }; },
  run(t, f = 2.6, amp = 1.0) { const s = Math.sin(t * f * Math.PI * 2); return { lL: -amp * s - 0.15, lR: amp * s - 0.15, aL: [amp * 1.3 * s - 0.2, 0.15], aR: [-amp * 1.3 * s - 0.2, 0.15], hip: 0.16 + 0.3 * Math.abs(Math.cos(t * f * Math.PI * 2)), lean: 0.28, head: [-0.15, 0, 0] }; },
  slowRun(t) { const s = Math.sin(t * 1.1 * Math.PI * 2); return { lL: -0.45 * s, lR: 0.45 * s, aL: [0.7 * s - 0.2, 0.35], aR: [-0.7 * s - 0.2, 0.35], hip: 0.06 + 0.1 * Math.abs(Math.cos(t * 1.1 * Math.PI * 2)), lean: 0.12, head: [-0.05, 0, 0.06 * s] }; },
  fly(t) { const f = Math.sin(t * 14); return { aL: [0, 1.25 + 0.45 * f], aR: [0, 1.25 + 0.45 * f], lL: 0.25, lR: 0.25, lean: 0.35, hip: 0, head: [-0.3, 0, 0] }; },
  swim(t, f = 3) { const s = Math.sin(t * f * Math.PI * 2); return { aL: [-3.0 + 0.15 * s, 0.25], aR: [-3.0 - 0.15 * s, 0.25], lL: 0.4 * s, lR: -0.4 * s, head: [-0.5, 0, 0] }; },
  flail(t) { const s = Math.sin(t * 9), c = Math.cos(t * 7.3); return { aL: [-2.6 + 0.6 * s, 0.6 + 0.4 * c], aR: [-2.6 - 0.6 * s, 0.6 - 0.4 * c], lL: 0.5 * c, lR: -0.5 * c, hip: 0.08, head: [-0.4, 0.3 * s, 0] }; },
  cheer(t) { const s = Math.abs(Math.sin(t * 6)); return { aL: [-2.8, 0.35 + 0.2 * s], aR: [-2.8, 0.35 + 0.2 * s], hip: 0.8 * s, lL: -0.2 * s, lR: -0.2 * s, head: [-0.2, 0, 0] }; },
  laugh(t) { const s = Math.sin(t * 16); return { lean: -0.12 + 0.05 * s, aL: [-0.4, 0.5], aR: [-0.3, 0.3], head: [-0.35 + 0.08 * s, 0, 0], hip: 0.03 * s }; },
  point(t) { return { aR: [-1.55, 0.05], aL: [0.1, 0.05], lean: -0.05, head: [0.05, 0, 0] }; },
  sit() { return { lL: -1.57, lR: -1.57, hip: 0, aL: [-0.25, 0.05], aR: [-0.25, 0.05] }; },
};
export function mix(...ps) { const o = {}; for (const p of ps) for (const k in p) o[k] = p[k]; return o; }

// ---------------- água ----------------
export function makeWater(w, d, segX, segZ, color = 0x1f8fa8, opts = {}) {
  const g = new THREE.PlaneGeometry(w, d, segX, segZ); g.rotateX(-Math.PI / 2);
  const nrm = tex('lib/water_normal.jpg', opts.rep || 6, false);
  const mat = new THREE.MeshPhysicalMaterial({ color, roughness: 0.06, metalness: 0.0, normalMap: nrm, normalScale: new THREE.Vector2(0.6, 0.6), transparent: true, opacity: opts.opacity ?? 0.86, envMapIntensity: 1.0, side: THREE.DoubleSide, clearcoat: 0.6, clearcoatRoughness: 0.15 });
  const m = new THREE.Mesh(g, mat); m.receiveShadow = true;
  const base = g.attributes.position.array.slice();
  m.userData.animate = (t, amp = 0.35, fn) => {
    const a = g.attributes.position.array;
    for (let i = 0; i < a.length; i += 3) {
      const x = base[i] + m.position.x, z = base[i + 2] + m.position.z; if (opts.calm && opts.calm(x, z)) { a[i + 1] = 0; continue; }
      a[i + 1] = amp * (Math.sin(x * 0.11 + t * 1.3) * 0.6 + Math.sin(z * 0.17 - t * 1.7) * 0.4 + Math.sin((x + z) * 0.31 + t * 2.3) * 0.2) + (fn ? fn(x, z, t) : 0);
    }
    g.attributes.position.needsUpdate = true; g.computeVertexNormals();
    nrm.offset.set(t * 0.02, t * 0.013);
  };
  return m;
}

// ---------------- colisão ----------------
export const HITS = [];
export function obbOf(mesh, shrink = 0.035) {
  if (!mesh.geometry.boundingBox) mesh.geometry.computeBoundingBox();
  const bb = mesh.geometry.boundingBox; const mw = mesh.matrixWorld; const o = new OBB();
  const pos = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3(); mw.decompose(pos, q, sc);
  o.center.copy(bb.getCenter(new THREE.Vector3())).applyMatrix4(mw);                       // centro girado + transladado (OBB.applyMatrix4 não gira o centro)
  o.halfSize.copy(bb.getSize(new THREE.Vector3()).multiplyScalar(0.5)).multiply(new THREE.Vector3(Math.abs(sc.x), Math.abs(sc.y), Math.abs(sc.z))).subScalar(shrink).max(new THREE.Vector3(0.001, 0.001, 0.001));
  o.rotation.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(q)); return o;
}
export function checkCollisions(t, avs, solids, camera) {
  for (const av of avs) {
    if (!av.group.visible || av.ghost) continue;
    av.group.updateMatrixWorld(true);
    for (const m of av.meshes) {
      if (!m.visible || /^(rosto|cabelo|sel_)/.test(m.name)) continue;
      const a = obbOf(m);
      for (const s of solids) { if (!s.obb || (s.on && !s.on())) continue; if (a.intersectsOBB(s.obb)) HITS.push({ t, quem: av.name + '.' + m.name, com: s.name }); }
    }
  }
  if (camera) for (const s of solids) { if (s.obb && !(s.on && !s.on()) && s.obb.containsPoint(camera.position)) HITS.push({ t, quem: 'camera', com: s.name }); }
}
export function solidBox(name, center, size, rotY = 0) {
  const o = new OBB(center.clone(), size.clone().multiplyScalar(0.5)); if (rotY) o.rotation.setFromMatrix4(new THREE.Matrix4().makeRotationY(rotY));
  return { name, obb: o };
}
