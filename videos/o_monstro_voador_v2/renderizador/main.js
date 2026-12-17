import { THREE, renderer, out, octx, W, H, SC, loadEnv, loadFaceKit, loadAvatars, AVATARS, checkCollisions, HITS, clamp, hash, noise1, obbOf } from './core.js';
import { SETS, buildAll, applyLight, ceuEnv } from './sets.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
const P = new URLSearchParams(location.search);
await document.fonts.load('700 72px Montserrat'); await document.fonts.load('900 300px Montserrat');
await loadEnv(); await loadFaceKit(); await loadAvatars(); await buildAll();
let S = await import('./shots.js');
window.reloadShots = async (v) => { S = await import('./shots.js?v=' + v); return S.SHOTS.length; };
S.setupCast();
const { CAST, CROWD } = await import('./cast.js'); const { TU } = await import('./sets.js');
const mkCam = (fov = 55, asp = W / H) => { const c = new THREE.PerspectiveCamera(fov, asp, 0.1, 30000);
  const key = new THREE.DirectionalLight(0xfff4e6, 1.0); key.position.set(3, 4, 0); key.target.position.set(0, 0, -10); c.add(key, key.target);
  const fill = new THREE.PointLight(0xffffff, 0.4, 0, 0); c.add(fill); c.userData.key = key; c.userData.fill = fill; return c; };
const camera = mkCam();

const composer = new EffectComposer(renderer);
const rp = new RenderPass(new THREE.Scene(), camera); composer.addPass(rp);
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.12, 0.45, 0.995); composer.addPass(bloom);
composer.addPass(new OutputPass());
const grade = new ShaderPass({ uniforms: { tDiffuse: { value: null }, sat: { value: 1.15 }, con: { value: 1.1 }, gam: { value: 1.03 }, warm: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
  fragmentShader: 'uniform sampler2D tDiffuse; uniform float sat; uniform float con; uniform float gam; uniform float warm; varying vec2 vUv; void main(){vec4 c=texture2D(tDiffuse,vUv); vec3 o=pow(c.rgb, vec3(gam)); float l=dot(o,vec3(0.2126,0.7152,0.0722)); o=mix(vec3(l),o,sat); o=(o-0.5)*con+0.5; o+=warm*vec3(0.06,0.025,-0.05); gl_FragColor=vec4(clamp(o,0.0,1.0),c.a);}' });
composer.addPass(grade);
let WORDS = []; try { WORDS = await (await fetch('http://app.local/words.json')).json(); } catch (e) { }
let active = null;
function useSet(name) { const set = SETS[name]; if (active !== set) { for (const av of AVATARS) if (!av.isRig) set.scene.add(av.group); set.scene.add(CROWD.root); for (const g of CAST.extras) set.scene.add(g); set.scene.add(camera); active = set; rp.scene = set.scene; } return set; }
function shotAt(t) { const L = S.SHOTS; for (let i = 0; i < L.length; i++) if (t < L[i].t1 || i === L.length - 1) return [L[i], i]; }
function prepare(t) {
  const [sh, idx] = shotAt(t); const set = useSet(sh.set);
  const lt = t - sh.t0, d = sh.t1 - sh.t0, u = clamp(lt / d);
  for (const av of AVATARS) if (!av.isRig) { av.group.visible = false; av.ghost = false; }
  for (const g of CAST.extras) g.visible = false; camera.userData.alvoSombra = null; TU.value = t; CROWD.begin(); S.resetFx(set, t); sh.act(lt, u, d, set, t); CROWD.commit(); for (const av of AVATARS) if (!av.isRig) av.group.updateMatrixWorld(true); 
  camera.up.set(0, 1, 0); const inf = sh.cam(camera, t); camera.fov = inf.f; camera.updateProjectionMatrix(); camera.userData.wide = !!(inf.wide ?? sh.wide); camera.updateMatrixWorld(true); camera.userData.roll = inf.r; set.fx.commit(camera);
  return { sh, idx, set, lt, u, d, t };
}
function light(ctx) {
  const { sh, set, t } = ctx;
  camera.userData.alvoSombra = sh.sombra ? sh.sombra(t) : null; applyLight(set, typeof sh.light === 'function' ? sh.light(t) : (sh.light || 'dia'), camera, renderer, {}); { const l = typeof sh.light === 'function' ? sh.light(t) : (sh.light || 'dia'), q = Array.isArray(l) ? (l[2] > .5 ? l[1] : l[0]) : l; const vm = CAST.esp.vidro.material, ev = ceuEnv(q, renderer); if (vm.envMap !== ev) { vm.envMap = ev; vm.needsUpdate = true; } vm.envMapIntensity = 1.25; }
  if (sh.luzCam) { const q = sh.luzCam(t); camera.userData.key.intensity *= q; camera.userData.fill.intensity *= q; set.lights.hemi.intensity *= .4 + .6 * q; }
  renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure *= parseFloat(P.get('exp') || '1.0') * (sh.expMul || 1);
  bloom.strength = sh.bloom ?? 0.06;
  const q = sh.grade === 'quente', fl = sh.grade === 'flash'; grade.uniforms.sat.value = (fl ? 0.72 : (sh.sat ?? 1.3)) * parseFloat(P.get('satm') || '1.0'); grade.uniforms.con.value = (sh.con ?? 1.3) * parseFloat(P.get('conm') || '0.95'); grade.uniforms.warm.value = q ? 0.8 : fl ? 0.9 : 0;
}
const clean = w => w.replace(/["“”.,:;!?]/g, '').toLowerCase();
function wordAt(t) { for (let i = 0; i < WORDS.length; i++) { const w = WORDS[i], nx = WORDS[i + 1]; const end = nx ? Math.min(nx.s, w.e + 0.6) : w.e + 0.6; if (t >= w.s - 0.02 && t < end) return w; } if (WORDS[0] && t < WORDS[0].s + 0.01) return WORDS[0]; return null; }
function borrao(t) { const f = Math.round(t * 60); if (f > 5) return; const k = 1 - f / 6; const tmp = window.__tmp || (window.__tmp = Object.assign(document.createElement('canvas'), { width: W, height: H })); const x = tmp.getContext('2d'); x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, H);
  for (let i = 0; i < 9; i++) { const s = 1 + 0.018 * k * i; x.globalAlpha = 1 / (i + 1); x.drawImage(out, W / 2 - W * s / 2, H * .45 - H * .45 * s, W * s, H * s); } x.globalAlpha = 1; x.globalCompositeOperation = 'destination-in'; const g = x.createRadialGradient(W / 2, H * .45, W * .42, W / 2, H * .45, W * .85); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,1)'); x.fillStyle = g; x.fillRect(0, 0, W, H); octx.drawImage(tmp, 0, 0); }
function gigante(t, st) { const n = (st.num || []).filter(o => t >= o.t && t < o.t + o.d).pop(); if (!n) return; const k = clamp((t - n.t) / 0.12), s = (1.5 - 0.5 * k) * SC; octx.save(); octx.globalAlpha = clamp((n.t + n.d - t) / 0.12); octx.translate(W / 2 + noise1(t * 28, 3) * 10 * SC, H * 0.2 + noise1(t * 27, 5) * 10 * SC); octx.scale(s, s); octx.font = '900 380px Montserrat'; octx.textAlign = 'center'; octx.textBaseline = 'middle'; octx.lineJoin = 'round'; octx.lineWidth = 40; octx.strokeStyle = '#101418'; octx.strokeText(n.txt, 0, 0); octx.fillStyle = n.cor; octx.fillText(n.txt, 0, 0); octx.restore(); }
function overlay(t, ctx) {
  borrao(t); const st = ctx.sh; const g = octx.createRadialGradient(W / 2, H * 0.48, H * 0.32, W / 2, H * 0.5, H * 0.78);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${st.vig ?? 0.3})`); octx.fillStyle = g; octx.fillRect(0, 0, W, H);
  if (st.memory) { const gm = octx.createRadialGradient(W / 2, H * 0.5, H * 0.25, W / 2, H * 0.5, H * 0.75); gm.addColorStop(0, 'rgba(255,245,225,0)'); gm.addColorStop(1, 'rgba(255,240,215,0.55)'); octx.fillStyle = gm; octx.fillRect(0, 0, W, H); }
  if (st.peri) { const k = st.peri(t); if (k > 0) { const R = W * 0.47 * (0.7 + 0.3 * k); octx.save(); octx.fillStyle = '#000'; octx.beginPath(); octx.rect(0, 0, W, H); octx.moveTo(W / 2 + R, H * 0.45); octx.arc(W / 2, H * 0.45, R, 0, Math.PI * 2, true); octx.fill();
    octx.strokeStyle = 'rgba(20,20,20,0.85)'; octx.lineWidth = 4 * SC; octx.beginPath(); octx.moveTo(W / 2 - R, H * 0.45); octx.lineTo(W / 2 + R, H * 0.45); octx.moveTo(W / 2, H * 0.45 - R); octx.lineTo(W / 2, H * 0.45 + R); octx.stroke();
    for (let i = -4; i <= 4; i++) { if (!i) continue; octx.beginPath(); octx.moveTo(W / 2 + i * R / 5, H * 0.45 - 10 * SC); octx.lineTo(W / 2 + i * R / 5, H * 0.45 + 10 * SC); octx.stroke(); }
    const gg = octx.createRadialGradient(W / 2, H * 0.45, R * 0.7, W / 2, H * 0.45, R); gg.addColorStop(0, 'rgba(0,0,0,0)'); gg.addColorStop(1, 'rgba(0,0,0,0.8)'); octx.fillStyle = gg; octx.beginPath(); octx.arc(W / 2, H * 0.45, R, 0, 7); octx.fill(); octx.restore(); } }
  if (st.tint) { const c = st.tint(t); if (c) { octx.fillStyle = c; octx.fillRect(0, 0, W, H); } }
  if (st.flash) { const a = clamp(st.flash(t)); if (a > 0) { octx.fillStyle = `rgba(255,250,235,${a})`; octx.fillRect(0, 0, W, H); } }
  gigante(t, st); const ono = (st.ono || []).find(o => t >= o.t && t < o.t + o.d); const w = wordAt(t);
  if (ono) { const k = clamp((t - ono.t) / 0.1); const s = (0.6 + 0.5 * k - 0.1 * clamp((t - ono.t - 0.1) / 0.15)) * SC;
    octx.save(); octx.translate(W / 2 + noise1(t * 30, 9) * 12 * SC, H * (ono.y || 0.32) + noise1(t * 31, 8) * 12 * SC); octx.rotate(-0.06); octx.scale(s, s);
    octx.font = '900 152px Montserrat'; octx.textAlign = 'center'; octx.textBaseline = 'middle'; octx.lineJoin = 'round'; octx.lineWidth = 28; octx.strokeStyle = '#101418'; octx.strokeText(ono.txt, 0, 0);
    octx.fillStyle = ono.cor || '#FFD23F'; octx.fillText(ono.txt, 0, 0); octx.restore(); }
  if (w && !ono && !(st.num || []).some(o => t >= o.t && t < o.t + o.d)) { const txt = clean(w.w); if (txt) { octx.save(); octx.font = `700 ${Math.round(74 * SC)}px Montserrat`; octx.textAlign = 'center'; octx.textBaseline = 'middle';
    octx.shadowColor = 'rgba(0,0,0,0.6)'; octx.shadowBlur = 6 * SC; octx.shadowOffsetX = 3 * SC; octx.shadowOffsetY = 3 * SC; octx.fillStyle = '#ffffff'; octx.fillText(txt, W / 2, H * 0.70); octx.restore(); } }
}
window.renderAt = (t, q = 0.92) => { const c = prepare(t); light(c); composer.render(); octx.drawImage(renderer.domElement, 0, 0); overlay(t, c); return out.toDataURL('image/jpeg', q); };
window.checkOnly = (t) => { const c = prepare(t); for (const s of c.set.solids) if (s.dyn) { s.dyn.updateMatrixWorld(true); s.obb = obbOf(s.dyn, 0.05); }
  checkCollisions(t, AVATARS.filter(a => !a.isRig), c.set.solids.filter(s => !(false)), camera); return HITS.length; };
window.hits = () => HITS;
window.renderMask = (t, layer) => { const c = prepare(t); light(c); const bg = c.set.scene.background, fog = c.set.scene.fog; c.set.scene.background = new THREE.Color(0); c.set.scene.fog = null;
  const W_ = new THREE.MeshBasicMaterial({ color: 0xffffff }), K_ = new THREE.MeshBasicMaterial({ color: 0x000000 }); const L = new THREE.Layers(); L.set(layer); const saved = [];
  c.set.scene.traverse(o => { if (o.isMesh || o.isInstancedMesh) { saved.push([o, o.material]); o.material = o.layers.test(L) && !(o.layers.mask === 1) ? W_ : K_; } });
  const pts = []; c.set.scene.traverse(o => { if ((o.isPoints || o.isSprite) && o.visible) { pts.push(o); o.visible = false; } });
  const tm = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping; renderer.render(c.set.scene, camera); renderer.toneMapping = tm;
  for (const o of pts) o.visible = true;
  for (const [o, m] of saved) o.material = m; c.set.scene.background = bg; c.set.scene.fog = fog; return renderer.domElement.toDataURL('image/png'); };
window.signCorners = (t) => { const c = prepare(t); if (c.set.name !== 'm') return null; const p = SETS.m.extra.placa; p.updateWorldMatrix(true, false); return [[-3.2, -2], [3.2, -2], [3.2, 2], [-3.2, 2]].map(([x, y]) => { const v = new THREE.Vector3(x, y, .16).applyMatrix4(p.matrixWorld).project(camera); return [v.x / 2 + .5, .5 - v.y / 2, v.z]; }); };
window.shotInfo = () => S.SHOTS.map((s, i) => ({ i, t0: s.t0, t1: s.t1, set: s.set, light: typeof s.light === 'string' ? s.light : 'fn', close: !!s.close, wide: !!s.wide, sfx: s.sfx || '', desc: s.desc || '', alvos: s.alvos.map(a => ({ palavra: a.palavra, t: a.t, viagem: a.viagem })) }));
window.camState = (t) => { prepare(t); const d = new THREE.Vector3(); camera.getWorldDirection(d); return [...camera.position.toArray(), ...d.toArray(), camera.fov, camera.userData.roll]; };
window.stats = () => ({ c: renderer.info.render.calls, t: renderer.info.render.triangles });
window.lost = () => renderer.getContext().isContextLost();
window.READY = true;
window.__dbg = { SETS, AVATARS, THREE, CAST, prepare: (t) => prepare(t) };
