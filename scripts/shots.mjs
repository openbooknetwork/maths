// Captures pages of one story from a build of its own, in one command that leaves no server running.
//   node scripts/shots.mjs <story> <out dir> [page id ...]
// It builds the story into <out dir>/site, serves that folder on a free port while the captures are taken, and runs
// scripts/screenshot.mjs on it, which prints each page's console errors. With no page id it captures every page.
// The SHOT_ settings of scripts/screenshot.mjs pass through, and SHOT_WAIT is 1500 here, which a figure of hesap
// needs to draw. Each agent gives its own <out dir>, so no agent's build reaches another's captures.
import { spawn, spawnSync } from 'child_process';
import fs from 'fs';
import http from 'http';
import path from 'path';
import { root, storyDir } from './story-dir.mjs';

const [story, out, ...named] = process.argv.slice(2);
const dir = story && storyDir(story);
if (!dir || !out) { console.error('usage: node scripts/shots.mjs <story> <out dir> [page id ...], from the repo root'); process.exit(2); }
process.chdir(root);
const site = path.join(out, 'site');
const built = spawnSync('./node_modules/.bin/kitap', ['build', '--story', story, '--out', site], { encoding: 'utf8' });
if (built.status !== 0) { console.error(`the build of ${story} failed:\n${built.stdout}${built.stderr}`); process.exit(1); }
const ids = named.length ? named : fs.readdirSync(path.join(dir, 'pages')).filter(n => /^\d{3}-/.test(n)).sort().map(n => n.replace(/^\d{3}-/, ''));

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.png': 'image/png' };
const server = http.createServer((req, res) => {
  let file = path.join(site, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!fs.existsSync(file)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': TYPES[path.extname(file)] ?? 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const url = `http://127.0.0.1:${server.address().port}/${story}/`;
const shots = spawn('node', [path.join('scripts', 'screenshot.mjs'), url, out, ...ids], { stdio: 'inherit', env: { SHOT_WAIT: '1500', ...process.env } });
for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(signal, () => shots.kill(signal));
shots.on('exit', code => { server.close(); process.exit(code ?? 1); });
