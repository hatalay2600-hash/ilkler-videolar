import * as T from 'three';
import {mergeGeometries, mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {MeshBVH} from 'three-mesh-bvh';

const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920), RAYS = +(Q.get('rays') || 48);
const FPS = 24;
const GUNES = new T.Vector3(Math.cos(0.235) * Math.cos(0.62), Math.sin(0.235), Math.cos(0.235) * Math.sin(0.62));
const GR = [5.2, 3.15, 1.65]; // güneş ışığı rengi

// ---------- gürültü ----------
const h3 = (x, y, z) => { let n = Math.imul(x, 73856093) ^ Math.imul(y, 19349663) ^ Math.imul(z, 83492791); n = Math.imul(n ^ (n >>> 15), 0x2c1b3c6d); n = Math.imul(n ^ (n >>> 12), 0x297a2d39); return ((n ^ (n >>> 15)) >>> 0) / 4294967296; };
const n3 = (x, y, z) => { const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); let a = x - X, b = y - Y, c = z - Z; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); c = c * c * (3 - 2 * c); const m = (p, q, t) => p + (q - p) * t; return m(m(m(h3(X, Y, Z), h3(X + 1, Y, Z), a), m(h3(X, Y + 1, Z), h3(X + 1, Y + 1, Z), a), b), m(m(h3(X, Y, Z + 1), h3(X + 1, Y, Z + 1), a), m(h3(X, Y + 1, Z + 1), h3(X + 1, Y + 1, Z + 1), a), b), c); };
const n2 = (x, y) => n3(x, y, 0.5);
const fb = (x, y, o) => { let s = 0, a = 0.5; for (let i = 0; i < o; i++) { s += a * n2(x, y); const t = x * 1.6 + y * 1.2; y = y * 1.6 - x * 1.2; x = t + 17.3; a *= 0.5; } return s; };
const ss = (a, b, x) => { const t = Math.min(Math.max((x - a) / (b - a), 0), 1); return t * t * (3 - 2 * t); };
let tohum = 7; const R = () => { tohum = (Math.imul(tohum, 1664525) + 1013904223) >>> 0; return tohum / 4294967296; };

// ---------- arazi ----------
const yuks = (x, z) => {
  const r = Math.hypot(x, z), ic = 0.05 * n2(x * 0.9, z * 0.9) + 0.02 * n2(x * 4, z * 4);
  if (r < 8.9) return ic;
  let o = 1.95 + 0.5 * (n2(x * 0.13 + 4, z * 0.13) - 0.3) + 0.12 * n2(x * 0.9, z * 0.9) + 0.03 * n2(x * 4, z * 4);
  if (r > 40) { o -= 46 * ss(40, 700, r); o += ss(120, 1500, r) * (fb(x * 0.0016 + 9.3, z * 0.0016 + 2.1, 6) - 0.36) * 250 + ss(60, 300, r) * 7 * (n2(x * 0.012, z * 0.012) - 0.5); o += ss(1500, 5000, r) * 520 * Math.max(0, fb(x * 0.0007 + 1.7, z * 0.0007 + 5, 6) - 0.34); }
  return ic + (o - ic) * ss(8.9, 9.5, r);
};

// ---------- geometri ----------
const kutu = (w, h, d, sx, sy, sz, yuv) => { // yuvarlak köşeli, bölünmüş kutu
  let g = new T.BoxGeometry(w, h, d, sx, sy, sz); g.deleteAttribute('uv'); g.deleteAttribute('normal'); g = mergeVertices(g, 1e-4);
  const p = g.attributes.position; const v = new T.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const c = new T.Vector3(T.MathUtils.clamp(v.x, -w / 2 + yuv, w / 2 - yuv), T.MathUtils.clamp(v.y, -h / 2 + yuv, h / 2 - yuv), T.MathUtils.clamp(v.z, -d / 2 + yuv, d / 2 - yuv)); const k = v.clone().sub(c); if (k.lengthSq() > 1e-9) { k.normalize().multiplyScalar(yuv); v.copy(c).add(k); } p.setXYZ(i, v.x, v.y, v.z); }
  return g;
};
const asindir = (g, tx, siddet, ek) => { // yıpranmış taş: yüzey boyunca gürültü ile oyulur
  g.computeVertexNormals(); const p = g.attributes.position, n = g.attributes.normal;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i) + tx, y = p.getY(i), z = p.getZ(i); let d = (n3(x * 1.7, y * 1.7, z * 1.7) - 0.5) * 0.065 + (n3(x * 5, y * 5, z * 5) - 0.5) * 0.05 + (n3(x * 13, y * 13, z * 13) - 0.5) * 0.022; const kir = n3(x * 2.6 + 9, y * 2.6, z * 2.6); if (kir > 0.72) d -= (kir - 0.72) * 0.25; d *= siddet; if (ek) d += ek(p.getX(i), y, p.getZ(i), n.getX(i)); p.setXYZ(i, p.getX(i) + n.getX(i) * d, y + n.getY(i) * d, p.getZ(i) + n.getZ(i) * d); }
  g.computeVertexNormals(); return g;
};
const dikilitas = (Hh, bas, L, w, th, s, tx, kabartma) => { // T biçimli
  const sap = Hh - bas; const seg = (m) => Math.max(2, Math.round(m / s));
  const a = kutu(th, sap + 0.3, w, seg(th), seg(sap), seg(w), 0.05); a.translate(0, sap / 2, 0);
  const b = kutu(th * 1.12, bas, L, seg(th), seg(bas), seg(L), 0.08); { const p = b.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) * (0.93 + 0.1 * (p.getY(i) / bas + 0.5))); } b.translate(0, sap + bas / 2, 0.12);
  const ek = kabartma && ((x, y, z, nx) => { if (Math.abs(nx) < 0.7) return 0; const kemer = Math.abs(y - 1.55) - 0.09; const kol = Math.max(Math.abs(z * 0.8 + (y - 2.6) * 0.45) - 0.085, Math.abs(y - 2.6) - 0.95); const el = Math.max(Math.abs(y - 1.95) - 0.03, Math.abs(z - 0.33) - 0.18); return 0.06 * (1 - ss(-0.01, 0.03, Math.min(kemer, kol, el))); });
  return mergeGeometries([asindir(a, tx, 1, ek), asindir(b, tx + 5, 1)]);
};
const tip = (g, t) => { g.setAttribute('tur', new T.BufferAttribute(new Float32Array(g.attributes.position.count).fill(t), 1)); const v = new Float32Array(g.attributes.position.count); v.fill(R()); g.setAttribute('ton', new T.BufferAttribute(v, 1)); return g; };

const parcalar = [];
{ const a = dikilitas(5.4, 1.35, 2.7, 1.45, 0.52, 0.035, 0, true); a.rotateY(0.03); a.translate(1.75, 0, 0.2); parcalar.push(tip(a, 1));
  const b = dikilitas(5.2, 1.3, 2.6, 1.4, 0.5, 0.035, 30, true); b.rotateZ(0.015); b.translate(-1.75, 0, -0.15); parcalar.push(tip(b, 1));
  for (const s of [-1, 1]) { const k = asindir(kutu(1.15, 0.34, 2.1, 24, 8, 42, 0.05), s * 9, 0.7); k.translate(s * 1.75, 0.12, 0.05); parcalar.push(tip(k, 1)); } }
for (let i = 0; i < 11; i++) { const e = h3(i, 5, 1), an = (i + 0.5) / 11 * Math.PI * 2 - 0.16; const g = i === 7 ? asindir(kutu(0.42, 2.3, 1.1, 9, 46, 22, 0.08), i * 11, 1.4).translate(0, 1.1, 0) : dikilitas(3.1 + 1.1 * e, 0.85, 1.9, 1.1, 0.42, 0.05, i * 13 + 50, false); g.rotateZ((h3(i, 1, 2) - 0.5) * 0.06); g.rotateY(-an - Math.PI / 2); g.translate(Math.cos(an) * 7.75, 0, Math.sin(an) * 7.75); parcalar.push(tip(g, 1)); }
// kuru taş duvar: her taş ayrı ayrı
const tasKoy = (r, y, an, bw, bh, bd) => { const g = asindir(kutu(bw, bh, bd, 6, 4, 4, Math.min(bw, bh, bd) * 0.27), R() * 90, 0.55); g.rotateZ((R() - 0.5) * 0.09); g.rotateY((R() - 0.5) * 0.14 - an - Math.PI / 2); g.translate(Math.cos(an) * r, y, Math.sin(an) * r); parcalar.push(tip(g, 2)); };
const halka = (r, y0, sira, bdr) => { let y = y0; for (let s = 0; s < sira; s++) { const bh = 0.15 + R() * 0.1; let an = R(); const son = an + Math.PI * 2; while (an < son) { const bw = 0.2 + R() * R() * 0.55; const tepe = y0 + sira * 0.2 - 0.55 * n2(an * 4, 3.3); if (y < tepe) tasKoy(r + (R() - 0.5) * 0.07, y + bh / 2 + (R() - 0.5) * 0.02, an + bw / 2 / r, bw * 0.98, bh * (0.9 + R() * 0.16), bdr * (0.8 + R() * 0.4)); an += bw / r; } y += bh * 0.95; } };
halka(8.55, 0, 13, 0.42); halka(8.98, 1.35, 6, 0.42); halka(7.5, -0.02, 3, 0.4);
// oturma sekisi üstü yassı taşlar
{ let an = 0; while (an < Math.PI * 2) { const bw = 0.45 + R() * 0.6; tasKoy(7.85, 0.55, an + bw / 16, bw * 0.98, 0.1 + R() * 0.03, 0.85); an += bw / 7.85; } }
// dağınık taşlar
for (let i = 0; i < 1500; i++) { const disari = i > 420; const r = disari ? 9.7 + 26 * R() * R() : 7.1 * Math.sqrt(R()), an = R() * 6.283, x = Math.cos(an) * r, z = Math.sin(an) * r; const b = (disari ? 0.05 + 0.3 * R() ** 5 : 0.025 + 0.12 * R() ** 5) * 2; const g = asindir(kutu(b, b * 0.6, b * 0.8, 4, 3, 3, b * 0.24), R() * 99, Math.min(1, b * 2.5)); g.rotateY(R() * 6); g.rotateX((R() - 0.5) * 0.5); g.translate(x, yuks(x, z) + b * 0.12, z); parcalar.push(tip(g, 2)); }
const tas = mergeGeometries(parcalar);
// arazi: içte ince ızgara, dışa doğru açılan halkalar
const arazi = (() => { const A = 720; const rr = [0]; let r = 0.05; while (r < 11000) { rr.push(r); r += r < 12 ? 0.06 : (r < 26 ? 0.06 + (r - 12) * 0.012 : r * 0.0145); } const P = new Float32Array(rr.length * (A + 1) * 3), I = []; for (let i = 0; i < rr.length; i++) for (let j = 0; j <= A; j++) { const a = j / A * Math.PI * 2, x = Math.cos(a) * rr[i], z = Math.sin(a) * rr[i], k = (i * (A + 1) + j) * 3; P[k] = x; P[k + 1] = yuks(x, z); P[k + 2] = z; if (i && j < A) { const a0 = (i - 1) * (A + 1) + j, b0 = i * (A + 1) + j; I.push(a0, a0 + 1, b0, b0, a0 + 1, b0 + 1); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return tip(g, 0); })();

// ---------- gökyüzü (JS): yaklaşık atmosfer, ışık pişirmede de kullanılır ----------
const gokR = (x, y, z) => { const mu = x * GUNES.x + y * GUNES.y + z * GUNES.z, e = Math.max(y, 0); const u = Math.exp(-e * 5.5), b = Math.exp(-e * 1.6), s = Math.max(mu, 0), g = 0.55 * s ** 6 + 1.2 * s ** 48; return [0.085 + 0.66 * u * (0.55 + 0.45 * mu) + g * 0.95, 0.22 + 0.38 * u * (0.7 + 0.3 * mu) + 0.03 * b + g * 0.46, 0.56 * (0.6 + 0.4 * b) - 0.16 * u * (0.5 + 0.5 * mu) + g * 0.13]; };

// ---------- ışık pişirme: her köşede gökyüzü görünürlüğü + 1 sekme güneş ışığı ----------
const pisir = () => {
  const ick = arazi.clone(); { const idx = arazi.index.array, pos = arazi.attributes.position, y = []; for (let i = 0; i < idx.length; i += 3) { const a = idx[i]; if (Math.hypot(pos.getX(a), pos.getZ(a)) < 40) y.push(idx[i], idx[i + 1], idx[i + 2]); } ick.setIndex(y); }
  const dunya = mergeGeometries([tas, ick]); const bvh = new MeshBVH(dunya); const ray = new T.Ray(), o = new T.Vector3(), d = new T.Vector3(), n = new T.Vector3(), a = new T.Vector3(), b = new T.Vector3(), hp = new T.Vector3();
  const yon = []; for (let k = 0; k < RAYS; k++) { const u = (k + 0.5) / RAYS, f = k * 2.399963; yon.push([Math.sqrt(u) * Math.cos(f), Math.sqrt(u) * Math.sin(f), Math.sqrt(1 - u)]); }
  const is = (g) => { const p = g.attributes.position, nn = g.attributes.normal, E = new Float32Array(p.count * 3);
    for (let i = 0; i < p.count; i++) { o.fromBufferAttribute(p, i); n.fromBufferAttribute(nn, i); let e0 = 0, e1 = 0, e2 = 0; const uzak = o.x * o.x + o.z * o.z > 900;
      a.set(0, 1, 0); if (Math.abs(n.y) > 0.9) a.set(1, 0, 0); a.cross(n).normalize(); b.crossVectors(n, a); const f0 = h3(i, 3, 1) * 6.283, c0 = Math.cos(f0), s0 = Math.sin(f0); const K = uzak ? 8 : RAYS;
      for (let k = 0; k < K; k++) { const y = yon[uzak ? Math.floor((k + 0.5) * RAYS / K) : k], ux = y[0] * c0 - y[1] * s0, uy = y[0] * s0 + y[1] * c0; d.set(a.x * ux + b.x * uy + n.x * y[2], a.y * ux + b.y * uy + n.y * y[2], a.z * ux + b.z * uy + n.z * y[2]); let v = null;
        if (!uzak) { ray.origin.copy(o).addScaledVector(n, 0.012); ray.direction.copy(d); v = bvh.raycastFirst(ray, T.DoubleSide, 0, 25); }
        if (v) { const nl = v.face.normal.dot(GUNES) * (v.face.normal.dot(d) > 0 ? -1 : 1); let g0 = 0; if (nl > 0) { hp.copy(v.point).addScaledVector(d, -0.01); ray.origin.copy(hp); ray.direction.copy(GUNES); if (!bvh.raycastFirst(ray, T.DoubleSide, 0, 30)) g0 = nl; } e0 += 0.5 * (GR[0] * g0 + 0.17); e1 += 0.40 * (GR[1] * g0 + 0.19); e2 += 0.29 * (GR[2] * g0 + 0.24); }
        else { const s = gokR(d.x, Math.max(d.y, 0.01), d.z); e0 += Math.min(s[0], 2); e1 += Math.min(s[1], 2); e2 += Math.min(s[2], 2); } }
      E[i * 3] = e0 / K; E[i * 3 + 1] = e1 / K; E[i * 3 + 2] = e2 / K; }
    { const ix = g.index.array, S = new Float32Array(E.length), C = new Float32Array(p.count), tr = g.attributes.tur.array; for (let t = 0; t < 10; t++) { S.set(E); C.fill(1); for (let q = 0; q < ix.length; q += 3) for (let m = 0; m < 3; m++) { const u = ix[q + m], v = ix[q + (m + 1) % 3]; for (let c = 0; c < 3; c++) { S[u * 3 + c] += E[v * 3 + c]; S[v * 3 + c] += E[u * 3 + c]; } C[u]++; C[v]++; } for (let i = 0; i < p.count; i++) if (tr[i] < 1.5 || t < 1) for (let c = 0; c < 3; c++) E[i * 3 + c] = S[i * 3 + c] / C[i]; } }
    g.setAttribute('isik', new T.BufferAttribute(E, 3)); };
  is(tas); is(arazi);
};

// ---------- döşenebilir doku: rg = eğim, b = yükseklik, a = leke ----------
const doku = (() => { const S = 512, hh = new Float32Array(S * S), l = new Float32Array(S * S); const per = (x, y, f, z) => { const X = Math.floor(x), Y = Math.floor(y); let a = x - X, b = y - Y; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); const q = (i, j) => h3(((i % f) + f) % f, ((j % f) + f) % f, z); return (q(X, Y) * (1 - a) + q(X + 1, Y) * a) * (1 - b) + (q(X, Y + 1) * (1 - a) + q(X + 1, Y + 1) * a) * b; };
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { let s = 0, a = 0.5, m = 0; for (let f = 8, k = 0; k < 6; k++, f *= 2) { s += a * per(x / S * f, y / S * f, f, k); m += a * per(x / S * f / 2, y / S * f / 2, f / 2, k + 20); a *= 0.58; } const c = per(x / S * 48, y / S * 48, 48, 40); s -= Math.max(0, c - 0.74) * 0.9; hh[y * S + x] = s; l[y * S + x] = m; }
  const D = new Uint8Array(S * S * 4); for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const i = y * S + x, gx = hh[y * S + (x + 1) % S] - hh[y * S + (x + S - 1) % S], gy = hh[((y + 1) % S) * S + x] - hh[((y + S - 1) % S) * S + x]; const c = (v) => Math.max(0, Math.min(255, v)); D[i * 4] = c(127.5 + gx * 700); D[i * 4 + 1] = c(127.5 + gy * 700); D[i * 4 + 2] = c((hh[i] - 0.15) * 230); D[i * 4 + 3] = c((l[i] - 0.15) * 230); }
  const t = new T.DataTexture(D, S, S); t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 1; t.needsUpdate = true; return t; })();

// ---------- çizici ----------
const cv = document.createElement('canvas'); const ren = new T.WebGLRenderer({canvas: cv, antialias: false, preserveDrawingBuffer: true}); ren.setSize(W, H, false); ren.outputColorSpace = T.LinearSRGBColorSpace; ren.toneMapping = T.NoToneMapping; ren.autoClear = false;
const kam = new T.PerspectiveCamera(60, W / H, 0.1, 14000);
const gurultu = `
float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float hs3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float vn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hs3(i),hs3(i+vec3(1,0,0)),f.x),mix(hs3(i+vec3(0,1,0)),hs3(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs3(i+vec3(0,0,1)),hs3(i+vec3(1,0,1)),f.x),mix(hs3(i+vec3(0,1,1)),hs3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb2(vec2 p,int o){float s=0.,a=.5;for(int i=0;i<o;i++){s+=a*vn(p);p=mat2(1.6,-1.2,1.2,1.6)*p+17.3;a*=.5;}return s;}
float fb3(vec3 p,int o){float s=0.,a=.5;for(int i=0;i<o;i++){s+=a*vn3(p);p=p.zxy*2.03+vec3(3.1,7.7,1.3);a*=.5;}return s;}`;
const GL = `const vec3 SUN=vec3(${GUNES.toArray().map((v) => v.toFixed(6)).join(',')});const vec3 SC=vec3(${GR.map((v) => v.toFixed(3)).join(',')});`;
const gokG = `vec3 atm(vec3 d){float mu=dot(d,SUN),e=max(d.y,0.),u=exp(-e*5.5),b=exp(-e*1.6),s=max(mu,0.);float g=.55*pow(s,6.)+1.2*pow(s,48.);return vec3(.085+.66*u*(.55+.45*mu)+g*.95,.22+.38*u*(.7+.3*mu)+.03*b+g*.46,.56*(.6+.4*b)-.16*u*(.5+.5*mu)+g*.13);}`;
// bulutlu gökyüzü panoraması (bir kez hesaplanır)
const tam = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), dort = new T.Mesh(new T.PlaneGeometry(2, 2)); dort.frustumCulled = false; const tamS = new T.Scene(); tamS.add(dort);
const gec = (mat, hedef) => { dort.material = mat; ren.setRenderTarget(hedef); ren.render(tamS, tam); };
const SV = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const pano = new T.WebGLRenderTarget(4096, 1536, {type: T.HalfFloatType, depthBuffer: false, wrapS: T.RepeatWrapping}); pano.texture.wrapS = T.RepeatWrapping;
const gokMat = new T.ShaderMaterial({depthTest: false, vertexShader: SV, fragmentShader: `varying vec2 u;${GL}${gurultu}${gokG}
float den(vec3 p,int o){float h=(p.y-1.7)/1.6;if(h<0.||h>1.)return 0.;float c=fb2(p.xz*.17+vec2(3.7,8.1),3);float cov=smoothstep(.42,.66,c);if(cov<=0.)return 0.;float n=fb3(p*vec3(1.1,1.5,1.1)+5.,o);float d=n*1.15-(1.-.64*cov)-.28*h*h;d*=smoothstep(0.,.12,h);return max(d,0.)*8.;}
void main(){float az=u.x*6.2831853,el=u.y*u.y*1.6208-.05;vec3 d=vec3(cos(el)*cos(az),sin(el),cos(el)*sin(az));vec3 c=atm(d);float mu=dot(d,SUN);
if(d.y>.015){float tc=8./d.y;vec2 q=d.xz*tc;float s=fb2(vec2(q.x*.05+2.*fb2(q*.03,3),q.y*.15),6);c=mix(c,vec3(1.,.66,.45)*(.8+1.3*pow(max(mu,0.),6.)),smoothstep(.44,.8,s)*.5*exp(-tc*.012));
float t0=1.7/d.y,t1=min(3.3/d.y,t0+13.);if(t0<75.){float ds=(t1-t0)/48.,Tr=1.,Ls=0.,La=0.,j=hs(gl_FragCoord.xy*.731);for(int i=0;i<48;i++){vec3 p=d*(t0+ds*(float(i)+j));float de=den(p,5);if(de>.002){float od=0.;for(int k=0;k<5;k++)od+=den(p+SUN*(.05+.13*float(k)),3)*(.06+.05*float(k));float ph=.4+2.*pow(max(.5+.5*mu,0.),10.);float li=(exp(-od*3.)+.3*exp(-od*.7))*ph;float a=exp(-de*ds*1.6);Ls+=Tr*(1.-a)*li;La+=Tr*(1.-a)*(.5+.5*(p.y-1.7)/1.6);Tr*=a;if(Tr<.02)break;}}
vec3 cc=vec3(1.,.60,.33)*Ls*2.2+vec3(.27,.31,.45)*La*.85;c=mix(c,c*Tr+cc,exp(-t0*.028));}}
gl_FragColor=vec4(c,1.);}`});
const gokOrnek = `vec3 gok(sampler2D S,vec3 d){float a=atan(d.z,d.x)/6.2831853;float el=asin(clamp(d.y,-.999,.999));return texture2D(S,vec2(a,sqrt(clamp((el+.05)/1.6208,0.0004,1.)))).rgb;}`;

// gölge haritası
const GS = 4096, golge = new T.WebGLRenderTarget(GS, GS, {type: T.FloatType, format: T.RedFormat, minFilter: T.NearestFilter, magFilter: T.NearestFilter});
const gk = new T.OrthographicCamera(-17, 17, 9, -9, 1, 90); gk.position.copy(GUNES).multiplyScalar(45).add(new T.Vector3(0, 1.5, 0)); gk.lookAt(0, 1.5, 0); gk.updateMatrixWorld(); gk.updateProjectionMatrix(); const gM = gk.projectionMatrix.clone().multiply(gk.matrixWorldInverse);
const golgeG = `uniform sampler2D gT;uniform mat4 gM;float g1(vec3 p){vec4 q=gM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.)return 1.;return texture2D(gT,s.xy).r+.00025<s.z?0.:1.;}`;
const golgeC = `uniform sampler2D cT;uniform mat4 cM;uniform float cA;
float g2(vec3 p,float b,float r){vec4 q=cM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<.003||s.x>.997||s.y<.003||s.y>.997)return 1.;float f=fract(sin(dot(floor(gl_FragCoord.xy),vec2(12.9898,78.233)))*43758.5)*6.283,o=0.;for(int i=0;i<12;i++){float a=float(i)*2.4+f,k=sqrt((float(i)+.5)/12.)*r/2048.;o+=(texture2D(cT,s.xy+vec2(cos(a),sin(a))*k).r+b/12.<s.z)?0.:1.;}return o/12.;}
float gk2(vec3 p,float r){vec4 q=cM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<.003||s.x>.997||s.y<.003||s.y>.997)return 0.;float f=fract(sin(dot(floor(gl_FragCoord.xy),vec2(12.9898,78.233)))*43758.5)*6.283,o=0.;for(int i=0;i<8;i++){float a=float(i)*2.4+f,k=sqrt((float(i)+.5)/8.)*r/2048.;o+=max(s.z-texture2D(cT,s.xy+vec2(cos(a),sin(a))*k).r,0.);}return o/8.*12.;}`;
const ort = {cT: {value: null}, cM: {value: new T.Matrix4()}, cA: {value: 0}, gT: {value: golge.texture}, gM: {value: gM}, sky: {value: pano.texture}, dk: {value: doku}, kp: {value: new T.Vector3()}, zmn: {value: 0}};
const pus = `${gokG}vec3 pusla(vec3 c,vec3 p){vec3 v=p-kp;float t=length(v);vec3 d=v/t;float Tr=exp(-t*.00021);float mu=max(dot(d,SUN),0.);vec3 h=atm(normalize(vec3(d.x,max(d.y,0.)+.04,d.z)))*.80+vec3(1.,.55,.25)*.18*pow(mu,8.);return c*Tr+h*(1.-Tr);}`;
const mat = new T.ShaderMaterial({uniforms: ort, vertexShader: `attribute float tur;attribute float ton;attribute vec3 isik;varying vec3 P,N,E;varying float t0,t1;void main(){P=position;N=normal;E=isik;t0=tur;t1=ton;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,
  fragmentShader: `varying vec3 P,N,E;varying float t0,t1;uniform sampler2D sky,dk;uniform vec3 kp;${GL}${gurultu}${golgeG}${golgeC}${pus}
void main(){vec3 n=normalize(N),v=normalize(kp-P);float dist=length(kp-P);vec3 w=pow(abs(n),vec3(4.));w/=w.x+w.y+w.z;vec3 q=P+t0*t1*7.;
 vec4 A=texture2D(dk,q.zy*.55)*w.x+texture2D(dk,q.xz*.55)*w.y+texture2D(dk,q.xy*.55)*w.z;
 vec4 ax=texture2D(dk,q.zy*2.1),ay=texture2D(dk,q.xz*2.1),az=texture2D(dk,q.xy*2.1);vec4 B=ax*w.x+ay*w.y+az*w.z;
 vec4 bx=texture2D(dk,q.zy*.6),by=texture2D(dk,q.xz*.6),bz=texture2D(dk,q.xy*.6);
 vec3 g=vec3(0.,ax.g-.5,ax.r-.5)*w.x+vec3(ay.r-.5,0.,ay.g-.5)*w.y+vec3(az.r-.5,az.g-.5,0.)*w.z;g+=.9*(vec3(0.,bx.g-.5,bx.r-.5)*w.x+vec3(by.r-.5,0.,by.g-.5)*w.y+vec3(bz.r-.5,bz.g-.5,0.)*w.z);
 vec4 cx=texture2D(dk,q.zy*6.7),cy=texture2D(dk,q.xz*6.7),cz=texture2D(dk,q.xy*6.7);vec4 F=cx*w.x+cy*w.y+cz*w.z;float yk=1.-smoothstep(5.,18.,dist);g+=.9*yk*(vec3(0.,cx.g-.5,cx.r-.5)*w.x+vec3(cy.r-.5,0.,cy.g-.5)*w.y+vec3(cz.r-.5,cz.g-.5,0.)*w.z);
 float yak=1.-smoothstep(12.,60.,dist);vec3 nn=normalize(n-(g-n*dot(g,n))*(t0<.5?.75:.80)*yak);
 vec3 al;float r=length(P.xz);
 if(t0<.5){float a=fb2(P.xz*.35,4);al=mix(vec3(.40,.275,.165),vec3(.57,.44,.29),smoothstep(.25,.7,a))*(.74+.36*B.b+.30*(F.b-.5)*yk+.22*texture2D(dk,mat2(.8,.6,-.6,.8)*P.xz*.31).a);float gr=smoothstep(.45,.62,fb2(P.xz*.09+5.,4))*smoothstep(9.6,14.,r);al=mix(al,vec3(.36,.31,.13)*(.6+.8*B.b),gr*.7);if(r>60.){float gg=fb2(P.xz*.02,5);al=mix(al,mix(vec3(.30,.27,.13),vec3(.50,.38,.22),smoothstep(.3,.6,gg)),smoothstep(60.,200.,r));}}
 else{al=mix(vec3(.50,.425,.325),vec3(.66,.585,.47),smoothstep(.2,.8,A.a));al*=(.84+.30*B.b)*mix(1.,.70+.60*F.b,yk);float ak=texture2D(dk,vec2(q.x+q.z,q.y*.16)*.9).a;al*=.80+.36*ak;
  float li=smoothstep(.62,.80,A.b*.55+B.a*.45);al=mix(al,vec3(.24,.22,.17),li*.45);float l2=smoothstep(.70,.82,texture2D(dk,(q.xy+q.zz)*.43+.3).a);al=mix(al,vec3(.60,.42,.15)*(.6+.6*B.b),l2*.35);
  if(t0>1.5)al*=vec3(.72,.70,.68)+.5*t1;}
 float nl=dot(nn,SUN),sh=0.;if(nl>0.&&dot(n,SUN)>-.1){vec4 z=gM*vec4(P+n*.02,1.);vec3 s=z.xyz*.5+.5;if(s.x<0.||s.x>1.||s.y<0.||s.y>1.)sh=1.;else{float fi=hs(floor(gl_FragCoord.xy))*6.283;float eb=0.,ec=0.;for(int i=0;i<8;i++){float a=float(i)*2.4+fi,rr=sqrt((float(i)+.5)/8.)*.006;float dd=texture2D(gT,s.xy+vec2(cos(a),sin(a)*1.89)*rr).r;if(dd<s.z-.0004){eb+=s.z-dd;ec+=1.;}}
   if(ec<.5)sh=1.;else{float pen=clamp(eb/ec*89.*.011/34.,.00025,.009);for(int i=0;i<20;i++){float a=float(i)*2.4+fi,rr=sqrt((float(i)+.5)/20.)*pen;sh+=texture2D(gT,s.xy+vec2(cos(a),sin(a)*1.89)*rr).r+.0004+rr*.10<s.z?0.:1.;}sh/=20.;}}}
 if(cA>.5)sh*=g2(P,.004,3.);
 vec3 hv=normalize(SUN+v);float fr=pow(1.-max(dot(hv,v),0.),5.);float sp=(.03+.5*fr)*pow(max(dot(nn,hv),0.),16.)*2.;float nv=max(dot(nn,v),.05),lv=dot(SUN,v);float on=.74+.3*max(lv-max(nl,0.)*nv,0.)/max(max(nl,nv),.12);
 float kav=.80+.30*B.b;vec3 e=E*mix(1.,kav,yak)*clamp(1.+1.15*dot(nn-n,vec3(-.25,.92,-.3)),.35,1.8);
 vec3 c=al*(SC*max(nl,0.)*sh*on+max(e,0.)*1.55)+SC*sp*sh*max(nl,0.)*.3;c=pusla(c,P);gl_FragColor=vec4(c/(1.+max(c.r,max(c.g,c.b))),1.);}`});
const sah = new T.Scene(); const mT = new T.Mesh(tas, mat), mA = new T.Mesh(arazi, mat); mT.frustumCulled = mA.frustumCulled = false; sah.add(mT, mA);
// kuru otlar: gerçek yapraklar, rüzgârda salınır
const ot = (() => { const Y = 3, P = [], I = []; for (let i = 0; i <= Y; i++) { const w = 0.5 * (1 - (i / Y) ** 1.5); P.push(-w, i / Y, 0, w, i / Y, 0); if (i) { const a = (i - 1) * 2; I.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); } } const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setIndex(I); const N = 80000, a = new Float32Array(N * 4), b = new Float32Array(N * 4); let k = 0; tohum = 99;
  while (k < N) { const r = R() < 0.03 ? 3.2 + 3.6 * R() : 9.75 + 30 * R() ** 1.7, an = R() * 6.283, x = Math.cos(an) * r, z = Math.sin(an) * r; const y = n2(x * 0.8, z * 0.8) * 0.6 + n2(x * 0.2 + 5, z * 0.2) * 0.6; if (y < 0.56 && R() > 0.06) continue; const m = 5 + Math.floor(R() * 12); for (let j = 0; j < m && k < N; j++, k++) { const xx = x + (R() - 0.5) * 0.16, zz = z + (R() - 0.5) * 0.16; a.set([xx, yuks(xx, zz) - 0.01, zz, (r < 9 ? 0.1 : 0.13) + R() * (r < 9 ? 0.14 : 0.3)], k * 4); b.set([R() * 6.283, 0.15 + R() * 0.75, 0.0035 + R() * 0.004, R()], k * 4); } }
  g.setAttribute('ia', new T.InstancedBufferAttribute(a, 4)); g.setAttribute('ib', new T.InstancedBufferAttribute(b, 4)); g.instanceCount = N; return g; })();
const otMat = new T.ShaderMaterial({uniforms: ort, side: T.DoubleSide, vertexShader: `attribute vec4 ia,ib;uniform float zmn;varying vec3 P;varying float k,s;void main(){k=position.y;s=ib.w;float c=cos(ib.x),q=sin(ib.x);float ru=sin(zmn*1.7+ia.x*.8+ia.z*.5)*.10+sin(zmn*4.1+ib.x*3.)*.035;float eg=ib.y*k*k+ru*k*k;P=ia.xyz+vec3(c*position.x*ib.z*2.-q*eg*ia.w,k*ia.w*(1.-.3*ib.y*k),q*position.x*ib.z*2.+c*eg*ia.w)+vec3(ru*k*k*ia.w,0.,0.);gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
  fragmentShader: `varying vec3 P;varying float k,s;uniform sampler2D sky;uniform vec3 kp;${GL}${golgeG}${pus}void main(){vec3 al=mix(vec3(.42,.31,.13),vec3(.72,.56,.28),k*.6+s*.4);float sh=g1(P+SUN*.03);vec3 v=normalize(P-kp);float ge=pow(max(dot(v,SUN),0.),4.);vec3 c=al*(SC*sh*(.26+.75*ge)+vec3(.30,.33,.42)*(.35+.65*k))*.72;c=pusla(c,P);gl_FragColor=vec4(c/(1.+max(c.r,max(c.g,c.b))),1.);}`});
const mO = new T.Mesh(ot, otMat); mO.frustumCulled = false; sah.add(mO);
const derMat = new T.ShaderMaterial({side: T.DoubleSide, vertexShader: 'varying float z;void main(){gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);z=gl_Position.z*.5+.5;}', fragmentShader: 'varying float z;void main(){gl_FragColor=vec4(z,0.,0.,1.);}'});

// ---------- çizim hedefleri ve son işlem ----------
const HF = T.HalfFloatType; const ana = new T.WebGLRenderTarget(W, H, {type: HF, samples: 4, depthTexture: new T.DepthTexture(W, H, T.UnsignedIntType)});
const kc = (k) => new T.WebGLRenderTarget(Math.round(W / k), Math.round(H / k), {type: HF, depthBuffer: false}); const isn = kc(3), is2 = kc(3), b1 = kc(4), b2 = kc(4), b3 = kc(16), b4 = kc(16);
const inv = {value: new T.Matrix4()};
const arka = new T.ShaderMaterial({depthTest: false, depthWrite: false, uniforms: {...ort, inv}, vertexShader: SV, fragmentShader: `varying vec2 u;uniform mat4 inv;uniform vec3 kp;uniform sampler2D sky;${GL}${gokOrnek}void main(){vec4 a=inv*vec4(u*2.-1.,1.,1.);vec3 d=normalize(a.xyz/a.w-kp);vec3 c=gok(sky,d);float mu=dot(d,SUN);c+=vec3(1.,.72,.42)*22.*smoothstep(.99990,.99997,mu);gl_FragColor=vec4(c/(1.+max(c.r,max(c.g,c.b))),1.);}`});
const huz = new T.ShaderMaterial({depthTest: false, uniforms: {...ort, inv, dz: {value: ana.depthTexture}}, vertexShader: SV, fragmentShader: `varying vec2 u;uniform mat4 inv;uniform vec3 kp;uniform sampler2D dz;${GL}${golgeG}float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}void main(){float z=texture2D(dz,u).r;vec4 a=inv*vec4(u*2.-1.,z*2.-1.,1.);vec3 v=a.xyz/a.w-kp;float t=min(length(v),30.);vec3 d=normalize(v);float j=hs(floor(gl_FragCoord.xy)),s=0.;for(int i=0;i<28;i++){vec3 p=kp+d*t*(float(i)+j)/28.;s+=g1(p)*exp(-max(p.y,0.)*.16);}gl_FragColor=vec4(s/28.*t,min(length(v),200.),0.,1.);}`});
const bul = (r, derin) => new T.ShaderMaterial({depthTest: false, uniforms: {t: {value: null}, y: {value: new T.Vector2()}}, vertexShader: SV, fragmentShader: `varying vec2 u;uniform sampler2D t;uniform vec2 y;void main(){vec4 c=texture2D(t,u);vec4 s=vec4(0.);float w=0.;for(int i=-${r};i<=${r};i++){vec4 q=texture2D(t,u+y*float(i));float k=exp(-float(i*i)/${(r * r / 3).toFixed(2)})${derin ? '*exp(-abs(q.g-c.g)/(.06*c.g+.05))' : ''};s+=${derin ? 'q' : 'min(q,vec4(12.))'}*k;w+=k;}gl_FragColor=s/w;}`});
const bD = bul(7, true), bB = bul(9, false), kop = new T.ShaderMaterial({depthTest: false, uniforms: {t: {value: null}, ak: {value: 1}}, vertexShader: SV, fragmentShader: 'varying vec2 u;uniform sampler2D t;uniform float ak;vec3 ac(vec3 c){return c/max(1.-max(c.r,max(c.g,c.b)),.02);}void main(){vec3 c=texture2D(t,u).rgb;gl_FragColor=vec4(min(ak>.5?ac(c):c,vec3(14.)),1.);}'});
const bula = (m, a, b, w, h) => { m.uniforms.t.value = a.texture; m.uniforms.y.value.set(1 / w, 0); gec(m, b); m.uniforms.t.value = b.texture; m.uniforms.y.value.set(0, 1 / h); gec(m, a); };
const odk = {value: 5}, apr = {value: 0}; const alan = new T.WebGLRenderTarget(W, H, {type: HF, depthBuffer: false});
const dofM = new T.ShaderMaterial({depthTest: false, uniforms: {a: {value: ana.texture}, dz: {value: ana.depthTexture}, odk, apr, px: {value: new T.Vector2(1 / W, 1 / H)}}, vertexShader: SV, fragmentShader: `varying vec2 u;uniform sampler2D a,dz;uniform float odk,apr;uniform vec2 px;float Z(vec2 q){float z=texture2D(dz,q).r*2.-1.;return 2.*yk*uz/(uz+yk-z*(uz-yk));}vec3 ac(vec3 c){return c/max(1.-max(c.r,max(c.g,c.b)),.02);}
float C(float z){return clamp(apr*abs(z-odk)/z,0.,${(H / 1920 * 30).toFixed(1)});}float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){float z0=Z(u),c0=C(z0);vec3 s=ac(texture2D(a,u).rgb);float w=1.;float R=${(H / 1920 * 30).toFixed(1)};float f=hs(gl_FragCoord.xy)*6.283;if(apr>0.)for(int i=0;i<64;i++){float r=sqrt((float(i)+.5)/64.)*R,g=float(i)*2.39996+f;vec2 q=u+vec2(cos(g),sin(g))*r*px;float z=Z(q),c=C(z);if(z>z0+.02*z0)c=min(c,c0);float k=smoothstep(r-1.5,r+1.5,c);k/=1.+c*c*.03;s+=min(ac(texture2D(a,q).rgb),vec3(9.))*k;w+=k;}s/=w;gl_FragColor=vec4(s/(1.+max(s.r,max(s.g,s.b))),1.);}`.replaceAll('yk', '0.1').replaceAll('uz', '14000.')});
const son = new T.ShaderMaterial({depthTest: false, uniforms: {...ort, inv, a: {value: alan.texture}, i: {value: isn.texture}, b: {value: b1.texture}, c: {value: b3.texture}}, vertexShader: SV, fragmentShader: `varying vec2 u;uniform mat4 inv;uniform vec3 kp;uniform sampler2D a,i,b,c;${GL}
vec3 ac(vec3 c){return c/max(1.-max(c.r,max(c.g,c.b)),.02);}float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){vec4 q=inv*vec4(u*2.-1.,1.,1.);vec3 d=normalize(q.xyz/q.w-kp);float mu=dot(d,SUN);float ph=.0796*(1.-.40)/pow(1.40-1.265*mu,1.5);vec2 r=u-.5;vec3 k=ac(texture2D(a,u).rgb);k+=SC*texture2D(i,u).r*ph*.022;k=k*.84+texture2D(b,u).rgb*.08+texture2D(c,u).rgb*.08;k*=(1.-.6*dot(r,r)*1.2)*.92;
 mat3 m1=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),m2=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);k=m1*k;k=(k*(k+.0245786)-.000090537)/(k*(.983729*k+.4329510)+.238081);k=clamp(m2*k,0.,1.);
 k=mix(12.92*k,1.055*pow(max(k,vec3(.0031308)),vec3(1./2.4))-.055,step(.0031308,k));k+=(hs(gl_FragCoord.xy)-.5)*.010;gl_FragColor=vec4(k,1.);}`});
//HAZIR
