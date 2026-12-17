// Mistura neve/rocha por inclinação com projeção triplanar (sem costuras de UV), para terrenos e montanhas.
// Uso: aplicarNeve(material, {neve, rocha, cascalho, escNeve, escRocha, limiar, suave})
//   neve/rocha/cascalho = THREE.Texture (sRGB, RepeatWrapping). Faces planas = neve; íngremes = rocha.
import * as THREE from 'three';

export function aplicarNeve(mat, o) {
  const U = {
    tNeve: { value: o.neve }, tRocha: { value: o.rocha }, tCasc: { value: o.cascalho || o.neve },
    escNeve: { value: o.escNeve || 1 / 28 }, escRocha: { value: o.escRocha || 1 / 55 },
    limiar: { value: o.limiar ?? 0.6 }, suave: { value: o.suave ?? 0.12 },
    tintNeve: { value: new THREE.Color(o.tintNeve || 0xf2f6ff) }, tintRocha: { value: new THREE.Color(o.tintRocha || 0xc8ccd6) },
  };
  mat.map = null;
  mat.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vWP; varying vec3 vWN;')
      .replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvWP = (modelMatrix * vec4(transformed, 1.0)).xyz; vWN = normalize(mat3(modelMatrix) * objectNormal);');
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', `#include <common>
varying vec3 vWP; varying vec3 vWN;
uniform sampler2D tNeve, tRocha, tCasc; uniform float escNeve, escRocha, limiar, suave; uniform vec3 tintNeve, tintRocha;
float h21(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
  return mix(mix(h21(i), h21(i+vec2(1,0)), f.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ float a=0.5, s=0.0; for(int i=0;i<4;i++){ s+=a*vn(p); p*=2.03; a*=0.5; } return s; }
vec3 tri(sampler2D t, vec3 p, vec3 n, float e){
  vec3 w = pow(abs(n), vec3(4.0)); w /= (w.x + w.y + w.z);
  return texture2D(t, p.zy * e).rgb * w.x + texture2D(t, p.xz * e).rgb * w.y + texture2D(t, p.xy * e).rgb * w.z; }
float gNeve = 1.0;`)
      .replace('#include <map_fragment>', `
{
  vec3 n = normalize(vWN);
  float ruido = fbm(vWP.xz * 0.018) - 0.5;
  float detalhe = fbm(vWP.xz * 0.11) - 0.5;
  gNeve = smoothstep(limiar - suave, limiar + suave, n.y + ruido * 0.32 + detalhe * 0.08);
  vec3 cn = tri(tNeve, vWP, n, escNeve) * tintNeve;
  vec3 cc = tri(tCasc, vWP, n, escNeve * 1.3) * tintNeve;
  vec3 cr = tri(tRocha, vWP, n, escRocha) * tintRocha;
  float faixa = smoothstep(0.0, 0.5, gNeve) * (1.0 - smoothstep(0.5, 1.0, gNeve));
  vec3 col = mix(cr, cn, gNeve);
  col = mix(col, cc, faixa * 0.8);
  diffuseColor.rgb *= col;
}`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = mix(0.88, 0.62, gNeve);');
  };
  mat.customProgramCacheKey = () => 'neve_tri_v1';
  mat.needsUpdate = true;
  return mat;
}
