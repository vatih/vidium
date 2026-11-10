// The one city every scene films. Kenney CC0 models from assets/3d/.
// A scene calls createWorld(), adds its own props and camera keys, then draws with world.draw(t).
// Everything is a pure function of t: people walk along paths, cars along lanes, the camera along keys.
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.184.0/+esm";
import { GLTFLoader } from "https://cdn.jsdelivr.net/npm/three@0.184.0/examples/jsm/loaders/GLTFLoader.js/+esm";
import * as SkeletonUtils from "https://cdn.jsdelivr.net/npm/three@0.184.0/examples/jsm/utils/SkeletonUtils.js/+esm";

export { THREE };
export const W = 1080, H = 1920;
export const E = Math.PI / 2; // model faces +x
export const WEST = -Math.PI / 2; // model faces -x
export const clamp01 = (x) => Math.min(1, Math.max(0, x));
export const easeInOut = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
export const easeOut = (x) => 1 - Math.pow(1 - x, 3);
export const backOut = (x, s = 1.8) => (x <= 0 ? 0 : x >= 1 ? 1 : 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2));
export const v3 = (x, y, z) => new THREE.Vector3(x, y, z);

const loader = new GLTFLoader();
const cache = {};
export function load(path) {
  if (!cache[path]) cache[path] = loader.loadAsync("assets/3d/" + path + ".glb");
  return cache[path];
}
export function shade(obj) {
  obj.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return obj;
}

const THEMES = {
  day: { sky: "#f3ead2", ground: "#ece0c0", lawn: "#a9cf7f", hemi: [0xfff6e0, 0xb8a888, 1.6], sun: [0xffe2b8, 2.6], exposure: 1.05, fog: [18, 34] },
  dusk: { sky: "#10131c", ground: "#1d2230", lawn: "#24402f", hemi: [0x8090c0, 0x202030, 0.9], sun: [0xffb070, 1.6], exposure: 1.0, fog: [14, 30] },
  night: { sky: "#0b0b0e", ground: "#16161b", lawn: "#1d2a22", hemi: [0x9aa6d0, 0x18181c, 0.8], sun: [0xffd8a8, 1.4], exposure: 1.0, fog: [10, 26] },
};

export async function createWorld(canvas, { theme = "day", city = true, shadowSize = 2048 } = {}) {
  const T = THEMES[theme];
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: theme === "night", preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = T.exposure;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;

  const scene = new THREE.Scene();
  const sky = new THREE.Color(T.sky);
  if (theme !== "night") scene.background = sky;
  scene.fog = new THREE.Fog(sky, T.fog[0], T.fog[1]);
  scene.add(new THREE.HemisphereLight(T.hemi[0], T.hemi[1], T.hemi[2]));
  const sun = new THREE.DirectionalLight(T.sun[0], T.sun[1]);
  sun.position.set(-6, 12, 5);
  sun.target.position.set(0, 0, -4);
  sun.castShadow = true;
  sun.shadow.mapSize.set(shadowSize, shadowSize);
  Object.assign(sun.shadow.camera, { left: -11, right: 11, top: 11, bottom: -11, near: 1, far: 40 });
  sun.shadow.bias = -0.0004;
  sun.shadow.normalBias = 0.02;
  scene.add(sun, sun.target);

  const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 100);
  const world = { THREE, scene, renderer, camera, sun, theme, people: [], cars: [], tickers: [], anchors: [], keys: null };

  world.put = async (path, x, z, rotY = 0, s = 1, parent = scene) => {
    const g = await load(path);
    const o = shade(g.scene.clone(true));
    o.position.set(x, 0, z);
    o.rotation.y = rotY;
    o.scale.setScalar(s);
    parent.add(o);
    return o;
  };

  // ---- people ---------------------------------------------------------------
  const CHARS = ["male-a", "female-a", "male-b", "female-b", "male-c", "female-c", "male-d", "female-d", "male-e", "female-e", "male-f", "female-f"];
  // path: [[x, z, wait?], ...]: walks from t0 at `speed`, pausing `wait` s at a point (facing `look`, an angle,
  // if given as a 4th value), then plays endAnim facing `face`. Everything is looked up from t.
  world.person = async (i, path, t0 = -99, speed = 0.45, { endAnim = "idle", scale = 0.5, face = null, parent = scene } = {}) => {
    const g = await load("chr/character-" + CHARS[((i % CHARS.length) + CHARS.length) % CHARS.length]);
    const o = shade(SkeletonUtils.clone(g.scene));
    o.scale.setScalar(scale);
    parent.add(o);
    const mixer = new THREE.AnimationMixer(o);
    const clip = (n) => THREE.AnimationClip.findByName(g.animations, n);
    const walk = mixer.clipAction(clip("walk"));
    const rest = mixer.clipAction(clip(endAnim) || clip("idle"));
    const pause = mixer.clipAction(clip("idle"));
    walk.play(); rest.play(); pause.play();
    const legs = []; // {a, b, s0, s1} moving, or {at, s0, s1, look} waiting
    let s = t0;
    for (let k = 0; k < path.length; k++) {
      const pt = path[k];
      if (k > 0) {
        const a = path[k - 1], len = Math.hypot(pt[0] - a[0], pt[1] - a[1]);
        legs.push({ a, b: pt, s0: s, s1: s + len / speed });
        s += len / speed;
      }
      if (pt[2]) { legs.push({ at: pt, s0: s, s1: s + pt[2], look: pt[3] }); s += pt[2]; }
    }
    const p = { o, mixer, walk, rest, pause, legs, t0, end: s, face, first: path[0], phase: (i * 0.37) % 1, hidden: null };
    world.people.push(p);
    return p;
  };
  function placePerson(p, t) {
    let mode = "rest", x = p.first[0], z = p.first[1], rot = p.face ?? 0;
    const leg = p.legs.find((l) => t >= l.s0 && t < l.s1);
    if (t < p.t0 && p.legs[0]) {
      const l0 = p.legs[0];
      if (l0.b) rot = Math.atan2(l0.b[0] - l0.a[0], l0.b[1] - l0.a[1]);
      mode = "pause";
    } else if (leg && leg.b) {
      const k = (t - leg.s0) / (leg.s1 - leg.s0);
      x = leg.a[0] + (leg.b[0] - leg.a[0]) * k;
      z = leg.a[1] + (leg.b[1] - leg.a[1]) * k;
      rot = Math.atan2(leg.b[0] - leg.a[0], leg.b[1] - leg.a[1]);
      mode = "walk";
    } else if (leg) {
      [x, z] = leg.at;
      const prev = p.legs[p.legs.indexOf(leg) - 1];
      rot = leg.look ?? (prev && prev.b ? Math.atan2(prev.b[0] - prev.a[0], prev.b[1] - prev.a[1]) : rot);
      mode = "pause";
    } else if (p.legs.length && t >= p.end) {
      const last = [...p.legs].reverse().find((l) => l.b);
      if (last) { [x, z] = last.b; rot = p.face ?? Math.atan2(last.b[0] - last.a[0], last.b[1] - last.a[1]); }
    }
    p.o.position.x = x;
    p.o.position.z = z;
    p.o.rotation.y = rot;
    p.walk.setEffectiveWeight(mode === "walk" ? 1 : 0);
    p.pause.setEffectiveWeight(mode === "pause" ? 1 : 0);
    p.rest.setEffectiveWeight(mode === "rest" ? 1 : 0);
    p.mixer.setTime(Math.max(0, t) + p.phase);
    if (p.hidden) p.o.visible = !p.hidden(t);
  }

  // ---- cars: x lane, z from z0 to z1 over [t0, t1] -------------------------------
  world.car = async (model, x, z0, z1, t0, t1, s = 0.28) => {
    const o = await world.put("car/" + model, x, z0, z1 < z0 ? Math.PI : 0, s);
    world.cars.push({ o, z0, z1, t0, t1 });
    return o;
  };

  // ---- camera: keys [{t, pos, look, fov}] eased between --------------------------
  world.cameraAt = (t) => {
    const K = world.keys;
    let i = K.findIndex((k) => k.t > t);
    if (i === -1) i = K.length - 1;
    if (i === 0) i = 1;
    const a = K[i - 1], b = K[i];
    const k = easeInOut(clamp01((t - a.t) / (b.t - a.t || 1)));
    camera.position.lerpVectors(a.pos, b.pos, k);
    camera.fov = a.fov + (b.fov - a.fov) * k;
    camera.updateProjectionMatrix();
    camera.lookAt(new THREE.Vector3().lerpVectors(a.look, b.look, k));
    if (world.shake) world.shake(t, camera);
    camera.updateMatrixWorld();
  };

  // ---- HTML labels pinned to 3D points ------------------------------------------
  world.anchor = (id, point) => world.anchors.push([document.getElementById(id), point]);
  const tmp = new THREE.Vector3();
  function placeAnchors() {
    for (const [el, p] of world.anchors) {
      tmp.copy(typeof p === "function" ? p() : p).project(camera);
      el.style.visibility = tmp.z < 1 && Math.abs(tmp.x) < 0.8 && Math.abs(tmp.y) < 0.9 ? "visible" : "hidden";
      el.style.left = ((tmp.x + 1) / 2) * W + "px";
      el.style.top = ((1 - tmp.y) / 2) * H + "px";
    }
  }

  world.draw = (t) => {
    world.cameraAt(t);
    for (const p of world.people) placePerson(p, t);
    for (const c of world.cars) {
      const k = clamp01((t - c.t0) / (c.t1 - c.t0));
      c.o.position.z = c.z0 + (c.z1 - c.z0) * k;
    }
    for (const f of world.tickers) f(t);
    placeAnchors();
    renderer.render(scene, camera);
  };

  // Ground and lawn.
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ color: T.ground, roughness: 1 }));
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = -0.005;
  ground.receiveShadow = true;
  scene.add(ground);
  world.ground = ground;
  if (city) await buildCity(world, T);
  return world;
}

// The street: campus + warung kopi at z = 0, the gang + minimarket at z = -5, filler blocks around.
async function buildCity(world, T) {
  const { put, scene } = world;
  const lawn = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 5), new THREE.MeshStandardMaterial({ color: T.lawn, roughness: 1 }));
  lawn.rotation.x = -Math.PI / 2;
  lawn.position.set(-2.6, 0.001, -0.3);
  lawn.receiveShadow = true;
  scene.add(lawn);
  const jobs = [];
  for (let z = 6; z >= -16; z--) {
    const kind = z === 0 ? "road/road-crossing" : z === -5 ? "road/road-intersection" : "road/road-straight";
    jobs.push(put(kind, 0, z, kind.endsWith("intersection") ? 0 : E));
  }
  for (let x = 1; x <= 6; x++) jobs.push(put("road/road-straight", x, -5, 0));
  for (const z of [3, -3, -10, -13]) { jobs.push(put("road/light-square", 0.62, z, WEST)); jobs.push(put("road/light-square", -0.62, z - 1.5, E)); }
  // Spot A
  jobs.push(put("com/building-j", -2.3, -0.9, E, 1.25));
  jobs.push(put("com/building-k", -2.3, 1.6, E, 1.05));
  for (const [x, z] of [[-1.15, -2.3], [-1.15, 0.4], [-1.15, 2.7], [-3.9, 3.0], [-1.2, -1.2]]) jobs.push(put("sub/tree-large", x, z, 0, 0.9));
  jobs.push(put("com/building-c", 1.55, 0.1, WEST, 1.1));
  jobs.push(put("com/detail-parasol-a", 0.9, -0.35, 0, 1));
  jobs.push(put("com/detail-parasol-b", 0.9, 0.55, 0, 1));
  jobs.push(put("com/building-d", 1.6, 1.6, WEST, 1));
  jobs.push(put("com/building-f", 1.6, -1.5, WEST, 1));
  // Spot B
  for (const [m, x] of [["sub/building-type-a", 1.9], ["sub/building-type-c", 3.3], ["sub/building-type-m", 4.7]]) jobs.push(put(m, x, -3.9, Math.PI, 1));
  for (const [m, x] of [["sub/building-type-f", 1.9], ["sub/building-type-k", 3.3], ["sub/building-type-a", 4.7]]) jobs.push(put(m, x, -6.1, 0, 1));
  jobs.push(put("com/building-e", -1.55, -5, E, 1.05));
  jobs.push(put("com/building-d", -1.5, -3.4, E, 1));
  jobs.push(put("com/building-f", -1.5, -6.7, E, 1));
  for (const [x, z] of [[6.2, -3.9], [6.2, -6.1]]) jobs.push(put("sub/tree-small", x, z, 0, 1));
  // Filler
  for (const [m, x, z, r] of [["com/building-k", -1.7, -11, E], ["com/building-j", 1.8, -11.5, WEST], ["com/building-c", -1.5, -13.4, E], ["com/building-f", 1.6, -13.8, WEST], ["com/building-j", -2.0, 4.3, E], ["com/building-k", 1.8, 4.2, WEST]])
    jobs.push(put(m, x, z, r, 1));
  await Promise.all(jobs);
}

// ---- props --------------------------------------------------------------------

// A billboard on two posts with a canvas face. draw(g, strike) paints the 1024x512 face.
export async function billboard(world, lines, { x = 0, z = 0, rotY = 0, scale = 1, color = "#2b2118" } = {}) {
  await document.fonts.load('900 120px "Rubik"');
  const c = document.createElement("canvas");
  c.width = 1024; c.height = 512;
  const g = c.getContext("2d");
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  let last = -1;
  function paint(strike) {
    if (strike === last) return;
    last = strike;
    g.fillStyle = color; g.fillRect(0, 0, 1024, 512);
    g.fillStyle = "#ffc83d"; g.fillRect(0, 0, 1024, 26); g.fillRect(0, 486, 1024, 26);
    g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle";
    g.font = '900 118px "Rubik"'; g.fillText(lines[0], 512, lines[1] ? 190 : 256);
    if (lines[1]) { g.font = '800 84px "Rubik"'; g.fillText(lines[1], 512, 330); }
    if (strike > 0) {
      g.strokeStyle = "#e23b2e"; g.lineWidth = 34; g.lineCap = "round";
      const p1 = Math.min(1, strike * 2), p2 = Math.max(0, strike * 2 - 1);
      g.beginPath(); g.moveTo(90, 80); g.lineTo(90 + 844 * p1, 80 + 352 * p1); g.stroke();
      if (p2 > 0) { g.beginPath(); g.moveTo(934, 80); g.lineTo(934 - 844 * p2, 80 + 352 * p2); g.stroke(); }
    }
    tex.needsUpdate = true;
  }
  paint(0);
  const board = new THREE.Group();
  const dark = new THREE.MeshStandardMaterial({ color: "#3a3028", roughness: 0.7 });
  for (const px of [-1.1, 1.1]) {
    const post = new THREE.Mesh(new THREE.BoxGeometry(0.14, 2.2, 0.14), dark);
    post.position.set(px, 1.1, 0);
    board.add(post);
  }
  const face = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: world.theme === "day" ? 0 : 0.55 });
  const panel = new THREE.Mesh(new THREE.BoxGeometry(3.4, 1.7, 0.14), [dark, dark, dark, dark, face, dark]);
  panel.position.y = 2.9;
  board.add(panel);
  shade(board);
  const pivot = new THREE.Group();
  pivot.position.set(x, 0, z);
  pivot.rotation.y = rotY;
  pivot.scale.setScalar(scale);
  pivot.add(board);
  world.scene.add(pivot);
  return { pivot, board, paint, top: () => pivot.localToWorld(new THREE.Vector3(0, 3.9, 0)) };
}

const coinGeo = new THREE.CylinderGeometry(0.16, 0.16, 0.05, 28);
const coinMat = new THREE.MeshStandardMaterial({ color: "#f4b81c", metalness: 0.6, roughness: 0.32, emissive: "#6a4300", emissiveIntensity: 0.25 });
export function coin(parent) {
  const m = new THREE.Mesh(coinGeo, coinMat);
  m.castShadow = true;
  parent.add(m);
  return m;
}
// A stack of n coins at (x, z); returns the meshes bottom to top.
export function coinStack(world, n, x, z, parent = world.scene) {
  const out = [];
  for (let i = 0; i < n; i++) {
    const m = coin(parent);
    m.position.set(x + Math.sin(i * 2.1) * 0.012, 0.03 + i * 0.052, z + Math.cos(i * 1.7) * 0.012);
    out.push(m);
  }
  return out;
}
// A seeded 0..1 hash so every scatter is the same on every render.
export const hash = (i) => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

// A product crate: orange box with a cream band.
export function crate(world, size = 0.5, parent = world.scene) {
  const g = new THREE.Group();
  const box = new THREE.Mesh(new THREE.BoxGeometry(size, size, size), new THREE.MeshStandardMaterial({ color: "#ff7a1a", roughness: 0.55 }));
  const band = new THREE.Mesh(new THREE.BoxGeometry(size * 1.01, size * 0.22, size * 1.01), new THREE.MeshStandardMaterial({ color: "#fdf9da", roughness: 0.6 }));
  box.position.y = band.position.y = size / 2;
  g.add(box, band);
  shade(g);
  parent.add(g);
  return g;
}

// Boilerplate every scene file shares: the GSAP clock drives world.draw(t) once the world is built.
export function mount(host, world) {
  host.render = (t) => world.draw(t);
  host.render(host.clock.t);
  host.ready();
}
