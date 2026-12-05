// SessionStart, in a cloud session alone. A container starts with no node_modules, or with those of an earlier
// run whose lock has changed since, and every script and hook of the pipeline needs them. So the packages are
// installed where the lock's hash differs from the one the last install left.
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { spawnSync } from 'child_process';
import { fileURLToPath } from 'url';

if (process.env.CLAUDE_CODE_REMOTE !== 'true') process.exit(0);
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const hash = crypto.createHash('sha256').update(fs.readFileSync(path.join(root, 'package-lock.json'))).digest('hex');
const stamp = path.join(root, 'node_modules', '.lock-hash');
if (fs.existsSync(stamp) && fs.readFileSync(stamp, 'utf8') === hash) process.exit(0);
const r = spawnSync('npm', ['ci'], { cwd: root, encoding: 'utf8' });
if (r.status !== 0) { console.log(`npm ci failed in ${root}: run it by hand before anything else.\n${r.stderr}`); process.exit(0); }
fs.writeFileSync(stamp, hash);
console.log('Installed the packages with npm ci.');
