export { setupCast } from './cast.js'; export { resetFx, SHOTS } from './f.js'; import { SHOTS } from './f.js';
import './c1.js';
const q = new URLSearchParams(location.search).get('caps'); for (const i of (q || '').split('').filter(Boolean)) await import(`./c${i}.js`);
SHOTS.sort((x, y) => x.t0 - y.t0); export const ABRE = true, DUR = 523.73;
