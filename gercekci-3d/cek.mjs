// node cek.mjs <klasör> <w> <h> <rays> <sade 0/1> <kareler: "0,200" ya da "0-448">
import p from 'puppeteer-core'; import fs from 'fs';
const KOK = import.meta.dirname; const [, , dir, w, h, rays, sade, ks] = process.argv; fs.mkdirSync(dir, {recursive: true});
const L = ks.includes('-') ? (([a, b]) => Array.from({length: b - a}, (_, i) => a + i))(ks.split('-').map(Number)) : ks.split(',').map(Number);
const ad = (f) => `${dir}/${String(f).padStart(5, '0')}.jpg`; const kalan = L.filter((f) => !fs.existsSync(ad(f)));
const b = await p.launch({executablePath: '/usr/bin/google-chrome', headless: true, protocolTimeout: 0, args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']});
const s = await b.newPage(); s.on('console', (m) => console.log('>', m.text().slice(0, 900))); s.on('pageerror', (e) => console.log('HATA', e.message));
await s.goto(`file://${KOK}/i.html?w=${w}&h=${h}&rays=${rays}`); await s.waitForFunction('window.hazir', {timeout: 0});
await s.evaluate(() => Promise.all([document.fonts.load('900 50px Kalin', 'ŞİĞ'), document.fonts.load('900 50px Kalin', 'ABC')])); console.log('hazırlık', await s.evaluate(() => window.hazirla()));
if (await s.evaluate(() => !!window.kayit)) { const n = await s.evaluate(() => window.kayit.length); const q = []; for (let i = 0; i < n; i += 6e6) q.push(await s.evaluate((i) => window.kayit.slice(i, i + 6e6), i)); fs.writeFileSync(KOK + '/onbellek.js', 'window.ONB="' + q.join('') + '"'); }
await s.evaluate(() => { window.kayit = null; });
const son = Date.now() + 1000 * +(process.env.SURE || 540); let t = Date.now(), n = 0;
for (const f of kalan) { if (Date.now() > son) break; const u = await s.evaluate((f, q) => window.kare(f, q), f * +(process.env.KARE || 1), sade === '1'); fs.writeFileSync(ad(f), Buffer.from(u.split(',')[1], 'base64')); n++; }
console.log(n, 'kare', ((Date.now() - t) / 1000 / Math.max(n, 1)).toFixed(2), 'sn/kare, kalan', kalan.length - n); await b.close();
