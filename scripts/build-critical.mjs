#!/usr/bin/env node
/* The first screen of the home page is painted from the server's first answer: the rules it needs are copied out of
 * munister.css and theme.css into <style id="critical"> of the five home pages, and the two files themselves are linked
 * right under the opening. The files still have the last word: nothing is ever styled only here.
 *
 *   node scripts/build-critical.mjs     after any change to munister.css, theme.css, the header or the opening
 *
 * Needs Chrome and Node 22. Look at the page afterwards with both files blocked: the first screen must be the same. */
import { readFileSync, writeFileSync, mkdtempSync, rmSync, existsSync, statSync } from 'node:fs';
import { createServer } from 'node:http';
import { spawn } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join, extname } from 'node:path';

const FILES = ['munister.css', 'theme.css'], PAGES = ['index.html', 'uk/index.html', 'it/index.html', 'fr/index.html', 'de/index.html'];
const SIZES = [[360, 740], [412, 915], [768, 1024], [1024, 768], [1440, 1000], [1920, 1200]];
const LINKS = /<link rel="stylesheet" href="\/munister\.css\?v=\d+">\n<link rel="stylesheet" href="\/theme\.css\?v=\d+">\n/;

// css → [{ at: ['@media …'], head: 'selector' | '@font-face', body }], in order
function parse(css, at = []) {
  css = css.replace(/\/\*[\s\S]*?\*\//g, ''); const out = []; let i = 0;
  const skip = k => { const q = css[k]; for (k++; css[k] !== q; k++) if (css[k] === '\\') k++; return k; };
  while (i < css.length) {
    let k = i; while (k < css.length && css[k] !== '{' && css[k] !== ';') k = css[k] === '"' || css[k] === "'" ? skip(k) + 1 : k + 1;
    if (k >= css.length) break; const head = css.slice(i, k).trim(); if (css[k] === ';') { i = k + 1; continue; }
    let d = 1, e = k + 1; while (d) { const c = css[e]; if (c === '"' || c === "'") e = skip(e); else if (c === '{') d++; else if (c === '}') d--; e++; }
    const body = css.slice(k + 1, e - 1).trim(); i = e;
    if (/^@(media|supports|container|layer)/.test(head)) out.push(...parse(body, [...at, head])); else out.push({ at, head, body });
  }
  return out;
}

const TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
const server = createServer((q, r) => {
  let f = '.' + decodeURIComponent(q.url.split('?')[0]); if (existsSync(f) && statSync(f).isDirectory()) f = join(f, 'index.html');
  if (!existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPE[extname(f)] || 'application/octet-stream' }); r.end(readFileSync(f));
}).listen(0, '127.0.0.1'); await new Promise(ok => server.once('listening', ok));

const rules = FILES.flatMap(f => parse(readFileSync(f, 'utf8')));
const plain = h => h.replace(/::?(before|after|hover|focus-visible|focus-within|focus|active|visited|placeholder|marker|selection|backdrop|-[a-z-]+)(\([^)]*\))?/g, '').replace(/(^|[\s>+~,])(?=[,>+~]|$)/g, '$1*');
const style = rules.map((r, i) => [i, r]).filter(([, r]) => !r.head.startsWith('@')).map(([i, r]) => [i, plain(r.head)]);
const used = new Set(), dir = mkdtempSync(join(tmpdir(), 'critical-'));
const chrome = spawn(process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--remote-debugging-port=0', '--no-first-run', '--user-data-dir=' + dir, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const ws = new WebSocket(await new Promise(ok => { let b = ''; chrome.stderr.on('data', d => { b += d; const m = b.match(/ws:\/\/\S+/); if (m) ok(m[0]); }); }));
await new Promise(ok => { ws.onopen = ok; });
let id = 0; const wait = new Map(); ws.onmessage = m => { const d = JSON.parse(m.data); wait.get(d.id)?.(d.result); };
const send = (method, params = {}, sessionId) => new Promise(ok => { wait.set(++id, ok); ws.send(JSON.stringify({ id, method, params, sessionId })); });
await Promise.all(PAGES.map(async page => {
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' }), { sessionId: s } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Page.enable', {}, s); await send('Page.navigate', { url: `http://127.0.0.1:${server.address().port}/${page}` }, s);
  const run = async expression => { const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true }, s); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description); return r.result.value; };
  for (let k = 0; k < 100 && !(await run(`location.href!=='about:blank'&&document.readyState==='complete'`)); k++) await new Promise(ok => setTimeout(ok, 50));
  for (const [width, height] of SIZES) {
    await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: width < 800 }, s);
    const hit = await run(`(()=>{const near=e=>e.getBoundingClientRect().top<innerHeight+40;return ${JSON.stringify(style)}.filter(([i,q])=>{try{return [...document.querySelectorAll(q)].some(near)}catch(e){return true}}).map(x=>x[0])})()`);
    hit.forEach(i => used.add(i));
  }
}));
ws.close(); chrome.kill(); server.close(); await new Promise(ok => setTimeout(ok, 300)); rmSync(dir, { recursive: true, force: true });

const text = rules.filter((r, i) => used.has(i)).map(r => r.body).join(';'), tidy = s => s.replace(/\s*\n\s*/g, ' ').replace(/\s{2,}/g, ' ');
let css = '', open = [];
rules.forEach((r, i) => {
  if (!(used.has(i) || r.head === '@font-face' || (r.head.startsWith('@keyframes') && new RegExp('\\b' + r.head.split(/\s+/)[1] + '\\b').test(text)))) return;
  if (r.at.join() !== open.join()) { css += '}'.repeat(open.length) + r.at.map(a => tidy(a) + '{').join(''); open = r.at; }
  css += `${tidy(r.head)}{${tidy(r.body)}}`;
});
css += '}'.repeat(open.length);

for (const page of PAGES) {
  let html = readFileSync(page, 'utf8'); const links = html.match(LINKS)[0];
  html = html.replace(LINKS, '');
  if (html.includes('<style id="critical">')) html = html.replace(/<style id="critical">[\s\S]*?<\/style>/, () => `<style id="critical">${css}</style>`);
  else html = html.replace('<link rel="preload" href="/fonts/', () => `<style id="critical">${css}</style>\n<link rel="preload" href="/fonts/`);
  const end = html.indexOf('</section>', html.indexOf('<section class="opening">')) + '</section>'.length;
  html = html.slice(0, end) + html.slice(end).replace(/^\n?/, '\n' + links); writeFileSync(page, html);
}
console.log(`${used.size} of ${rules.length} rules, ${css.length} bytes, in ${PAGES.length} pages`); process.exit(0);
