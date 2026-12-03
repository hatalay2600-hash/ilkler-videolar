import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
import path from 'node:path';
const frames = process.argv.slice(2).map(Number);
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const browser = await openBrowser('chrome', {browserExecutable: '/usr/bin/google-chrome'});
const composition = await selectComposition({serveUrl, id: 'Video', puppeteerInstance: browser, browserExecutable: '/usr/bin/google-chrome'});
for (const fr of frames) {
  try {
    await renderStill({composition, serveUrl, frame: fr, output: `onizleme/k${String(fr).padStart(4, '0')}.png`, puppeteerInstance: browser, browserExecutable: '/usr/bin/google-chrome', scale: 0.5});
    console.log('ok', fr);
  } catch (e) { console.log('HATA', fr, String(e.message).slice(0, 200)); }
}
await browser.close({silent: true});
